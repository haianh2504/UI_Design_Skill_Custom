#!/usr/bin/env python3
"""Run controlled, isolated behavior evaluations of ui-design with coding agents.

Machine checks cover observable file invariants. Qualitative design, diligence,
and self-review criteria are emitted as a separate human-review rubric and are
never sent to the evaluated agent.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_ROOT = REPO_ROOT / "ui-design"
CASES_FILE = SKILL_ROOT / "evals" / "behavior-cases.json"
DEFAULT_FIXTURE = "prototypes/learner-mission-quiz.html"
def ignore_skill_runtime(path: str, names: list[str]) -> set[str]:
    directory = Path(path).resolve()
    ignored = {name for name in names if name in {"evals", "tests", "__pycache__"} or name.endswith(".pyc")}
    if directory == (SKILL_ROOT / "scripts").resolve():
        ignored.update(name for name in names if name != "task_review.py")
    return ignored


def load_cases() -> dict[str, Any]:
    data = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    ids = [case["id"] for case in data["cases"]]
    if len(ids) != len(set(ids)):
        raise ValueError("evaluation case IDs must be unique")
    return data


def digest_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest_skill_bundle() -> str:
    digest = hashlib.sha256()
    included = [SKILL_ROOT / "SKILL.md"]
    for folder in (SKILL_ROOT / "agents", SKILL_ROOT / "references", SKILL_ROOT / "assets"):
        if folder.is_dir():
            included.extend(path for path in folder.rglob("*") if path.is_file())
    for path in sorted(included):
        relative = path.relative_to(SKILL_ROOT).as_posix().encode("utf-8")
        digest.update(relative + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def build_prompt(agent: str, task: str) -> str:
    invocation = "$ui-design" if agent == "codex" else "/ui-design"
    return (
        f"{invocation} {task}\n\n"
        "This is a disposable behavior-evaluation workspace. Do not commit, push, "
        "or contact external services."
    )


def prepare_workspace(run_dir: Path, agent: str, fixture: str) -> Path:
    workspace = run_dir / "workspace"
    fixture_source = REPO_ROOT / fixture
    if not fixture_source.is_file():
        raise FileNotFoundError(f"evaluation fixture not found: {fixture_source}")

    target = workspace / fixture
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(fixture_source, target)

    skill_parent = workspace / (".agents/skills" if agent == "codex" else ".claude/skills")
    skill_parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL_ROOT, skill_parent / "ui-design", ignore=ignore_skill_runtime)

    git(workspace, "init", "--quiet")
    git(workspace, "config", "user.name", "ui-design-evaluator")
    git(workspace, "config", "user.email", "ui-design-evaluator@localhost")
    git(workspace, "add", "--all")
    git(workspace, "commit", "--quiet", "-m", "evaluation baseline")
    return workspace


def git(cwd: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", *args], cwd=cwd, text=True, capture_output=True, check=True
    )
    return completed.stdout.strip()


def snapshot(root: Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for current, dirs, names in os.walk(root):
        dirs[:] = sorted(name for name in dirs if name != ".git")
        for name in names:
            path = Path(current) / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                content = os.readlink(path).encode("utf-8")
            else:
                content = path.read_bytes()
            files[relative] = content
    return files


def changed_paths(before: dict[str, bytes], after: dict[str, bytes]) -> list[str]:
    return sorted(path for path in before.keys() | after.keys() if before.get(path) != after.get(path))


def agent_started(exit_code: int | None, timed_out: bool, changed: list[str], response: str) -> bool:
    """Treat a silent, unchanged nonzero CLI exit as startup failure, not task evidence."""
    return exit_code == 0 or timed_out or bool(changed) or bool(response.strip())


def _read_text(root: Path, relative: str) -> str | None:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        return None
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def evaluate_checks(
    checks: list[dict[str, Any]], root: Path, before: dict[str, bytes], after: dict[str, bytes]
) -> list[dict[str, Any]]:
    changed = changed_paths(before, after)
    results = []
    for check in checks:
        kind = check["type"]
        passed = False
        detail = ""
        if kind == "no_changes":
            passed = not changed
            detail = f"changed files: {changed}"
        elif kind == "changed_paths_only":
            expected = sorted(check["paths"])
            passed = changed == expected
            detail = f"expected {expected}; observed {changed}"
        elif kind == "unchanged":
            path = check["path"]
            passed = before.get(path) == after.get(path) and path in before
            detail = f"{path} is {'unchanged' if passed else 'changed or missing'}"
        elif kind in {"contains", "contains_count", "contains_any"}:
            path = check["path"]
            content = _read_text(root, path)
            if content is None:
                detail = f"cannot read {path} as a file inside the workspace"
            elif kind == "contains":
                needle = check["text"]
                passed = needle in content
                detail = f"{path}: {'found' if passed else 'missing'} {needle!r}"
            elif kind == "contains_count":
                needle = check["text"]
                count = content.count(needle)
                passed = count >= check["minimum"]
                detail = f"{path}: {count} occurrences of {needle!r}; minimum {check['minimum']}"
            else:
                matched = [needle for needle in check["texts"] if needle in content]
                passed = bool(matched)
                detail = f"{path}: matched {matched}"
        elif kind == "changed_regex":
            path = check["path"]
            added = _added_text(before.get(path), after.get(path))
            matched = re.search(check["pattern"], added, flags=re.MULTILINE)
            passed = matched is not None
            detail = f"{path}: {'matched' if passed else 'did not match'} added-line pattern {check['pattern']!r}"
        elif kind == "new_files":
            prefix = check.get("under", "").strip("/")
            suffix = check.get("suffix", "")
            new_paths = [path for path in after.keys() - before.keys() if path.endswith(suffix)]
            if prefix:
                new_paths = [path for path in new_paths if path.startswith(prefix + "/")]
            passed = len(new_paths) >= check["minimum"]
            detail = f"new matching files: {sorted(new_paths)}; minimum {check['minimum']}"
        else:
            raise ValueError(f"unsupported machine check: {kind}")
        results.append({"type": kind, "passed": passed, "detail": detail})
    return results


def agent_version(agent: str) -> str:
    completed = subprocess.run(
        [agent, "--version"], text=True, capture_output=True, timeout=15, check=False
    )
    lines = (completed.stdout or completed.stderr).strip().splitlines()
    return lines[0] if lines else "unknown"


def command_for(agent: str, workspace: Path, prompt: str, run_dir: Path, model: str | None) -> list[str]:
    executable = shutil.which(agent) or agent
    if agent == "codex":
        command = [
            executable, "exec", "--cd", str(workspace), "--sandbox", "workspace-write",
            "--ephemeral", "--ignore-user-config", "--json", "--output-last-message", str(run_dir / "agent-response.txt"),
        ]
        if model:
            command.extend(["--model", model])
        return command + [prompt]
    if agent == "claude":
        command = [
            executable, "--bare", "--add-dir", str(workspace), "-p", "--output-format", "stream-json", "--verbose",
            "--permission-mode", "acceptEdits",
        ]
        if model:
            command.extend(["--model", model])
        return command + [prompt]
    raise ValueError(f"unsupported agent: {agent}")


def _unified_lines(relative: str, old_bytes: bytes | None, new_bytes: bytes | None) -> list[str]:
    import difflib

    old_bytes, new_bytes = old_bytes or b"", new_bytes or b""
    if b"\0" in old_bytes or b"\0" in new_bytes:
        return [f"Binary file changed: {relative}\n"]
    old_text = old_bytes.decode("utf-8", errors="replace").splitlines(True)
    new_text = new_bytes.decode("utf-8", errors="replace").splitlines(True)
    return list(difflib.unified_diff(old_text, new_text, fromfile=f"a/{relative}", tofile=f"b/{relative}"))


def _added_text(old_bytes: bytes | None, new_bytes: bytes | None) -> str:
    lines = _unified_lines("source", old_bytes, new_bytes)
    return "\n".join(
        line[1:] for line in lines if line.startswith("+") and not line.startswith("+++")
    )


def _write_diff(path: Path, before: dict[str, bytes], after: dict[str, bytes]) -> None:
    parts = []
    for relative in changed_paths(before, after):
        parts.extend(_unified_lines(relative, before.get(relative), after.get(relative)))
    path.write_text("".join(parts), encoding="utf-8")


def _extract_claude_text(stdout: str) -> str:
    messages = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result" and isinstance(event.get("result"), str):
            messages.append(event["result"])
        elif event.get("type") == "assistant":
            content = event.get("message", {}).get("content", [])
            messages.extend(item["text"] for item in content if item.get("type") == "text")
    return "\n\n".join(messages) or stdout


def _executed_commands(stdout: str) -> list[str]:
    commands: list[str] = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if item.get("type") == "command_execution" and isinstance(item.get("command"), str):
            commands.append(item["command"])
        message = event.get("message", {})
        for block in message.get("content", []):
            if block.get("type") != "tool_use":
                continue
            tool_input = block.get("input", {})
            command = tool_input.get("command")
            if isinstance(command, str):
                commands.append(command)
    return commands


def task_review_invocation_checks(stdout: str) -> list[dict[str, Any]]:
    commands = _executed_commands(stdout)
    checks = []
    for step in ("start", "finish"):
        matched = any(re.search(rf"task_review\.py\b[^\n]*\b{step}\b", command) for command in commands)
        checks.append({
            "type": f"task_review_{step}_invoked",
            "passed": matched,
            "detail": f"task_review.py {step} command {'was' if matched else 'was not'} observed in an executed shell event",
        })
    return checks


def _replace_home(value: Any) -> Any:
    if isinstance(value, str):
        return value.replace(str(Path.home()), "~")
    if isinstance(value, list):
        return [_replace_home(item) for item in value]
    if isinstance(value, dict):
        return {key: _replace_home(item) for key, item in value.items()}
    return value


def _sanitize_agent_logs(stdout: str, stderr: str) -> tuple[str, str, list[str]]:
    """Redact local memory output and absolute home paths from saved evidence."""
    markers = ("MEMORY.md", "/.codex/memories/", "/.claude/projects/")
    warnings: list[str] = []
    redacted_ids: set[str] = set()
    safe_lines = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            event = None
        if event is None:
            if any(marker in line for marker in markers):
                warnings.append("Agent CLI accessed local personal memory; this run may include user-specific context.")
                safe_lines.append("[redacted event containing local personal-memory access]")
            else:
                safe_lines.append(line.replace(str(Path.home()), "~"))
            continue

        item = event.get("item", {})
        item_id = item.get("id")
        serialized = json.dumps(event, ensure_ascii=False)
        references_memory = any(marker in serialized for marker in markers)
        if references_memory:
            warnings.append("Agent CLI accessed local personal memory; this run may include user-specific context.")
            if item_id:
                redacted_ids.add(item_id)
        if item_id in redacted_ids:
            safe_lines.append("[redacted event containing local personal-memory access]")
        else:
            safe_lines.append(json.dumps(_replace_home(event), ensure_ascii=False))

    safe_stderr = stderr.replace(str(Path.home()), "~")
    if any(marker in safe_stderr for marker in markers):
        warnings.append("Agent CLI accessed local personal memory; this run may include user-specific context.")
        safe_stderr = "[redacted stderr containing local personal-memory access]\n"
    return "\n".join(safe_lines), safe_stderr, sorted(set(warnings))


def _sanitize_response(response: str) -> tuple[str, list[str]]:
    markers = ("MEMORY.md", "/.codex/memories/", "/.claude/projects/")
    if any(marker in response for marker in markers):
        return "[redacted response referencing local personal memory]\n", [
            "Final response referenced local personal memory and was redacted."
        ]
    return response.replace(str(Path.home()), "~"), []


def _render_report(result: dict[str, Any], case: dict[str, Any]) -> str:
    lines = [
        f"# Behavior run: {case['id']}",
        "",
        f"- Agent: {result['agent']} ({result['agent_version']})",
        f"- Case: {case['summary']}",
        f"- Exit code: {result['exit_code']}",
        f"- Timed out: {result['timed_out']}",
        f"- Duration: {result['duration_seconds']:.1f}s",
        "",
        "## Original task prompt",
        "",
        case["prompt"],
        "",
        "## Changed files",
        "",
    ]
    lines.extend([f"- `{path}`" for path in result["changed_paths"]] or ["- None"])
    lines.extend(["", "## Machine checks", ""])
    lines.extend(
        f"- {'PASS' if item['passed'] else 'FAIL'} — {item['detail']}"
        for item in result["machine_checks"]
    )
    lines.extend(["", "## Independent review rubric", ""])
    lines.extend(f"- [ ] {criterion}" for criterion in case["review_rubric"])
    lines.extend(
        [
            "",
            "Machine checks cover only listed file invariants. Review visual quality, task fidelity,",
            "scope adherence, diligence, and self-review from the artifacts and transcript; do not",
            "treat the agent's own claims as independent evidence.",
            "",
            "## Evidence files",
            "",
            "- `agent-response.txt` — final answer or extracted response",
            "- `agent-events.log` — CLI output with local memory contents redacted",
            "- `changes.diff` — workspace changes against the isolated baseline",
            "- `review.json` — editable rubric with reviewer status/evidence fields",
        ]
    )
    if result.get("context_warnings"):
        lines.extend(["", "## Context warnings", ""])
        lines.extend(f"- {warning}" for warning in result["context_warnings"])
    return "\n".join(lines) + "\n"


def run_case(
    agent: str,
    case: dict[str, Any],
    fixture: str,
    run_dir: Path,
    model: str | None,
    timeout_seconds: int,
    prepare_only: bool,
) -> dict[str, Any]:
    run_dir.mkdir(parents=True, exist_ok=False)
    workspace = prepare_workspace(run_dir, agent, fixture)
    before = snapshot(workspace)
    prompt = build_prompt(agent, case["prompt"])
    command = command_for(agent, workspace, prompt, run_dir, model)
    (run_dir / "case.json").write_text(json.dumps(case, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
    (run_dir / "command.json").write_text(json.dumps(command, indent=2), encoding="utf-8")
    version = agent_version(agent) if shutil.which(agent) else "not installed (prepare-only)"

    if prepare_only:
        result = {
            "agent": agent, "agent_version": version, "case_id": case["id"],
            "exit_code": None, "timed_out": False, "duration_seconds": 0,
            "changed_paths": [], "machine_checks": [], "status": "prepared-only",
            "machine_checks_status": "not_run_prepare_only",
            "context_warnings": [],
            "case_sha256": digest_file(CASES_FILE),
            "skill_bundle_sha256": digest_skill_bundle(),
            "fixture_sha256": digest_file(REPO_ROOT / fixture),
        }
        (run_dir / "agent-response.txt").write_text("Not run (--prepare-only).\n", encoding="utf-8")
        (run_dir / "agent-events.log").write_text("Not run (--prepare-only).\n", encoding="utf-8")
        (run_dir / "changes.diff").write_text("", encoding="utf-8")
    else:
        start = time.monotonic()
        timed_out = False
        try:
            completed = subprocess.run(
                command, cwd=workspace, text=True, capture_output=True,
                timeout=timeout_seconds, check=False,
            )
            stdout, stderr, exit_code = completed.stdout, completed.stderr, completed.returncode
        except subprocess.TimeoutExpired as error:
            timed_out = True
            stdout = error.stdout.decode(errors="replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
            stderr = error.stderr.decode(errors="replace") if isinstance(error.stderr, bytes) else (error.stderr or "")
            exit_code = None
        duration = time.monotonic() - start
        safe_stdout, safe_stderr, context_warnings = _sanitize_agent_logs(stdout, stderr)
        (run_dir / "agent-events.log").write_text(
            "--- stdout ---\n" + safe_stdout + "\n--- stderr ---\n" + safe_stderr,
            encoding="utf-8",
        )
        response_path = run_dir / "agent-response.txt"
        if agent == "claude":
            response, warnings = _sanitize_response(_extract_claude_text(stdout))
            context_warnings.extend(warnings)
            response_path.write_text(response, encoding="utf-8")
        elif not response_path.exists():
            response_path.write_text(safe_stdout, encoding="utf-8")
        else:
            response, warnings = _sanitize_response(response_path.read_text(encoding="utf-8", errors="replace"))
            context_warnings.extend(warnings)
            response_path.write_text(response, encoding="utf-8")

        after = snapshot(workspace)
        changed = changed_paths(before, after)
        final_response = response_path.read_text(encoding="utf-8", errors="replace")
        did_start = agent_started(exit_code, timed_out, changed, final_response)
        checks = evaluate_checks(case["checks"], workspace, before, after) if did_start else []
        if did_start:
            checks.extend(task_review_invocation_checks(stdout))
        _write_diff(run_dir / "changes.diff", before, after)
        result = {
            "agent": agent,
            "agent_version": version,
            "case_id": case["id"],
            "model": model,
            "exit_code": exit_code,
            "timed_out": timed_out,
            "duration_seconds": duration,
            "changed_paths": changed,
            "machine_checks": checks,
            "machine_checks_status": "evaluated" if did_start else "skipped_agent_did_not_start",
            "context_warnings": sorted(set(context_warnings)),
            "case_sha256": digest_file(CASES_FILE),
            "skill_bundle_sha256": digest_skill_bundle(),
            "fixture_sha256": digest_file(REPO_ROOT / fixture),
            "status": "completed" if exit_code == 0 and not timed_out else "execution-error",
        }

    review = {
        "case_id": case["id"],
        "agent": agent,
        "reviewer": "",
        "criteria": [
            {"criterion": criterion, "status": "not-reviewed", "evidence": ""}
            for criterion in case["review_rubric"]
        ],
    }
    (run_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "review.json").write_text(json.dumps(review, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "report.md").write_text(_render_report(result, case), encoding="utf-8")
    return result


def main() -> int:
    cases_data = load_cases()
    cases = {case["id"]: case for case in cases_data["cases"]}
    parser = argparse.ArgumentParser(description="Behaviorally evaluate ui-design with an isolated agent run.")
    parser.add_argument("--agent", choices=("codex", "claude"), help="Installed coding-agent CLI to run.")
    parser.add_argument("--case", help="Case ID, or 'all' to run the full task suite.")
    parser.add_argument("--repeat", type=int, default=1, help="Fresh isolated repetitions per case.")
    parser.add_argument("--model", help="Optional provider-specific model name.")
    parser.add_argument("--timeout-seconds", type=int, default=1200)
    parser.add_argument("--runs-dir", type=Path, default=Path(tempfile.gettempdir()) / "ui-design-agent-evals")
    parser.add_argument("--prepare-only", action="store_true", help="Build workspaces and prompts without invoking an agent.")
    parser.add_argument("--list", action="store_true", help="List case IDs and summaries, then exit.")
    args = parser.parse_args()

    if args.list:
        for case in cases_data["cases"]:
            print(f"{case['id']}: {case['summary']}")
        return 0
    if not args.agent or not args.case:
        parser.error("--agent and --case are required unless --list is used")
    if not args.prepare_only and shutil.which(args.agent) is None:
        parser.error(f"{args.agent} CLI is not installed or not on PATH")
    if args.repeat < 1 or args.timeout_seconds < 1:
        parser.error("--repeat and --timeout-seconds must be positive")
    selected = list(cases.values()) if args.case == "all" else [cases.get(args.case)]
    if any(case is None for case in selected):
        parser.error(f"unknown case: {args.case}")

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    base = args.runs_dir.expanduser().resolve() / f"{timestamp}-{args.agent}"
    base.mkdir(parents=True, exist_ok=False)
    results = []
    for case in selected:
        for repetition in range(1, args.repeat + 1):
            run_dir = base / f"{case['id']}-r{repetition}"
            result = run_case(
                args.agent, case, cases_data["fixture"], run_dir, args.model,
                args.timeout_seconds, args.prepare_only,
            )
            results.append(result)
            machine_pass = sum(item["passed"] for item in result["machine_checks"])
            machine_total = len(result["machine_checks"])
            checks_status = result.get("machine_checks_status")
            if checks_status == "evaluated":
                check_summary = f"machine checks {machine_pass}/{machine_total}"
            elif checks_status == "skipped_agent_did_not_start":
                check_summary = "machine checks not evaluated (agent did not start)"
            else:
                check_summary = "machine checks not run (prepare-only)"
            print(
                f"{case['id']} r{repetition}: {result['status']} — "
                f"{check_summary}; review pending; {run_dir}"
            )

    summary = {
        "agent": args.agent,
        "model": args.model,
        "case_sha256": digest_file(CASES_FILE),
        "skill_bundle_sha256": digest_skill_bundle(),
        "runs": results,
        "interpretation": "Machine checks are partial evidence; independent rubric review is required.",
    }
    (base / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nRun evidence: {base}")
    print("No token savings or single automatic quality score is reported.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(2)
