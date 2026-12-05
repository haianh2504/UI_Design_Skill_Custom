# UI_Design_Skill_Custom

Personal project for building a context-grounded UI design and frontend implementation skill for Codex and Claude.

## Current status

- **Phase 0 — Use-case inventory:** approved. The ten use cases and owner-assigned priority scores are in [`USE_CASES.md`](USE_CASES.md).
- **Phase 1 — Intake brief:** draft created at [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md); it is awaiting review and the Phase 1 behavior check.
- The installable `SKILL.md`, design reference library, agent workflow scripts, and Codex-specific metadata have not been created yet.

## Context model

The planned skill uses two context sources:

1. **Project context:** UI-specific documents derived from source materials such as a README, BRD/PRD, use cases, API contract, and seed data.
2. **Design context:** curated references, design knowledge, and established UI patterns/formats that help agents make grounded recommendations.

## Repository contents

- [`docs/create_custom_skill.md`](docs/create_custom_skill.md) — the supplied phase-based build guide. Use it as process context; the owner's decisions in the conversation define the skill's scope.
- [`USE_CASES.md`](USE_CASES.md) — approved use-case inventory, MVP, scope boundaries, and priority scores.
- [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md) — Phase 1 intake contract draft.

## Build principles

- Inspect project documents and source before asking for information already available there.
- Treat AI-generated visual directions and design tokens as recommendations, not existing project facts.
- Present three or four visual directions for new screens/flows and substantial redesigns, and wait for the owner's choice before coding.
- For an audit-only request, report evidence and three resolution paths, then wait before editing.
- For implementation work, guide agents with persistent context, review the result, fix in-scope issues, and report what was actually checked.
