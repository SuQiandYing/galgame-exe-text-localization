from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote

from experience_privacy import ABSOLUTE_PATH, FILENAME, HOME_PATH, check_identity
from record_runtime_experience import (
    FORMAT,
    OBSERVATION_FORMAT,
    derived_documents,
    load_store,
    load_observation_store,
    observation_markdown_path,
    render_observation,
    render_observation_index,
)
from audit_documentation import audit_documents


ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "references" / "garbro-catalogue.json"
GARBro_SOURCE = ROOT / "sources" / "garbro-source.json"
SOURCE_RECORDS = ROOT / "sources" / "source-records.json"
SOURCE_REFRESH_REPORT = ROOT / "reports" / "source-refresh-report.json"
READER_NOTES = ROOT / "references" / "megu-lit-reader-hook-notes.json"
RUNTIME_CASE_MAP = ROOT / "references" / "runtime-case-map.json"
SOURCE_VERSION = "2026-12-21-normalized"
HASH_NAMED_DIRECTORY = re.compile(r"^[0-9a-f]{8,}(?:[-_].*)?$", re.I)


def check_catalogue() -> dict[str, int | str]:
    source = json.loads(GARBro_SOURCE.read_text(encoding="utf-8"))
    if source.get("source_version") != SOURCE_VERSION or len(source.get("rows", [])) != 472:
        raise ValueError("Normalized GARbro source data is incomplete")
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    if data.get("source_version") != SOURCE_VERSION:
        raise ValueError("GARbro catalogue source version mismatch")
    if len(data["rows"]) != 472 or len(data["resource_labels"]) != 236:
        raise ValueError("GARbro catalogue count mismatch")
    create_count = sum(bool(row["create_marked"]) for row in data["rows"])
    if create_count != 27:
        raise ValueError("GARbro Create count mismatch")
    index = ROOT / "references" / "resource-candidates.md"
    if not index.is_file():
        raise ValueError("Compact GARbro resource index is missing")
    legacy_directory = ROOT / "references" / "resource-candidates" / "garbro-by-name"
    if legacy_directory.exists() and any(legacy_directory.iterdir()):
        raise ValueError("Per-label GARbro Markdown pages remain in the resource index")
    return {"rows": len(data["rows"]), "resource_labels": len(data["resource_labels"]), "create_marked": create_count}


def check_links() -> int:
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    missing: list[str] = []
    links = 0
    for source in ROOT.rglob("*.md"):
        if source.is_relative_to(ROOT / "references" / "source-notes"):
            continue
        text = source.read_text(encoding="utf-8")
        in_fence = False
        for line in text.splitlines():
            if line.lstrip().startswith(chr(96) * 3):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for raw in pattern.findall(line):
                if raw.startswith(("http://", "https://", "#")):
                    continue
                if any(character.isspace() for character in raw) or "^" in raw:
                    continue
                target = raw.split("#", 1)[0]
                if not target:
                    continue
                links += 1
                path = (source.parent / target).resolve()
                if not path.is_file():
                    missing.append(f"{source.relative_to(ROOT)} -> {raw}")
    if missing:
        raise ValueError("Missing local links:\n" + "\n".join(missing[:20]))
    return links


def check_reader_notes(catalogue: dict[str, object]) -> dict[str, int | str]:
    evidence = json.loads(READER_NOTES.read_text(encoding="utf-8"))
    if not evidence["commit"] or not evidence["profiles"]:
        raise ValueError("Third-party reader-notes map is empty")
    if "commercial original EXE" not in evidence["scope"] or "not source" not in evidence["scope"]:
        raise ValueError("Third-party reader-notes evidence scope is not explicit")
    source_base = f"https://github.com/{evidence['repository']}/blob/{evidence['commit']}/"
    for name, profile in evidence["profiles"].items():
        expected_urls = [source_base + profile[field] for field in ("profile", "service")]
        if profile.get("source_urls", [])[:2] != expected_urls:
            raise ValueError(f"Reader source links do not match locked paths for {name}")
    return {"third_party_reader_profiles": len(evidence["profiles"]), "reader_source_repository": evidence["repository"], "reader_source_commit": evidence["commit"]}


def check_runtime_cases(catalogue: dict[str, object]) -> dict[str, int]:
    data = json.loads(RUNTIME_CASE_MAP.read_text(encoding="utf-8"))
    resource_index = (ROOT / "references" / "resource-candidates.md").read_text(encoding="utf-8")
    case_directory = ROOT / "references" / "runtime-cases"
    case_pages = {page.name for page in case_directory.glob("*.md") if page.name != "README.md"}
    checked = 0
    linked_names: set[str] = set()
    for case in data["cases"]:
        guide = ROOT / "references" / case["page"]
        if not guide.is_file() or guide.name not in case_pages:
            raise ValueError(f"Missing runtime patch case page: {case['page']}")
        if case["brand_name"] in resource_index and case["page"].split("/")[-1] not in resource_index:
            raise ValueError(f"Runtime patch case not routed from resource index: {case['brand_name']}")
        if case["page"].split("/")[-1] in resource_index:
            checked += 1
            linked_names.add(case["brand_name"])
    return {"runtime_patch_case_pages": len(case_pages), "runtime_patch_name_routes": len(data["cases"]), "runtime_patch_name_pages": len(linked_names), "runtime_patch_case_name_links": checked}


def check_runtime_experience() -> dict[str, int]:
    store_path = ROOT / "references" / "iteration" / "experience-records.json"
    if not store_path.is_file():
        raise ValueError("Runtime experience store is missing")
    raw = json.loads(store_path.read_text(encoding="utf-8"))
    if raw.get("format") != FORMAT or not isinstance(raw.get("records"), list):
        raise ValueError("Runtime experience store format or records field is invalid")
    data = load_store()
    if len(data["records"]) != len(raw["records"]):
        raise ValueError("Runtime experience store could not be normalized consistently")
    records_root = ROOT / "references" / "iteration" / "records"
    adapters_root = ROOT / "references" / "iteration" / "adapters"
    expected = derived_documents(data["records"])
    actual = set(records_root.glob("*.md")) | set(adapters_root.glob("*.md"))
    if actual != expected.keys():
        raise ValueError("Runtime experience Markdown set is out of sync")
    for page, content in expected.items():
        if page.read_text(encoding="utf-8") != content:
            raise ValueError(f"Generated page differs from the checked records: {page.name}")
    return {
        "runtime_experience_records": len(data["records"]),
        "runtime_experience_adapters": len({record["engine"] for record in data["records"]}),
    }


def check_runtime_observations() -> dict[str, int]:
    store_path = ROOT / "references" / "iteration" / "observations" / "observations.json"
    if not store_path.is_file():
        raise ValueError("Runtime observation store is missing")
    raw = json.loads(store_path.read_text(encoding="utf-8"))
    if raw.get("format") != OBSERVATION_FORMAT or not isinstance(raw.get("observations"), list):
        raise ValueError("Runtime observation store format or observations field is invalid")
    data = load_observation_store()
    if len(data["observations"]) != len(raw["observations"]):
        raise ValueError("Runtime observation store could not be normalized consistently")
    observation_root = store_path.parent
    expected: set[str] = set()
    for observation in data["observations"]:
        observation_id = str(observation["observation_id"])
        path = observation_markdown_path(observation_id)
        if not path.is_file():
            raise ValueError(f"Runtime observation Markdown is missing: {observation_id}")
        if path.read_text(encoding="utf-8") != render_observation(observation) + "\n":
            raise ValueError(f"Runtime observation Markdown differs from the checked record: {observation_id}")
        expected.add(path.name)
    actual = {path.name for path in observation_root.glob("*.md") if path.name != "README.md"}
    if actual != expected:
        raise ValueError("Runtime observation Markdown set is out of sync")
    if (observation_root / "README.md").read_text(encoding="utf-8") != render_observation_index(data["observations"]):
        raise ValueError("Runtime observation index is out of sync")
    return {"runtime_observations": len(data["observations"])}


def check_source_notes() -> dict[str, int]:
    data = json.loads(SOURCE_RECORDS.read_text(encoding="utf-8"))
    records = data.get("records")
    if data.get("format") != "local-source-notes-v2" or not isinstance(records, list) or data.get("url_count") != len(records):
        raise ValueError("Source records format or count mismatch")
    expected_note_files: set[str] = set()
    available = 0
    unavailable = 0
    for record in records:
        note = record.get("note_file")
        if not isinstance(note, str) or not note.startswith("references/source-notes/"):
            raise ValueError(f"Source note path is outside the clean note directory: {record.get('url')}")
        expected_note_files.add(note.removeprefix("references/source-notes/"))
        path = ROOT / note
        if not path.is_file():
            raise ValueError(f"Source note is missing: {record.get('url')}")
        expected = record.get("note_sha256")
        if not isinstance(expected, str) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Source note hash mismatch: {record.get('url')}")
        if record.get("status") in {"archived", "local-existing", "stale-local"}:
            available += 1
        elif record.get("status") == "unavailable":
            unavailable += 1
        else:
            raise ValueError(f"Unknown source-note status: {record.get('status')}")
    if data.get("available_count") != available or data.get("unavailable_count") != unavailable:
        raise ValueError("Source-note status counts mismatch")
    actual_note_files = {
        path.name
        for path in (ROOT / "references" / "source-notes").glob("*.md")
        if path.name != "README.md"
    }
    if actual_note_files != expected_note_files:
        orphaned = sorted(actual_note_files - expected_note_files)
        missing = sorted(expected_note_files - actual_note_files)
        details = []
        if orphaned:
            details.append("orphaned=" + ", ".join(orphaned[:10]))
        if missing:
            details.append("missing=" + ", ".join(missing[:10]))
        raise ValueError("Source-note directory is out of sync: " + "; ".join(details))
    return {"source_notes": len(records), "available_sources": available, "unavailable_sources": unavailable}


def check_source_refresh_report() -> dict[str, int]:
    if not SOURCE_REFRESH_REPORT.is_file():
        raise ValueError("Source refresh report is missing")
    data = json.loads(SOURCE_REFRESH_REPORT.read_text(encoding="utf-8"))
    records = data.get("records")
    if data.get("format") != "local-source-refresh-v1" or not isinstance(records, list):
        raise ValueError("Source refresh report format or records field is invalid")
    unavailable = sum(record.get("status") == "unavailable" for record in records)
    stale = sum(record.get("status") == "stale-local" for record in records)
    changed = sum(bool(record.get("changed")) for record in records)
    if data.get("url_count") != len(records):
        raise ValueError("Source refresh report URL count mismatch")
    if data.get("unavailable_count") != unavailable or data.get("stale_count") != stale:
        raise ValueError("Source refresh report status counts mismatch")
    if data.get("changed_count") != changed or data.get("failure_count") != unavailable + stale:
        raise ValueError("Source refresh report change or failure counts mismatch")
    source_records = json.loads(SOURCE_RECORDS.read_text(encoding="utf-8")).get("records", [])
    by_url = {str(record.get("url")): record for record in source_records}
    report_urls = {str(record.get("url")) for record in records}
    if report_urls != set(by_url):
        raise ValueError("Source refresh report URL set does not match source records")
    for report_record in records:
        current = by_url[str(report_record["url"])]
        if report_record.get("status") != current.get("status") or report_record.get("note_file") != current.get("note_file"):
            raise ValueError(f"Source refresh report is out of sync: {report_record['url']}")
        if report_record.get("source_sha256") != current.get("source_sha256"):
            raise ValueError(f"Source refresh report hash is out of sync: {report_record['url']}")
    return {
        "source_refresh_records": len(records),
        "source_refresh_unavailable": unavailable,
        "source_refresh_stale": stale,
        "source_refresh_changed": changed,
    }


def check_clean_sources() -> dict[str, int]:
    source_files = [path for path in (ROOT / "sources").rglob("*") if path.is_file()]
    forbidden = [path for path in source_files if path.suffix.lower() in {".html", ".htm", ".txt", ".bin"}]
    if forbidden or (ROOT / "sources" / "archive").exists():
        raise ValueError("Raw HTML, text snapshots, or legacy archive folders remain under sources")
    return {"source_files": len(source_files), "raw_source_files": 0}


def check_public_files() -> None:
    # The skill and iteration guide may name repository files. Engine reference
    # pages also cite filenames from published third-party implementations.
    files = [path for path in ROOT.rglob("*") if ".git" not in path.parts and path.is_file()]
    names = {path.name for path in files}
    guides = {
        "README.md", "SKILL.md", "reports/coverage.md",
        "references/documentation-conventions.md", "references/ai-investigation-workflow.md",
    }
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() not in {".md", ".json", ".py", ".cpp"}:
            continue
        text = path.read_text(encoding="utf-8")
        # Upstream documentation includes public examples of installation paths.
        is_excerpt = name.startswith("references/source-notes/")
        if HOME_PATH.search(text) or (not is_excerpt and ABSOLUTE_PATH.search(text)):
            raise ValueError(f"Remove machine-specific paths from {name}")
        if is_excerpt or path.suffix.lower() != ".md":
            continue
        prose = re.sub(r"https?://[^\s)]+", "", text)
        prose = unicodedata.normalize("NFKC", unquote(prose))
        check_identity(prose, name)
        if name in guides or name.startswith("references/iteration/"):
            if any(match.group() not in names for match in FILENAME.finditer(prose)):
                raise ValueError(f"Describe local files by their role in {name}")


def check_clean_layout() -> dict[str, int]:
    forbidden = []
    for path in ROOT.rglob("*"):
        if not path.is_dir():
            continue
        if path.name == "__pycache__" or HASH_NAMED_DIRECTORY.fullmatch(path.name):
            forbidden.append(path.relative_to(ROOT).as_posix())
    if forbidden:
        raise ValueError("Hash-named or generated cache directories remain: " + ", ".join(forbidden[:10]))
    return {"forbidden_directories": 0}


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify the skill and its local references.")
    parser.add_argument("--check-only", action="store_true", help="verify without updating reports")
    args = parser.parse_args()
    check_public_files()
    result = check_catalogue()
    catalogue = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    result.update(check_reader_notes(catalogue))
    result.update(check_runtime_cases(catalogue))
    result.update(check_runtime_experience())
    result.update(check_runtime_observations())
    result.update(check_source_notes())
    result.update(check_source_refresh_report())
    documentation = audit_documents(write_report=not args.check_only)
    result["documentation_pages"] = documentation["page_count"]
    result["documentation_issues"] = documentation["issue_count"]
    result.update(check_clean_sources())
    result.update(check_clean_layout())
    result["local_links"] = check_links()
    result["supplemental_pages"] = len(list((ROOT / "references" / "engine-routes" / "supplemental").glob("*.md")))
    if not args.check_only:
        report = ROOT / "reports" / "project-verification.json"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
