# UI_Design_Skill_Custom

Personal project for building a context-grounded UI design and frontend implementation skill for Codex and Claude.

## Current status

- **Phase 0 — Use-case inventory:** approved. The ten use cases and owner-assigned priority scores are in [`USE_CASES.md`](USE_CASES.md).
- **Phase 1 — Intake brief:** approved rules and conditional questions are recorded at [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md), with responsive/SEO as baseline goals. A manual in-chat behavior check using “Design an app for me” passed for the missing-information gate: it gathered product, audience, goals, platform, and quiz/code submission details without generating a design during intake. The first screen/flow remains to be chosen for any actual design task. This was a conversation simulation; no installable skill has been tested.
- **Phase 2 — Visual knowledge:** approved within the documented scope. This includes the core workflow and research principles, the supplemental source register and layout/style guidance, six concept-only palette recipes, and three limited candidate examples. These references do not prescribe a mandatory global style or palette. They record a clean/minimal owner preference as a starting point; palette recipes remain concept-only, not implementation-ready tokens.
- **Phase 3 — Structure and description:** approved. Skill name is `ui-design`; the owner approved the updated 598-character description below. The resource structure follows the substantive references in the repository; optional scripts/assets were deferred until a concrete need was established.
- **Phase 4 — Skill instructions:** v1 was approved by the owner and then extended with React/TypeScript component design guidance per follow-up. For broad frontend context work, it generates an entry-point file plus detailed per-page layout, per-component design, and per-milestone roadmap packages. Structural validation passes; no end-to-end run of the installed skill has been performed. It also covers new screens/flows, redesign, audit/review, frontend-only implementation, responsive/accessibility checks, and applicable SEO.
- **Phase 5 — Progressive disclosure:** the detailed browser inspection procedure lives in the responsive/accessibility reference; `SKILL.md` routes to every supporting reference with when-and-what guidance, and every reference starts with an open-when instruction. The skill-creator structural validator passes. No script or asset was needed.
- **Phase 6 — Codex installation:** Codex metadata is in `ui-design/agents/openai.yaml`, and the project-level install at `.agents/skills/ui-design` points to the maintained `ui-design/` source. Open a new Codex thread and run `/skills` to confirm discovery and invoke `$ui-design`; that UI check is still pending.

Approved skill description:

> Design responsive UI and React/TypeScript components using project docs, existing screens, design systems, and stack. Analyze requirements into traceable frontend context files; design or redesign pages/components, show 3–4 visual options for new screens, shared components, or major changes and wait for selection; implement frontend when asked, prepare agent handoffs, and review UI plus applicable SEO. Use for “tạo UI context,” “thiết kế component React,” “3–4 phương án prototype,” “thiết kế lại layout,” or “audit frontend.” Not for backend/API/schema changes, unrelated fixes, or deployment.

## Context model

The planned skill uses two context sources:

1. **Project context:** UI-specific documents derived from source materials such as a README, BRD/PRD, use cases, API contract, and seed data.
2. **Design context:** curated references, design knowledge, and established UI patterns/formats that help agents make grounded recommendations.

## Repository contents

- [`docs/create_custom_skill.md`](docs/create_custom_skill.md) — the supplied phase-based build guide. Use it as process context; the owner's decisions in the conversation define the skill's scope.
- [`USE_CASES.md`](USE_CASES.md) — approved use-case inventory, MVP, scope boundaries, and priority scores.
- [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md) — Phase 1 intake contract draft.
- [`ui-design/references/project-context-generation.md`](ui-design/references/project-context-generation.md) — source authority, traceability, seed-data use, and rules for generating frontend-specific context files.
- [`ui-design/references/react-typescript-components.md`](ui-design/references/react-typescript-components.md) — source-grounded component design and implementation guidance for React/TypeScript projects, including shadcn/Radix/primitive-library selection.
- [`ui-design/references/responsive-accessibility.md`](ui-design/references/responsive-accessibility.md) — responsive review loop and draft accessibility baseline.
- [`ui-design/references/seo-baseline.md`](ui-design/references/seo-baseline.md) — draft UI-facing SEO rules for public/indexable pages.
- [`ui-design/references/typography-and-font-pairing.md`](ui-design/references/typography-and-font-pairing.md) — project-grounded method, English-first Inter/Poppins starting options, complementary candidates, and language/evidence limits; no fixed pair is a default.
- [`ui-design/references/visual-language.md`](ui-design/references/visual-language.md) — approved visual-design principles and direction/review workflow.
- [`ui-design/references/visual-pattern-catalog.md`](ui-design/references/visual-pattern-catalog.md) — bounded context-to-direction guide for common styles, layout patterns, and concept-only palettes; none is a project default.
- [`ui-design/references/taste-and-examples.md`](ui-design/references/taste-and-examples.md) — source register, preference workflow, and three limited candidate examples; records the owner's clean/minimal starting preference, not a fixed layout or palette.
- [`prototypes/learner-mission-quiz.html`](prototypes/learner-mission-quiz.html) — isolated, interactive prototype used to exercise the selected lesson-and-quiz flow; its lesson and quiz content is illustrative, not approved product content.

## Build principles

- Inspect project documents and source before asking for information already available there.
- Treat AI-generated visual directions and design tokens as recommendations, not existing project facts.
- Make responsive behavior a baseline for all UI work, and treat SEO as a baseline quality goal, applying relevant SEO requirements to public, indexable pages.
- Present three or four visual directions for new screens/flows and substantial redesigns, and wait for the owner's choice before coding.
- For an audit-only request, report evidence and three resolution paths, then wait before editing.
- For implementation work, guide agents with persistent context, review the result, fix in-scope issues, and report what was actually checked.
