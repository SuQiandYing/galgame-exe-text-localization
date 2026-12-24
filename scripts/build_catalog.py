from __future__ import annotations

import argparse
import html
import json
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources" / "garbro-source.json"
CATALOGUE = ROOT / "references" / "garbro-catalogue.json"
INDEX = ROOT / "references" / "resource-candidates.md"
RUNTIME_CASE_MAP = ROOT / "references" / "runtime-case-map.json"
SOURCE_URL = "https://morkt.github.io/GARbro/supported.html"
SOURCE_VERSION = "2026-12-21-normalized"

IMPLEMENTATION_ROUTES = {
    "KiriKiri": "implementation-notes/kirikiriz.md",
    "ONScripter": "implementation-notes/onscripter-en.md",
    "NScripter": "implementation-notes/onscripter-en.md",
    "BGI": "implementation-notes/ethornell-reimplementation.md",
    "Ethornell": "implementation-notes/ethornell-reimplementation.md",
    "CMVS": "implementation-notes/cmvs-reimplementation.md",
    "CVNS": "implementation-notes/cmvs-reimplementation.md",
    "RealLive": "implementation-notes/reallive.md",
    "SiglusEngine": "implementation-notes/siglus-reimplementation.md",
    "NeXAS": "implementation-notes/nexas-reimplementation.md",
    "Hot Soup Processor": "implementation-notes/openhsp.md",
    "AliceSoft": "implementation-notes/xsystem4.md",
    "Alice Soft": "implementation-notes/xsystem4.md",
    "YU-RIS": "implementation-notes/yuris-kernel.md",
    "Shiina Rio": "implementation-notes/shiina-rio-runtime.md",
    "Silky's": "implementation-notes/silky-gsiwin-runtime.md",
    "CatSystem": "implementation-notes/catsystem2-utf8-transplant.md",
    "CatSystem2": "implementation-notes/catsystem2-utf8-transplant.md",
    "LiveMaker": "implementation-notes/livemaker-cp932-jis-font.md",
    "Bruns": "implementation-notes/bruns-runtime.md",
    "AdvHD": "implementation-notes/vntranslationtools-matrix.md",
    "ArcGameEngine": "implementation-notes/vntranslationtools-matrix.md",
    "AI5WIN": "implementation-notes/ai5-ai6-silky-yane-musica.md",
    "AI6WIN": "implementation-notes/ai5-ai6-silky-yane-musica.md",
    "EAGLS": "implementation-notes/ai5-ai6-silky-yane-musica.md",
    "YaneSDK": "implementation-notes/ai5-ai6-silky-yane-musica.md",
    "Musica": "implementation-notes/ai5-ai6-silky-yane-musica.md",
    "Liar-soft": "implementation-notes/codex-rscript-liar-soft.md",
    "NScripter2": "implementation-notes/nscripter2.md",
}

SUPPLEMENTAL_ROUTES = {
    "Artemis Engine": "engine-routes/supplemental/artemis.md",
    "Ren'Py": "engine-routes/supplemental/renpy.md",
    "RPG Maker": "engine-routes/supplemental/rpg-maker-mv-mz.md",
    "Unity": "engine-routes/supplemental/unity.md",
}


def normalize_slug(value: str) -> str:
    ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-") or "unlabelled"


def unique_anchors(names: list[str]) -> dict[str, str]:
    used: dict[str, int] = {}
    anchors: dict[str, str] = {}
    for name in names:
        base = "tag-" + normalize_slug(name)
        used[base] = used.get(base, 0) + 1
        suffix = "" if used[base] == 1 else f"-{used[base]}"
        anchors[name] = base + suffix
    return anchors


def parse_catalogue() -> tuple[list[dict[str, object]], dict[str, list[dict[str, object]]]]:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    if source.get("source_url") != SOURCE_URL:
        raise ValueError("Unexpected GARbro source URL")
    if source.get("source_version") != SOURCE_VERSION:
        raise ValueError("Unexpected GARbro normalized source version")

    rows = [dict(row) for row in source.get("rows", [])]
    by_name: dict[str, list[dict[str, object]]] = {}
    for row in rows:
        names = list(row.get("brand_names", [])) or ["(unlabelled)"]
        row["brand_names"] = names
        for name in names:
            by_name.setdefault(name, []).append(row)

    if len(rows) != 472:
        raise ValueError(f"Expected 472 rows, found {len(rows)}")
    if sum(bool(row["create_marked"]) for row in rows) != 27:
        raise ValueError("Create capability count changed")
    if len(by_name) != 236:
        raise ValueError(f"Expected 236 distinct labels, found {len(by_name)}")
    return rows, by_name


def runtime_cases_by_name() -> dict[str, list[dict[str, str]]]:
    data = json.loads(RUNTIME_CASE_MAP.read_text(encoding="utf-8"))
    cases: dict[str, list[dict[str, str]]] = {}
    for case in data["cases"]:
        cases.setdefault(case["brand_name"], []).append(case)
    return cases


def markdown_code(value: str) -> str:
    escaped = value.replace(chr(96), "\\" + chr(96)).replace("|", "\\|")
    return chr(96) + escaped + chr(96)


def markdown_link(label: str, target: str) -> str:
    safe_label = label.replace("[", "\\[").replace("]", "\\]")
    return f"[{safe_label}]({target})"


def render_resource_index(
    by_name: dict[str, list[dict[str, object]]],
    cases: dict[str, list[dict[str, str]]],
) -> tuple[str, list[dict[str, object]]]:
    names = sorted(by_name, key=str.casefold)
    anchors = unique_anchors(names)
    labels: list[dict[str, object]] = []
    lines = [
        "# 资源输入候选索引",
        "",
        "仅在目标 EXE/DLL 的实际读取路径仍缺文件或字节边界时查本页。GARbro 的标签、格式和样例只帮助寻找输入，不说明目标程序怎样解码、测宽、取字形或绘制。",
        "",
        f"当前快照包含 472 条格式记录和 {len(names)} 个原始标签。原始字段见 [GARbro 规范化数据](../sources/garbro-source.json)，来源为 [GARbro Supported Formats]({SOURCE_URL})。",
        "",
        "先核对目标程序实际打开的文件、读取范围和返回缓冲区，再用运行时调用继续追踪 decoder 与显示路径。相关运行时案例只对各自记录的作品或构建有效。",
        "",
        "## 标签与文件线索",
        "",
        "| GARbro 标签 | 文件字段 | 签名 | Create | 样例数 | 数据行 | 可选运行时资料 |",
        "|---|---|---|:---:|---:|---:|---|",
    ]

    for name in names:
        records = by_name[name]
        anchor = anchors[name]
        patterns = sorted({str(value) for row in records for value in row["file_patterns"]})
        signatures = sorted({str(value) for row in records for value in row["signatures"]})
        titles = {str(title) for row in records for title in row["tested_titles"]}
        row_numbers = [int(row["row"]) for row in records]
        create = any(bool(row["create_marked"]) for row in records)

        related: list[str] = []
        for case in cases.get(name, []):
            related.append(markdown_link("个案", "runtime-cases/" + Path(case["page"]).name))
        implementation = IMPLEMENTATION_ROUTES.get(name)
        if implementation:
            related.append(markdown_link("实现笔记", implementation))
        supplemental = SUPPLEMENTAL_ROUTES.get(name)
        if supplemental:
            related.append(markdown_link("项目路线", supplemental))

        tag_cell = f'<a id="{anchor}"></a>{html.escape(name)}'
        pattern_cell = "<br>".join(markdown_code(value) for value in patterns) or "—"
        signature_cell = "<br>".join(markdown_code(value) for value in signatures) or "—"
        related_cell = "、".join(related) if related else "—"
        row_cell = ", ".join(str(value) for value in row_numbers)
        lines.append(
            f"| {tag_cell} | {pattern_cell} | {signature_cell} | {'✓' if create else '—'} | {len(titles)} | {row_cell} | {related_cell} |"
        )
        labels.append({
            "name": name,
            "file": "references/resource-candidates.md",
            "anchor": anchor,
            "rows": row_numbers,
        })

    lines.extend([
        "",
        "## 证据边界",
        "",
        "- GARbro 的 Create 标记只描述其格式表中的写入能力。",
        "- 标签可能是品牌、别名或格式归类，不能直接当作目标 EXE 的运行时身份。",
        "- 工具成功读取或重建文件，只能支持输入结构判断。运行时编码结论要回到目标 EXE/DLL 的 decoder、字符边界、长度、测宽、字体和绘制调用。",
        "- 表中的补丁案例、公开实现和项目路线属于不同版本或证据层，必须先核对页面写明的适用范围。",
        "",
    ])
    return "\n".join(lines), labels


def build() -> dict[str, object]:
    rows, by_name = parse_catalogue()
    cases = runtime_cases_by_name()
    index_text, labels = render_resource_index(by_name, cases)
    catalogue = {
        "source_url": SOURCE_URL,
        "source_version": SOURCE_VERSION,
        "rows": rows,
        "resource_labels": labels,
    }
    CATALOGUE.write_text(json.dumps(catalogue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    INDEX.write_text(index_text, encoding="utf-8", newline="\n")
    return {
        "format_rows": len(rows),
        "resource_labels": len(labels),
        "runtime_case_links": sum(len(cases.get(name, [])) for name in by_name),
        "source_version": SOURCE_VERSION,
    }


def check() -> dict[str, object]:
    rows, by_name = parse_catalogue()
    if not CATALOGUE.is_file() or not INDEX.is_file():
        raise ValueError("Resource catalogue output is missing")

    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    index_text = INDEX.read_text(encoding="utf-8")
    if data.get("source_version") != SOURCE_VERSION:
        raise ValueError("Generated catalogue source version mismatch")
    if len(data.get("rows", [])) != len(rows) or len(data.get("resource_labels", [])) != len(by_name):
        raise ValueError("Generated resource catalogue counts do not match normalized source")

    expected_text, expected_labels = render_resource_index(by_name, runtime_cases_by_name())
    if data.get("resource_labels") != expected_labels or index_text != expected_text:
        raise ValueError("Generated resource index is out of sync with its source data")

    legacy_directory = ROOT / "references" / "resource-candidates" / "garbro-by-name"
    if legacy_directory.exists() and any(legacy_directory.iterdir()):
        raise ValueError("Per-label GARbro Markdown pages remain in the resource index")

    return {
        "format_rows": len(rows),
        "resource_labels": len(by_name),
        "runtime_case_links": sum(len(runtime_cases_by_name().get(name, [])) for name in by_name),
        "source_version": SOURCE_VERSION,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build or verify the compact GARbro resource-input index.")
    parser.add_argument("action", choices=("build", "check"))
    args = parser.parse_args()
    print(json.dumps(build() if args.action == "build" else check(), ensure_ascii=False))
