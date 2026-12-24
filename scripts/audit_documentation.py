from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "documentation-audit.json"

GROUPS = (
    {
        "name": "runtime-cases",
        "directory": ROOT / "references" / "runtime-cases",
        "layer": "运行时案例",
        "scope_markers": ("固定来源", "证据", "验证边界", "诊断用途", "运行时", "代码实际做什么"),
        "runtime_markers": ("运行时", "decoder", "hook", "字符", "字体", "绘制", "glyph", "TextOut"),
        "input_markers": ("资源", "脚本", "归档", "输入", "来源"),
    },
    {
        "name": "implementation-notes",
        "directory": ROOT / "references" / "implementation-notes",
        "layer": "公开实现与工具路线",
        "scope_markers": ("资料范围", "证据范围", "证据边界", "固定提交", "源码", "工具", "不能替代"),
        "runtime_markers": ("运行时", "decoder", "字符", "字体", "绘制", "layout", "字符串"),
        "input_markers": ("资源", "脚本", "归档", "输入", "格式", "工具"),
    },
    {
        "name": "supplemental-routes",
        "directory": ROOT / "references" / "engine-routes" / "supplemental",
        "layer": "项目型运行时路线",
        "scope_markers": ("固定目标", "适用范围", "识别", "运行时", "资料范围", "来源"),
        "runtime_markers": ("运行时", "decoder", "字符", "字体", "绘制", "layout", "字符串", "glyph"),
        "input_markers": ("资源", "脚本", "归档", "输入", "来源", "文件"),
    },
)


def contains_any(text: str, markers: tuple[str, ...]) -> bool:
    return any(marker.casefold() in text.casefold() for marker in markers)


def audit_page(path: Path, layer: str, scope_markers: tuple[str, ...], runtime_markers: tuple[str, ...], input_markers: tuple[str, ...]) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    headings = [line.strip() for line in text.splitlines() if line.startswith("#")]
    issues: list[str] = []
    if not headings or not headings[0].startswith("# "):
        issues.append("missing-h1")
    if not contains_any(text, scope_markers):
        issues.append("missing-scope")
    if not contains_any(text, runtime_markers):
        issues.append("missing-runtime-observation")
    if not contains_any(text, input_markers):
        issues.append("missing-input-boundary")
    if not re.search(r"https?://|来源|固定提交|固定来源", text, re.I):
        issues.append("missing-source-trace")
    return {
        "file": path.relative_to(ROOT).as_posix(),
        "layer": layer,
        "title": headings[0][2:].strip() if headings and headings[0].startswith("# ") else None,
        "has_scope": "missing-scope" not in issues,
        "has_runtime_observation": "missing-runtime-observation" not in issues,
        "has_input_boundary": "missing-input-boundary" not in issues,
        "has_source_trace": "missing-source-trace" not in issues,
        "issues": issues,
    }


def audit_documents(write_report: bool = True) -> dict[str, object]:
    groups: list[dict[str, object]] = []
    pages: list[dict[str, object]] = []
    for group in GROUPS:
        group_pages = []
        for path in sorted(group["directory"].glob("*.md")):
            if path.name == "README.md":
                continue
            page = audit_page(
                path,
                str(group["layer"]),
                tuple(group["scope_markers"]),
                tuple(group["runtime_markers"]),
                tuple(group["input_markers"]),
            )
            group_pages.append(page)
            pages.append(page)
        groups.append({
            "name": group["name"],
            "layer": group["layer"],
            "page_count": len(group_pages),
            "pages": group_pages,
        })
    issues = [
        {"file": page["file"], "issues": page["issues"]}
        for page in pages
        if page["issues"]
    ]
    result: dict[str, object] = {
        "format": "documentation-audit-v1",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "page_count": len(pages),
        "issue_count": len(issues),
        "groups": groups,
        "issues": issues,
    }
    if write_report:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    if issues:
        details = "; ".join(f"{item['file']}: {','.join(item['issues'])}" for item in issues[:8])
        raise ValueError(f"documentation audit found {len(issues)} pages with missing fields: {details}")
    return result


def main() -> None:
    result = audit_documents(write_report=True)
    print(json.dumps({"page_count": result["page_count"], "issue_count": result["issue_count"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
