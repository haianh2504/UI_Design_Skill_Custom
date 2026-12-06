# UI_Design_Skill_Custom

Personal project for building a context-grounded UI design and frontend implementation skill for Codex and Claude.

## Current status

- **Phase 0 — Use-case inventory:** approved. The ten use cases and owner-assigned priority scores are in [`USE_CASES.md`](USE_CASES.md).
- **Phase 1 — Intake brief:** approved rules and conditional questions are recorded at [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md), with responsive/SEO as baseline goals. A manual in-chat behavior check using “Design an app for me” passed for the missing-information gate: it gathered product, audience, goals, platform, and quiz/code submission details without generating a design during intake. The first screen/flow remains to be chosen for any actual design task. This was a conversation simulation; no installable skill has been tested.
- **Phase 2 — Visual knowledge:** the core visual workflow and research synthesis are approved. The catalog now includes source-grounded palette examples, six labeled synthesis recipes with recalculated text-pair ratios, and context-based layout/style guidance. The updated source register and three browser-inspected candidate examples remain for owner review. None is an owner-approved global style or palette.
- **Phase 3 — Structure and description:** approved. Skill name is `ui-design`; the owner selected the balanced 593-character description below. The resource structure follows the substantive references in the repository; optional scripts/assets and Codex UI metadata are deferred until a concrete need is established.
- **Phase 4 — Skill instructions:** v1 is drafted in [`ui-design/SKILL.md`](ui-design/SKILL.md), statically reviewed against the Phase 4 checklist and approved use cases, and awaits owner review. The output contracts and component/audit input evidence were tightened in this review. No end-to-end run of the installable skill has been performed. It covers project context and handoff, new screens/flows, redesign, component work, audit/review, frontend-only implementation, responsive/accessibility checks, and applicable SEO.

Approved skill description:

> Design responsive web UI using project docs, the existing interface, design system, and stack. Analyze frontend context; propose 3–4 visual directions for new screens/flows or major redesigns and wait for the owner's choice; redesign pages, specify relevant component states, implement frontend when asked, prepare agent handoffs, and review UI plus applicable SEO on public, indexable pages. Use for “tạo UI context,” “3–4 phương án prototype,” “thiết kế lại layout,” “guide agents triển khai frontend,” or “audit frontend.” Not for backend/API/schema changes, unrelated fixes, or deployment.

## Context model

The planned skill uses two context sources:

1. **Project context:** UI-specific documents derived from source materials such as a README, BRD/PRD, use cases, API contract, and seed data.
2. **Design context:** curated references, design knowledge, and established UI patterns/formats that help agents make grounded recommendations.

## Repository contents

- [`docs/create_custom_skill.md`](docs/create_custom_skill.md) — the supplied phase-based build guide. Use it as process context; the owner's decisions in the conversation define the skill's scope.
- [`USE_CASES.md`](USE_CASES.md) — approved use-case inventory, MVP, scope boundaries, and priority scores.
- [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md) — Phase 1 intake contract draft.
- [`ui-design/references/responsive-accessibility.md`](ui-design/references/responsive-accessibility.md) — responsive review loop and draft accessibility baseline.
- [`ui-design/references/seo-baseline.md`](ui-design/references/seo-baseline.md) — draft UI-facing SEO rules for public/indexable pages.
- [`ui-design/references/visual-language.md`](ui-design/references/visual-language.md) — approved visual-design principles and direction/review workflow.
- [`ui-design/references/visual-pattern-catalog.md`](ui-design/references/visual-pattern-catalog.md) — draft context-to-direction guide for common styles, layout patterns, and sample color palettes; none is a default.
- [`ui-design/references/taste-and-examples.md`](ui-design/references/taste-and-examples.md) — source register, preference workflow, and three inspected candidate examples; the new entries await owner review, and no visual preset or example is owner-approved.
- [`prototypes/learner-mission-quiz.html`](prototypes/learner-mission-quiz.html) — isolated, interactive prototype used to exercise the selected lesson-and-quiz flow; its lesson and quiz content is illustrative, not approved product content.

## Build principles

- Inspect project documents and source before asking for information already available there.
- Treat AI-generated visual directions and design tokens as recommendations, not existing project facts.
- Make responsive behavior a baseline for all UI work, and treat SEO as a baseline quality goal, applying relevant SEO requirements to public, indexable pages.
- Present three or four visual directions for new screens/flows and substantial redesigns, and wait for the owner's choice before coding.
- For an audit-only request, report evidence and three resolution paths, then wait before editing.
- For implementation work, guide agents with persistent context, review the result, fix in-scope issues, and report what was actually checked.
