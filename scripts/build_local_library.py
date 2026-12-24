from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORDS_PATH = ROOT / "sources" / "source-records.json"
OUTPUT = ROOT / "references" / "local-library" / "source-index.md"
NOTES_INDEX = ROOT / "references" / "source-notes" / "README.md"


def relative_link(path: str, base: Path) -> str:
    return Path(os.path.relpath(ROOT / path.replace("\\", "/"), base)).as_posix()


def reference_links(references: object) -> str:
    if not isinstance(references, list):
        return ""
    links: list[str] = []
    for reference in references:
        if isinstance(reference, str):
            label = Path(reference.replace("\\", "/")).as_posix()
            links.append(f"[{label}]({relative_link(label, OUTPUT.parent)})")
    return "、".join(links)


def main() -> None:
    data = json.loads(RECORDS_PATH.read_text(encoding="utf-8"))
    records = data.get("records", [])
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for record in records:
        domain = str(record["url"]).split("/", 3)[2].lower()
        grouped[domain].append(record)

    lines = [
        "# 外部资料本地来源索引",
        "",
        "这份索引对应技能文档中实际引用的外部网址。每条记录保留原始网址、来源状态、内容校验和本地资料卡片。日常阅读进入本地改写文档，只有需要核对出处时才打开来源卡片。",
        "",
        f"当前清单包含 {data['url_count']} 个去重网址，其中 {data['available_count']} 个有本地提取内容，{data['unavailable_count']} 个来源当前不可访问。",
        "",
        "## 目录结构",
        "",
        "- [source-notes](../source-notes/README.md) 保存平铺的来源资料卡片。",
        "- [source-records.json](../../sources/source-records.json) 保存机器可读的来源状态和校验信息。",
        "- [source-refresh-report.json](../../reports/source-refresh-report.json) 保存最近一次逐网址检查、内容变化和失效状态。",
        "- [sources.md](../sources.md) 保存按主题整理的证据路线。",
        "",
        "## 状态含义",
        "",
        "- archived 表示网页正文或固定提交文本已经提取到本地资料卡片。",
        "- local-existing 表示数据已经规范化到本地结构化资料中。",
        "- stale-local 表示最近更新时来源已不可访问，但此前提取的本地正文仍然保留。",
        "- unavailable 表示整理时来源返回 404 或无法访问，网址和状态仍然保留。",
        "",
    ]
    for domain in sorted(grouped):
        lines.extend([f"## {domain}", ""])
        for record in sorted(grouped[domain], key=lambda item: str(item["url"])):
            note = str(record.get("note_file", ""))
            note_link = f"[{record.get('title', record['url'])}]({relative_link(note, OUTPUT.parent)})" if note else "无本地资料卡片"
            references = reference_links(record.get("references"))
            route = f" · 引用文档 {references}" if references else ""
            digest = str(record.get("source_sha256") or "未取得")
            lines.append(f"- {note_link} · {record.get('status', 'unknown')} · 校验 {digest}{route} · 原始网址 {record['url']}")
        lines.append("")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    note_lines = [
        "# 本地来源资料卡片",
        "",
        f"这里有 {data['url_count']} 张平铺来源卡片。每张卡片只保留可读正文摘录、固定提交源码摘录或状态说明，并记录它在技能文档中的引用位置。卡片用于离线核对出处，不属于 EXE/DLL 运行时的默认阅读路径。",
        "",
        "原始 HTML、网页脚本、样式和抓取哈希目录不属于本地资料层。来源网址与内容校验仍记录在 [source-records.json](../../sources/source-records.json) 和 [外部资料本地来源索引](../local-library/source-index.md)。",
        "",
        "## 按域名浏览",
        "",
    ]
    for domain in sorted(grouped):
        note_lines.append(f"- **{domain}** · {len(grouped[domain])} 张资料卡片")
    note_lines.extend([
        "",
        "## 使用规则",
        "",
        "来源卡片只复述来源实际写出的内容。运行时结论仍要回到具体 EXE/DLL、源码提交和调用链，不能因为来源卡片存在就扩大证据范围。",
        "",
        "来源网站删除或过期时，先使用卡片里的内容校验、抓取状态、固定提交和主题文档继续工作。需要刷新时再运行来源维护脚本，不把网站在线状态当作运行时调查的前置条件。",
        "",
    ])
    NOTES_INDEX.parent.mkdir(parents=True, exist_ok=True)
    NOTES_INDEX.write_text("\n".join(note_lines), encoding="utf-8", newline="\n")
    print(json.dumps({"output": str(OUTPUT.relative_to(ROOT)), "sources": len(records), "domains": len(grouped)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
