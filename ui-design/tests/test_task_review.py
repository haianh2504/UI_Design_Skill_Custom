import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "task_review.py"
sys.path.insert(0, str(SCRIPT.parent))
import task_review  # noqa: E402


def init_repo(root: Path) -> None:
    subprocess.run(["git", "init", "--quiet", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.name", "Review Test"], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.email", "review@example.invalid"], check=True)
    (root / "page.html").write_text("<main>initial</main>\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "page.html"], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "--quiet", "-m", "baseline"], check=True)


def cli(root: Path, state_dir: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--project-root", str(root), "--state-dir", str(state_dir)],
        text=True,
        capture_output=True,
        check=False,
    )


class TaskReviewTests(unittest.TestCase):
    def test_scope_matching_preserves_dot_directories(self):
        self.assertTrue(task_review._scope_matches(".github/workflows/check.yml", [".github"]))
        self.assertTrue(task_review._scope_matches("src/page.tsx", ["./src/"]))
        self.assertFalse(task_review._scope_matches("src-other/page.tsx", ["src"]))

    def test_audit_passes_without_attributing_preexisting_dirty_work(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            init_repo(root)
            page = root / "page.html"
            page.write_text("<main>preexisting owner change</main>\n", encoding="utf-8")
            state_dir = Path(directory) / "review-state"
            started = cli(root, state_dir, "start", "--mode", "audit", "--scope", "page.html")
            task_id = json.loads(started.stdout)["task_id"]
            finished = cli(root, state_dir, "finish", "--task-id", task_id)
            report = json.loads(finished.stdout)
            self.assertEqual(finished.returncode, 0, finished.stderr)
            self.assertEqual(report["status"], "machine-checks-passed")
            self.assertEqual(report["changed_paths"], [])

    def test_audit_fails_when_the_task_changes_a_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            init_repo(root)
            state_dir = Path(directory) / "review-state"
            started = cli(root, state_dir, "start", "--mode", "audit", "--scope", "page.html")
            task_id = json.loads(started.stdout)["task_id"]
            (root / "page.html").write_text("<main>edited</main>\n", encoding="utf-8")
            finished = cli(root, state_dir, "finish", "--task-id", task_id)
            report = json.loads(finished.stdout)
            self.assertEqual(finished.returncode, 1)
            self.assertEqual(report["status"], "needs-fix")
            self.assertFalse(next(check for check in report["checks"] if check["name"] == "audit_read_only")["passed"])

    def test_scope_check_compares_only_changes_since_task_start(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            init_repo(root)
            (root / "page.html").write_text("<main>preexisting</main>\n", encoding="utf-8")
            (root / "style.css").write_text("body { color: black; }\n", encoding="utf-8")
            state_dir = Path(directory) / "review-state"
            started = cli(root, state_dir, "start", "--mode", "small-edit", "--scope", "style.css", "--expect-changes")
            task_id = json.loads(started.stdout)["task_id"]
            (root / "page.html").write_text("<main>new change outside task</main>\n", encoding="utf-8")
            (root / "style.css").write_text("body { color: blue; }\n", encoding="utf-8")
            finished = cli(root, state_dir, "finish", "--task-id", task_id)
            report = json.loads(finished.stdout)
            self.assertEqual(finished.returncode, 1)
            self.assertEqual(report["changed_paths"], ["page.html", "style.css"])
            scope_check = next(check for check in report["checks"] if check["name"] == "declared_scope")
            self.assertFalse(scope_check["passed"])
            self.assertIn("page.html", scope_check["detail"])

    def test_filesystem_fallback_detects_new_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            state_dir = Path(directory) / "review-state"
            started = cli(root, state_dir, "start", "--mode", "design", "--scope", "prototypes")
            task_id = json.loads(started.stdout)["task_id"]
            (root / "prototypes").mkdir()
            (root / "prototypes" / "direction.html").write_text("<main>Option A</main>\n", encoding="utf-8")
            finished = cli(root, state_dir, "finish", "--task-id", task_id)
            report = json.loads(finished.stdout)
            self.assertEqual(finished.returncode, 0, finished.stderr)
            self.assertEqual(report["changed_paths"], ["prototypes/direction.html"])
            self.assertEqual(report["snapshot_backend"], "filesystem")


if __name__ == "__main__":
    unittest.main()
