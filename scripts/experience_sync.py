"""Publish verified runtime experience from a locally enrolled Git checkout."""

from __future__ import annotations

import errno
import hashlib
import os
import re
import subprocess
import tempfile
from collections.abc import Callable
from contextlib import contextmanager
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE = "references/iteration/"
STORE = BASE + "experience-records.json"
GENERATED_PAGE = re.compile(BASE + r"(records|adapters)/(README|[a-z0-9-]+)\.md")
SUBJECT = "skill: record runtime experience "
BRANCH = "refs/heads/main"
VerifyCommit = Callable[[str, list[str]], None]


class RemoteGitError(RuntimeError):
    """A remote Git command failed, possibly after accepting a push."""


@contextmanager
def iteration_lock():
    # All writers share the same JSON, Markdown and Git index. The OS releases
    # this lock on process exit, including after interruption.
    key = hashlib.sha256(os.fsencode(os.path.normcase(ROOT))).hexdigest()
    lock_path = Path(tempfile.gettempdir()) / f"skill-iteration-{key}.lock"
    with lock_path.open("a+b") as handle:
        handle.seek(0)
        try:
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            if exc.errno not in (errno.EACCES, errno.EAGAIN):
                raise
            raise RuntimeError("Another experience update is running. Retry after it finishes.") from exc
        yield


def git(*args: str) -> str:
    error = RemoteGitError if args[0] in {"ls-remote", "push"} else RuntimeError
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        env.pop(key, None)
    try:
        process = subprocess.run(
            ["git", *args], cwd=ROOT, env=env, capture_output=True, timeout=45,
        )
    except subprocess.TimeoutExpired as exc:
        raise error(f"git {args[0]} timed out") from exc
    if process.returncode:
        # Network errors can contain URLs with credentials. Only expose the operation.
        raise error(f"git {args[0]} failed (exit {process.returncode})")
    return process.stdout.decode("utf-8").strip()


def require_publish_target(remote: str) -> None:
    if git("branch", "--show-current") != "main":
        raise RuntimeError("Switch to main to sync experience commits.")
    fetch_url = git("remote", "get-url", "--all", "origin")
    push_url = git("remote", "get-url", "--push", "--all", "origin")
    if fetch_url != remote or push_url != remote:
        raise RuntimeError("The origin URL differs from the enrolled repository.")


def require_publish_checkout() -> str:
    if not (ROOT / ".git").exists():
        raise RuntimeError(f"Missing .git in {ROOT}. Run the script from the installed skill checkout.")
    remote = git("config", "--local", "--default", "", "--get", "skill.experienceRemote")
    if not remote:
        raise RuntimeError(f"Missing skill.experienceRemote in {ROOT}. Use the enrolled skill checkout.")
    require_publish_target(remote)
    return remote


def require_clean_outputs() -> None:
    edits = git(
        "status", "--porcelain", "--untracked-files=all", "--",
        STORE, BASE + "records/*.md", BASE + "adapters/*.md",
    )
    if edits:
        raise RuntimeError("Resolve local edits to the experience store or generated pages before apply.")


def commit_record(record_id: str, paths: list[Path]) -> None:
    # --only ignores unrelated changes even when the user has already staged them.
    files = [path.relative_to(ROOT).as_posix() for path in paths]
    subject = SUBJECT + record_id
    before = git("rev-parse", "HEAD")
    try:
        git("add", "--intent-to-add", "--", *files)
        git("commit", "--only", "-m", subject, "--", *files)
    except RuntimeError:
        if git("log", "-1", "--format=%P %s") == f"{before} {subject}":
            return
        git("restore", "--staged", "--", *files)
        raise


def remote_head() -> str:
    entry = git("ls-remote", "--exit-code", "origin", BRANCH)
    return entry.split()[0]


def check_history(upstream: str, head: str, verify_commit: VerifyCommit) -> None:
    # Check every pending commit. A clean working tree can still contain unrelated
    # local history, and checking just the final diff would miss reverted secrets.
    history = f"{upstream}..{head}"
    try:
        git("merge-base", "--is-ancestor", upstream, head)
    except RuntimeError as exc:
        raise RuntimeError("Remote main advanced. Reconcile the branches before retrying sync.") from exc
    if git("rev-list", "--merges", history):
        raise RuntimeError("Pending history includes a merge. Review main manually.")
    for entry in git("log", "--format=%H %s", history).splitlines():
        commit, _, subject = entry.partition(" ")
        if not subject.startswith(SUBJECT):
            raise RuntimeError(f"Unrelated local commit {commit[:12]}. Review main manually.")
        files = git("diff-tree", "--no-commit-id", "-r", "--name-only", "--no-renames", commit).splitlines()
        if STORE not in files or any(path != STORE and not GENERATED_PAGE.fullmatch(path) for path in files):
            raise RuntimeError(f"Unexpected file in commit {commit[:12]}. Review main manually.")
        try:
            verify_commit(commit, files)
        except ValueError as exc:
            raise RuntimeError(f"Commit {commit[:12]} failed the publication check. Review it locally.") from exc


def push_pending(remote: str, head: str, verify_commit: VerifyCommit) -> str:
    # The checkout can change during project verification or a failed push.
    require_publish_target(remote)
    upstream = remote_head()
    if upstream == head:
        return "up-to-date"

    check_history(upstream, head, verify_commit)
    git("push", "--no-follow-tags", "origin", f"{head}:{BRANCH}")
    if remote_head() != head:
        raise RuntimeError("Remote main changed during sync. Check the remote before retrying.")
    return "pushed"


def sync_result(remote: str, verify_commit: VerifyCommit) -> dict[str, str]:
    head = git("rev-parse", "HEAD")
    try:
        try:
            status = push_pending(remote, head, verify_commit)
        except RemoteGitError:
            # Re-read origin/main before retrying the same commit once.
            status = push_pending(remote, head, verify_commit)
    except (RuntimeError, OSError) as exc:
        return {"status": "pending", "commit": head, "reason": str(exc)}
    return {"status": status, "commit": head}
