#!/usr/bin/env python3
"""Capture and review the working-tree changes made during one ui-design task.

This per-task helper is separate from evaluate_behavior.py, which runs benchmark
tasks. It checks observable scope and diff invariants; the agent still reviews
the user's acceptance criteria and rendered behavior.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import reference_review
import reference_search


SKIP_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "coverage", "vendor",
    ".venv", "venv", "__pycache__", ".turbo", ".cache",
}
DEFAULT_STATE_ROOT = Path(tempfile.gettempdir()) / "ui-design-task-review"


def run_git(root: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, check=False
    )


def git_root(project_root: Path) -> Path | None:
    result = run_git(project_root, "rev-parse", "--show-toplevel")
    if result.returncode:
        return None
    return Path(os.fsdecode(result.stdout.strip())).resolve()


def _hash_path(root: Path, relative: str) -> str:
    path = root / relative
    if path.is_symlink():
        data = b"symlink\0" + os.fsencode(os.readlink(path))
    elif path.is_file():
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
        data = b"file\0" + digest.digest()
    elif path.exists():
        data = b"other\0"
    else:
        return "missing"
    return hashlib.sha256(data).hexdigest()


def git_snapshot(root: Path) -> dict[str, str]:
    result = run_git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    if result.returncode:
        raise RuntimeError(os.fsdecode(result.stderr).strip() or "git status failed")
    entries = result.stdout.split(b"\0")
    paths: set[str] = set()
    index = 0
    while index < len(entries):
        entry = entries[index]
        index += 1
        if not entry:
            continue
        status = entry[:2]
        relative = os.fsdecode(entry[3:])
        paths.add(relative)
        if b"R" in status or b"C" in status:
            if index < len(entries) and entries[index]:
                paths.add(os.fsdecode(entries[index]))
                index += 1
    return {relative: _hash_path(root, relative) for relative in sorted(paths)}


def filesystem_snapshot(root: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    for current, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(name for name in dirs if name not in SKIP_DIRS)
        for name in names:
            path = Path(current) / name
            try:
                if path.stat().st_size > 10 * 1024 * 1024:
                    continue
                relative = path.relative_to(root).as_posix()
                files[relative] = _hash_path(root, relative)
            except OSError:
                continue
    return files


def snapshot(project_root: Path) -> tuple[Path, str, dict[str, str]]:
    root = git_root(project_root)
    if root is not None:
        return root, "git", git_snapshot(root)
    root = project_root.resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"project root is not a directory: {root}")
    return root, "filesystem", filesystem_snapshot(root)


def _state_dir(root: Path, requested: Path | None) -> Path:
    base = requested or DEFAULT_STATE_ROOT
    key = hashlib.sha256(os.fsencode(str(root))).hexdigest()[:16]
    return base.expanduser().resolve() / key


def _scope_matches(path: str, scopes: list[str]) -> bool:
    normalized = path.replace("\\", "/")
    if normalized.startswith("./"):
        normalized = normalized[2:]
    for scope in scopes:
        candidate = scope.replace("\\", "/")
        if candidate.startswith("./"):
            candidate = candidate[2:]
        candidate = candidate.rstrip("/")
        if candidate in {"", "."} or normalized == candidate or normalized.startswith(candidate + "/"):
            return True
    return False


def begin(args: argparse.Namespace) -> int:
    categories = list(dict.fromkeys(args.category))
    if args.mode in ("design", "implementation", "component") and not categories:
        raise RuntimeError("Choose --category for each major design surface. Use small-edit only for specified local changes.")
    root, backend, before = snapshot(args.project_root)
    state_dir = _state_dir(root, args.state_dir)
    state_dir.mkdir(parents=True, exist_ok=True)
    task_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    state = {
        "task_id": task_id,
        "project_root": str(root),
        "snapshot_backend": backend,
        "mode": args.mode,
        "scopes": [scope.strip("/") for scope in args.scope],
        "expect_changes": args.expect_changes,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "before": before,
        "categories": categories,
    }
    state_path = state_dir / f"{task_id}.json"
    state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    output = {"task_id": task_id, "mode": args.mode, "snapshot_backend": backend, "state_file": str(state_path)}
    if categories:
        evidence = state_path.with_suffix(".references.json")
        evidence.write_text(json.dumps(reference_review.template(task_id, categories), indent=2), encoding="utf-8")
        output["reference_file"] = str(evidence)
        output["shortlist"] = reference_search.search(categories, args.query)
    print(json.dumps(output, ensure_ascii=False))
    return 0


def _diff_check(root: Path) -> dict[str, Any]:
    unstaged = run_git(root, "diff", "--check")
    staged = run_git(root, "diff", "--cached", "--check")
    details = [os.fsdecode(part).strip() for part in (unstaged.stdout, unstaged.stderr, staged.stdout, staged.stderr) if part]
    passed = unstaged.returncode == 0 and staged.returncode == 0
    return {"name": "git_diff_check", "passed": passed, "detail": "\n".join(details) or "no whitespace errors in staged or unstaged diff"}


def preview(root, state_dir, args):
    if not args.preview:
        return {"passed": False, "detail": "Rendered review blocked. Supply --preview URL for each authorized route."}
    if any(w < 1 or w > 4096 for w in args.width):
        return {"passed": False, "detail": "Invalid viewport width"}
    folder = Path(tempfile.mkdtemp(dir=state_dir.resolve(), prefix="preview-"))
    command = ["node", str(Path(__file__).resolve().with_name("responsive.cjs")),
               str(folder), json.dumps(args.width), *args.preview]
    try:
        proc = subprocess.run(command, cwd=root, capture_output=True, text=True,
                              timeout=180 * len(args.preview))
        samples = [json.loads(line) for line in proc.stdout.splitlines()]
        if proc.returncode or not samples:
            return {"passed": False, "detail": proc.stderr[-1200:] or "No preview evidence"}
        expected = {(route, width) for route in range(len(args.preview))
                    for width in {320, 360, 375, 390, 414, 430, 768, 1024, 1440, *args.width}}
        if {(row["route"], row["width"]) for row in samples} != expected:
            return {"passed": False, "detail": "Incomplete viewport coverage"}
        for row in samples:
            if not all((folder / row[key]).stat().st_size for key in ("file", "evidence")):
                return {"passed": False, "detail": "Empty screenshot or hierarchy evidence"}
        return {"passed": not any(row["issues"] for row in samples),
                "detail": {"screenshots": str(folder), "samples": samples}}
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError) as error:
        return {"passed": False, "detail": str(error)}


def finish(args: argparse.Namespace) -> int:
    project_root = args.project_root.resolve()
    root, backend, after = snapshot(project_root)
    state_dir = _state_dir(root, args.state_dir)
    state_path = state_dir / f"{args.task_id}.json"
    if not state_path.is_file():
        raise FileNotFoundError(f"task baseline not found: {state_path}; start a review before editing")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state["project_root"] != str(root) or state["snapshot_backend"] != backend:
        raise RuntimeError("project root or snapshot backend differs from the task baseline")

    before: dict[str, str] = state["before"]
    changed = sorted(path for path in before.keys() | after.keys() if before.get(path) != after.get(path))
    checks: list[dict[str, Any]] = []
    if state["mode"] == "audit":
        checks.append({"name": "audit_read_only", "passed": not changed, "detail": f"task changes: {changed or 'none'}"})
    if state["expect_changes"]:
        checks.append({"name": "expected_change_present", "passed": bool(changed), "detail": f"task changes: {changed or 'none'}"})
    scopes: list[str] = state["scopes"]
    if scopes:
        out_of_scope = [path for path in changed if not _scope_matches(path, scopes)]
        checks.append({"name": "declared_scope", "passed": not out_of_scope, "detail": f"allowed scopes: {scopes}; out-of-scope changes: {out_of_scope or 'none'}"})
    else:
        checks.append({"name": "declared_scope", "passed": None, "detail": "no paths were declared; review changed paths against the user's scope"})
    if backend == "git":
        checks.append(_diff_check(root))
    else:
        checks.append({"name": "diff_whitespace", "passed": None, "detail": "not available outside a Git worktree"})

    categories = state.get("categories", [])
    if categories or state["mode"] in ("design", "implementation", "component"):
        reviewed = reference_review.check(state_path.with_suffix(".references.json"),
                                          args.task_id, categories, final=True)
        checks.append({"name": "reference_review", **reviewed})

    if state["mode"] != "context" or args.preview:
        result = preview(root, state_dir, args)
        checks.append({"name": "responsive_preview", **result})
        if snapshot(project_root)[2] != after:
            checks.append({"name": "stable_snapshot", "passed": False, "detail": "Files changed during preview. Rerun finish."})

    failed = [check for check in checks if check["passed"] is False]
    warnings = [check for check in checks if check["passed"] is None]
    report = {
        "task_id": args.task_id,
        "mode": state["mode"],
        "project_root": str(root),
        "snapshot_backend": backend,
        "changed_paths": changed,
        "checks": checks,
        "status": "needs-fix" if failed else "review-required" if warnings else "machine-checks-passed",
        "agent_review_required": True,
        "agent_review_prompt": "Compare each user acceptance criterion with the actual output/diff and relevant UI behavior. Run only task-appropriate checks; report source, rendered, and runtime evidence separately.",
        "finished_at": datetime.now(timezone.utc).isoformat(),
    }
    report_path = state_dir / f"{args.task_id}-report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "snapshot_backend": backend, "changed_paths": changed, "checks": checks, "report": str(report_path)}, ensure_ascii=False))
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Automatically verify the current ui-design task's scope and diff invariants.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    start_parser = subparsers.add_parser("start", help="capture the working-tree baseline before task edits")
    start_parser.add_argument("--project-root", type=Path, default=Path.cwd())
    start_parser.add_argument("--mode", choices=("audit", "context", "design", "implementation", "small-edit", "component"), required=True)
    start_parser.add_argument("--scope", action="append", default=[], help="allowed file or directory path, relative to project root; repeat as needed")
    start_parser.add_argument("--expect-changes", action="store_true", help="fail the final check if an implementation produced no file changes")
    start_parser.add_argument("--state-dir", type=Path)
    start_parser.add_argument("--category", action="append", choices=reference_search.CATEGORIES, default=[])
    start_parser.add_argument("--query", default="", help="public, non-sensitive English design keywords")
    start_parser.set_defaults(handler=begin)
    finish_parser = subparsers.add_parser("finish", help="compare the current working tree with its task baseline")
    finish_parser.add_argument("--project-root", type=Path, default=Path.cwd())
    finish_parser.add_argument("--task-id", required=True)
    finish_parser.add_argument("--state-dir", type=Path)
    finish_parser.add_argument("--preview", action="append", default=[], help="authorized preview URL, repeat per route")
    finish_parser.add_argument("--width", type=int, action="append", default=[], help="additional viewport width")
    finish_parser.set_defaults(handler=finish)
    args = parser.parse_args()
    try:
        return args.handler(args)
    except (FileNotFoundError, RuntimeError, OSError) as error:
        print(f"task review error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
