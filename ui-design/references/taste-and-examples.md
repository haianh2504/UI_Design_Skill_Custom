# Taste and Examples

Status: The Phase 2 source register and preference workflow were approved by the owner. Additional palette/layout/style research sources and three inspected candidate examples were recorded 2026-12-06; entries are references for review, not owner-approved global preferences. No global aesthetic preset or inspected example is owner-approved.

Open this file when checking a design source, inspecting a supplied visual reference, or updating the owner's approved visual preferences.

## Owner preference status

No specific visual style, font, palette, spacing scale, density, or motion preference is recorded as owner-approved in this file. When these are unspecified, use the current project's documents and UI to propose a direction, label it as an AI recommendation, and let the owner choose before substantial changes. Do not infer a global preference from the AI-curated sources below or silently turn a one-project choice into a global rule.

This file contains a curated source register and three inspected candidate examples. They help explain transferable principles, but none defines the owner's taste or is an approved global visual style. Add examples only when they answer a real project question.

## How to assess an example

Record only examples that help answer a real project question. Inspect the live page or a supplied screenshot before making claims about its appearance. A written design-system page can support claims about that system's documented rules, but it does not prove what a current rendered product looks like.

For a useful example, use this process once:

1. Inspect the exact live page or supplied screenshot. Record its URL and inspection date; say when visual inspection was not possible.
2. Separate what is visibly present from the principle inferred from it.
3. Explain how that principle may fit this project's users and task, including trade-offs.
4. Record what should not transfer. Mark the entry as candidate, inspected, owner-approved, or rejected.

Capture the result with this compact record:

```text
Name and URL:
Status: candidate / inspected / owner-approved / rejected
Inspected on:
Page or component inspected:
Observable evidence:
Transferable principle:
Fit for this project and users:
What should not be copied:
Owner feedback, if any:
```

Extract principles, not brand identity. Do not copy reference-specific logos, copy, imagery, or a distinctive composition into a product design. Use assets supplied for the project or assets the project is allowed to use. If the owner requests a faithful recreation, label it as a study. Keep examples relevant to the actual product type and task.

## Curated source register

These sources are selected for different kinds of guidance. Their inclusion does not mean their visual style is approved. Distinguish UX guidance, accessibility standards, design-system examples, repository opinions, and this skill's own synthesis. A source can support only the claim it actually makes.

| Source | Evidence type and use | Source / access dates | Limits and status |
|---|---|---|
| NN/g: [Good Visual Design](https://www.nngroup.com/articles/good-visual-design/), [Visual Hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/), [Proximity](https://www.nngroup.com/articles/gestalt-proximity/), and [Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/) | UX research and practitioner guidance about attention, grouping, grid/alignment, scale, contrast, typography, and imagery. | Pages reviewed 2026-12-06; publication/review dates appear on each page. | Evidence-informed guidance, not a normative standard. Use examples and heuristics as prompts for design reasoning, not universal thresholds. |
| [GOV.UK Design System: Patterns](https://design-system.service.gov.uk/patterns/), [Question pages](https://design-system.service.gov.uk/patterns/question-pages/), and [Type scale](https://design-system.service.gov.uk/styles/type-scale/) | Documented, task-specific patterns and a tested type scale for government services. | Pages reviewed 2026-12-06; update dates not shown on reviewed pattern page. | The question-per-page pattern has context and exceptions. GOV.UK's visual identity and numeric scale are system-specific, not default web rules. |
| [IBM Carbon: Spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview), [2x grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines), and [Component checklist](https://www.carbondesignsystem.com/getting-started/contributing/component-checklist) | Examples of spacing tokens, layout/density choices, and documenting component states and behavior. | Pages reviewed 2026-12-06; Carbon page metadata lists updates in 2026. | Carbon's scales and component requirements belong to Carbon. Transfer rationale only after checking the product, screen, and task. |
| [Apple Human Interface Guidelines: Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Platform-specific guidance on hierarchy, alignment, grouping, and adapting layouts. | Page reviewed 2026-12-06; Apple page updated 2026-09-09. | Designed for Apple platforms. Use as a source of ideas, not a web requirement or a substitute for web testing. |
| [Material Design 3: Color roles](https://m3.material.io/styles/color/roles) | Candidate reference for semantic color roles. | Search excerpts reviewed 2026-12-06; the page did not render in the text browser because it requires JavaScript. | Do not make detailed or normative claims from the excerpt alone. Material role names, pairings, and tokens are system-specific; re-open the source when a concrete claim is needed. |
| [IBM Carbon: Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Directly reviewed design-system example for role-based color tokens, light/dark themes, layered surfaces, and named background values. | Page opened 2026-12-06; page metadata says last updated 2026-09-25. | Carbon's palette and its neutral/blue assignments are IBM-specific. The palette/layout catalog uses this only as a documented example, not a default. |
| [USWDS: Using color](https://designsystem.digital.gov/design-tokens/color/overview/) and [System color tokens](https://designsystem.digital.gov/design-tokens/color/system-tokens/) | Directly reviewed government design-system guidance for system/theme/state/project color tokens, color families/grades, project-level selection, and contrast. | Pages opened 2026-12-06; USWDS documentation identifies v3.14.0 in the page navigation. | USWDS naming, grades, and project palette constraints are system-specific. Its own guidance cautions that color effects vary and that color should not be the only signal. |
| [Taste Skill: palette data](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/library/palettes.json) | GitHub dataset directly reviewed for role fields (`bg`, `surface`, `ink`, `muted`, `accent`, `accentInk`) plus tags, trade labels, notes, and `seenIn` references. | Pinned commit `952435f63acece7d2fcb4b4d3c1786c1c43603e0`; accessed 2026-12-06; repository reports MIT. | Landing/company-site oriented. Trade labels are author metadata; `seenIn` sites were not individually inspected, and palette accessibility was not established by the dataset. |
| [UI UX Pro Max: `colors.csv`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/colors.csv) and [`styles.csv`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/styles.csv) | GitHub catalog directly reviewed for product-type palette roles and for visual-style cues, `Best For`, `Do Not Use For`, accessibility-risk, and performance fields. | Branch `main`; files opened 2026-12-06; repository reports MIT. | Repository-authored guidance rather than independent research. Counts differ across README/skill snapshots; some `On-*` pairs look questionable and require measuring before reuse. Pin the commit before later importing data. |
| [Radix Colors: `src/light.ts`](https://github.com/radix-ui/colors/blob/dbdb85470547c7d34b9001f48fddb08ded335979/src/light.ts) | GitHub source directly reviewed for ordered hue scales, including the blue family from `blue1` through `blue12`. | Pinned commit `dbdb85470547c7d34b9001f48fddb08ded335979`; accessed 2026-12-06; repository reports MIT. | Color primitives only; no product/user fit or finished brand palette is supplied. Role mapping must be decided and validated per project. |
| [Anthropic skills: frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Repository-authored guidance for grounding frontend choices and reviewing common AI output patterns. | File reviewed 2026-12-06; repository guidance has no independent standard status. | Treat its opinions and examples as prompts for critique, not universal rules. The file points to `LICENSE.txt`, but that file was not retrievable from `main` in this review; license status is unverified, so do not copy substantial text or assets. |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/2c8eadfe116fd49e53ac8bc7e0b90495758335e5) | Repository-authored design review commands and detector examples for identifying repeated generic UI treatments. | Pinned commit `2c8eadfe116fd49e53ac8bc7e0b90495758335e5`; accessed 2026-12-06; repository reports Apache-2.0. | Review heuristics, not an authoritative style taxonomy or palette source. Rule counts drift across versions; use individual observed examples as prompts, not automatic bans. |
| [Oil UI: design direction](https://github.com/oil-oil/oil-ui/blob/f153c963a8b11ebebccfcca0de1d60f7c633ea61/references/design-direction.md), plus [layout and viewport](https://github.com/oil-oil/oil-ui/blob/f153c963a8b11ebebccfcca0de1d60f7c633ea61/references/layout-and-viewport.md) | GitHub references directly reviewed for separating persuasion pages from task/tool pages, making design directions concrete, and reviewing layout/viewport behavior. | Pinned commit `f153c963a8b11ebebccfcca0de1d60f7c633ea61`; accessed 2026-12-06; repository reports MIT. | Repository-authored workflow, not an authoritative design standard. Some references and examples were not inspected; findings apply only to the linked `oil-oil/oil-ui` repository. |
| [Oil UI skill](https://github.com/oil-oil/oil-ui/blob/main/SKILL.md) | Workflow inspiration: visual direction exploration, comparison, conflict handling, and browser-based review. | oil-oil repository; version 0.34.11, updated 2026-12-03 as recorded in the source review; accessed 2026-12-06. | Repository-authored workflow, not an authoritative design standard. The relationship to `haianh2504/UI_UX-Skill-Oil` was not verified; findings apply only to the linked `oil-oil/oil-ui` repository. |
| [Netguru: Web design trends 2026](https://www.netguru.com/blog/modern-web-design-trends) | Current practitioner commentary on bento layouts, dark themes, expressive effects, mobile behavior, accessibility, and performance trade-offs. | Updated 2026-10-16; accessed 2026-12-06. | Editorial advice from a service provider, not an independent adoption survey or standard. Use to identify candidates and trade-offs, not to claim a style is universally popular. |

For accessibility criteria, use [responsive-accessibility.md](responsive-accessibility.md) and its linked W3C sources; do not duplicate the WCAG checklist here.

### Further candidates, not yet working rules

- [Baymard Institute](https://baymard.com/): consider for e-commerce-specific tasks such as product discovery, product pages, and checkout. Its research focus is not a general visual-design standard.

Do not expand this list just to increase the number of sources. Add a source when it fills a documented knowledge gap for a real use case, offers traceable evidence, and does not merely repeat a stronger source.

## Owner-approved preferences

Add an entry only after the owner explicitly selects or describes it. For the general design workflow, see [visual-language.md](visual-language.md).

| Preference | Scope | Evidence or owner wording | Status |
|---|---|---|---|
| No fixed global aesthetic preset; propose a project-grounded direction and let the owner choose before substantial changes. | Skill-wide workflow | Owner-approved decision from prior conversation | Approved 2026-12-06 |

## Inspected visual examples

These are candidate examples inspected in a browser on 2026-12-06. Their observations are limited to the page or embedded sample visible during that inspection. They are not owner-approved visual preferences.

### GOV.UK Question Pages

- **URL:** [Question pages pattern](https://design-system.service.gov.uk/patterns/question-pages/)
- **Status:** inspected candidate
- **Inspected:** 2026-12-06; the pattern documentation page and its embedded example.
- **Observable evidence:** a specific question heading, a focused set of radio options, a back link, and a continue action. The documentation explains that one question per page can help focus, while related questions may be grouped when research supports it.
- **Transferable principle:** make the task and next action explicit; split or group questions according to user needs and the information people need to consider together.
- **Fit and trade-off:** useful to evaluate for guided, unfamiliar, or consequential flows. Splitting can add navigation and effort; grouping can create scanning or comprehension burden.
- **Do not copy:** government branding, exact layout, or the one-question pattern as a universal rule.

### Stripe Docs

- **URL:** [Stripe documentation homepage](https://docs.stripe.com/)
- **Status:** inspected candidate
- **Inspected:** 2026-12-06; public documentation homepage and visible interactive example.
- **Observable evidence:** a clear documentation purpose, topical entry points, and a visible try-it/code example pairing an action selector with a code/result area.
- **Transferable principle:** where learning requires both explanation and practice, consider keeping the concept and a relevant example close enough to compare without losing context.
- **Fit and trade-off:** may suit technical learning or reference tasks. A multi-region workspace costs space and can overwhelm a simple reading page, especially at narrow widths.
- **Do not copy:** Stripe's brand colors, product language, or the visible layout without checking the intended learning task and responsive behavior.

### Linear landing page

- **URL:** [Linear](https://linear.app/)
- **Status:** inspected candidate
- **Inspected:** 2026-12-06; public marketing page and its product screenshot, not an authenticated live workspace.
- **Observable evidence:** the hero pairs concise product positioning with a screenshot showing product navigation, issue content, and a properties/activity area.
- **Transferable principle:** a truthful product view can demonstrate a product's structure and use more concretely than unrelated decorative imagery.
- **Fit and trade-off:** useful when the interface itself is part of the product's value and a representative view is available. A screenshot can become too small or decorative if it does not show the user's real task.
- **Do not copy:** Linear's dark aesthetic, exact workspace, or assume the screenshot alone explains product value.

## Rejected or avoid references

Add a reference here only when the owner identifies it as something to avoid. Record the reason and whether the decision is global or limited to a project. Do not invent dislikes from generic AI-design critiques.
