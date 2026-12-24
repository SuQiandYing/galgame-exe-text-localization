from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_step(script: str, *arguments: str) -> None:
    command = [sys.executable, "-B", str(ROOT / "scripts" / script), *arguments]
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Refresh local source notes, compact resource index and project verification.")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--refresh", action="store_true", help="refetch sources that already have local cards")
    args = parser.parse_args()
    if args.workers < 1 or args.workers > 16:
        raise SystemExit("--workers must be between 1 and 16")

    archive_arguments = ["archive", "--workers", str(args.workers)]
    if args.refresh:
        archive_arguments.append("--refresh")
    steps = [
        ("archive_sources.py", archive_arguments),
        ("build_local_library.py", []),
        ("build_catalog.py", ["build"]),
        ("verify_project.py", []),
    ]
    completed: list[str] = []
    for script, arguments in steps:
        run_step(script, *arguments)
        completed.append(script)
    print(json.dumps({"completed": completed, "refresh": args.refresh, "workers": args.workers}, ensure_ascii=False))


if __name__ == "__main__":
    main()

