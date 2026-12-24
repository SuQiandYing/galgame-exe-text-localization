from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "b09ee4570ccb1daf6ac56710ee8934dc0b8baeb0"
CLASS_PATTERN = re.compile(r"\b(?:public|internal)\s+(?:sealed\s+|abstract\s+|static\s+)?class\s+(\w+)\s*:\s*([\w.]+)")
LITERAL_PATTERN = re.compile(r"\"([^\"\r\n]{1,100})\"")


def source_entry(path: Path, arc_root: Path) -> dict[str, object]:
    relative = PurePosixPath(path.relative_to(arc_root).as_posix())
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Unsafe source path: {relative}")
    data = path.read_bytes()
    if len(data) > 3_000_000:
        raise ValueError(f"Source file is unexpectedly large: {relative}")
    text = data.decode("utf-8", errors="replace")
    classes = [{"name": name, "base": base} for name, base in CLASS_PATTERN.findall(text)]
    property_lines = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        if re.search(r"\b(Tag|Signature|Signatures|Extensions|CanWrite)\b", line):
            value = " ".join(line.strip().split())
            if len(value) <= 220:
                property_lines.append({"line": line_number, "source": value})
    return {
        "path": relative.as_posix(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "classes": classes,
        "format_property_lines": property_lines[:100],
        "string_literals": sorted(set(LITERAL_PATTERN.findall(text)))[:100],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a source-only inventory for GARbro format readers.")
    parser.add_argument("source_root", type=Path, help="GARbro checkout root containing ArcFormats")
    args = parser.parse_args()
    checkout = args.source_root.resolve()
    arc_root = checkout / "ArcFormats"
    if not arc_root.is_dir():
        raise SystemExit(f"No ArcFormats directory in {checkout}")
    entries = []
    for path in sorted(arc_root.rglob("*.cs")):
        entries.append(source_entry(path, arc_root))
    directories = sorted({PurePosixPath(entry["path"]).parts[0] for entry in entries if len(PurePosixPath(entry["path"]).parts) > 1})
    result = {"repository": "morkt/GARbro", "commit": COMMIT, "scope": "format reader source inventory, not original game runtime source", "directories": directories, "files": entries}
    target = ROOT / "references" / "garbro-reader-map.json"
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"directories": len(directories), "files": len(entries), "bytes": target.stat().st_size}, ensure_ascii=False))


if __name__ == "__main__":
    main()
