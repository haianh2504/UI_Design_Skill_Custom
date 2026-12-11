# UI_Design_Skill_Custom

Personal project for building a context-grounded UI design and frontend implementation skill for Codex and Claude.

## Current status

The repository now maintains two cooperating skills with distinct responsibilities: `ui-design` owns project-grounded UI/UX and page-level presentation review; `frontend-engineering` owns frontend architecture, runtime behavior, rendering performance, data mutations, large collections, and technical SEO. Use both when a task needs both design and engineering decisions.

- **Phase 0 — Use-case inventory:** approved. The ten use cases and owner-assigned priority scores are in [`USE_CASES.md`](USE_CASES.md).
- **Phase 1 — Intake brief:** approved rules and conditional questions are recorded at [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md), with responsive/SEO as baseline goals. A manual in-chat behavior check using “Design an app for me” passed for the missing-information gate: it gathered product, audience, goals, platform, and quiz/code submission details without generating a design during intake. The first screen/flow remains to be chosen for any actual design task. This was a conversation simulation; no installable skill has been tested.
- **Phase 2 — Visual knowledge:** approved within the documented scope. This includes the core workflow and research principles, the supplemental source register and layout/style guidance, six concept-only palette recipes, and three limited candidate examples. These references do not prescribe a mandatory global style or palette. They record a clean/minimal owner preference as a starting point; palette recipes remain concept-only, not implementation-ready tokens.
- **Phase 3 — Structure and description:** approved. Skill name is `ui-design`; its description now matches the conditional visual-direction gate clarified during this optimization. The resource structure follows the substantive references in the repository; optional scripts/assets were deferred until a concrete need was established.
- **Phase 4 — Skill instructions:** v1 was approved by the owner and then extended with React/TypeScript component design guidance per follow-up. Source review added a direct path for specified small edits, conditional reference loading, task-based first-screen guidance, a controlling visual-direction test, and review effort scaled to change size. Four fresh behavior tasks ran against isolated copies of the illustrative lesson fixture; the subsequent authorized browser review, self-review, and Muse assessment are recorded in [`docs/oil-ui-comparison-review.md`](docs/oil-ui-comparison-review.md). Keyboard quiz flow passed in the fixture, while mobile clipping in the direction artifact and a visual/accessibility order mismatch exposed two targeted review-rule gaps. The skill now calls out nested clipping and responsive reading order. A context-led art-direction layer is in the current source; Muse's independent review identified and helped close a wording conflict that could have pressured the model to add unnecessary styling. The earlier decision not to build a general evaluator reflected that small sample; subsequent owner direction now prioritizes repeatable, cross-agent behavior evidence.
- **Behavior evaluation harness:** [`ui-design/scripts/evaluate_behavior.py`](ui-design/scripts/evaluate_behavior.py) runs benchmark tasks in fresh isolated workspaces, records agent output and diffs, checks objective file invariants, verifies that both per-task review commands actually appeared in executed shell events, and creates a separate independent-review rubric. The five cases cover small edits, existing-pattern features, unresolved visual directions, report-only audits, and component interaction states. Run `python3 ui-design/scripts/evaluate_behavior.py --list`, then select a case with `--agent codex|claude --case <id> --repeat <n>`. Machine checks do not score visual quality or self-review; a silent CLI startup failure is reported separately from task checks. Codex CLI runs now cover all five cases. Claude Code CLI is not installed in this environment, so its adapter has only been checked in prepare-only mode and is not live-verified.
- **Automatic task review:** [`ui-design/scripts/task_review.py`](ui-design/scripts/task_review.py) is now part of the skill workflow: agents start a task baseline before project work and finish with a scope/diff check, without the user invoking a command. It distinguishes pre-existing dirty files, rejects edits during audit-only work, checks declared output paths and Git whitespace, and writes a small report under the system temporary directory. It does not judge design quality or replace task-appropriate checks and the skill's semantic self-review. This is instruction-driven invocation by the active skill, not a platform-level enforcement hook.
- **Phase 5 — Progressive disclosure:** the detailed browser inspection procedure lives in the responsive/accessibility reference; `SKILL.md` routes to every supporting reference with when-and-what guidance, and every reference starts with an open-when instruction. The skill-creator structural validator passes. No runtime helper or asset is needed for this disclosure workflow.
- **Phase 6 — Codex installation:** Codex metadata is in `ui-design/agents/openai.yaml`, and the project-level install at `.agents/skills/ui-design` points to the maintained `ui-design/` source. `ui-design` appears in the current session's available-skill list; a fresh-thread `/skills` discovery/invocation check is still pending.
- **Frontend engineering skill — initial draft:** `frontend-engineering/` adds engineering workflows for rendering/performance, data mutations and optimistic UI, large collections/virtualization, and technical SEO. The structural validator passes and `.agents/skills/frontend-engineering` points to the maintained source; behavior on a real application repository has not yet been tested.

Approved skill description:

> Design responsive UI and React/TypeScript components using project docs, existing screens, design systems, and stack. Analyze requirements into traceable frontend context files; design or redesign pages/components; propose 3–4 visual options and wait for selection when requested or when project rules leave a material choice unresolved; implement frontend when asked, prepare agent handoffs, and review UI plus applicable SEO. Use for “tạo UI context,” “thiết kế component React,” “3–4 phương án prototype,” “thiết kế lại layout,” or “audit frontend.” Not for backend/API/schema changes, unrelated fixes, or deployment.

## Context model

The planned skill uses two context sources:

1. **Project context:** UI-specific documents derived from source materials such as a README, BRD/PRD, use cases, API contract, and seed data.
2. **Design context:** curated references, design knowledge, and established UI patterns/formats that help agents make grounded recommendations.

## Repository contents

- [`docs/create_custom_skill.md`](docs/create_custom_skill.md) — the supplied phase-based build guide. Use it as process context; the owner's decisions in the conversation define the skill's scope.
- [`docs/oil-ui-comparison-review.md`](docs/oil-ui-comparison-review.md) — source-fit decisions, self-review of AI workflow risks, confidence limits, and a small behavioral evaluation prompt set.
- [`docs/design-reference-research-review.md`](docs/design-reference-research-review.md) — primary-source checks, Muse's research contribution, reference updates, and prototype interaction/responsive/contrast review.
- [`USE_CASES.md`](USE_CASES.md) — approved use-case inventory, MVP, scope boundaries, and priority scores.
- [`ui-design/references/intake-brief.md`](ui-design/references/intake-brief.md) — Phase 1 intake contract draft.
- [`ui-design/references/project-context-generation.md`](ui-design/references/project-context-generation.md) — source authority, traceability, seed-data use, and rules for generating frontend-specific context files.
- [`ui-design/references/react-typescript-components.md`](ui-design/references/react-typescript-components.md) — source-grounded component design and implementation guidance for React/TypeScript projects, including shadcn/Radix/primitive-library selection.
- [`ui-design/references/responsive-accessibility.md`](ui-design/references/responsive-accessibility.md) — responsive review loop and draft accessibility baseline.
- [`ui-design/references/seo-baseline.md`](ui-design/references/seo-baseline.md) — draft UI-facing SEO rules for public/indexable pages.
- [`frontend-engineering/SKILL.md`](frontend-engineering/SKILL.md) — engineering scope and routing across frontend system maps, implementation, performance, technical SEO, and review.
- [`frontend-engineering/references/rendering-performance.md`](frontend-engineering/references/rendering-performance.md) — measured diagnosis and proportionate frontend performance changes.
- [`frontend-engineering/references/data-mutations.md`](frontend-engineering/references/data-mutations.md) — frontend mutation ownership, optimistic updates, rollback, reconciliation, and race review.
- [`frontend-engineering/references/large-collections.md`](frontend-engineering/references/large-collections.md) — pagination versus virtualization and interaction/accessibility constraints.
- [`frontend-engineering/references/technical-seo.md`](frontend-engineering/references/technical-seo.md) — rendering and indexing implementation checks distinct from UI-facing SEO.
- [`ui-design/references/typography-and-font-pairing.md`](ui-design/references/typography-and-font-pairing.md) — project-grounded method, English-first Inter/Poppins starting options, complementary candidates, and language/evidence limits; no fixed pair is a default.
- [`ui-design/references/visual-language.md`](ui-design/references/visual-language.md) — approved visual-design principles and direction/review workflow.
- [`ui-design/references/visual-pattern-catalog.md`](ui-design/references/visual-pattern-catalog.md) — bounded context-to-direction guide for common styles, layout patterns, and concept-only palettes; none is a project default.
- [`ui-design/scripts/task_review.py`](ui-design/scripts/task_review.py) — per-task baseline and automatic scope/diff review invoked by `ui-design`.
- [`ui-design/references/taste-and-examples.md`](ui-design/references/taste-and-examples.md) — source register, preference workflow, and three limited candidate examples; records the owner's clean/minimal starting preference, not a fixed layout or palette.
- [`prototypes/learner-mission-quiz.html`](prototypes/learner-mission-quiz.html) — isolated, interactive prototype used to exercise the selected lesson-and-quiz flow; its lesson and quiz content is illustrative, not approved product content.
- [`prototypes/research-inspired-ui-directions.html`](prototypes/research-inspired-ui-directions.html) — three source-informed visual studies for a learner home, editorial lesson, and SaaS workspace; illustrative and not an approved product direction.

## Build principles

- Inspect project documents and source before asking for information already available there.
- Treat AI-generated visual directions and design tokens as recommendations, not existing project facts.
- Make responsive behavior a baseline for all UI work, and treat SEO as a baseline quality goal, applying relevant SEO requirements to public, indexable pages.
- Present three or four visual directions when the controlling gate finds a material choice unresolved or the owner asks; follow established patterns when they resolve the choice.
- For an audit-only request, report evidence and three resolution paths, then wait before editing.
- For implementation work, guide agents with persistent context, review the result, fix in-scope issues, and report what was actually checked.
- Use `frontend-engineering` for code-system and runtime engineering; keep visual direction and page-level presentation with `ui-design`.
