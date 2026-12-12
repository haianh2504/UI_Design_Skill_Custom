Open this file when inspecting a visual reference or design source, or when recording owner-approved preferences; use its evidence record and status distinctions.

# Taste and Examples

Status: Phase 2 source register, preference workflow, supplemental research references, and inspected candidate examples are approved within the evidence limits recorded here. Candidate pages remain examples for analysis, not owner-selected visual preferences. Owner-approved background, clean/minimal presentation, and localized-refinement preferences are recorded below; none defines a fixed palette or mandatory screen template.

Open this file when checking a design source, inspecting a supplied visual reference, or updating the owner's approved visual preferences.

## Owner preference status

**Owner-approved background preference (2026-12-08):** the owner prefers plain white for general canvas and common content surfaces instead of pale tinted backgrounds. Apply this preference to proposed UI directions unless project-specific brand or product evidence calls for another treatment. Keep colored surfaces when they carry a clear grouping, progress, or semantic role; this preference does not approve a palette or brand.

**Owner-approved clean/minimal presentation preference (2026-12-09):** start most projects from a Functional Minimal / Clean Product UI direction: light or white surfaces, subtle cool-neutral borders, legible sans-serif hierarchy, clear grouping and alignment, measured spacing, and restrained color used mainly for real interaction or status meaning. The supplied dashboard image is a presentation reference, not a universal screen template: use KPI cards, filters, tables, and forms only when the product task calls for them. Exact font families, palette values, spacing, and density remain project-specific and must be checked against brand, language, accessibility, and existing product evidence.

**Owner-approved art-direction principle (2026-12-10):** a clean layout can feel bland when its visual character is repeated without regard to the product. Adapt aesthetic expression to the product's domain, audience, task, usage, and scale. This is a context-setting principle, not approval of a new global style or a requirement to add decoration; retain Functional Minimal as a starting preference for most projects and depart from it only when project evidence supports the direction.

**Owner-approved localized-refinement example (2026-12-11):** the owner liked the A homepage prototype's restrained amber highlight on the main heading paired with a pill-shaped primary CTA and a decorative arrow. Reuse the balance—one clear expressive detail on the heading coordinated with a distinctive main action—only when it fits the current product and design system. This example does not make amber, pill buttons, arrows, or heading highlights global defaults.

The owner prefers Inter and Poppins as the first font families to consider across projects, especially English-language projects; this does not require using both together or force them when a project's brand, stack, language coverage, or task calls for another choice. For non-English content, recheck script/glyph coverage before applying this preference. No fixed font pairing or role assignment is approved. No global spacing scale, density, motion preference, or full palette is recorded here. When these are unspecified, use current project documents and UI, label proposals, and let the owner choose before substantial changes.

This file contains a curated source register and inspected candidate examples. They help explain transferable principles, but none defines the owner's taste or is an approved global visual style. Add examples only when they answer a real project question.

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
| [GOV.UK Design System: Patterns](https://design-system.service.gov.uk/patterns/), [Question pages](https://design-system.service.gov.uk/patterns/question-pages/), [Typeface](https://design-system.service.gov.uk/styles/typeface/), and [Type scale](https://design-system.service.gov.uk/styles/type-scale/) | Documented task-specific patterns and typography for government services; the type-scale page says v6.0.0 increased small-screen text and that the scale was tested for readability across devices. | Typography pages opened 2026-12-08; type-scale page identifies GOV.UK Frontend v6.0.0 and is available under OGL v3.0. | The font and numeric scale apply to GOV.UK's service context and identity, not as default web rules. |
| [IBM Carbon: Spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview), [2x grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines), and [Component checklist](https://www.carbondesignsystem.com/getting-started/contributing/component-checklist) | Examples of spacing tokens, layout/density choices, and documenting component states and behavior. | Pages reviewed 2026-12-06; Carbon page metadata lists updates in 2026. | Carbon's scales and component requirements belong to Carbon. Transfer rationale only after checking the product, screen, and task. |
| [Apple Human Interface Guidelines: Layout](https://developer.apple.com/design/human-interface-guidelines/layout) and [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) | Platform-specific guidance on hierarchy, alignment, grouping, adapting layouts, and typography that supports larger text sizes. | Layout reviewed 2026-12-06; Typography opened 2026-12-08. | Designed for Apple platforms. Dynamic Type and system text styles are Apple-specific; use as a source of ideas, not a web requirement or a substitute for web testing. |
| [Material Design 3: Applying type](https://m3.material.io/styles/typography/applying-type) | Official Material example organizing typography by named roles and scale variants. | Opened directly by Muse 2026-12-08; Codex's text-browser extraction returned only a JavaScript notice. | Material's roles and scale are system-specific. Re-open the page before relying on detailed specifications; do not treat its role count or values as universal. |
| [MDN: `font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family) | CSS reference explaining prioritized family lists, per-character font fallback when a glyph is missing, and generic-family fallback. | Opened 2026-12-08. | Describes browser/CSS behavior, not a recommendation for a particular family or proof that a project's chosen fonts cover its languages. Test real project text in the target browsers. |
| [Material Design 3: Color roles](https://m3.material.io/styles/color/roles) | Candidate reference for semantic color roles. | Search excerpts reviewed 2026-12-06; the page did not render in the text browser because it requires JavaScript. | Do not make detailed or normative claims from the excerpt alone. Material role names, pairings, and tokens are system-specific; re-open the source when a concrete claim is needed. |
| [IBM Carbon: Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Directly reviewed design-system example for role-based color tokens, light/dark themes, layered surfaces, and named background values. | Page opened 2026-12-06; page metadata says last updated 2026-09-25. | Carbon's palette and its neutral/blue assignments are IBM-specific. The palette/layout catalog uses this only as a documented example, not a default. |
| [Adobe: Colour Palette Guide](https://www.adobe.com/uk/creativecloud/design/discover/color-palette.html) | Directly reviewed practitioner guide describing monochromatic, analogous, complementary, triadic, and split-complementary harmony families, with mood and base-color selection. | Opened 2026-12-08. | This is practitioner guidance, not a UI standard. Harmony labels do not guarantee good color composition; the 60/30/10 rule and its brand advice are not universal interface requirements. |
| [Harding University: Hue, Value, Chroma](https://sites.harding.edu/gclayton/Color/Topics/001_HueValueChroma.html) and [Palomar: Color](https://pressbooks.palomar.edu/art102/chapter/color/) | Art-education sources used in the 2026-12-08 palette review to distinguish hue from value/chroma and to consider color contrast and composition. | Reviewed by Codex/Muse/Gemini research during 2026-12-08. | Art education supports the vocabulary and composition discussion, not a universal UI formula, user preference, or fixed area/chroma threshold. |
| [IxDF: What is Color Harmony?](https://assets.interaction-design.org/literature/topics/color-harmony) | Practitioner/UX overview used to connect color harmony with hue, value, saturation, context, and tone. | Reviewed 2026-12-08. | Explanatory guidance, not a formal standard or evidence of preference for this project's learners. |
| [Radix Colors: Composing a Palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette), [Primer Primitives](https://github.com/primer/primitives), and [Carbon Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Official design-system examples used in the 2026-12-08 review for scales, surface layering, and semantic/functional token roles. | Reviewed directly or cross-checked by Codex/Muse/Gemini research during 2026-12-08. | Values, role names, and assignments are system-specific. They do not supply this project with a brand palette or prove a particular harmony. |
| [W3C WCAG 2.2: Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | Normative source for separating text and non-text contrast checks from aesthetic palette review. | Criteria reviewed 2026-12-08. | Passing pair checks does not prove aesthetic quality, usability, or full WCAG conformance. |
| [USWDS: Using color](https://designsystem.digital.gov/design-tokens/color/overview/) and [System color tokens](https://designsystem.digital.gov/design-tokens/color/system-tokens/) | Directly reviewed government design-system guidance for system/theme/state/project color tokens, color families/grades, project-level selection, and contrast. | Pages opened 2026-12-06; USWDS documentation identifies v3.14.0 in the page navigation. | USWDS naming, grades, and project palette constraints are system-specific. Its own guidance cautions that color effects vary and that color should not be the only signal. |
| [Taste Skill: palette data](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/library/palettes.json) | GitHub dataset directly reviewed for role fields (`bg`, `surface`, `ink`, `muted`, `accent`, `accentInk`) plus tags, trade labels, notes, and `seenIn` references. | Pinned commit `952435f63acece7d2fcb4b4d3c1786c1c43603e0`; accessed 2026-12-06; repository reports MIT. | Landing/company-site oriented. Trade labels are author metadata; `seenIn` sites were not individually inspected, and palette accessibility was not established by the dataset. |
| [UI UX Pro Max: `colors.csv`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/colors.csv) and [`styles.csv`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/styles.csv) | GitHub catalog directly reviewed for product-type palette roles and for visual-style cues, `Best For`, `Do Not Use For`, accessibility-risk, and performance fields. | Branch `main`; files opened 2026-12-06; repository reports MIT. | Repository-authored guidance rather than independent research. Counts differ across README/skill snapshots; some `On-*` pairs look questionable and require measuring before reuse. Pin the commit before later importing data. |
| [Radix Colors: `src/light.ts`](https://github.com/radix-ui/colors/blob/dbdb85470547c7d34b9001f48fddb08ded335979/src/light.ts) | GitHub source directly reviewed for ordered hue scales, including the blue family from `blue1` through `blue12`. | Pinned commit `dbdb85470547c7d34b9001f48fddb08ded335979`; accessed 2026-12-06; repository reports MIT. | Color primitives only; no product/user fit or finished brand palette is supplied. Role mapping must be decided and validated per project. |
| [Anthropic skills: frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Repository-authored guidance for grounding frontend choices and reviewing common AI output patterns. | File reviewed 2026-12-06; repository guidance has no independent standard status. | Treat its opinions and examples as prompts for critique, not universal rules. The file points to `LICENSE.txt`, but that file was not retrievable from `main` in this review; license status is unverified, so do not copy substantial text or assets. |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/2c8eadfe116fd49e53ac8bc7e0b90495758335e5) | Repository-authored design review commands and detector examples for identifying repeated generic UI treatments. | Pinned commit `2c8eadfe116fd49e53ac8bc7e0b90495758335e5`; accessed 2026-12-06; repository reports Apache-2.0. | Review heuristics, not an authoritative style taxonomy or palette source. Rule counts drift across versions; use individual observed examples as prompts, not automatic bans. |
| [Oil UI: design direction](https://github.com/oil-oil/oil-ui/blob/f153c963a8b11ebebccfcca0de1d60f7c633ea61/references/design-direction.md), plus [layout and viewport](https://github.com/oil-oil/oil-ui/blob/f153c963a8b11ebebccfcca0de1d60f7c633ea61/references/layout-and-viewport.md) | GitHub references directly reviewed for separating persuasion pages from task/tool pages, making design directions concrete, and reviewing layout/viewport behavior. | Pinned commit `f153c963a8b11ebebccfcca0de1d60f7c633ea61`; accessed 2026-12-06; repository reports MIT. | Repository-authored workflow, not an authoritative design standard. Some references and examples were not inspected; findings apply only to the linked `oil-oil/oil-ui` repository. |
| [Oil UI skill](https://github.com/oil-oil/oil-ui/blob/main/SKILL.md) | Workflow inspiration: visual direction exploration, comparison, conflict handling, and browser-based review. | oil-oil repository; version 0.34.11, updated 2026-12-03 as recorded in the source review; accessed 2026-12-06. | Repository-authored workflow, not an authoritative design standard. The relationship to `haianh2504/UI_UX-Skill-Oil` was not verified; findings apply only to the linked `oil-oil/oil-ui` repository. |
| [shadcn/ui introduction](https://ui.shadcn.com/docs), [project setup](https://ui.shadcn.com/docs/new), and [theming](https://ui.shadcn.com/docs/theming) | Official documentation for adding editable component source to a project, composing components, and theming through semantic CSS variables. | Opened 2026-12-08. | shadcn's component defaults and token naming are its design-system choices; customize them for the product and follow the project's actual installed source and version. |
| [Radix Primitives](https://www.radix-ui.com/primitives) | Official documentation for unstyled React primitives, accessible behavior, keyboard interaction, focus management, and typed APIs. | Opened 2026-12-08. | Behavior primitives do not supply a complete visual design system; style and compose them using project-specific rules. |
| [shadcn/ui: Base UI becomes default](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default) | Official changelog documenting Base UI as the default primitive for new shadcn projects while Radix remains supported. | Opened 2026-12-08; source dated 2026-07. | This default can change. Recheck current documentation for new-project decisions; never migrate an existing project based only on the default. |
| [Google Design: Choosing Web Fonts](https://design.google/library/choosing-web-fonts-beginners-guide), [W3C CSS Fonts 4](https://www.w3.org/TR/2026/WD-css-fonts-4-20261016/#font-matching), [Stanford primary typefaces](https://identity.stanford.edu/design-elements/typography/primary-typefaces/), [IBM Design: Plex](https://www.ibm.com/design/impact/plex/), and Google Fonts family metadata linked from [typography-and-font-pairing.md](typography-and-font-pairing.md) | Directly opened guidance on font selection/pairing, CSS glyph and cluster matching, two concrete brand-specific type-role examples, and family/license/subset metadata. | Opened 2026-12-08. Google Design and brand guides are guidance/example, not universal rules; the W3C document is a Working Draft; Google Fonts GitHub `main` metadata is mutable. Candidate pairings and role maps are hypotheses except Stanford’s specific Source family use. See the typography guide for claim-level source notes. |
| [Inter project README](https://github.com/rsms/inter/blob/master/README.md), Google Fonts [Poppins metadata](https://github.com/google/fonts/blob/main/ofl/poppins/METADATA.pb) and [Poppins upstream summary](https://github.com/google/fonts/blob/main/ofl/poppins/upstream_info.md), and [Anduin Brand Standards, Typography](https://anduintransact.com/hubfs/Anduin%20Brand%20Standards%20-%20February%202024.pdf#page=17) | Directly reviewed on 2026-12-08 for Inter's maintainer-described features/licensing, Poppins family metadata, and an example assigning Poppins to headings and Inter to body/content. | Inter/Poppins documentation does not establish fit in every UI; Anduin's role assignment is specific to its brand. The Inter README warns that its Google Fonts distribution may be outdated and lacks italics, so verify the exact files used. Google Fonts metadata is mutable. See the typography guide before applying these as candidates. |
| Google Fonts Knowledge: [Pairing typefaces by designer or foundry](https://fonts.google.com/knowledge/choosing_type/pairing_typefaces_by_the_same_type_designer_or_type_foundry) | Muse directly opened this practice article on narrowing pairing candidates by designer/foundry. | Opened by Muse 2026-12-08 and cross-reviewed by Codex. Practice guidance, not a guarantee of shared design traits or UI fitness; language/glyph, roles, licensing, and rendered UI require separate checks. See [typography-and-font-pairing.md](typography-and-font-pairing.md). |
| [Netguru: Web design trends 2026](https://www.netguru.com/blog/modern-web-design-trends) | Current practitioner commentary on bento layouts, dark themes, expressive effects, mobile behavior, accessibility, and performance trade-offs. | Updated 2026-10-16; accessed 2026-12-06. | Editorial advice from a service provider, not an independent adoption survey or standard. Use to identify candidates and trade-offs, not to claim a style is universally popular. |

For accessibility criteria, use [responsive-accessibility.md](responsive-accessibility.md) and its linked W3C sources; do not duplicate the WCAG checklist here.

### Further candidates, not yet working rules

- [Baymard Institute](https://baymard.com/): consider for e-commerce-specific tasks such as product discovery, product pages, and checkout. Its research focus is not a general visual-design standard.

Do not expand this list just to increase the number of sources. Add a source when it fills a documented knowledge gap for a real use case, offers traceable evidence, and does not merely repeat a stronger source.

## Owner-approved preferences

Add an entry only after the owner explicitly selects or describes it. For the general design workflow, see [visual-language.md](visual-language.md).

| Preference | Scope | Evidence or owner wording | Status |
|---|---|---|---|
| Each palette should consider a distinct standout detail-accent role when the project tokens and context allow it. Use it sparingly and consistently on small details (such as a short rule, small icon, or key-word underline) to add contrast; keep it subordinate to the task, avoid random scattering, and do not use it for semantic states unless deliberately mapped and checked. Do not force a new hue against approved tokens. | Palette selection and screen-region role mapping | Owner clarification on 2026-12-12 | Approved 2026-12-12 |
| For substantial visual exploration, propose at least five viable layout/component directions first in comparable neutral wireframes; pause for layout selection, then present every palette that passes topic-fit, distinctness, approved-role, and contrast checks on the selected structure (normally six or more, without an arbitrary cap), and pause again before implementation. If fewer than six palettes pass, show all and explain the constraints. Palette-only work uses the approved current structure. | UI exploration workflow; does not prescribe any global style or palette | Owner request, 2026-12-12 | Approved 2026-12-12 |
| No mandatory global visual preset; use the owner’s clean/minimal preference as a starting point for most projects, then adapt it to project evidence and seek owner choice before substantial changes. | Skill-wide workflow | Owner-approved decision, updated 2026-12-09 | Approved 2026-12-09 |
| Prefer Functional Minimal / Clean Product UI: light surfaces, subtle cool-neutral borders, clear sans hierarchy, purposeful spacing/alignment, and restrained semantic color. Treat the attached dashboard as presentation evidence only; do not copy its exact layout or tokens by default. | Default visual starting point across most projects; product context may call for another direction | Owner explicitly selected the attached dashboard image on 2026-12-09 and requested this clean layout, font presentation, and restrained color treatment for most projects. | Approved 2026-12-09 |
| Give each project's visual character a context-based assessment: domain, audience, primary task, typical usage, scope, and established system can justify more or less expression. Keep Functional Minimal as a starting point, not a fixed style or a demand for a signature flourish. | Art-direction recommendations; adapt per project and preserve established systems | Owner feedback on 2026-12-10: layouts and colors work, but can feel bland when repeated; creativity should depend on the web/app's scale and field. | Approved 2026-12-10 |
| Prefer Inter and Poppins as the first typeface candidates, especially for English-language projects; use either family alone or consider a role-based pairing. Extend beyond them only when the product context, typography roles, or language needs justify it. Recheck coverage for non-English content. This does not approve a universal pair or require both fonts in every project. | Typography starting preference across projects; especially English-language projects | Owner requested Inter and Poppins as the main font choices and asked to extend with suitable typography for English projects. | Approved 2026-12-08 |
| When the owner has no visual direction, explore an optional hue-complementary counterpoint if it fits the project. It can add contrast through a consistent set of purposeful small details; do not force it to be a large surface, a complementary hue, or a single isolated dot. Keep semantic states distinct. | Palette proposals | Owner requested an opposing color role and clarified after the fifth mockup review on 2026-12-08 that it should contribute to a creative, harmonious palette; refined by the owner on 2026-12-12. | Approved 2026-12-12 |
| Palette proposals should feel aesthetically coherent and creative across meaningful screen regions; a contrasting hue confined to a tiny decorative detail does not satisfy that goal. | Palette proposals and visual directions | Owner feedback after reviewing the fifth mockup direction on 2026-12-08 | Approved 2026-12-08 |

## Inspected visual examples

These are candidate examples inspected in a browser on the dates recorded below. Their observations are limited to the page or embedded sample visible during that inspection. They are not owner-approved visual preferences or component specifications. The records below do not claim a complete responsive or state audit. Before using an example as detailed implementation evidence, record the exact section/component, viewport and visible state, structural/behavioral observations, responsive checks (or state not checked), and what must not transfer. If those details are unavailable, keep the example as a limited candidate and use only its stated transferable principle. Portfolio placement, likes, and view counts do not establish product usability, conversion, popularity across users, or accessibility.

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

### Language Learning Dashboard — Nixtio

- **URL:** [Dribbble shot](https://dribbble.com/shots/26946131-Language-Learning-Dashboard)
- **Status:** inspected candidate; inspiration, not tested.
- **Inspected:** 2026-12-10; shot detail and embedded dashboard image visible in the browser.
- **Observable evidence:** the image combines a performance chart, progress summaries, course recommendations, and student comparisons in a dashboard shell; a large promotional scene frames the desktop screen.
- **Transferable principle:** for an at-a-glance learner home, distinguish the next course/action from supporting progress and comparison data; use hierarchy and grouping so charts do not compete with the learner's next step.
- **Fit and trade-off:** candidate for evaluating a learning dashboard with both next-step and progress needs. The dense desktop composition and promotional framing may not fit a learner who only needs to resume one lesson; mobile behavior and chart alternatives were not checked.
- **Do not copy:** the brand, image, exact dashboard arrangement, or any implied usability from the portfolio presentation or its engagement counters.

### Wonderkids Education Landing Page UI Kit — Paperpillar

- **URL:** [Dribbble shot](https://dribbble.com/shots/24948322-Wonderkids-Education-Landing-Page-UI-Kit)
- **Status:** inspected candidate; inspiration, not tested.
- **Inspected:** 2026-12-10; shot detail and visible landing-page composition.
- **Observable evidence:** a purple hero field, oversized headline, tilted product preview, and smaller feature cards create an expressive promotional composition; supporting sections appear behind the main preview.
- **Transferable principle:** a marketing page may use one dominant statement and one truthful product preview, with secondary feature examples supporting the promise rather than competing with it.
- **Fit and trade-off:** a candidate for a playful, child-focused product story when the brand and audience support that tone. The angled preview and saturated field take space and need separate mobile and contrast review.
- **Do not copy:** the violet/yellow identity, illustration style, exact hero layout, or claims about reading/conversion performance.

### SaaS Analytics Platform Dashboard — Zajno

- **URL:** [Dribbble shot](https://dribbble.com/shots/27663724-SaaS-Analytics-Platform-Dashboard)
- **Status:** inspected candidate; inspiration, not tested.
- **Inspected:** 2026-12-10; shot detail, creator's written description, and dashboard image.
- **Observable evidence:** the creator describes an almost-white canvas, saturated blue accent, navy contrast, rounded components, and spacing intended to help organize a data-heavy view; the shown screen uses several metrics and chart regions.
- **Transferable principle:** a dense workspace can use neutral layers and repeated component shapes to organize information while reserving stronger color for key accents; verify chart meaning through labels and shape/position rather than color alone.
- **Fit and trade-off:** candidate for reviewing visual organization in a data-heavy SaaS view. The shot describes the creator's intent, not measured outcomes; actual mobile, keyboard, data, and contrast states were not checked.
- **Do not copy:** the creator's colors, rounded geometry, specific chart/card layout, or the stated design intent as proof that the interface reduces cognitive load.

### Mondly Learning Dashboard — Outcrowd

- **URL:** [Dribbble shot](https://dribbble.com/shots/23949154-Mondly-UX-UI-Dashboard-Design-for-Language-Learning-Platform)
- **Status:** inspected portfolio candidate; not tested.
- **Inspected:** 2026-12-11; Dribbble search listing, shot page, and embedded dashboard image.
- **Engagement observation:** listing showed 1.1k likes and 499k views on 2026-12-11. This records visibility on that service only.
- **Observable evidence:** light dashboard with progress metrics, a featured personalized lesson, course progress, points/badges, and a continue-learning action. The creator describes personalized paths and gamification.
- **Transferable principle:** separate the learner's next action from secondary progress and reward information.
- **Fit and trade-off:** useful as a candidate for a learner home that combines resumption and progress. Gamification modules can compete with the next lesson; mobile behavior was not checked.
- **Do not copy:** brand, flower motif, exact layout, or imply measured learning/usability results.

### Finance Dashboard & Mobile Banking App — Nixtio

- **URL:** [Dribbble shot](https://dribbble.com/shots/27608522-Finance-Dashboard-Mobile-Banking-App-UI-Design)
- **Status:** limited inspected portfolio candidate; not tested.
- **Inspected:** 2026-12-11; Dribbble search listing and shot page text/palette metadata.
- **Engagement observation:** listing showed 496 likes and 92.4k views on 2026-12-11. This is not evidence of user or product effectiveness.
- **Observable evidence:** shot title identifies a mobile-banking dashboard; description mentions accounts, transactions, analytics, and insights. Page palette metadata lists `#C62907`, `#190202`, `#640503`, `#F9F8F8`, `#E18F69`, `#D3B09C`, and `#5E5751`.
- **Transferable principle:** an earthy red and warm-neutral color direction can be considered beyond conventional cool-blue finance palettes, after assigning semantic roles and testing contrast.
- **Fit and trade-off:** candidate for a financial interface with expressive but restrained color. Palette metadata does not show role mapping or prove a shipped product.
- **Do not copy:** the colors as a ready-made token set or treat red as appropriate for finance actions/status by default.

### E-commerce App Design — Anastasia Golovko / Tino

- **URL:** [Dribbble shot](https://dribbble.com/shots/25613513-Ecommerce-App-Design)
- **Status:** inspected portfolio candidate; not tested.
- **Inspected:** 2026-12-11; Dribbble search listing, shot page, and visible mobile screens.
- **Engagement observation:** listing showed 705 likes and 293k views on 2026-12-11. These are portfolio recognition signals only.
- **Observable evidence:** product-first mobile shopping composition with product images, dark green/light neutral surfaces, and vivid lime accents. The page lists palette metadata including `#070D05`, `#E6E6E5`, `#324924`, `#A1A69E`, `#5C5F57`, `#20FC00`, `#B68140`, and `#4DA834`; those values are not mapped to semantic UI roles.
- **Transferable principle:** product imagery can carry much of a retail palette while a quieter shell supports scanning; check whether vivid accents compete with the items.
- **Fit and trade-off:** a candidate for image-led catalogue exploration. Product imagery and lime accents compete in the shown composition; contrast and purchase behavior were not checked.
- **Do not copy:** brand, product images, exact layout, or infer color roles from palette metadata alone.

### Dark Minimalist Editorial Portfolio — LAIN UI/UX

- **URL:** [Dribbble shot](https://dribbble.com/shots/27550614-EM-Dark-Minimalist-Editorial-Personal-Portfolio-Website-Design)
- **Status:** inspected portfolio candidate; not tested.
- **Inspected:** 2026-12-11; Dribbble search listing, shot page, and visible editorial portfolio image.
- **Engagement observation:** listing showed 147 likes and 110k views on 2026-12-11. This does not measure usability or accessibility.
- **Observable evidence:** dark portfolio image with asymmetric oversized typography, portrait imagery, and stacked project modules. Palette metadata includes `#040505`, `#3F433E`, `#9B9E9C`, `#F1F1EF`, and `#7C817C`.
- **Transferable principle:** editorial hierarchy and image/typography balance can create character without adding extra component decoration.
- **Fit and trade-off:** a candidate for narrative portfolio or editorial work. Dark long-form reading and mobile order require separate checks; neither was audited.
- **Do not copy:** type treatment, portrait, composition, or impose a dark theme on unrelated products.

## Rejected or avoid references

Add a reference here only when the owner identifies it as something to avoid. Record the reason and whether the decision is global or limited to a project. Do not invent dislikes from generic AI-design critiques.
