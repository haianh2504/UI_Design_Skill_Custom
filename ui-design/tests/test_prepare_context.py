import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from prepare_context import discover_candidates  # noqa: E402


class PrepareContextTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        files = (
            "README.md",
            "BRD-phase-1.md",
            "api-contract.md",
            "use_cases.md",
            "ui_layout_spec.md",
            "docs/design-system.md",
            "prototypes/homepage-directions.html",
            "prototypes/homepage.html",
            "prototypes/homepage.css",
            "src/components/nav.tsx",
        )
        for relative in files:
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("fixture source", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def paths(self, mode, target=None):
        return [path for path, _ in discover_candidates(self.root, mode, target)]

    def test_project_context_includes_core_docs_and_ui_entrypoints(self):
        paths = self.paths("project-context")
        for expected in ("README.md", "BRD-phase-1.md", "api-contract.md", "use_cases.md"):
            self.assertIn(expected, paths)
        self.assertIn("prototypes/homepage.html", paths)

    def test_component_target_prefers_target_and_matching_siblings(self):
        paths = self.paths("component", "prototypes/homepage-directions.html")
        self.assertEqual(paths[0], "prototypes/homepage-directions.html")
        self.assertIn("prototypes/homepage.html", paths)
        self.assertIn("prototypes/homepage.css", paths)
        self.assertNotIn("prototypes/runtime-runner/README.md", paths)
        self.assertNotIn("BRD-phase-1.md", paths)
        self.assertNotIn("api-contract.md", paths)

    def test_audit_target_avoids_broad_business_and_api_docs(self):
        paths = self.paths("audit", "prototypes/homepage-directions.html")
        self.assertIn("ui_layout_spec.md", paths)
        self.assertNotIn("BRD-phase-1.md", paths)
        self.assertNotIn("api-contract.md", paths)

    def test_small_edit_only_returns_the_known_target(self):
        self.assertEqual(
            self.paths("small-edit", "prototypes/homepage-directions.html"),
            ["prototypes/homepage-directions.html"],
        )


if __name__ == "__main__":
    unittest.main()
