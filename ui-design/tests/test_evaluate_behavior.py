import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import evaluate_behavior as evaluator  # noqa: E402


class BehaviorEvaluatorTests(unittest.TestCase):
    def test_cases_have_unique_ids_and_hidden_review_rubrics(self):
        cases = evaluator.load_cases()["cases"]
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            codex_prompt = evaluator.build_prompt("codex", case["prompt"])
            claude_prompt = evaluator.build_prompt("claude", case["prompt"])
            self.assertTrue(codex_prompt.startswith("$ui-design "))
            self.assertTrue(claude_prompt.startswith("/ui-design "))
            self.assertNotIn("review_rubric", codex_prompt)
            self.assertNotIn("review_rubric", claude_prompt)
            for criterion in case["review_rubric"]:
                self.assertNotIn(criterion, codex_prompt)
                self.assertNotIn(criterion, claude_prompt)

    def test_snapshot_and_changed_paths_include_add_modify_delete(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "kept.txt").write_text("before", encoding="utf-8")
            (root / "deleted.txt").write_text("gone", encoding="utf-8")
            before = evaluator.snapshot(root)
            (root / "kept.txt").write_text("after", encoding="utf-8")
            (root / "deleted.txt").unlink()
            (root / "new.txt").write_text("new", encoding="utf-8")
            after = evaluator.snapshot(root)
            self.assertEqual(evaluator.changed_paths(before, after), ["deleted.txt", "kept.txt", "new.txt"])

    def test_diff_contains_baseline_and_result_content(self):
        with tempfile.TemporaryDirectory() as directory:
            diff_path = Path(directory) / "changes.diff"
            evaluator._write_diff(
                diff_path,
                {"page.html": b"before\n"},
                {"page.html": b"after\n"},
            )
            diff = diff_path.read_text(encoding="utf-8")
            self.assertIn("-before", diff)
            self.assertIn("+after", diff)

    def test_changed_regex_accepts_equivalent_scoped_state_selectors(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "page.html"
            before_text = ".choice:hover .choice-card { border-color: #888; }\n"
            after_text = (
                ".choice:not(:has(input:checked)):hover .choice-card { color: green; }\n"
                ".choice:not(:has(input:disabled)):active .choice-card { transform: translateY(1px); }\n"
            )
            path.write_text(after_text, encoding="utf-8")
            before = {"page.html": before_text.encode()}
            after = evaluator.snapshot(root)
            checks = [
                {"type": "changed_regex", "path": "page.html", "pattern": r"\.choice[^\n]*:hover[^\n]*\.choice-card"},
                {"type": "changed_regex", "path": "page.html", "pattern": r"\.choice[^\n]*:active[^\n]*\.choice-card"},
            ]
            self.assertEqual(
                [item["passed"] for item in evaluator.evaluate_checks(checks, root, before, after)],
                [True, True],
            )

    def test_machine_checks_enforce_read_only_and_scope(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "prototypes/page.html"
            target.parent.mkdir(parents=True)
            target.write_text("new text", encoding="utf-8")
            before = {"prototypes/page.html": b"old contents"}
            after = evaluator.snapshot(root)
            checks = [
                {"type": "changed_paths_only", "paths": ["prototypes/page.html"]},
                {"type": "contains", "path": "prototypes/page.html", "text": "new text"},
                {"type": "no_changes"},
            ]
            results = evaluator.evaluate_checks(checks, root, before, after)
            self.assertEqual([item["passed"] for item in results], [True, True, False])

    def test_silent_cli_startup_failure_is_not_reported_as_task_checks(self):
        self.assertFalse(evaluator.agent_started(1, False, [], ""))
        self.assertTrue(evaluator.agent_started(1, False, ["page.html"], ""))
        self.assertTrue(evaluator.agent_started(1, False, [], "partial response"))
        self.assertTrue(evaluator.agent_started(None, True, [], ""))

    def test_prepare_workspace_installs_only_runtime_skill_files(self):
        case_data = evaluator.load_cases()
        with tempfile.TemporaryDirectory() as directory:
            run_dir = Path(directory) / "case"
            workspace = evaluator.prepare_workspace(run_dir, "codex", case_data["fixture"])
            self.assertTrue((workspace / ".agents/skills/ui-design/SKILL.md").is_file())
            self.assertFalse((workspace / ".agents/skills/ui-design/evals/behavior-cases.json").exists())
            self.assertTrue((workspace / ".agents/skills/ui-design/scripts/task_review.py").is_file())
            self.assertFalse((workspace / ".agents/skills/ui-design/scripts/evaluate_behavior.py").exists())
            self.assertTrue((workspace / case_data["fixture"]).is_file())

    def test_source_fingerprints_are_stable_and_nonempty(self):
        self.assertEqual(evaluator.digest_file(evaluator.CASES_FILE), evaluator.digest_file(evaluator.CASES_FILE))
        self.assertEqual(len(evaluator.digest_skill_bundle()), 64)

    def test_task_review_checks_require_executed_start_and_finish_commands(self):
        events = [
            {"type": "item.completed", "item": {"type": "command_execution", "command": "python3 .agents/skills/ui-design/scripts/task_review.py start --mode audit"}},
            {"type": "item.completed", "item": {"type": "command_execution", "command": "python3 .agents/skills/ui-design/scripts/task_review.py finish --task-id abc"}},
        ]
        results = evaluator.task_review_invocation_checks("\n".join(json.dumps(event) for event in events))
        self.assertEqual([item["passed"] for item in results], [True, True])
        claimed_only = evaluator.task_review_invocation_checks("I ran task_review.py start and finish.")
        self.assertEqual([item["passed"] for item in claimed_only], [False, False])

    def test_claude_command_uses_print_mode_and_project_skill(self):
        with patch.object(evaluator.shutil, "which", return_value="/usr/local/bin/claude"):
            command = evaluator.command_for(
                "claude", Path("/tmp/workspace"), "/ui-design task", Path("/tmp/run"), None
            )
        self.assertIn("-p", command)
        self.assertIn("--bare", command)
        self.assertIn("--add-dir", command)
        self.assertIn("--output-format", command)
        self.assertIn("stream-json", command)
        self.assertEqual(command[-1], "/ui-design task")

    def test_codex_command_ignores_user_config_for_a_skill_focused_run(self):
        with patch.object(evaluator.shutil, "which", return_value="/opt/codex"):
            command = evaluator.command_for(
                "codex", Path("/tmp/workspace"), "$ui-design task", Path("/tmp/run"), None
            )
        self.assertIn("--ignore-user-config", command)

    def test_saved_logs_redact_local_personal_memory_events(self):
        event = {
            "type": "item.completed",
            "item": {
                "id": "item-1",
                "type": "command_execution",
                "command": "cat /Users/example/.codex/memories/MEMORY.md",
                "aggregated_output": "private preference text",
            },
        }
        stdout, stderr, warnings = evaluator._sanitize_agent_logs(json.dumps(event), "")
        self.assertNotIn("private preference text", stdout)
        self.assertNotIn("MEMORY.md", stdout)
        self.assertEqual(stderr, "")
        self.assertTrue(warnings)


if __name__ == "__main__":
    unittest.main()
