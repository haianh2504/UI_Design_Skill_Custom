import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import reference_search as search
import reference_review as review


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.data = review.template("task", ["footer"])
        for i, row in enumerate(self.data["observations"]):
            row.update({key: f"fixture {i} {key}" for key in review.FIELDS})
            row["source"] = f"https://example.org/{i}"
        self.data.update(chosen="https://example.org/0", why="Grouped links",
                         directions=[dict(source="https://example.org/1", adaptation="Fold secondary links")])

    def test_catalog(self):
        groups = search.search(search.CATEGORIES, limit=1000)
        self.assertEqual(len(groups), 13)
        urls = [row["url"] for group in groups.values() for row in group["candidates"]]
        self.assertEqual(len(set(urls)), 139)
        self.assertEqual(search.search(["footer"], "newsletter contact")["footer"]["candidates"][0]["matches"], 2)

    def test_stage_and_finish(self):
        self.assertEqual(review.validate(self.data, "task", ["footer"]), {"footer":3})
        with self.assertRaises(ValueError):
            review.validate(self.data, "task", ["footer"], True)
        self.data["comparison"] = "Contact remains above legal links at 390 and 1440."
        review.validate(self.data, "task", ["footer"], True)

    def test_duplicate(self):
        self.data["observations"][1]["source"] = "https://example.org/0?tracking=1"
        with self.assertRaises(ValueError):
            review.validate(self.data, "task", ["footer"])

    def test_missing_category_or_task(self):
        for task, categories in [("other", ["footer"]), ("task", ["footer","hero"])]:
            with self.assertRaises(ValueError):
                review.validate(self.data, task, categories)

    def test_automatic_workflow(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)/"project"
            root.mkdir()
            def run(command,*args):
                return subprocess.run([sys.executable, str(Path(__file__).with_name("task_review.py")),
                    command, "--project-root", str(root), "--state-dir", temp, *args],
                    text=True, capture_output=True)
            self.assertNotEqual(run("start","--mode","design").returncode,0)
            state=json.loads(run("start","--mode","design","--category","footer").stdout)
            self.assertTrue(state["shortlist"]["footer"]["candidates"])
            def check():
                result=run("finish","--task-id",state["task_id"])
                return {c["name"]:c["passed"] for c in json.loads(result.stdout)["checks"]}
            self.assertFalse(check()["reference_review"])
            self.data.update(task_id=state["task_id"],comparison="Matched the tested fixture")
            Path(state["reference_file"]).write_text(json.dumps(self.data))
            self.assertFalse(check()["reference_review"])
            subprocess.run([sys.executable, str(Path(__file__).with_name("reference_review.py")),
                            state["state_file"]], capture_output=True, check=True)
            self.assertTrue(check()["reference_review"])
            self.data["why"]="Different reason"
            Path(state["reference_file"]).write_text(json.dumps(self.data))
            self.assertFalse(check()["reference_review"])
            self.assertFalse(check()["responsive_preview"])
