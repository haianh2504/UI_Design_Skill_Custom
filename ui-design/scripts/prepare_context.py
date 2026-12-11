#!/usr/bin/env python3
"""Print a compact, mode-aware shortlist of ui-design sources."""

from __future__ import annotations

import argparse
import os
from pathlib import Path


SKILL_REFERENCES = {
    "project-context": [
        "references/intake-brief.md",
        "references/project-context-generation.md",
    ],
    "small-edit": [],
    "new-screen": [
        "references/intake-brief.md",
        "references/visual-language.md",
    ],
    "existing-ui": ["references/visual-language.md"],
    "component": [],
    "audit": ["references/responsive-accessibility.md"],
}

CONDITIONAL_REFERENCES = {
    "new-screen": [
        ("references/visual-pattern-catalog.md", "when a material visual choice remains open"),
        ("references/color-palette-composition.md", "when proposing or reviewing a palette"),
        ("references/typography-and-font-pairing.md", "when choosing or reviewing typefaces"),
        ("references/seo-baseline.md", "for a public, indexable page"),
    ],
    "existing-ui": [
        ("references/color-palette-composition.md", "when changing palette or component-state colors"),
        ("references/responsive-accessibility.md", "when changing or reviewing responsive behavior/accessibility"),
        ("references/seo-baseline.md", "for a public, indexable page"),
    ],
    "component": [
        ("references/visual-language.md", "when specifying or reviewing component states"),
        ("references/color-palette-composition.md", "when changing hover/pressed or other state colors"),
        ("references/react-typescript-components.md", "only when the project uses React and TypeScript"),
    ],
    "audit": [
        ("references/seo-baseline.md", "for a public, indexable page"),
        ("references/typography-and-font-pairing.md", "when typography is in review scope"),
    ],
}

IGNORED_DIRS = {
    ".git", ".next", ".turbo", "build", "coverage", "dist",
    "node_modules", "out", "vendor",
}
DOCUMENT_EXTENSIONS = (".md", ".mdx", ".yaml", ".yml", ".json", ".toml")
SOURCE_EXTENSIONS = (".tsx", ".ts", ".jsx", ".js", ".vue", ".svelte", ".html", ".css")
ALL_EXTENSIONS = DOCUMENT_EXTENSIONS + SOURCE_EXTENSIONS
MAX_CANDIDATES = 12
ENTRYPOINT_NAMES = {
    "index.html", "index.tsx", "index.jsx", "page.tsx", "page.jsx",
    "app.tsx", "app.jsx", "main.tsx", "main.jsx", "layout.tsx", "layout.jsx",
}

# Broad product/API documents belong to planning modes. Existing UI, component,
# and audit tasks start from the target/source and UI-specific guidance instead.
MODE_DOC_HINTS = {
    "project-context": (
        "prd", "brd", "usecase", "use_case", "use-case",
        "api-contract", "api_contract", "openapi", "design-system", "design_system",
        "ui-layout", "ui_layout", "ui-spec", "ui_spec", "layout-spec", "layout_spec",
        "component-spec", "component_spec",
    ),
    "small-edit": (),
    "new-screen": (
        "prd", "brd", "usecase", "use_case", "use-case",
        "api-contract", "api_contract", "openapi", "design-system", "design_system",
        "ui-layout", "ui_layout", "ui-spec", "ui_spec", "layout-spec", "layout_spec",
    ),
    "existing-ui": (
        "design-system", "design_system", "ui-layout", "ui_layout",
        "ui-spec", "ui_spec", "layout-spec", "layout_spec", "component-spec", "component_spec",
    ),
    "component": (
        "design-system", "design_system", "ui-spec", "ui_spec",
        "component-spec", "component_spec", "token", "theme",
    ),
    "audit": (
        "design-system", "design_system", "ui-layout", "ui_layout",
        "ui-spec", "ui_spec", "layout-spec", "layout_spec", "accessibility", "seo",
    ),
}


def _source_entrypoint(path: Path) -> bool:
    """Recognize conventional UI entry files without guessing from every source name."""
    return path.suffix.lower() in SOURCE_EXTENSIONS and path.name.lower() in ENTRYPOINT_NAMES or (
        path.suffix.lower() in SOURCE_EXTENSIONS
        and path.stem.lower().startswith(("home", "homepage"))
    )


def _target_sibling_key(target: Path) -> str:
    stem = target.stem.lower()
    for suffix in ("-directions", "_directions", "-prototype", "_prototype"):
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
    return stem


def discover_candidates(root: Path, mode: str, target: str | None) -> list[tuple[str, str]]:
    """Return (relative path, reason), capped to keep the shortlist small."""
    if mode == "small-edit":
        return [(target, "requested target")] if target else []

    doc_hints = MODE_DOC_HINTS[mode]
    target_path = Path(target) if target else None
    sibling_key = _target_sibling_key(target_path) if target_path else None
    ranked: list[tuple[int, str, str]] = []

    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED_DIRS and not d.startswith("."))
        relative_dir = Path(current).relative_to(root)
        for filename in sorted(files):
            path = Path(relative_dir, filename)
            normalized = path.as_posix().lower()
            name = path.name.lower()
            suffix = path.suffix.lower()
            if suffix not in ALL_EXTENSIONS:
                continue

            score = 0
            reasons: list[str] = []

            if target_path and path.as_posix() == target_path.as_posix():
                score += 1000
                reasons.append("target")
            elif target_path and suffix in SOURCE_EXTENSIONS and path.parent == target_path.parent:
                if _target_sibling_key(path) == sibling_key:
                    score += 100
                    reasons.append("matching sibling")

            matched_hints = [hint for hint in doc_hints if hint in normalized]
            if matched_hints:
                score += 20 + len(matched_hints)
                reasons.append("mode-relevant document name")

            is_root_readme = name.startswith("readme") and path.parent == Path(".")
            is_target_ancestor_readme = (
                name.startswith("readme")
                and target_path is not None
                and path.parent in target_path.parents
            )
            if is_root_readme or is_target_ancestor_readme:
                score += 8
                reasons.append("project orientation")

            if not target_path and _source_entrypoint(path):
                score += 15
                reasons.append("UI entrypoint")

            if score:
                ranked.append((score, path.as_posix(), ", ".join(reasons)))

    if target and not any(path == target for _, path, _ in ranked):
        ranked.append((1000, target, "requested target (not found during scan)"))

    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [(path, reason) for _, path, reason in ranked[:MAX_CANDIDATES]]


def validate_target(target: str | None, parser: argparse.ArgumentParser) -> str | None:
    if target is None:
        return None
    relative = Path(target)
    if relative.is_absolute() or ".." in relative.parts:
        parser.error("--target must be a relative path inside --project-root")
    return relative.as_posix()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="List mode-specific ui-design references and likely project sources."
    )
    parser.add_argument("--mode", required=True, choices=tuple(SKILL_REFERENCES))
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--target", help="Known target path relative to the project root.")
    args = parser.parse_args()

    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"project root is not a directory: {root}")
    target = validate_target(args.target, parser)

    skill_root = Path(__file__).resolve().parent.parent
    print(f"Mode: {args.mode}")
    print(f"Project root: {root}")
    print("\nSkill references for this mode:")
    refs = SKILL_REFERENCES[args.mode]
    if refs:
        for ref in refs:
            print(f"- {skill_root / ref}")
    else:
        print("- None required by default; follow the mode-specific guidance in SKILL.md.")

    conditional_refs = CONDITIONAL_REFERENCES.get(args.mode, [])
    if conditional_refs:
        print("\nAdditional references (read only when the condition applies):")
        for ref, condition in conditional_refs:
            print(f"- {skill_root / ref} — {condition}")

    candidates = discover_candidates(root, args.mode, target)
    print("\nProject-source candidates (paths only; inspect selectively):")
    if candidates:
        for path, reason in candidates:
            print(f"- {root / path} [{reason}]")
    else:
        print("- No likely sources found; use the request and inspect the project tree narrowly.")

    print("\nShortlist only; confirm relevance before opening files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
