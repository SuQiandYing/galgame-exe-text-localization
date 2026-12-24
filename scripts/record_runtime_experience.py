from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from . import experience_sync
    from .experience_privacy import check_public_record, public_record
else:
    import experience_sync
    from experience_privacy import check_public_record, public_record


ROOT = experience_sync.ROOT
STORE = ROOT / experience_sync.STORE
ITERATION_ROOT = STORE.parent
RECORDS_ROOT = ITERATION_ROOT / "records"
ADAPTERS_ROOT = ITERATION_ROOT / "adapters"
FORMAT = "runtime-experience-v2"
OBSERVATIONS_ROOT = ITERATION_ROOT / "observations"
OBSERVATION_STORE = OBSERVATIONS_ROOT / "observations.json"
OBSERVATION_FORMAT = "runtime-observation-v1"
SHA256_PATTERN = re.compile(r"[0-9a-fA-F]{64}")
RECORD_ID_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]{2,119}")
PLACEHOLDER_MARKERS = ("填写", "待填写", "TODO", "TBD", "PLACEHOLDER", "REPLACE_ME", "{{", "}}")
def slug(value: str) -> str:
    original = value.strip()
    normalized = unicodedata.normalize("NFKD", original).encode("ascii", "ignore").decode("ascii").lower()
    base = re.sub(r"[^a-z0-9]+", "-", normalized).strip("-")
    if not base:
        digest = hashlib.sha256(original.encode("utf-8")).hexdigest()[:10]
        return f"engine-{digest}"
    if normalized != base or normalized != original.lower():
        digest = hashlib.sha256(original.encode("utf-8")).hexdigest()[:8]
        base = f"{base}-{digest}"
    if len(base) > 80:
        digest = hashlib.sha256(original.encode("utf-8")).hexdigest()[:10]
        base = f"{base[:69].rstrip('-')}-{digest}"
    return base


def record_markdown_path(record_id: str) -> Path:
    return RECORDS_ROOT / f"{record_id}.md"


def adapter_markdown_path(engine: str) -> Path:
    return ADAPTERS_ROOT / f"{slug(engine)}.md"


def observation_markdown_path(observation_id: str) -> Path:
    return OBSERVATIONS_ROOT / f"{observation_id}.md"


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


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_date(value: str, field: str) -> str:
    value = required_string(value, field)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"{field} must use YYYY-MM-DD")
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(f"{field} must use YYYY-MM-DD") from exc
    return value


def prepare_report(
    engine: str,
    game_title: str,
    engine_version: str,
    architecture: str,
    verified_at: str,
    targets: list[list[str]],
    output: Path,
    force: bool,
) -> dict[str, object]:
    engine = required_string(engine, "engine")
    verified_at = validate_date(verified_at, "verified_at")
    if not targets:
        raise ValueError("at least one --target PATH ROLE is required")
    target_files = []
    seen_paths: set[str] = set()
    for index, pair in enumerate(targets):
        if len(pair) != 2:
            raise ValueError(f"target[{index}] must contain PATH and ROLE")
        raw_path, role = pair
        path = Path(raw_path)
        if not path.is_file():
            raise ValueError(f"target file does not exist or is not a file: {raw_path}")
        stored_path = path.resolve().as_posix()
        if stored_path in seen_paths:
            raise ValueError(f"target contains the path more than once: {stored_path}")
        seen_paths.add(stored_path)
        target_files.append({
            "path": stored_path,
            "role": required_string(role, f"target[{index}].role"),
            "sha256": sha256_file(path),
        })
    report = {
        "record_schema": FORMAT,
        "engine": engine,
        "game_title": required_string(game_title, "game_title"),
        "engine_version": required_string(engine_version, "engine_version"),
        "architecture": required_string(architecture, "architecture"),
        "verified_at": verified_at,
        "result": "success",
        "target_files": sorted(target_files, key=lambda item: item["path"]),
        "runtime": {
            "encoding": {"source": "填写实际原始编码", "translation": "填写实际译文编码", "internal": "填写实际内部表示"},
            "decoder": "填写实际解码函数、hook 或资源替换入口",
            "length": {"input": "填写输入长度单位", "internal": "填写内部字符串长度单位", "measure": "填写测宽长度单位", "draw": "填写绘制长度单位"},
            "font": "填写字体选择或字形图集处理方式",
            "draw": "填写实际测宽和绘制路径",
            "patch_method": "填写实际补丁方法",
        },
        "adapter": {
            "summary": "填写这次实战真正走通的适配路线",
            "scope": "仅适用于填写的游戏、版本、架构和目标文件 SHA-256",
            "trigger": "填写后续使用前必须匹配的文件和运行时条件",
            "route": [{"stage": "decoder", "observation": "填写实际观察", "change": "填写实际改动"}],
            "reuse_conditions": ["填写后续复用前必须重新匹配的条件"],
            "manual_steps": ["填写后续复用前的第一步检查"],
        },
        "validation": [{"case": "dialogue", "status": "passed", "evidence": "填写对白回归证据文件路径"}],
        "limitations": ["填写适用版本、输入类型和功能边界，使用角色描述文件"],
        "evidence": [
            {"kind": "runtime-trace", "path": "填写运行时调用轨迹文件路径"},
            {"kind": "game-regression", "path": "填写游戏回归报告文件路径"},
        ],
        "sources": [],
        "notes": "",
    }
    if output.exists() and not force:
        raise ValueError(f"output already exists: {output}. Use --force to replace it.")
    atomic_write(output, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return {"output": str(output), "engine": engine, "target_files": len(target_files)}


def prepare_observation(
    engine: str,
    game_title: str,
    engine_version: str,
    architecture: str,
    observed_at: str,
    status: str,
    targets: list[list[str]],
    output: Path,
    force: bool,
) -> dict[str, object]:
    engine = required_string(engine, "engine")
    observed_at = validate_date(observed_at, "observed_at")
    status = required_string(status, "status").lower()
    if status not in {"blocked", "failed", "partial"}:
        raise ValueError("status must be blocked, failed, or partial")
    if not targets:
        raise ValueError("at least one --target PATH ROLE is required")
    target_files = []
    seen_paths: set[str] = set()
    for index, pair in enumerate(targets):
        if len(pair) != 2:
            raise ValueError(f"target[{index}] must contain PATH and ROLE")
        raw_path, role = pair
        path = Path(raw_path)
        if not path.is_file():
            raise ValueError(f"target file does not exist or is not a file: {raw_path}")
        stored_path = path.resolve().as_posix()
        if stored_path in seen_paths:
            raise ValueError(f"target contains the path more than once: {stored_path}")
        seen_paths.add(stored_path)
        target_files.append({
            "path": stored_path,
            "role": required_string(role, f"target[{index}].role"),
            "sha256": sha256_file(path),
        })
    observation = {
        "record_schema": OBSERVATION_FORMAT,
        "observation_id": None,
        "status": status,
        "engine": engine,
        "game_title": required_string(game_title, "game_title"),
        "engine_version": required_string(engine_version, "engine_version"),
        "architecture": required_string(architecture, "architecture"),
        "observed_at": observed_at,
        "target_files": sorted(target_files, key=lambda item: item["path"]),
        "symptom": "填写实际可复现的显示或运行时现象",
        "last_known_good": "填写最后一个已经正确的边界",
        "first_bad_boundary": "填写第一个出现错误数据、计数或字形的边界",
        "runtime": {
            "decoder": "填写当前已观察到的 decoder 或未定位状态",
            "length": {
                "input": "填写输入长度观察",
                "internal": "填写内部长度观察",
                "measure": "填写测宽长度观察",
                "draw": "填写绘制长度观察",
            },
            "font": "填写字体、glyph 或 atlas 观察",
            "draw": "填写测宽和最终绘制观察",
        },
        "failure_boundaries": ["填写已确认的失败边界"],
        "evidence": [{"kind": "runtime-observation", "path": "填写运行时观察文件路径"}],
        "next_steps": ["填写下一次调查的第一步"],
        "sources": [],
        "notes": "",
    }
    if output.exists() and not force:
        raise ValueError(f"output already exists: {output}. Use --force to replace it.")
    atomic_write(output, json.dumps(observation, ensure_ascii=False, indent=2) + "\n")
    return {"output": str(output), "engine": engine, "status": status, "target_files": len(target_files)}


def required_string(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    value = value.strip()
    upper_value = value.upper()
    if any(marker in value or marker in upper_value for marker in PLACEHOLDER_MARKERS):
        raise ValueError(f"{field} still contains a template placeholder")
    return value


def required_string_list(value: object, field: str) -> list[str]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{field} must be a non-empty list")
    result = []
    for index, item in enumerate(value):
        result.append(required_string(item, f"{field}[{index}]"))
    return result


def required_mapping(value: object, field: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError(f"{field} must be an object")
    return dict(value)


def ensure_known_fields(value: dict[str, object], allowed: set[str], field: str) -> None:
    unknown = sorted(set(value) - allowed)
    if unknown:
        raise ValueError(f"{field} contains unsupported fields: {', '.join(unknown)}")


def optional_string_list(value: object, field: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ValueError(f"{field} must be a list")
    return [required_string(item, f"{field}[{index}]") for index, item in enumerate(value)]


def normalize_target_files(value: object) -> list[dict[str, str]]:
    if not isinstance(value, list) or not value:
        raise ValueError("target_files must be a non-empty list")
    result: list[dict[str, str]] = []
    seen_paths: set[str] = set()
    for index, item in enumerate(value):
        item = required_mapping(item, f"target_files[{index}]")
        ensure_known_fields(item, {"path", "role", "sha256"}, f"target_files[{index}]")
        path = required_string(item.get("path"), f"target_files[{index}].path")
        role = required_string(item.get("role"), f"target_files[{index}].role")
        sha256 = required_string(item.get("sha256"), f"target_files[{index}].sha256").lower()
        if not SHA256_PATTERN.fullmatch(sha256):
            raise ValueError(f"target_files[{index}].sha256 must be a SHA-256 value")
        if sha256 in {"0" * 64, "1" * 64}:
            raise ValueError(f"target_files[{index}].sha256 still contains a template placeholder")
        if path in seen_paths:
            raise ValueError(f"target_files contains the path more than once: {path}")
        seen_paths.add(path)
        result.append({"path": path, "role": role, "sha256": sha256})
    return sorted(result, key=lambda item: item["path"])


def normalize_runtime(value: object) -> dict[str, object]:
    runtime = required_mapping(value, "runtime")
    ensure_known_fields(runtime, {"encoding", "decoder", "length", "font", "draw", "patch_method"}, "runtime")
    encoding = required_mapping(runtime.get("encoding"), "runtime.encoding")
    length = required_mapping(runtime.get("length"), "runtime.length")
    ensure_known_fields(encoding, {"source", "translation", "internal"}, "runtime.encoding")
    ensure_known_fields(length, {"input", "internal", "measure", "draw"}, "runtime.length")
    normalized = {
        "encoding": {
            "source": required_string(encoding.get("source"), "runtime.encoding.source"),
            "translation": required_string(encoding.get("translation"), "runtime.encoding.translation"),
            "internal": required_string(encoding.get("internal"), "runtime.encoding.internal"),
        },
        "decoder": required_string(runtime.get("decoder"), "runtime.decoder"),
        "length": {
            "input": required_string(length.get("input"), "runtime.length.input"),
            "internal": required_string(length.get("internal"), "runtime.length.internal"),
            "measure": required_string(length.get("measure"), "runtime.length.measure"),
            "draw": required_string(length.get("draw"), "runtime.length.draw"),
        },
        "font": required_string(runtime.get("font"), "runtime.font"),
        "draw": required_string(runtime.get("draw"), "runtime.draw"),
        "patch_method": required_string(runtime.get("patch_method"), "runtime.patch_method"),
    }
    return normalized


def normalize_observation_runtime(value: object) -> dict[str, object]:
    runtime = required_mapping(value, "runtime")
    ensure_known_fields(runtime, {"decoder", "length", "font", "draw"}, "runtime")
    length = required_mapping(runtime.get("length"), "runtime.length")
    ensure_known_fields(length, {"input", "internal", "measure", "draw"}, "runtime.length")
    return {
        "decoder": required_string(runtime.get("decoder"), "runtime.decoder"),
        "length": {
            "input": required_string(length.get("input"), "runtime.length.input"),
            "internal": required_string(length.get("internal"), "runtime.length.internal"),
            "measure": required_string(length.get("measure"), "runtime.length.measure"),
            "draw": required_string(length.get("draw"), "runtime.length.draw"),
        },
        "font": required_string(runtime.get("font"), "runtime.font"),
        "draw": required_string(runtime.get("draw"), "runtime.draw"),
    }


def normalize_observation(
    report: object,
    require_evidence_hash: bool = False,
) -> dict[str, object]:
    report = required_mapping(report, "runtime observation")
    ensure_known_fields(report, {
        "record_schema", "observation_id", "status", "engine", "game_title", "engine_version",
        "architecture", "observed_at", "target_files", "symptom", "last_known_good",
        "first_bad_boundary", "runtime", "failure_boundaries", "evidence", "next_steps",
        "sources", "notes",
    }, "runtime observation")
    if report.get("record_schema") not in {None, OBSERVATION_FORMAT}:
        raise ValueError(f"record_schema does not match {OBSERVATION_FORMAT}")
    status = required_string(report.get("status"), "status").lower()
    if status not in {"blocked", "failed", "partial"}:
        raise ValueError("status must be blocked, failed, or partial")
    observation_id = report.get("observation_id")
    if observation_id is not None:
        observation_id = required_string(observation_id, "observation_id")
        if not RECORD_ID_PATTERN.fullmatch(observation_id):
            raise ValueError("observation_id must contain only lowercase ASCII letters, numbers, and hyphens")
    observed_at = validate_date(report.get("observed_at"), "observed_at")
    notes = report.get("notes", "")
    if not isinstance(notes, str):
        raise ValueError("notes must be a string")
    return {
        "record_schema": OBSERVATION_FORMAT,
        "observation_id": observation_id,
        "status": status,
        "engine": required_string(report.get("engine"), "engine"),
        "game_title": required_string(report.get("game_title"), "game_title"),
        "engine_version": required_string(report.get("engine_version"), "engine_version"),
        "architecture": required_string(report.get("architecture"), "architecture"),
        "observed_at": observed_at,
        "target_files": normalize_target_files(report.get("target_files")),
        "symptom": required_string(report.get("symptom"), "symptom"),
        "last_known_good": required_string(report.get("last_known_good"), "last_known_good"),
        "first_bad_boundary": required_string(report.get("first_bad_boundary"), "first_bad_boundary"),
        "runtime": normalize_observation_runtime(report.get("runtime")),
        "failure_boundaries": required_string_list(report.get("failure_boundaries"), "failure_boundaries"),
        "evidence": normalize_evidence(report.get("evidence"), require_evidence_hash),
        "next_steps": required_string_list(report.get("next_steps"), "next_steps"),
        "sources": normalize_sources(report.get("sources")),
        "notes": notes.strip(),
    }


def normalize_adapter(value: object) -> dict[str, object]:
    adapter = required_mapping(value, "adapter")
    ensure_known_fields(adapter, {"summary", "scope", "trigger", "route", "reuse_conditions", "manual_steps"}, "adapter")
    route = adapter.get("route")
    if not isinstance(route, list) or not route:
        raise ValueError("adapter.route must be a non-empty list")
    normalized_route = []
    for index, item in enumerate(route):
        item = required_mapping(item, f"adapter.route[{index}]")
        ensure_known_fields(item, {"stage", "observation", "change"}, f"adapter.route[{index}]")
        normalized_route.append({
            "stage": required_string(item.get("stage"), f"adapter.route[{index}].stage"),
            "observation": required_string(item.get("observation"), f"adapter.route[{index}].observation"),
            "change": required_string(item.get("change"), f"adapter.route[{index}].change"),
        })
    return {
        "summary": required_string(adapter.get("summary"), "adapter.summary"),
        "scope": required_string(adapter.get("scope"), "adapter.scope"),
        "trigger": required_string(adapter.get("trigger"), "adapter.trigger"),
        "route": normalized_route,
        "reuse_conditions": required_string_list(adapter.get("reuse_conditions"), "adapter.reuse_conditions"),
        "manual_steps": required_string_list(adapter.get("manual_steps"), "adapter.manual_steps"),
    }


def normalize_validation(value: object) -> list[dict[str, str]]:
    if not isinstance(value, list) or not value:
        raise ValueError("validation must be a non-empty list")
    result = []
    for index, item in enumerate(value):
        item = required_mapping(item, f"validation[{index}]")
        ensure_known_fields(item, {"case", "status", "passed", "evidence"}, f"validation[{index}]")
        if "passed" in item and item["passed"] is not True:
            raise ValueError(f"validation[{index}].passed must be true when present")
        status = item.get("status")
        if status is None and item.get("passed") is True:
            status = "passed"
        status = required_string(status, f"validation[{index}].status").lower()
        if status != "passed":
            raise ValueError(f"validation[{index}] must have status passed")
        result.append({
            "case": required_string(item.get("case"), f"validation[{index}].case"),
            "status": status,
            "evidence": required_string(item.get("evidence"), f"validation[{index}].evidence"),
        })
    return result


def normalize_evidence(value: object, require_hash: bool = False) -> list[dict[str, str]]:
    if not isinstance(value, list) or not value:
        raise ValueError("evidence must be a non-empty list of local files")
    result: list[dict[str, str]] = []
    seen_paths: set[str] = set()
    for index, item in enumerate(value):
        item = required_mapping(item, f"evidence[{index}]")
        ensure_known_fields(item, {"kind", "path", "sha256"}, f"evidence[{index}]")
        path = required_string(item.get("path"), f"evidence[{index}].path")
        kind = required_string(item.get("kind"), f"evidence[{index}].kind")
        if path in seen_paths:
            raise ValueError(f"evidence contains the same path more than once: {path}")
        seen_paths.add(path)
        sha256 = item.get("sha256")
        if sha256 is None:
            if require_hash:
                raise ValueError(f"evidence[{index}].sha256 is missing; run validate before apply")
            result.append({"kind": kind, "path": path})
            continue
        sha256 = required_string(sha256, f"evidence[{index}].sha256").lower()
        if not SHA256_PATTERN.fullmatch(sha256) or sha256 in {"0" * 64, "1" * 64}:
            raise ValueError(f"evidence[{index}].sha256 must be a real SHA-256 value")
        result.append({"kind": kind, "path": path, "sha256": sha256})
    return result


def normalize_sources(value: object) -> list[object]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ValueError("sources must be a list")
    result: list[object] = []
    for index, item in enumerate(value):
        if isinstance(item, str):
            result.append(required_string(item, f"sources[{index}]"))
            continue
        item = required_mapping(item, f"sources[{index}]")
        # validate writes the canonical location field, which apply reads again.
        ensure_known_fields(item, {"label", "url", "path", "location"}, f"sources[{index}]")
        location = item.get("url", item.get("path", item.get("location")))
        result.append({
            "label": required_string(item.get("label"), f"sources[{index}].label"),
            "location": required_string(location, f"sources[{index}].url or path"),
        })
    return result


def normalize_record(
    report: object,
    require_evidence_hash: bool = False,
) -> dict[str, object]:
    report = required_mapping(report, "success report")
    ensure_known_fields(report, {
        "record_schema", "record_id", "status", "result", "engine", "game_title", "engine_version",
        "architecture", "verified_at", "recorded_at", "target_files", "runtime", "adapter",
        "validation", "limitations", "failure_boundaries", "evidence", "sources", "notes",
    }, "success report")
    if report.get("record_schema") not in {None, FORMAT}:
        raise ValueError(f"record_schema does not match {FORMAT}")
    if report.get("status") not in {None, "verified"}:
        raise ValueError("status must be verified when present")
    engine = required_string(report.get("engine"), "engine")
    verified_at = required_string(report.get("verified_at"), "verified_at")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", verified_at):
        raise ValueError("verified_at must use YYYY-MM-DD")
    try:
        datetime.strptime(verified_at, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("verified_at must use YYYY-MM-DD") from exc
    if report.get("result") != "success":
        raise ValueError("result must be success")
    record_id = report.get("record_id")
    if record_id is not None:
        record_id = required_string(record_id, "record_id")
        if not RECORD_ID_PATTERN.fullmatch(record_id):
            raise ValueError("record_id must contain only lowercase ASCII letters, numbers, and hyphens")
    notes = report.get("notes", "")
    if not isinstance(notes, str):
        raise ValueError("notes must be a string")
    recorded_at = report.get("recorded_at")
    if recorded_at is None:
        recorded_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    recorded_at = required_string(recorded_at, "recorded_at")
    try:
        datetime.fromisoformat(recorded_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("recorded_at must be an ISO-8601 timestamp") from exc
    return {
        "record_schema": FORMAT,
        "record_id": record_id,
        "status": "verified",
        "result": "success",
        "engine": engine,
        "game_title": required_string(report.get("game_title"), "game_title"),
        "engine_version": required_string(report.get("engine_version"), "engine_version"),
        "architecture": required_string(report.get("architecture"), "architecture"),
        "verified_at": verified_at,
        "recorded_at": recorded_at,
        "target_files": normalize_target_files(report.get("target_files")),
        "runtime": normalize_runtime(report.get("runtime")),
        "adapter": normalize_adapter(report.get("adapter")),
        "validation": normalize_validation(report.get("validation")),
        "limitations": required_string_list(report.get("limitations"), "limitations"),
        "failure_boundaries": optional_string_list(report.get("failure_boundaries"), "failure_boundaries"),
        "evidence": normalize_evidence(report.get("evidence"), require_evidence_hash),
        "sources": normalize_sources(report.get("sources")),
        "notes": notes.strip(),
    }


def bind_evidence_files(
    record: dict[str, object],
    report_path: Path,
    require_hash: bool,
) -> None:
    base = report_path.resolve().parent
    evidence: list[dict[str, str]] = []
    evidence_paths: set[str] = set()
    evidence_kinds: set[str] = set()
    for index, item in enumerate(record["evidence"]):
        raw_path = Path(item["path"]).expanduser()
        path = raw_path.resolve() if raw_path.is_absolute() else (base / raw_path).resolve()
        if not path.is_file():
            raise ValueError(f"evidence[{index}].path does not name a readable local file: {path}")
        actual_hash = sha256_file(path)
        expected_hash = item.get("sha256")
        if require_hash and expected_hash is None:
            raise ValueError(f"evidence[{index}].sha256 is missing; run validate before apply")
        if expected_hash is not None and expected_hash != actual_hash:
            raise ValueError(f"evidence file changed after validation: {path}")
        absolute_path = path.as_posix()
        if absolute_path in evidence_paths:
            raise ValueError(f"evidence resolves to the same file more than once: {path}")
        evidence_paths.add(absolute_path)
        evidence_kinds.add(item["kind"])
        evidence.append({"kind": item["kind"], "path": absolute_path, "sha256": actual_hash})
    if "runtime-trace" not in evidence_kinds:
        raise ValueError("evidence must include a runtime-trace file")
    if "game-regression" not in evidence_kinds:
        raise ValueError("evidence must include a game-regression file")

    regression_paths = {item["path"] for item in evidence if item["kind"] == "game-regression"}
    for index, item in enumerate(record["validation"]):
        raw_path = Path(item["evidence"]).expanduser()
        path = raw_path.resolve() if raw_path.is_absolute() else (base / raw_path).resolve()
        absolute_path = path.as_posix()
        if absolute_path not in regression_paths:
            raise ValueError(f"validation[{index}].evidence must reference game-regression evidence")
        item["evidence"] = absolute_path
    record["evidence"] = evidence


def bind_observation_evidence(
    observation: dict[str, object],
    report_path: Path,
    require_hash: bool,
) -> None:
    base = report_path.resolve().parent
    evidence: list[dict[str, str]] = []
    evidence_paths: set[str] = set()
    evidence_kinds: set[str] = set()
    for index, item in enumerate(observation["evidence"]):
        raw_path = Path(item["path"]).expanduser()
        path = raw_path.resolve() if raw_path.is_absolute() else (base / raw_path).resolve()
        if not path.is_file():
            raise ValueError(f"evidence[{index}].path does not name a readable local file: {path}")
        actual_hash = sha256_file(path)
        expected_hash = item.get("sha256")
        if require_hash and expected_hash is None:
            raise ValueError(f"evidence[{index}].sha256 is missing; run validate-observation before apply")
        if expected_hash is not None and expected_hash != actual_hash:
            raise ValueError(f"evidence file changed after validation: {path}")
        absolute_path = path.as_posix()
        if absolute_path in evidence_paths:
            raise ValueError(f"evidence resolves to the same file more than once: {path}")
        evidence_paths.add(absolute_path)
        evidence_kinds.add(item["kind"])
        evidence.append({"kind": item["kind"], "path": absolute_path, "sha256": actual_hash})
    if not {"runtime-trace", "runtime-observation"}.intersection(evidence_kinds):
        raise ValueError("evidence must include a runtime-trace or runtime-observation file")
    observation["evidence"] = evidence


def verify_target_files(record: dict[str, object]) -> None:
    for index, item in enumerate(record["target_files"]):
        path = Path(str(item["path"])).expanduser()
        if not path.is_file():
            raise ValueError(f"target_files[{index}].path does not name a readable local file: {path}")
        actual_hash = sha256_file(path)
        if actual_hash != item["sha256"]:
            raise ValueError(f"target file changed after fingerprinting: {path}")


def target_fingerprint_identity(record: dict[str, object]) -> list[dict[str, str]]:
    fingerprints = [
        {"role": str(item["role"]), "sha256": str(item["sha256"])}
        for item in record["target_files"]
    ]
    return sorted(fingerprints, key=lambda item: (item["role"], item["sha256"]))


def generated_record_id(record: dict[str, object]) -> str:
    identity = {
        "engine": record["engine"],
        "game_title": record["game_title"],
        "engine_version": record["engine_version"],
        "architecture": record["architecture"],
        "target_files": target_fingerprint_identity(record),
    }
    digest = hashlib.sha256(json.dumps(identity, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    engine_part = slug(str(record["engine"]))[:32].rstrip("-") or "engine"
    game_part = slug(str(record["game_title"]))[:48].rstrip("-") or "game"
    return f"{engine_part}-{game_part}-{record['verified_at']}-{digest}"


def generated_observation_id(observation: dict[str, object]) -> str:
    identity = {
        "engine": observation["engine"],
        "game_title": observation["game_title"],
        "engine_version": observation["engine_version"],
        "architecture": observation["architecture"],
        "observed_at": observation["observed_at"],
        "status": observation["status"],
        "target_files": target_fingerprint_identity(observation),
        "first_bad_boundary": observation["first_bad_boundary"],
    }
    digest = hashlib.sha256(json.dumps(identity, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    engine_part = slug(str(observation["engine"]))[:32].rstrip("-") or "engine"
    game_part = slug(str(observation["game_title"]))[:48].rstrip("-") or "game"
    return f"{engine_part}-{game_part}-{observation['observed_at']}-{digest}"


def load_store() -> dict[str, object]:
    if not STORE.is_file():
        return {"format": FORMAT, "records": []}
    return parse_store(STORE.read_text(encoding="utf-8"))


def parse_store(content: str) -> dict[str, object]:
    data = json.loads(content)
    if not isinstance(data, dict) or set(data) - {"format", "records"}:
        raise ValueError("experience-records.json contains unsupported top-level fields")
    if data.get("format") != FORMAT or not isinstance(data.get("records"), list):
        raise ValueError("experience-records.json has an invalid format")
    records = [normalize_record(item, require_evidence_hash=True) for item in data["records"]]
    seen_ids: set[str] = set()
    seen_identities: set[str] = set()
    for record in records:
        check_public_record(record)
        record_id = record.get("record_id")
        if not isinstance(record_id, str) or not RECORD_ID_PATTERN.fullmatch(record_id):
            raise ValueError("every stored record needs a valid record_id")
        if record_id in seen_ids:
            raise ValueError(f"duplicate runtime experience record_id: {record_id}")
        seen_ids.add(record_id)
        identity = record_identity(record)
        if identity in seen_identities:
            raise ValueError(f"duplicate runtime experience target build: {record_id}")
        seen_identities.add(identity)
    return {"format": FORMAT, "records": records}


def load_observation_store() -> dict[str, object]:
    if not OBSERVATION_STORE.is_file():
        return {"format": OBSERVATION_FORMAT, "observations": []}
    data = json.loads(OBSERVATION_STORE.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) - {"format", "observations"}:
        raise ValueError("observations.json contains unsupported top-level fields")
    if data.get("format") != OBSERVATION_FORMAT or not isinstance(data.get("observations"), list):
        raise ValueError("observations.json has an invalid format")
    observations = []
    seen_ids: set[str] = set()
    for item in data["observations"]:
        observation = normalize_observation(item, require_evidence_hash=True)
        check_public_record(observation)
        observation_id = observation.get("observation_id")
        if not isinstance(observation_id, str) or not RECORD_ID_PATTERN.fullmatch(observation_id):
            raise ValueError("every stored observation needs a valid observation_id")
        if observation_id in seen_ids:
            raise ValueError(f"duplicate runtime observation id: {observation_id}")
        seen_ids.add(observation_id)
        observations.append(observation)
    return {"format": OBSERVATION_FORMAT, "observations": observations}


def record_identity(record: dict[str, object]) -> str:
    identity = {
        "engine": record["engine"],
        "game_title": record["game_title"],
        "engine_version": record["engine_version"],
        "architecture": record["architecture"],
        "target_files": target_fingerprint_identity(record),
    }
    return json.dumps(identity, ensure_ascii=False, sort_keys=True)


def comparison_payload(record: dict[str, object]) -> dict[str, object]:
    result = dict(record)
    result.pop("recorded_at", None)
    result.pop("status", None)
    return result


def source_markdown(item: object) -> str:
    tick = chr(96)
    if isinstance(item, str):
        return f"- {item}"
    location = str(item["location"])
    label = str(item["label"])
    if location.startswith(("http://", "https://")):
        return f"- [{label}]({location})"
    return f"- {label}：{tick}{location}{tick}"


def render_record(record: dict[str, object]) -> str:
    tick = chr(96)
    runtime = record["runtime"]
    encoding = runtime["encoding"]
    length = runtime["length"]
    adapter = record["adapter"]
    lines = [
        f"# {record['game_title']} · {record['engine']} 实战成功记录",
        "",
        "## 记录信息",
        "",
        f"- 记录 ID：{tick}{record['record_id']}{tick}",
        f"- 运行时路线标签：{record['engine']}",
        f"- 运行时版本或构建标签：{record['engine_version']}",
        f"- 游戏标题：{record['game_title']}",
        f"- PE 架构：{record['architecture']}",
        f"- 验证日期：{record['verified_at']}",
        f"- 记录时间：{record['recorded_at']}",
        "- 记录状态：verified",
        "",
        "## 目标文件指纹",
        "",
        "| 目标编号 | 作用 | SHA-256 |",
        "|---|---|---|",
    ]
    lines.extend(f"| {tick}{item['path']}{tick} | {item['role']} | {tick}{item['sha256']}{tick} |" for item in record["target_files"])
    lines.extend([
        "",
        "## 已验证的运行时经验",
        "",
        "| 项目 | 实际结果 |",
        "|---|---|",
        f"| 原始编码 | {encoding['source']} |",
        f"| 译文编码 | {encoding['translation']} |",
        f"| 内部表示 | {encoding['internal']} |",
        f"| decoder | {runtime['decoder']} |",
        f"| 输入长度 | {length['input']} |",
        f"| 内部长度 | {length['internal']} |",
        f"| 测宽长度 | {length['measure']} |",
        f"| 绘制长度 | {length['draw']} |",
        f"| 字体与字形 | {runtime['font']} |",
        f"| 绘制流程 | {runtime['draw']} |",
        f"| 补丁方法 | {runtime['patch_method']} |",
        "",
        "## 适配路线",
        "",
        f"**适配摘要**  {adapter['summary']}",
        "",
        f"**适用范围**  {adapter['scope']}",
        "",
        f"**匹配条件**  {adapter['trigger']}",
        "",
        "| 阶段 | 观察结果 | 实际改动 |",
        "|---|---|---|",
    ])
    lines.extend(f"| {item['stage']} | {item['observation']} | {item['change']} |" for item in adapter["route"])
    lines.extend(["", "## 验证结果", ""])
    lines.extend(f"- ✅ {item['case']} · 证据编号 {item['evidence']}" for item in record["validation"])
    if record["evidence"]:
        lines.extend(["", "## 实战证据", ""])
        lines.extend(
            f"- {item['kind']} · {item['path']} · SHA-256 {item['sha256']}"
            for item in record["evidence"]
        )
    lines.extend(["", "## 可复用条件", ""])
    lines.extend(f"- {item}" for item in adapter["reuse_conditions"])
    lines.extend(["", "## 复用边界", ""])
    lines.extend(f"- {item}" for item in record["limitations"])
    if record["failure_boundaries"]:
        lines.extend(["", "## 已确认的失败边界", ""])
        lines.extend(f"- {item}" for item in record["failure_boundaries"])
    lines.extend(["", "## 后续操作", ""])
    lines.extend(f"{index}. {item}" for index, item in enumerate(adapter["manual_steps"], start=1))
    if record["notes"]:
        lines.extend(["", "## 备注", "", record["notes"]])
    if record["sources"]:
        lines.extend(["", "## 来源", ""])
        lines.extend(source_markdown(item) for item in record["sources"])
    lines.extend([
        "",
        "## 自动迭代说明",
        "",
        f"这条记录已经进入 [{record['engine']} 运行时路线适配页](../adapters/{slug(str(record['engine']))}.md)。后续使用时先匹配版本或构建标签与目标文件 SHA-256，再复核调用路径和回归条件。",
        "",
    ])
    return "\n".join(lines)


def render_observation(observation: dict[str, object]) -> str:
    runtime = observation["runtime"]
    length = runtime["length"]
    tick = chr(96)
    lines = [
        f"# {observation['game_title']} · {observation['engine']} 运行时观察",
        "",
        "## 观察信息",
        "",
        f"- 观察 ID：{tick}{observation['observation_id']}{tick}",
        f"- 运行时路线标签：{observation['engine']}",
        f"- 版本或构建标签：{observation['engine_version']}",
        f"- 游戏标题：{observation['game_title']}",
        f"- PE 架构：{observation['architecture']}",
        f"- 观察日期：{observation['observed_at']}",
        f"- 状态：{observation['status']}",
        "",
        "## 目标文件指纹",
        "",
        "| 目标编号 | 作用 | SHA-256 |",
        "|---|---|---|",
    ]
    lines.extend(f"| {tick}{item['path']}{tick} | {item['role']} | {tick}{item['sha256']}{tick} |" for item in observation["target_files"])
    lines.extend([
        "",
        "## 当前现象",
        "",
        f"- 可复现现象：{observation['symptom']}",
        f"- 最后一个正确边界：{observation['last_known_good']}",
        f"- 首个错误边界：{observation['first_bad_boundary']}",
        "",
        "## 运行时观察",
        "",
        "| 项目 | 观察结果 |",
        "|---|---|",
        f"| decoder | {runtime['decoder']} |",
        f"| 输入长度 | {length['input']} |",
        f"| 内部长度 | {length['internal']} |",
        f"| 测宽长度 | {length['measure']} |",
        f"| 绘制长度 | {length['draw']} |",
        f"| 字体 / glyph | {runtime['font']} |",
        f"| 测宽 / 绘制路径 | {runtime['draw']} |",
        "",
        "## 已确认的失败边界",
        "",
    ])
    lines.extend(f"- {item}" for item in observation["failure_boundaries"])
    lines.extend(["", "## 下一步调查", ""])
    lines.extend(f"{index}. {item}" for index, item in enumerate(observation["next_steps"], start=1))
    if observation["evidence"]:
        lines.extend(["", "## 观察证据", ""])
        lines.extend(f"- {item['kind']} · {item['path']} · SHA-256 {tick}{item['sha256']}{tick}" for item in observation["evidence"])
    if observation["notes"]:
        lines.extend(["", "## 备注", "", observation["notes"]])
    lines.extend([
        "",
        "## 使用边界",
        "",
        "这条记录只表示一次目标构建中的失败或未完成观察。它用于下一轮调查，不表示兼容成功，也不会进入运行时路线适配页。",
        "",
    ])
    return "\n".join(lines)


def adapter_level(records: list[dict[str, object]]) -> str:
    unique_builds = {(str(record["game_title"]), str(record["engine_version"])) for record in records}
    return "候选复用" if len(unique_builds) >= 2 else "版本级验证"


def render_adapter(engine: str, records: list[dict[str, object]]) -> str:
    level = adapter_level(records)
    lines = [
        f"# {engine} 实战适配记录",
        "",
        f"这里汇总 {engine} 运行时路线的已验证实战记录。当前证据层级为 **{level}**。每条记录都绑定具体游戏、版本或构建标签和目标文件 SHA-256。",
        "",
        "使用前先检查目标文件指纹、文本路径和版本条件。记录提供版本级适配路线，多条不同作品或版本重复通过后才显示为候选复用。",
        "",
    ]
    for record in records:
        adapter = record["adapter"]
        record_path = f"../records/{record['record_id']}.md"
        hashes = ", ".join(item["sha256"][:16] for item in record["target_files"])
        lines.extend([
            f"## [{record['game_title']} · {record['engine_version']}]({record_path})",
            "",
            f"- 验证日期：{record['verified_at']}",
            f"- 适配摘要：{adapter['summary']}",
            f"- 匹配条件：{adapter['trigger']}",
            f"- 目标文件 SHA-256 前缀：{hashes}",
            "",
        ])
    return "\n".join(lines)


def render_record_index(records: list[dict[str, object]]) -> str:
    lines = [
        "# 版本实战记录",
        "",
        "这里由 record_runtime_experience.py 自动维护。每条记录绑定目标文件 SHA-256、运行时路径、字体、绘制路径和回归结果。",
        "",
    ]
    if not records:
        lines.append("当前还没有提交成功记录。完成一次真实实战并通过 validate 后，再运行 apply。")
        return "\n".join(lines) + "\n"
    lines.extend([
        f"当前有 {len(records)} 条版本级成功记录。页面只支持记录中的文件和运行时条件。",
        "",
        "| 游戏 | 引擎 | 版本 | 验证日期 | 记录 |",
        "|---|---|---|---|---|",
    ])
    for record in sorted(records, key=lambda item: (str(item["verified_at"]), str(item["game_title"]), str(item["record_id"]))):
        lines.append(
            f"| {record['game_title']} | {record['engine']} | {record['engine_version']} | {record['verified_at']} | "
            f"[{record['record_id']}](../records/{record['record_id']}.md) |"
        )
    return "\n".join(lines) + "\n"


def render_adapter_index(grouped: dict[str, list[dict[str, object]]]) -> str:
    lines = [
        "# 运行时路线适配页",
        "",
        "这里由 record_runtime_experience.py 自动维护按运行时路线汇总的实战适配页。每个页面只汇总已经提交并通过校验的版本记录。",
        "",
    ]
    if not grouped:
        lines.append("当前还没有运行时路线适配记录。完成一次真实实战并通过 validate 后，再运行 apply。")
        return "\n".join(lines) + "\n"
    lines.extend([
        f"当前有 {len(grouped)} 个运行时路线适配页。适配等级由独立作品或版本记录自动计算。",
        "",
        "| 引擎 | 记录数 | 页面 |",
        "|---|---:|---|",
    ])
    for engine in sorted(grouped, key=str.casefold):
        lines.append(f"| {engine} | {len(grouped[engine])} | [{engine}](../adapters/{adapter_markdown_path(engine).name}) |")
    return "\n".join(lines) + "\n"


def derived_documents(records: list[dict[str, object]]) -> dict[Path, str]:
    documents = {}
    grouped: dict[str, list[dict[str, object]]] = {}
    for record in records:
        documents[record_markdown_path(str(record["record_id"]))] = render_record(record) + "\n"
        grouped.setdefault(str(record["engine"]), []).append(record)
    for engine, engine_records in grouped.items():
        engine_records.sort(key=lambda item: (str(item["verified_at"]), str(item["game_title"]), str(item["record_id"])))
        documents[adapter_markdown_path(engine)] = render_adapter(engine, engine_records) + "\n"
    documents[RECORDS_ROOT / "README.md"] = render_record_index(records)
    documents[ADAPTERS_ROOT / "README.md"] = render_adapter_index(grouped)
    return documents


def write_derived_documents(records: list[dict[str, object]]) -> None:
    for path, content in derived_documents(records).items():
        atomic_write(path, content)


def write_store(records: list[dict[str, object]]) -> None:
    data = {
        "format": FORMAT,
        "records": records,
    }
    atomic_write(STORE, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def write_observation_store(observations: list[dict[str, object]]) -> None:
    atomic_write(OBSERVATION_STORE, json.dumps({
        "format": OBSERVATION_FORMAT,
        "observations": observations,
    }, ensure_ascii=False, indent=2) + "\n")


def write_observation_documents(observations: list[dict[str, object]]) -> None:
    OBSERVATIONS_ROOT.mkdir(parents=True, exist_ok=True)
    for observation in observations:
        atomic_write(
            observation_markdown_path(str(observation["observation_id"])),
            render_observation(observation) + "\n",
        )
    atomic_write(OBSERVATIONS_ROOT / "README.md", render_observation_index(observations))


def render_observation_index(observations: list[dict[str, object]]) -> str:
    lines = [
        "# 运行时失败与未完成观察",
        "",
        "观察库保存目标构建的失败边界和下一步调查动作。按[观察流程](../README.md#记录未完成的观察)登记证据，使用匿名编号引用本地文件。",
        "",
    ]
    if not observations:
        lines.append("当前还没有运行时观察记录。")
        return "\n".join(lines) + "\n"
    lines.extend([
        f"当前有 {len(observations)} 条运行时观察记录。",
        "",
        "| 游戏 | 运行时路线 | 状态 | 首个错误边界 | 观察记录 |",
        "|---|---|---|---|---|",
    ])
    for observation in sorted(observations, key=lambda item: (str(item["observed_at"]), str(item["game_title"]), str(item["observation_id"]))):
        lines.append(
            f"| {observation['game_title']} | {observation['engine']} | {observation['status']} | "
            f"{observation['first_bad_boundary']} | [{observation['observation_id']}]({observation_markdown_path(str(observation['observation_id'])).name}) |"
        )
    return "\n".join(lines) + "\n"


def generated_document_snapshot() -> tuple[dict[Path, str], dict[Path, str]]:
    records = {
        path: path.read_text(encoding="utf-8")
        for path in RECORDS_ROOT.glob("*.md")
    }
    adapters = {
        path: path.read_text(encoding="utf-8")
        for path in ADAPTERS_ROOT.glob("*.md")
    }
    return records, adapters


def restore_generated_documents(snapshot: tuple[dict[Path, str], dict[Path, str]]) -> None:
    records, adapters = snapshot
    for directory, expected in ((RECORDS_ROOT, records), (ADAPTERS_ROOT, adapters)):
        for path in directory.glob("*.md"):
            if path not in expected:
                path.unlink()
        for path, content in expected.items():
            atomic_write(path, content)


def run_verify(*, check_only: bool = False) -> None:
    command = [sys.executable, "-B", "scripts/verify_project.py"]
    if check_only:
        command.append("--check-only")
    subprocess.run(command, cwd=ROOT, check=True, stdout=subprocess.DEVNULL)


def validate_report(input_path: Path) -> dict[str, object]:
    record = normalize_record(json.loads(input_path.read_text(encoding="utf-8")))
    if record["record_id"] is None:
        record["record_id"] = generated_record_id(record)
    verify_target_files(record)
    bind_evidence_files(record, input_path, require_hash=False)
    public_record(record)
    atomic_write(input_path, json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    return {
        "valid": True,
        "record_id": record["record_id"],
        "engine": record["engine"],
        "evidence_files": len(record["evidence"]),
        "evidence_hashes_bound": True,
    }


def verify_public_commit(commit: str, files: list[str]) -> None:
    # Offline sync must check the actual Git objects, including intermediate commits.
    content = experience_sync.git("show", f"{commit}:{experience_sync.STORE}")
    store = parse_store(content)
    message = experience_sync.git("show", "-s", "--format=%B", commit)
    if not any(message == experience_sync.SUBJECT + item["record_id"] for item in store["records"]):
        raise ValueError("Unexpected experience commit message")
    if json.dumps(store, ensure_ascii=False, indent=2) != content:
        raise ValueError("Pending experience JSON differs from the validated records")
    pages = derived_documents(store["records"])
    for name in files:
        if name == experience_sync.STORE:
            continue
        expected = pages.get(ROOT / name)
        if expected is None or experience_sync.git("show", f"{commit}:{name}") != expected.strip():
            raise ValueError("Pending Markdown differs from the validated records")


def apply_report(input_path: Path, replace: bool) -> dict[str, object]:
    with experience_sync.iteration_lock():
        remote = experience_sync.require_publish_checkout()
        experience_sync.require_clean_outputs()
        result = store_report(input_path, replace)
        # Remote errors must never roll back a verified local commit.
        result["sync"] = experience_sync.sync_result(remote, verify_public_commit)
        return result


def store_report(input_path: Path, replace: bool) -> dict[str, object]:
    candidate = normalize_record(
        json.loads(input_path.read_text(encoding="utf-8")),
        require_evidence_hash=True,
    )
    verify_target_files(candidate)
    bind_evidence_files(candidate, input_path, require_hash=True)
    if candidate["record_id"] is None:
        candidate["record_id"] = generated_record_id(candidate)
    candidate = public_record(candidate)
    stored = load_store()
    records = list(stored["records"])
    store_before = STORE.read_text(encoding="utf-8") if STORE.is_file() else None
    documents_before = generated_document_snapshot()
    identity = record_identity(candidate)
    identity_index = next((index for index, record in enumerate(records) if record_identity(record) == identity), None)
    if identity_index is not None and records[identity_index]["record_id"] != candidate["record_id"]:
        if not replace:
            raise ValueError(f"the target build is already recorded as {records[identity_index]['record_id']}")
        candidate["record_id"] = records[identity_index]["record_id"]
    existing_index = identity_index
    if existing_index is None:
        existing_index = next((index for index, record in enumerate(records) if record["record_id"] == candidate["record_id"]), None)
    existing = records[existing_index] if existing_index is not None else None
    if existing is None:
        records.append(candidate)
        action = "added"
    elif comparison_payload(existing) == comparison_payload(candidate):
        action = "already-recorded"
    else:
        if not replace:
            raise ValueError(f"record_id already exists with different data: {candidate['record_id']}. Use --replace to update it.")
        records[existing_index] = candidate
        action = "replaced"
    try:
        if action != "already-recorded":
            write_store(records)
            write_derived_documents(records)
        run_verify(check_only=True)
        # Read back through the same fingerprint lookup used by review before committing.
        requested = {(target["role"], target["sha256"]) for target in candidate["target_files"]}
        matches = matching_records(requested, candidate["engine"])
        if not any(item["record_id"] == candidate["record_id"] and item["match"] == "exact" for item in matches):
            raise RuntimeError("The saved record did not match the verified target fingerprints.")
        if action != "already-recorded":
            paths = [STORE]
            for before, after in zip(documents_before, generated_document_snapshot()):
                paths.extend(path for path, text in after.items() if before.get(path) != text)
            experience_sync.commit_record(candidate["record_id"], paths)
    except Exception:
        try:
            if store_before is None:
                if STORE.is_file():
                    STORE.unlink()
            else:
                atomic_write(STORE, store_before)
            restore_generated_documents(documents_before)
            run_verify(check_only=True)
        except Exception as rollback_error:
            raise RuntimeError("runtime experience update failed and rollback did not complete") from rollback_error
        raise
    return {"action": action, "record_id": candidate["record_id"], "match": "exact", "records": len(records)}


def generated_observation_snapshot() -> dict[Path, str]:
    if not OBSERVATIONS_ROOT.is_dir():
        return {}
    return {
        path: path.read_text(encoding="utf-8")
        for path in OBSERVATIONS_ROOT.glob("*.md")
    }


def restore_observation_documents(snapshot: dict[Path, str]) -> None:
    OBSERVATIONS_ROOT.mkdir(parents=True, exist_ok=True)
    for path in OBSERVATIONS_ROOT.glob("*.md"):
        if path not in snapshot:
            path.unlink()
    for path, content in snapshot.items():
        atomic_write(path, content)


def validate_observation_report(input_path: Path) -> dict[str, object]:
    observation = normalize_observation(json.loads(input_path.read_text(encoding="utf-8")))
    if observation["observation_id"] is None:
        observation["observation_id"] = generated_observation_id(observation)
    verify_target_files(observation)
    bind_observation_evidence(observation, input_path, require_hash=False)
    public_record(observation)
    atomic_write(input_path, json.dumps(observation, ensure_ascii=False, indent=2) + "\n")
    return {
        "valid": True,
        "observation_id": observation["observation_id"],
        "engine": observation["engine"],
        "evidence_files": len(observation["evidence"]),
        "evidence_hashes_bound": True,
    }


def apply_observation_report(input_path: Path, replace: bool) -> dict[str, object]:
    candidate = normalize_observation(
        json.loads(input_path.read_text(encoding="utf-8")),
        require_evidence_hash=True,
    )
    verify_target_files(candidate)
    bind_observation_evidence(candidate, input_path, require_hash=True)
    if candidate["observation_id"] is None:
        candidate["observation_id"] = generated_observation_id(candidate)
    candidate = public_record(candidate)
    stored = load_observation_store()
    observations = list(stored["observations"])
    store_before = OBSERVATION_STORE.read_text(encoding="utf-8") if OBSERVATION_STORE.is_file() else None
    documents_before = generated_observation_snapshot()
    identity = json.dumps({
        "engine": candidate["engine"],
        "game_title": candidate["game_title"],
        "engine_version": candidate["engine_version"],
        "architecture": candidate["architecture"],
        "target_files": target_fingerprint_identity(candidate),
        "first_bad_boundary": candidate["first_bad_boundary"],
    }, ensure_ascii=False, sort_keys=True)
    identity_index = next((index for index, observation in enumerate(observations) if json.dumps({
        "engine": observation["engine"],
        "game_title": observation["game_title"],
        "engine_version": observation["engine_version"],
        "architecture": observation["architecture"],
        "target_files": target_fingerprint_identity(observation),
        "first_bad_boundary": observation["first_bad_boundary"],
    }, ensure_ascii=False, sort_keys=True) == identity), None)
    if identity_index is not None and observations[identity_index]["observation_id"] != candidate["observation_id"]:
        if not replace:
            raise ValueError(f"the runtime observation is already recorded as {observations[identity_index]['observation_id']}")
        candidate["observation_id"] = observations[identity_index]["observation_id"]
    existing_index = identity_index
    if existing_index is None:
        existing_index = next((index for index, observation in enumerate(observations) if observation["observation_id"] == candidate["observation_id"]), None)
    if existing_index is not None:
        if observations[existing_index] == candidate:
            try:
                write_observation_documents(observations)
                run_verify()
            except Exception:
                try:
                    restore_observation_documents(documents_before)
                    run_verify()
                except Exception as rollback_error:
                    raise RuntimeError("runtime observation regeneration failed and rollback did not complete") from rollback_error
                raise
            return {"action": "already-recorded", "observation_id": candidate["observation_id"], "observations": len(observations)}
        if not replace:
            raise ValueError(f"observation_id already exists with different data: {candidate['observation_id']}. Use --replace to update it.")
        observations[existing_index] = candidate
        action = "replaced"
    else:
        observations.append(candidate)
        action = "added"
    try:
        write_observation_store(observations)
        write_observation_documents(observations)
        run_verify()
    except Exception:
        try:
            if store_before is None:
                if OBSERVATION_STORE.is_file():
                    OBSERVATION_STORE.unlink()
            else:
                atomic_write(OBSERVATION_STORE, store_before)
            restore_observation_documents(documents_before)
            run_verify()
        except Exception as rollback_error:
            raise RuntimeError("runtime observation update failed and rollback did not complete") from rollback_error
        raise
    return {"action": action, "observation_id": candidate["observation_id"], "observations": len(observations)}


def match_observations(requested: set[tuple[str, str]], engine: str | None) -> list[dict[str, object]]:
    observations = load_observation_store()["observations"]
    results: list[dict[str, object]] = []
    for observation in observations:
        if engine is not None and str(observation["engine"]) != engine:
            continue
        available = {(str(item["role"]), str(item["sha256"])) for item in observation["target_files"]}
        if not requested.issubset(available):
            continue
        results.append({
            "match": "exact" if requested == available else "partial",
            "observation_id": observation["observation_id"],
            "engine": observation["engine"],
            "game_title": observation["game_title"],
            "engine_version": observation["engine_version"],
            "observed_at": observation["observed_at"],
            "status": observation["status"],
            "target_files": observation["target_files"],
            "symptom": observation["symptom"],
            "last_known_good": observation["last_known_good"],
            "first_bad_boundary": observation["first_bad_boundary"],
            "runtime": observation["runtime"],
            "failure_boundaries": observation["failure_boundaries"],
            "next_steps": observation["next_steps"],
            "evidence": observation["evidence"],
        })
    results.sort(key=lambda item: (0 if item["match"] == "exact" else 1, str(item["observed_at"]), str(item["observation_id"])))
    return results


def match_records(targets: list[list[str]], engine: str | None) -> dict[str, object]:
    if not targets:
        raise ValueError("at least one --target PATH ROLE is required")
    requested: set[tuple[str, str]] = set()
    for index, pair in enumerate(targets):
        if len(pair) != 2:
            raise ValueError(f"target[{index}] must contain PATH and ROLE")
        raw_path, role = pair
        path = Path(raw_path)
        if not path.is_file():
            raise ValueError(f"target file does not exist or is not a file: {raw_path}")
        normalized_role = required_string(role, f"target[{index}].role")
        fingerprint = (normalized_role, sha256_file(path))
        if fingerprint in requested:
            raise ValueError(f"target contains the same role and file fingerprint more than once: {normalized_role}")
        requested.add(fingerprint)

    engine_filter = required_string(engine, "engine") if engine is not None else None
    return {
        "requested_targets": [{"role": role, "sha256": sha256} for role, sha256 in sorted(requested)],
        "matches": matching_records(requested, engine_filter),
        "observations": match_observations(requested, engine_filter),
        "reuse_requires_review": True,
    }


def matching_records(requested: set[tuple[str, str]], engine_filter: str | None) -> list[dict[str, object]]:
    stored_records = load_store()["records"]
    grouped: dict[str, list[dict[str, object]]] = {}
    for record in stored_records:
        grouped.setdefault(str(record["engine"]), []).append(record)
    matches: list[dict[str, object]] = []
    for record in stored_records:
        if engine_filter is not None and str(record["engine"]) != engine_filter:
            continue
        available = {(str(item["role"]), str(item["sha256"])) for item in record["target_files"]}
        if not requested.issubset(available):
            continue
        match_kind = "exact" if requested == available else "partial"
        engine_records = grouped[str(record["engine"])]
        matches.append({
            "match": match_kind,
            "record_id": record["record_id"],
            "engine": record["engine"],
            "game_title": record["game_title"],
            "engine_version": record["engine_version"],
            "verified_at": record["verified_at"],
            "target_files": record["target_files"],
            "adapter_level": adapter_level(engine_records),
            "runtime": record["runtime"],
            "adapter": record["adapter"],
            "limitations": record["limitations"],
            "failure_boundaries": record["failure_boundaries"],
            "evidence": record["evidence"],
        })
    matches.sort(key=lambda item: (0 if item["match"] == "exact" else 1, str(item["verified_at"]), str(item["record_id"])))
    return matches


def review_records(targets: list[list[str]], engine: str | None) -> dict[str, object]:
    matched = match_records(targets, engine)
    publish_step = (
        "真实游戏回归通过后，在正式技能仓库执行 prepare、validate、apply。"
        "交付前核对记录 ID、match=exact、同步状态和远端提交号。"
    )
    if not matched["matches"]:
        conclusion = "observations-require-investigation" if matched["observations"] else "no-compatible-record"
        checklist = [
            "记录目标 EXE/DLL、架构、实际加载模块和 SHA-256。",
            "从同一条可见文本追踪 decoder、字符边界、四类长度、测宽、字形和绘制。",
        ]
        if matched["observations"]:
            checklist.extend([
                "先读取匹配的失败观察，确认首个错误边界与当前目标仍然相同。",
                "按观察记录中的下一步调查动作补齐运行时证据，再决定是否修改。",
            ])
        checklist.append(publish_step)
        return {
            "format": "runtime-adaptation-review-v1",
            "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "conclusion": conclusion,
            "requested_targets": matched["requested_targets"],
            "engine_filter": engine,
            "matches": [],
            "observations": matched["observations"],
            "review_checklist": checklist,
            "reuse_requires_review": True,
        }

    checklist = [
        "确认当前目标的运行时版本或构建标签、架构和参与文件与匹配记录一致。",
        "沿同一条可见文本重新确认 decoder、字符迭代和控制码边界。",
        "逐项对比输入、内部、测宽和绘制四类长度单位。",
        "确认字体、glyph/fallback、测宽和最终绘制路径仍然相同。",
        "复核记录中的适用范围、复用条件和失败边界。",
        "在对白、姓名、选项、历史、换页、存档和长文本中完成目标版本回归。",
        publish_step,
    ]
    reviewed_matches = []
    for match in matched["matches"]:
        runtime = match["runtime"]
        reviewed_matches.append({
            **match,
            "review": {
                "status": "manual-review-required",
                "checks": [
                    {"name": "target-fingerprint", "status": "matched", "detail": "目标文件 SHA-256 已匹配记录中的参与文件。"},
                    {"name": "decoder", "status": "recheck", "detail": runtime["decoder"]},
                    {"name": "lengths", "status": "recheck", "detail": runtime["length"]},
                    {"name": "font-and-draw", "status": "recheck", "detail": f"字体：{runtime['font']}。路径：{runtime['draw']}"},
                    {"name": "reuse-conditions", "status": "recheck", "detail": match["adapter"]["trigger"]},
                    {"name": "limitations", "status": "read", "detail": match["limitations"]},
                    {"name": "failure-boundaries", "status": "read", "detail": match["failure_boundaries"]},
                    {"name": "game-regression", "status": "required", "detail": "匹配记录不能代替当前目标版本的实际游戏回归。"},
                ],
            },
        })
    return {
        "format": "runtime-adaptation-review-v1",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "conclusion": "matched-records-require-review",
        "requested_targets": matched["requested_targets"],
        "engine_filter": engine,
        "matches": reviewed_matches,
        "observations": matched["observations"],
        "review_checklist": checklist,
        "reuse_requires_review": True,
    }


def list_records() -> list[dict[str, object]]:
    data = load_store()
    return [
        {
            "record_id": record["record_id"],
            "engine": record["engine"],
            "game_title": record["game_title"],
            "engine_version": record["engine_version"],
            "verified_at": record["verified_at"],
            "status": record["status"],
        }
        for record in data["records"]
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish verified game localization experience and keep partial observations locally.")
    subparsers = parser.add_subparsers(dest="action", required=True)

    prepare_parser = subparsers.add_parser("prepare", help="hash target files and create a report draft without changing compatibility records")
    prepare_parser.add_argument("--engine", required=True)
    prepare_parser.add_argument("--game-title", required=True)
    prepare_parser.add_argument("--engine-version", required=True)
    prepare_parser.add_argument("--architecture", required=True)
    prepare_parser.add_argument("--verified-at", required=True)
    prepare_parser.add_argument("--target", action="append", nargs=2, metavar=("PATH", "ROLE"), required=True)
    prepare_parser.add_argument("--output", required=True, type=Path)
    prepare_parser.add_argument("--force", action="store_true", help="replace an existing draft at --output")

    validate_parser = subparsers.add_parser("validate", help="validate a success report and bind evidence-file hashes in the report")
    validate_parser.add_argument("--input", required=True, type=Path)

    apply_parser = subparsers.add_parser("apply", help="verify, commit and publish experience to the enrolled origin/main")
    apply_parser.add_argument("--input", required=True, type=Path)
    apply_parser.add_argument("--replace", action="store_true", help="replace an existing record with the same record_id")
    subparsers.add_parser("sync", help="retry pending verified experience commits on origin/main")

    prepare_observation_parser = subparsers.add_parser("prepare-observation", help="hash target files and create a failed or partial runtime observation draft")
    prepare_observation_parser.add_argument("--engine", required=True)
    prepare_observation_parser.add_argument("--game-title", required=True)
    prepare_observation_parser.add_argument("--engine-version", required=True)
    prepare_observation_parser.add_argument("--architecture", required=True)
    prepare_observation_parser.add_argument("--observed-at", required=True)
    prepare_observation_parser.add_argument("--status", choices=("blocked", "failed", "partial"), required=True)
    prepare_observation_parser.add_argument("--target", action="append", nargs=2, metavar=("PATH", "ROLE"), required=True)
    prepare_observation_parser.add_argument("--output", required=True, type=Path)
    prepare_observation_parser.add_argument("--force", action="store_true", help="replace an existing observation draft at --output")

    validate_observation_parser = subparsers.add_parser("validate-observation", help="validate an observation and bind evidence-file hashes")
    validate_observation_parser.add_argument("--input", required=True, type=Path)

    apply_observation_parser = subparsers.add_parser("apply-observation", help="store a failed or partial runtime observation")
    apply_observation_parser.add_argument("--input", required=True, type=Path)
    apply_observation_parser.add_argument("--replace", action="store_true", help="replace an existing observation")

    match_parser = subparsers.add_parser("match", help="find stored runtime experience by target file SHA-256 without changing project files")
    match_parser.add_argument("--target", action="append", nargs=2, metavar=("PATH", "ROLE"), required=True)
    match_parser.add_argument("--engine")

    review_parser = subparsers.add_parser("review", help="create a read-only adaptation review checklist from matching runtime experience")
    review_parser.add_argument("--target", action="append", nargs=2, metavar=("PATH", "ROLE"), required=True)
    review_parser.add_argument("--engine")
    review_parser.add_argument("--output", type=Path, help="optionally write the review JSON to a local file")

    subparsers.add_parser("list", help="list stored runtime experience records")

    args = parser.parse_args()
    if args.action == "prepare":
        result = prepare_report(
            args.engine,
            args.game_title,
            args.engine_version,
            args.architecture,
            args.verified_at,
            args.target,
            args.output.resolve(),
            args.force,
        )
        print(json.dumps(result, ensure_ascii=False))
        return
    if args.action == "validate":
        print(json.dumps(validate_report(args.input.resolve()), ensure_ascii=False))
        return
    if args.action in {"apply", "sync"}:
        if args.action == "apply":
            result = apply_report(args.input.resolve(), args.replace)
        else:
            with experience_sync.iteration_lock():
                remote = experience_sync.require_publish_checkout()
                result = {"sync": experience_sync.sync_result(remote, verify_public_commit)}
        print(json.dumps(result, ensure_ascii=False))
        if result["sync"]["status"] not in {"pushed", "up-to-date"}:
            raise SystemExit(2)
        return
    if args.action == "prepare-observation":
        result = prepare_observation(
            args.engine,
            args.game_title,
            args.engine_version,
            args.architecture,
            args.observed_at,
            args.status,
            args.target,
            args.output.resolve(),
            args.force,
        )
        print(json.dumps(result, ensure_ascii=False))
        return
    if args.action == "validate-observation":
        print(json.dumps(validate_observation_report(args.input.resolve()), ensure_ascii=False))
        return
    if args.action == "apply-observation":
        with experience_sync.iteration_lock():
            print(json.dumps(apply_observation_report(args.input.resolve(), args.replace), ensure_ascii=False))
        return
    if args.action == "match":
        print(json.dumps(match_records(args.target, args.engine), ensure_ascii=False, indent=2))
        return
    if args.action == "review":
        review = review_records(args.target, args.engine)
        if args.output is not None:
            atomic_write(args.output.resolve(), json.dumps(review, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps(review, ensure_ascii=False, indent=2))
        return
    print(json.dumps(list_records(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError, subprocess.CalledProcessError) as exc:
        print(f"runtime experience update failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
