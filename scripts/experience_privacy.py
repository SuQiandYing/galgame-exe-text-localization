"""Public experience records contain anonymous file references and technical prose."""

from __future__ import annotations

import copy
import json
import os
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit


# Outside the experience store, repository-relative links and code examples are valid.
HOME_PATH = re.compile(r"(?i)(?:[a-z]\\?:|(?<![\w./:]))[/\\]+(?:users|home)[/\\]+[^/\\\s<>\"']+")
ABSOLUTE_PATH = re.compile(
    r"(?i)(?<![a-z])[a-z]:[/\\]|file:/{2}|\\\\(?!x[\da-f]{2})[a-z][\w.-]+\\|(?:^|[\s(\x60])(?:~?/(?:[^/\s]+/)+)"
    r"|%\w+%[/\\]|(?<!\\)\.(?:codex|ssh)[/\\]|(?:\$env:|\$\{?)(?:USERPROFILE|HOME)[/\\]"
)
IDENTIFIER = re.compile(
    r"(?i)[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}|(?:desktop|laptop)-[a-z0-9]{5,}"
    r"|[\w.+-]+@[\w.-]+\.\w+|localhost|\.codex\b|%\w+%|\$env:"
)
FILENAME = re.compile(
    r"(?i)[\w.-]+\.(?:exe|dll|hcb|s|scn|ks|xp3|arc|pak|dat|bin|sav|ini|cfg|jsonl?|xml|csv|txt|md|log|"
    r"png|jpe?g|bmp|webp|gif|tt[cf]|otf|py|js|ps1|bat|zip|7z|rar|i64|idb|scx|rpyc?|scr|pck|mp4|wav|bak|dmp|tmp)(?![a-z0-9_])"
)
REFERENCE_FIELDS = (("target_files", "target"), ("evidence", "evidence"))
NAMED_DIRECTORY = re.compile(
    r"(?i)(?<![a-z0-9_.-])[a-z][a-z0-9_.-]*\s*(?:目录|文件夹)"
    r"|(?:目录|文件夹)(?:名为|名|是|为|:)\s*[a-z0-9_.-]+"
)


def check_identity(text: str, field: str) -> None:
    if IDENTIFIER.search(text):
        raise ValueError(f"{field}: remove personal or machine-specific details")
    for key in ("USERNAME", "COMPUTERNAME"):
        name = os.environ.get(key)
        if name and re.search(rf"(?<![a-z0-9]){re.escape(name)}(?![a-z0-9])", text, re.I):
            raise ValueError(f"{field}: remove the local account or computer name")


def check_text(value: str, field: str) -> None:
    text = unicodedata.normalize("NFKC", unquote(value))
    check_identity(text, field)
    # Common technical pairs (EXE/DLL, CP932/CP936) and spaced alternatives
    # can appear in descriptions. File and directory references belong in local fields.
    prose = re.sub(r"(?<![a-zA-Z0-9])(?:EXE/DLL|CP\d+/CP\d+|I/O|A/W)(?![a-zA-Z0-9])|(?<=\s)/(?=\s)", " ", text)
    if any(sep in prose for sep in ("/", "\\", "∕", "⁄")) or FILENAME.search(text) or NAMED_DIRECTORY.search(text):
        raise ValueError(f"{field}: replace local identifiers, paths or filenames with a technical description")


def check_source(url: str, field: str) -> None:
    decoded = unicodedata.normalize("NFKC", unquote(url))
    check_identity(decoded, field)
    parts = urlsplit(url)
    host = (parts.hostname or "").rstrip(".")
    if (parts.scheme not in {"http", "https"} or not re.fullmatch(r"[\w.-]+\.[a-z]+", host)
            or parts.username is not None or parts.query or "\\" in decoded or re.search(r"\s", decoded)
            or host.endswith((".local", ".internal", ".lan")) or HOME_PATH.search(unquote(parts.path))
            or ABSOLUTE_PATH.search(decoded) or FILENAME.search(unquote(parts.fragment))):
        raise ValueError(f"{field}: use a public HTTP(S) reference without credentials or query parameters")


def check_fields(value: object, field: str) -> None:
    if isinstance(value, dict):
        for name, item in value.items():
            check_fields(item, f"{field}.{name}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            check_fields(item, f"{field}[{index}]")
    elif isinstance(value, str):
        check_text(value, field)


def check_public_record(record: dict) -> None:
    for field, prefix in REFERENCE_FIELDS:
        for index, item in enumerate(record[field], 1):
            if item["path"] != f"{prefix}-{index:04d}":
                raise ValueError(f"{field}[{index - 1}].path: expected an anonymous reference")
    regressions = {entry["path"] for entry in record["evidence"] if entry["kind"] == "game-regression"}
    for index, item in enumerate(record.get("validation", [])):
        if item["evidence"] not in regressions:
            raise ValueError(f"validation[{index}].evidence: unknown regression reference")
    for field, value in record.items():
        if field != "sources":
            check_fields(value, field)
    for index, source in enumerate(record["sources"]):
        field = f"sources[{index}]"
        if isinstance(source, dict):
            check_text(source["label"], field + ".label")
            check_source(source["location"], field + ".location")
        elif source.startswith(("https://", "http://")):
            check_source(source, field)
        else:
            check_text(source, field)


def public_record(local: dict) -> dict:
    """Keep real paths in the verified local report only, including on replay."""
    record = copy.deepcopy(local)
    aliases = {}
    filenames = set()
    for field, prefix in REFERENCE_FIELDS:
        for index, item in enumerate(record[field], 1):
            path = Path(item["path"])
            if path.suffix:
                filenames.add(unicodedata.normalize("NFKC", path.name).casefold())
            alias = f"{prefix}-{index:04d}"
            if field == "evidence":
                aliases[item["path"]] = alias
            item["path"] = alias
    for item in record.get("validation", []):
        item["evidence"] = aliases[item["evidence"]]
    check_public_record(record)
    # Cover uncommon extensions when a local filename is repeated in a description.
    text = unicodedata.normalize("NFKC", unquote(json.dumps(record, ensure_ascii=False))).casefold()
    if any(name in text for name in filenames):
        raise ValueError("A local filename occurs in the public text. Describe the file by its role.")
    return record
