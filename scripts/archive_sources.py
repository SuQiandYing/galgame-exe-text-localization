from __future__ import annotations

import argparse
import hashlib
import html
import ipaddress
import json
import os
import re
import socket
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, getproxies

if __package__:
    from .experience_privacy import HOME_PATH
else:
    from experience_privacy import HOME_PATH

ROOT = Path(__file__).resolve().parents[1]
RECORDS_PATH = ROOT / "sources" / "source-records.json"
NOTES_ROOT = ROOT / "references" / "source-notes"
GARBro_SOURCE = ROOT / "sources" / "garbro-source.json"
REFRESH_REPORT = ROOT / "reports" / "source-refresh-report.json"
USER_AGENT = "galgame-exe-text-localization-source-notes/2.0"
MAX_RESPONSE_BYTES = 16 * 1024 * 1024
TIMEOUT_SECONDS = 25
URL_PATTERN = re.compile(r"https?://[^)\s>]+")


class VisibleTextExtractor(HTMLParser):
    ignored_tags = {
        "script", "style", "noscript", "svg", "canvas", "template",
        "nav", "header", "footer", "aside", "form", "button", "select", "option",
    }
    block_tags = {
        "address", "article", "blockquote", "br", "dd", "div", "dl", "dt",
        "h1", "h2", "h3", "h4", "h5", "h6", "hr", "li", "main", "p",
        "pre", "section", "table", "td", "th", "tr", "ul", "ol",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.content_parts: list[str] = []
        self.ignored_depth = 0
        self.content_depth = 0
        self.content_stack: list[tuple[str, bool]] = []
        self.title_parts: list[str] = []
        self.in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        class_value = " ".join(value or "" for key, value in attrs if key.lower() == "class")
        is_content = tag in {"article", "main"} or (tag == "div" and re.search(r"(?:post[-_]content|article[-_]content|entry[-_]content|markdown|document)", class_value, re.I) is not None)
        self.content_stack.append((tag, is_content))
        if is_content:
            self.content_depth += 1
        if tag == "title":
            self.in_title = True
        if tag in self.ignored_tags:
            self.ignored_depth += 1
        if self.ignored_depth == 0 and tag in self.block_tags:
            self.parts.append("\n")
            if self.content_depth:
                self.content_parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        if self.ignored_depth == 0 and tag in self.block_tags and self.content_depth:
            self.content_parts.append("\n")
        if self.ignored_depth and tag in self.ignored_tags:
            self.ignored_depth -= 1
        if self.ignored_depth == 0 and tag in self.block_tags:
            self.parts.append("\n")
        for index in range(len(self.content_stack) - 1, -1, -1):
            if self.content_stack[index][0] == tag:
                removed = self.content_stack[index:]
                del self.content_stack[index:]
                self.content_depth -= sum(is_content for _, is_content in removed)
                break

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.ignored_depth == 0:
            self.parts.append(data)
            if self.content_depth:
                self.content_parts.append(data)

    def title(self) -> str:
        return re.sub(r"\s+", " ", html.unescape("".join(self.title_parts))).strip()

    def text(self) -> str:
        source = self.content_parts if any(value.strip() for value in self.content_parts) else self.parts
        value = html.unescape("".join(source))
        lines: list[str] = []
        for raw_line in value.splitlines():
            line = re.sub(r"[ \t\f\v]+", " ", raw_line).strip()
            if line and (not lines or lines[-1] != line):
                lines.append(line)
        return "\n".join(lines)


def canonical_url(url: str) -> str:
    parts = urlsplit(url.rstrip(".,;"))
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path, parts.query, ""))


def source_urls() -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT).as_posix()
        if relative.startswith("references/source-notes/") or relative.startswith("references/local-library/"):
            continue
        text = path.read_text(encoding="utf-8")
        for raw_url in URL_PATTERN.findall(text):
            url = canonical_url(raw_url)
            result.setdefault(url, []).append(relative)
    return result


def github_raw_url(url: str) -> str | None:
    parts = urlsplit(url)
    if parts.netloc.lower() != "github.com":
        return None
    segments = [unquote(part) for part in parts.path.split("/") if part]
    if len(segments) < 5 or segments[2] != "blob":
        return None
    owner, repository, _, commit = segments[:4]
    return f"https://raw.githubusercontent.com/{owner}/{repository}/{commit}/" + "/".join(segments[4:])


def github_tree_api_url(url: str) -> str | None:
    parts = urlsplit(url)
    if parts.netloc.lower() != "github.com":
        return None
    segments = [unquote(part) for part in parts.path.split("/") if part]
    if len(segments) < 4 or segments[2] != "tree":
        return None
    owner, repository, _, commit = segments[:4]
    return f"https://api.github.com/repos/{owner}/{repository}/git/trees/{commit}?recursive=1"


def github_wiki_url(url: str) -> str | None:
    parts = urlsplit(url)
    if parts.netloc.lower() != "github.com":
        return None
    segments = [unquote(part) for part in parts.path.split("/") if part]
    if len(segments) < 5 or segments[2] != "blob" or not segments[1].endswith(".wiki"):
        return None
    owner = segments[0]
    repository = segments[1][:-5]
    page = "/".join(segments[4:])
    if page.lower().endswith(".md"):
        page = page[:-3]
    return f"https://github.com/{owner}/{repository}/wiki/{quote(page, safe='/-')}"


def fetch_candidates(url: str) -> list[str]:
    candidates: list[str] = []
    raw_url = github_raw_url(url)
    tree_url = github_tree_api_url(url)
    if raw_url:
        candidates.append(raw_url)
    if tree_url:
        candidates.append(tree_url)
    wiki_url = github_wiki_url(url)
    if wiki_url:
        candidates.append(wiki_url)
    candidates.append(url)
    return list(dict.fromkeys(candidates))


def decode_text(data: bytes, content_type: str) -> str:
    match = re.search(r"charset=([\w.-]+)", content_type, re.I)
    encodings = [match.group(1)] if match else []
    encodings.extend(["utf-8", "utf-8-sig", "cp932", "gb18030", "latin-1"])
    for encoding in encodings:
        try:
            return data.decode(encoding)
        except (LookupError, UnicodeDecodeError):
            continue
    return data.decode("utf-8", errors="replace")


def github_tree_summary(decoded: str, url: str) -> tuple[str, str]:
    payload = json.loads(decoded)
    entries = payload.get("tree")
    if not isinstance(entries, list):
        raise ValueError("GitHub tree response has no file list")
    parts = [part for part in urlsplit(url).path.split("/") if part]
    repository = parts[1] if len(parts) > 1 else "GitHub repository"
    commit = parts[3] if len(parts) > 3 else str(payload.get("sha", "unknown"))
    lines = [
        f"仓库：{repository}",
        f"固定提交：{commit}",
        f"文件条目：{len(entries)}",
        "",
        "## 文件树",
        "",
    ]
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        path = entry.get("path")
        kind = entry.get("type")
        size = entry.get("size")
        if not isinstance(path, str) or not isinstance(kind, str):
            continue
        suffix = f"，{size} bytes" if isinstance(size, int) else ""
        lines.append(f"- {chr(96)}{path}{chr(96)} · {kind}{suffix}")
    if payload.get("truncated"):
        lines.extend(["", "GitHub 返回的文件树被截断，以上列表不是完整树。"])
    return f"{repository} 固定提交文件树", "\n".join(lines)


class PublicRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_fetch_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str, fetch_url: str) -> tuple[bytes, str, str]:
    validate_fetch_url(fetch_url)
    request = Request(fetch_url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    opener = build_opener(PublicRedirectHandler())
    with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
        chunks: list[bytes] = []
        total = 0
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_RESPONSE_BYTES:
                raise ValueError(f"response exceeds {MAX_RESPONSE_BYTES} bytes")
            chunks.append(chunk)
        final_url = response.geturl()
        validate_fetch_url(final_url)
        return b"".join(chunks), response.headers.get("Content-Type", ""), final_url


def validate_fetch_url(url: str) -> None:
    parts = urlsplit(url)
    if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
        raise ValueError(f"unsupported source URL: {url}")
    if parts.username is not None or parts.password is not None:
        raise ValueError(f"source URL must not contain credentials: {url}")
    hostname = parts.hostname.rstrip(".").lower()
    if hostname in {"localhost", "localhost.localdomain"} or hostname.endswith(".localhost") or hostname.endswith(".local"):
        raise ValueError(f"source URL resolves to a local hostname: {url}")
    literal_address: ipaddress.IPv4Address | ipaddress.IPv6Address | None = None
    try:
        literal_address = ipaddress.ip_address(hostname)
        addresses = [literal_address]
    except ValueError:
        try:
            addresses = [
                ipaddress.ip_address(result[4][0])
                for result in socket.getaddrinfo(
                    hostname,
                    parts.port or (443 if parts.scheme.lower() == "https" else 80),
                    type=socket.SOCK_STREAM,
                )
            ]
        except OSError as exc:
            raise ValueError(f"source hostname cannot be resolved: {hostname}") from exc
    if not addresses:
        raise ValueError(f"source URL has no resolved address: {url}")
    if any(not address.is_global for address in addresses):
        proxy = getproxies().get(parts.scheme.lower())
        if literal_address is not None or not proxy:
            raise ValueError(f"source URL must resolve to a public address: {url}")


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    os.close(descriptor)
    temporary = Path(temporary_name)
    try:
        temporary.write_text(content, encoding="utf-8", newline="\n")
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def source_slug(url: str) -> str:
    parts = urlsplit(url)
    path = unquote(parts.path).strip("/") or "root"
    value = f"{parts.netloc}-{path}"
    value = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    return value[:150] or "source"


def unique_note_path(url: str, used: set[str]) -> Path:
    base = source_slug(url)
    candidate = base
    counter = 2
    while f"{candidate}.md" in used:
        candidate = f"{base}-{counter}"
        counter += 1
    used.add(f"{candidate}.md")
    return NOTES_ROOT / f"{candidate}.md"


def title_from_content(url: str, content: str, html_title: str = "") -> str:
    if html_title:
        return html_title
    code_suffixes = {
        ".c", ".h", ".cpp", ".cc", ".hpp", ".cs", ".cjs", ".js", ".json", ".py", ".rs", ".toml", ".xml", ".yaml", ".yml",
    }
    source_path = unquote(urlsplit(url).path).strip("/")
    if Path(source_path).suffix.lower() in code_suffixes:
        parts = [part for part in source_path.split("/") if part]
        if len(parts) >= 2:
            return "/".join(parts[-2:])
        if parts:
            return parts[-1]
    for line in content.splitlines():
        value = line.strip().lstrip("#").strip()
        if value.startswith(("来源：", "Source:", "http://", "https://")):
            continue
        if value in {"本地网页文字摘录", "Local web page text"}:
            continue
        if value and len(value) < 180:
            return value
    path = unquote(urlsplit(url).path).strip("/")
    return path.split("/")[-1] if path else urlsplit(url).netloc


def clean_web_text(content: str) -> str:
    navigation_lines = {
        "Actions", "Code", "Developer", "Demo", "Download", "Home", "Issues",
        "Login", "Plugins", "Projects", "Pull requests", "Repository navigation",
        "Search Features", "Security and quality", "Share", "Sign in", "Table of Contents",
        "Table of contents",
        "BranchesTags", "Folders and files", "Last commit date", "Last commit message",
        "Name", "Open more actions menu", "Repository files navigation",
        "Jump to bottom",
    }
    lines: list[str] = []
    for raw_line in content.splitlines():
        line = raw_line.rstrip()
        if not line.strip():
            lines.append("")
            continue
        stripped = line.strip()
        if stripped in navigation_lines or stripped == "On this page":
            continue
        if stripped == "·" or re.fullmatch(r"\d+ revisions", stripped):
            continue
        if re.search(r" edited this page ", stripped):
            continue
        if len(lines) < 12 and re.match(r"^(?:Created|Updated)\s*\d{4}", stripped):
            continue
        if len(lines) < 12 and re.match(r"^\|?Word count:", stripped):
            continue
        if len(lines) < 12 and re.match(r"^by\s+[^ ]", stripped, re.I):
            continue
        lines.append(line)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and (lines[0].lstrip().startswith("#") or lines[0].startswith("来源：") or lines[0].startswith("Source:")):
        lines.pop(0)
        while lines and not lines[0].strip():
            lines.pop(0)
    compact: list[str] = []
    for line in lines:
        if line.strip() and compact and compact[-1].strip() == line.strip():
            continue
        compact.append(line)
    while compact and not compact[-1].strip():
        compact.pop()
    return "\n".join(compact).strip()


def code_language(url: str) -> str:
    suffix = Path(unquote(urlsplit(url).path)).suffix.lower()
    return {
        ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp", ".hpp": "cpp",
        ".cs": "csharp", ".js": "javascript", ".json": "json", ".md": "markdown",
        ".py": "python", ".rs": "rust", ".toml": "toml", ".xml": "xml",
        ".yaml": "yaml", ".yml": "yaml",
    }.get(suffix, "text")


def relative_reference(reference: str) -> str:
    target = ROOT / reference.replace("\\", "/")
    return Path(os.path.relpath(target, NOTES_ROOT)).as_posix()


def render_note(record: dict[str, object], content: str, content_kind: str) -> str:
    lines = [
        f"# {record['title']}",
        "",
        "## 资料卡片",
        "",
        f"- 原始网址：{record['url']}",
        f"- 来源类型：{record['kind']}",
        f"- 资料状态：{record['status']}",
        f"- 抓取时间：{record.get('fetched_at', '未记录')}",
        f"- 内容校验：{record.get('source_sha256', '未记录')}",
        "",
        "## 本地使用范围",
        "",
        "本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。",
    ]
    if record.get("fetch_url") and record.get("fetch_url") != record.get("url"):
        lines.insert(5, f"- 实际读取地址：{record['fetch_url']}")
    references = record.get("references", [])
    if isinstance(references, list) and references:
        lines.extend(["", "本项目中引用它的文档：", ""])
        for reference in references:
            if isinstance(reference, str):
                lines.append(f"- [{reference}]({relative_reference(reference)})")
    lines.extend(["", "## 提取内容", ""])
    if not content:
        lines.append("该来源当前没有可读取的本地正文。")
    elif content_kind == "code":
        fence = chr(96) * 3
        longest = max((len(match.group(0)) for match in re.finditer(chr(96) + r"+", content)), default=0)
        if longest >= len(fence):
            fence = chr(96) * (longest + 1)
        lines.extend([f"{fence}{code_language(str(record['url']))}", content, fence])
    else:
        lines.append(content)
    lines.extend(["", "## 证据边界", "", "这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。", ""])
    return "\n".join(lines)


def write_note(record: dict[str, object], content: str, content_kind: str, note_path: Path) -> dict[str, object]:
    NOTES_ROOT.mkdir(parents=True, exist_ok=True)
    # Keep the upstream byte digest, and hash the anonymized excerpt separately.
    record["title"] = HOME_PATH.sub("{PROFILE}", str(record["title"]))
    content = HOME_PATH.sub("{PROFILE}", content)
    body = render_note(record, content, content_kind)
    atomic_write(note_path, body + "\n")
    record["note_file"] = str(note_path.relative_to(ROOT)).replace("\\", "/")
    record["note_sha256"] = hashlib.sha256(note_path.read_bytes()).hexdigest()
    record["content_sha256"] = hashlib.sha256(content.encode("utf-8")).hexdigest() if content else None
    record["content_kind"] = content_kind
    return record


def update_note_references(record: dict[str, object], note_path: Path, references: list[str]) -> dict[str, object]:
    text = note_path.read_text(encoding="utf-8")
    reference_lines = ["本项目中引用它的文档：", ""]
    for reference in sorted(set(references)):
        reference_lines.append(f"- [{reference}]({relative_reference(reference)})")
    replacement = "\n" + "\n".join(reference_lines) + "\n"
    pattern = re.compile(r"\n本项目中引用它的文档：\n(?:\n- .*?\n)+")
    if references:
        if pattern.search(text):
            text = pattern.sub(replacement, text, count=1)
        else:
            text = text.replace("\n## 提取内容\n", replacement + "\n## 提取内容\n", 1)
    else:
        text = pattern.sub("\n", text, count=1)
    atomic_write(note_path, text)
    record["references"] = sorted(set(references))
    record["note_sha256"] = hashlib.sha256(note_path.read_bytes()).hexdigest()
    return record


def load_records() -> dict[str, dict[str, object]]:
    if not RECORDS_PATH.is_file():
        return {}
    data = json.loads(RECORDS_PATH.read_text(encoding="utf-8"))
    return {str(item["url"]): item for item in data.get("records", [])}


def save_records(records: list[dict[str, object]]) -> None:
    records.sort(key=lambda item: str(item["url"]))
    data = {
        "format": "local-source-notes-v2",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "url_count": len(records),
        "available_count": sum(item.get("status") in {"archived", "local-existing", "stale-local"} for item in records),
        "unavailable_count": sum(item.get("status") == "unavailable" for item in records),
        "records": records,
    }
    atomic_write(RECORDS_PATH, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def retain_stale_note(
    existing: dict[str, object],
    note_path: Path,
    references: list[str],
    checked_at: str,
    error: str,
) -> dict[str, object]:
    record = dict(existing)
    record["references"] = sorted(set(references))
    record["status"] = "stale-local"
    record["last_checked_at"] = checked_at
    record["last_error"] = error
    text = note_path.read_text(encoding="utf-8")
    text = re.sub(r"^- 资料状态：.*$", "- 资料状态：stale-local", text, count=1, flags=re.MULTILINE)
    check_line = f"- 最近检查：{checked_at}"
    error_line = f"- 最近错误：{error}"
    if re.search(r"^- 最近检查：.*$", text, flags=re.MULTILINE):
        text = re.sub(r"^- 最近检查：.*$", check_line, text, count=1, flags=re.MULTILINE)
    else:
        text = text.replace("- 资料状态：stale-local\n", f"- 资料状态：stale-local\n{check_line}\n", 1)
    if re.search(r"^- 最近错误：.*$", text, flags=re.MULTILINE):
        text = re.sub(r"^- 最近错误：.*$", error_line, text, count=1, flags=re.MULTILINE)
    else:
        text = text.replace(check_line + "\n", check_line + "\n" + error_line + "\n", 1)
    atomic_write(note_path, text)
    record["note_sha256"] = hashlib.sha256(note_path.read_bytes()).hexdigest()
    return record


def fetch_one(url: str, references: list[str], existing: dict[str, object] | None, refresh: bool, note_path: Path) -> dict[str, object]:
    if existing:
        note = existing.get("note_file")
        if isinstance(note, str) and (ROOT / note).is_file():
            if not refresh:
                record = dict(existing)
                old_references = sorted(set(existing.get("references", []))) if isinstance(existing.get("references"), list) else []
                new_references = sorted(set(references))
                if old_references != new_references:
                    return update_note_references(record, note_path, new_references)
                record["note_sha256"] = hashlib.sha256(note_path.read_bytes()).hexdigest()
                return record

    if url == "https://morkt.github.io/GARbro/supported.html" and GARBro_SOURCE.is_file():
        record: dict[str, object] = {
            "url": url,
            "references": sorted(set(references)),
            "fetch_url": url,
            "kind": "structured-local-source",
            "status": "local-existing",
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "title": "GARbro supported formats",
            "source_sha256": hashlib.sha256(GARBro_SOURCE.read_bytes()).hexdigest(),
        }
        content = "本项目将该表规范化为 [garbro-source.json](../../sources/garbro-source.json)，并由 [资源输入候选索引](../resource-candidates.md)生成紧凑的本地输入线索表。"
        return write_note(record, content, "text", note_path)

    candidates = fetch_candidates(url)
    last_error: Exception | None = None
    for candidate in candidates:
        try:
            data, content_type, final_url = fetch(url, candidate)
            is_html = "html" in content_type.lower() or data.lstrip().lower().startswith(b"<!doctype html")
            decoded = decode_text(data, content_type)
            if is_html:
                parser = VisibleTextExtractor()
                parser.feed(decoded)
                content = parser.text()
                title = parser.title()
                content_kind = "text"
            elif github_tree_api_url(url) == candidate:
                title, content = github_tree_summary(decoded, url)
                content_kind = "text"
            else:
                content = decoded
                title = ""
                content_kind = "code" if github_raw_url(url) == candidate or Path(urlsplit(candidate).path).suffix else "text"
            record = {
                "url": url,
                "references": sorted(set(references)),
                "fetch_url": candidate,
                "final_url": final_url,
                "kind": (
                    "github-fixed-file" if github_raw_url(url) == candidate
                    else "github-tree-index" if github_tree_api_url(url) == candidate
                    else "github-wiki-fallback" if github_wiki_url(url) == candidate
                    else "web-page"
                ),
                "status": "archived",
                "fetched_at": datetime.now(timezone.utc).isoformat(),
                "title": title_from_content(url, content, title),
                "source_sha256": hashlib.sha256(data).hexdigest(),
                "content_type": content_type,
                "bytes": len(data),
            }
            return write_note(record, clean_web_text(content) if content_kind == "text" else content, content_kind, note_path)
        except (HTTPError, URLError, TimeoutError, ValueError, OSError, UnicodeError) as exc:
            last_error = exc
    # OS errors can contain host paths and proxy details.
    error = type(last_error).__name__ if last_error else "no fetch candidate"
    if isinstance(last_error, HTTPError):
        error = f"HTTP {last_error.code}"
    if (
        existing
        and existing.get("status") in {"archived", "local-existing", "stale-local"}
        and existing.get("content_sha256")
        and note_path.is_file()
    ):
        return retain_stale_note(existing, note_path, references, datetime.now(timezone.utc).isoformat(), error)
    record = {
        "url": url,
        "references": sorted(set(references)),
        "fetch_url": candidates[0] if candidates else url,
        "kind": "web-page",
        "status": "unavailable",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "title": title_from_content(url, ""),
        "source_sha256": None,
        "error": error,
    }
    return write_note(record, "原始来源当前不可访问。保留原始网址和错误状态，引用它的本地改写仍可独立阅读。", "text", note_path)


def archive_sources(refresh: bool, workers: int) -> dict[str, object]:
    urls = source_urls()
    existing = load_records()
    used = {Path(str(item.get("note_file"))).name for item in existing.values() if item.get("note_file")}
    note_paths: dict[str, Path] = {}
    for url in sorted(urls):
        old_note = existing.get(url, {}).get("note_file")
        if isinstance(old_note, str) and (ROOT / old_note).is_file():
            note_paths[url] = ROOT / old_note
        else:
            note_paths[url] = unique_note_path(url, used)
    records: list[dict[str, object]] = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(fetch_one, url, refs, existing.get(url), refresh, note_paths[url]): url
            for url, refs in urls.items()
        }
        for future in as_completed(futures):
            records.append(future.result())
    save_records(records)
    records.sort(key=lambda item: str(item["url"]))
    checked_at = datetime.now(timezone.utc).isoformat()
    changed_count = 0
    report_records: list[dict[str, object]] = []
    for record in records:
        url = str(record["url"])
        previous = existing.get(url, {})
        previous_hash = previous.get("source_sha256")
        current_hash = record.get("source_sha256")
        changed = bool(previous_hash and current_hash and previous_hash != current_hash)
        if changed:
            changed_count += 1
        report_records.append({
            "url": url,
            "status": record.get("status"),
            "previous_source_sha256": previous_hash,
            "source_sha256": current_hash,
            "note_file": record.get("note_file"),
            "error": record.get("error", record.get("last_error")),
            "changed": changed,
        })
    unavailable_count = sum(record.get("status") == "unavailable" for record in records)
    stale_count = sum(record.get("status") == "stale-local" for record in records)
    result = {
        "url_count": len(records),
        "available_count": sum(record.get("status") in {"archived", "local-existing", "stale-local"} for record in records),
        "unavailable_count": unavailable_count,
        "stale_count": stale_count,
        "changed_count": changed_count,
        "failure_count": unavailable_count + stale_count,
    }
    REFRESH_REPORT.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(REFRESH_REPORT, json.dumps({
        "format": "local-source-refresh-v1",
        "checked_at": checked_at,
        "refresh_requested": refresh,
        "workers": workers,
        **result,
        "records": report_records,
    }, ensure_ascii=False, indent=2) + "\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Create clean local source notes without storing raw HTML or hashed archive folders.")
    parser.add_argument("action", choices=("archive",), nargs="?", default="archive")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    if args.workers < 1 or args.workers > 16:
        raise SystemExit("--workers must be between 1 and 16")
    result = archive_sources(args.refresh, args.workers)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
