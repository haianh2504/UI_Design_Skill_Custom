Open this file when comparing common layout, style, or color candidates; use its contextual recipes and source limitations without treating examples as project defaults.

# Visual Pattern Catalog

Status: Approved as a bounded reference catalog. Layout/style mappings are repository synthesis hypotheses; source-grounded examples apply to their named systems; the six palette recipes are concept-only and cannot be used as implementation-ready token sets or project defaults.

Open this file when comparing common visual styles, selecting a starting layout, or proposing color palette directions.

## Use the catalog as a set of choices

Treat **layout**, **visual style**, and **color palette** as related but separate decisions. A dashboard can use an editorial type style and a warm palette; a bento layout can use a restrained corporate style. Choose from the user's task, content, product, audience, existing interface, and brand constraints. Explain the fit and trade-off, then let the owner select among distinct directions before substantial implementation.

The names below are useful shorthand, not a complete or universal taxonomy. A trend list is not proof of broad adoption or a reason to apply a style. Current trend coverage discusses bento grids, dark themes, glass effects, expressive typography, and neo-brutalist treatments, while also noting mobile, performance, contrast, and reading-order trade-offs ([Netguru, updated 2026-10-16](https://www.netguru.com/blog/modern-web-design-trends); [S Evans Design, accessed 2026-12-06](https://www.sophie-evans.com/blog/web-design-trends-worth-keeping)). Treat those as editorial examples, not adoption measurements.

## Match the direction to the people and task

First establish these from project sources or the owner: who uses the screen, what they are trying to do, how often they do it, what they need to compare or learn, their device/context, and any brand or accessibility constraints. Do not infer a visual preference from age, gender, job title, or a broad user label alone. If a key fact is missing, label the direction as a hypothesis and say what evidence would change it.

| Observed need or task | Starting layout to consider | Style and palette direction to consider | Confirm before settling |
|---|---|---|---|
| A first-time user is learning an unfamiliar flow | Single-column explanation with a short step-by-step form where needed | Functional minimal or supportive/playful; calm, high-contrast palette | Whether users need all steps visible, examples, reassurance, or freedom to skip |
| A frequent user scans status and acts on exceptions | App shell with a prioritized dashboard or master–detail view | Product clarity; neutral base with restrained, consistent status colors | Which metrics/actions matter most, refresh cadence, density preference, and data meaning |
| A user compares several products, plans, or records | Filterable list, aligned comparison table, or cards when images matter | Functional or editorial hierarchy; neutral surfaces with one clear action color | Which attributes users compare and whether the collection is small enough for cards |
| A reader follows a lesson, article, or reference | Single-column content with a clear table of contents or optional side navigation | Editorial or calm functional; warm-neutral or quiet cool palette | Reading length, code/media needs, language, and how the user returns to a larger path |
| A maker edits a visible artifact while adjusting controls | Canvas with inspector or split preview-and-controls | Functional minimal or focused dark theme when the work surface benefits | Small-screen editing strategy, keyboard workflow, and whether preview or controls take priority |
| A brand-led page needs to communicate a distinctive offer | Editorial, split-screen, or bento only when the content is genuinely modular | Expressive, playful, or neo-brutalist accents using brand-grounded colors | The brand voice, conversion task, content sequence, performance budget, and mobile story |

These are starting hypotheses, not fixed mappings. Color can reinforce identity and hierarchy, but it cannot substitute for research, readable content, clear actions, or accessible states.

### Retrieval and selection order

Use this order when an AI consults the catalog. A complete-looking palette must not win just because it is easier to retrieve. Keep confidence in the source claim separate from confidence that it fits this project: a directly sourced value can have high source confidence and still have low project-fit confidence.

1. Preserve owner-approved brand rules and the project's existing design tokens/components. Treat system palette values as examples unless the project has explicitly adopted that system.
2. Establish the screen's primary user task, content shape, user familiarity and task frequency, target platform/input, information density, available brand assets, and relevant constraints from project sources. Mark missing evidence.
3. Choose a layout from the task and content shape; then consider visual style; then choose or map a theme/palette. Do not use product category alone as the selector.
4. Use a candidate recipe only when its stated conditions match. If no candidate has a clear fit, do not choose the nearest-looking recipe. Reuse existing project tokens if they exist. If the project has no suitable tokens, keep colors explicitly undecided in the proposed direction (for example, show structural wireframes or sourced palette references without assigning them as project tokens), state the gap, and ask only for information that changes the direction. Do not silently invent a neutral palette.
5. Before implementation, map every role required by the actual UI to project tokens or to a deliberately derived value; record the source, evidence type, confidence, contrast pairs checked, and unresolved roles. Keep a candidate marked incomplete until those required roles are resolved. In the presented direction, list each unresolved role and the action needed to resolve it.

For these records, use **high** confidence only for a claim directly checked in the cited source or measured for the stated pair; use **medium** for a repository author's explicit recommendation or a synthesis with a clear rationale; use **low** for project fit that depends on missing or unconfirmed context. Mark unmeasured/unverified claims separately; do not turn “not checked” into low-confidence evidence or a pass.

When the skill's controlling direction-gate test requires options, use the chosen references to produce distinct directions; do not simply output the top three rows from this catalog. A palette reference is never owner approval.

## Layout patterns

**Evidence basis for every pattern below:** repository synthesis and fit hypothesis, not a measured or universal usability rule. The GOV.UK question-page example elsewhere is evidence for that specific service pattern only; it does not validate the other rows.

| Pattern | Useful when | Structure | Style pairings to consider | Watch for |
|---|---|---|---|
| Single-column content | Reading, lessons, forms, focused tasks | One main reading/action column with clear headings and a supporting rail only when useful | Editorial, calm functional, playful learning | Long unbroken pages; burying the primary action |
| Split-screen | Sign-in, onboarding, comparison, explanation paired with a task | Two related regions, such as message + form or preview + controls | Product clarity, editorial, functional minimal | Narrow screens need a deliberate stacking order; avoid making both sides compete equally |
| App shell | Repeated navigation across a multi-page product | Header and/or side navigation around a stable content area | Corporate/product clarity, functional minimal, dark theme | Navigation should collapse without hiding the current location or primary task |
| Master–detail | Selecting records, messages, lessons, or products and inspecting one | List/search pane plus selected-item detail | Functional minimal, product clarity, editorial for content libraries | On mobile, define list-to-detail navigation and a clear way back |
| Dashboard | Monitoring several related metrics or operational tasks | Summary, trends, filters, and prioritized data sections | Product clarity, restrained dark theme, editorial data views | Do not give every metric equal weight; state units, time range, and data freshness |
| Step-by-step form or wizard | A task has dependencies, several decisions, or meaningful validation stages | One step or a small related group at a time, with progress and back/continue actions | Functional minimal, supportive/playful, product clarity | Avoid unnecessary steps; preserve answers and explain errors in context |
| Card grid | Comparing a collection of items with repeated fields | Repeated cards with consistent image, title, summary, and action roles | Editorial, playful/illustrative, product clarity | Cards are not automatically clearer than a list; keep comparison fields aligned |
| List / table | Scanning, sorting, filtering, or comparing records with shared fields | Repeated rows for structured attributes; use a table when aligned columns aid comparison, and a list when each item needs a flexible summary | Functional minimal, product clarity | Keep comparable fields aligned; specify sorting, empty/error states, and the small-screen fallback instead of shrinking every column |
| Search / filtered results | Finding an item in a large or unfamiliar collection | Query and meaningful filters above a result list/grid, with applied filters and result count visible | Functional minimal, product clarity, editorial for discovery | Do not add facets without useful distinctions; on narrow screens expose filters in a sheet/drawer and preserve query and selected filters |
| Bento / modular grid | A landing or overview page has several distinct highlights with unequal importance | A grid of mixed-size regions, each with one clear message or task | Editorial, playful, product clarity, neo-brutalist accents | Bento is a layout pattern, not a complete visual style. Set mobile and DOM reading order deliberately; do not fill tiles just to complete a grid |
| Canvas with inspector | Creating or editing an object where the result must remain visible while controls change it | Large work area plus contextual tools/properties | Functional minimal, focused dark theme | Provide keyboard access and a usable narrow-screen mode; avoid squeezing the work area between permanent panels |

Start with the structure that makes the user's task easiest to understand. Use cards, sidebars, grids, and panels only when their grouping or comparison role is clear.

## Common visual styles

These are descriptive directions, not mutually exclusive design systems. The fit column is a **Codex synthesis hypothesis** unless it explicitly says “repository label”; it is not validated user research. Confidence in a particular project's fit stays low until checked against its users, task, product evidence, and constraints.

| Style direction | Visual cues | Often fits / layout pairings to consider | Trade-offs and checks | Basis |
|---|---|---|---|---|
| Functional minimal | Restrained surfaces, clear type hierarchy, purposeful spacing, few decorative effects; prioritizes the immediate task | Focused tools and forms; single-column, app shell, wizard, or canvas | Minimal chrome can hide navigation, state, or affordances; verify discoverability | Codex synthesis; project fit unverified |
| Corporate / product clarity | Consistent, legible controls and hierarchy across related product screens; measured brand accents | B2B and service products; app shell, dashboard, master–detail | Can look generic if hierarchy and product-specific content are weak | Codex synthesis; project fit unverified |
| Editorial / typographic | Strong headline scale, considered text columns, asymmetric composition, image or pull-quote rhythm | Publishing, learning, portfolios, storytelling; single-column, card grid, or bento | Test long titles, dense text, localization, and small screens; avoid oversized type that displaces the task | Codex synthesis; project fit unverified |
| Swiss / grid-led | Strict column/alignment logic and typographic hierarchy are the visible organizing idea | Documentation, catalogs, structured content; content column, list, dashboard | A rigid grid can feel cold or constrain irregular content; adapt it where reading order requires | Codex synthesis; related Pro Max entry is repository opinion |
| Neo-brutalist | Hard borders, flat high-contrast blocks, blunt type, offset shadows, deliberately raw details | Distinctive brands, playful campaigns, portfolios; split-screen or bento | Use selectively. Check text contrast, focus, density, and conversion flows; roughness does not excuse unclear controls | Codex synthesis; related Pro Max entry is repository opinion |
| Glass / translucent layers | Transparent surfaces, backdrop blur, luminous edges or gradients | A small number of overlays over a known background; app shell accents or a focused overlay | Text contrast changes with whatever sits behind the surface; provide opaque fallbacks and avoid stacking blur everywhere | Codex synthesis; Pro Max fit/risk fields are repository opinion |
| Soft depth / neumorphic | Low-contrast raised or inset surfaces, soft shadows | Limited decorative or tactile demos; simple card or control studies | Often weak for contrast and control affordance; avoid making essential controls depend on subtle shadows | Codex synthesis; project fit unverified |
| Playful / illustrative | Friendly shapes, expressive color, custom illustration, softer geometry | Learning, family, community, or approachable consumer tasks; wizard, editorial, card grid | Keep illustrations subordinate to the task; check content tone, asset cost, and consistent component behavior | Codex synthesis; project fit unverified |

Combine styles only when their roles are clear. For example, an editorial layout can use restrained corporate controls; a bento layout can use playful color. Avoid layering multiple signature effects just to make a direction look different.

## Theme modes (separate from style)

| Theme mode | What it changes | Selection rule |
|---|---|---|
| Light | Canvas/surface relationships, text, borders, and interaction states on lighter surfaces | Use the project/system theme if one exists; otherwise treat a new mapping as a proposal and check every needed state. |
| Dark | Canvas/surface relationships, text, borders, and interaction states tuned for darker surfaces | Select only when user/product context supports it or the project already offers it. Do not mechanically invert light values. |
| High contrast / contrast preference | Contrast treatment and possibly borders, focus, and other non-color cues | Follow the platform and project accessibility behavior; do not assume a palette alone implements this preference. |

Theme names and behavior can be system-specific. Carbon's documented light/dark token examples below are evidence about Carbon, not default mappings for other products.

### Repository style and layout data: useful, but author-labeled

The [UI UX Pro Max style catalog](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/styles.csv) records `Best For`, `Do Not Use For`, accessibility-risk, and performance fields. These are the repository author's classifications, not independently measured popularity or user-fit evidence. This is a moving `main` link reviewed 2026-12-06; it is review-only. Do not import its data until the exact commit and file version have been verified and pinned.

The four rows below were selected as examples of distinct treatments and trade-offs, not as the best or representative four of the repository's full catalog. Other entries were not evaluated for this short reference. Because the source is a moving `main` branch, treat these rows as review-only; do not use their classifications as evidence for a proposed direction until the exact source commit and file version are pinned.

| Catalog entry | The repo describes it as fitting | The repo warns against | How to use that data here |
|---|---|---|---|
| Minimalism & Swiss style | Enterprise apps, dashboards, documentation, SaaS | Creative portfolios, entertainment, playful brands | Candidate for task-focused product UI; check that reduced decoration has not hidden affordances or navigation. |
| Glassmorphism | Limited modern product surfaces and overlays | Low-contrast backgrounds and performance-limited contexts | Candidate for a bounded overlay only after checking changing backdrops, text contrast, fallback rendering, and device performance. |
| Brutalism | Design portfolios, artistic/editorial work, tech blogs | Conservative corporate contexts and interfaces where its rough treatment harms clarity | Candidate for an intentional brand direction; keep the interaction model understandable and verify controls/states. |
| Editorial Grid / Magazine | News, blogs, magazines, long-form reading | Dense dashboards, app workspaces, e-commerce catalogs | Candidate for reading and storytelling pages; preserve scanning and task access when the page also contains actions. |

The [Oil UI direction reference](https://github.com/oil-oil/oil-ui/blob/f153c963a8b11ebebccfcca0de1d60f7c633ea61/references/design-direction.md) distinguishes persuasion-oriented pages from tool/content pages and offers landing skeletons. Treat these as repository-authored decision aids. For a directly documented task pattern, [GOV.UK Question Pages](https://design-system.service.gov.uk/patterns/question-pages/) describes its service-form pattern and its conditions. The fit mappings in this catalog remain synthesis; no source reviewed here measures how prevalent these layouts/styles are across the web.

## Source-grounded palette references

These examples make the reference data concrete. The first two document named design systems; the repository datasets are curated starting points written by their authors. Keep their evidence types separate, and do not copy a system's values into a different product without checking its brand, content, states, and contrast.

| Reference | Role data and observable direction | Potential fit to investigate | Evidence type and limits |
|---|---|---|---|
| [IBM Carbon color themes](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Carbon's light theme backgrounds include White `#FFFFFF` and Gray 10 `#F4F4F4`; dark backgrounds include Gray 90 `#262626` and Gray 100 `#161616`. The system describes neutral gray as dominant, blue as its primary action family, and role-based tokens whose values change by theme. | Reference for product interfaces that need layered surfaces and coordinated light/dark themes, such as Carbon's own dashboard examples. | **Design-system example.** These values, roles, and pairings belong to Carbon/IBM; the blue family is not a universal action-color rule. The source describes its own implementation, not user preference for another product. |
| [Adobe: Colour Palette Guide](https://www.adobe.com/uk/creativecloud/design/discover/color-palette.html) | Practitioner guide describing monochromatic, analogous, complementary, triadic, and split-complementary hue relationships, starting from a base color and considering mood. | A vocabulary and starting point for describing why candidate hues may feel related or contrasting before mapping them to UI roles. | **Practitioner guidance, not a UI standard.** Harmony labels do not guarantee visual quality; the guide's brand and 60/30/10 advice are not universal interface rules. Judge hue, tone, saturation, semantic roles, and distribution in the actual screen. |
| [USWDS color guidance](https://designsystem.digital.gov/design-tokens/color/overview/) | USWDS separates system color tokens from theme/state tokens and a smaller, role-based project subset. Its guidance is to start with functional needs, then use color to support tone; it notes that tone can be personal and cultural. | Reference for building a project palette from a larger color system, rather than assigning raw hex values directly to every component. | **Design-system guidance.** USWDS has 24 system color families and its own grade/token model. Treat names, scales, and examples as USWDS-specific. Its page also states the relevant text contrast criteria; detailed checks remain in `responsive-accessibility.md`. |
| [Taste Skill palette catalog](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/library/palettes.json), example `cool-white-slate` | Repository record: background `#F7F9FA`, surface `#ECF0F2`, ink `#1F3038`, muted `#5D6B72`, accent `#0D7480`; the record includes tags/trades and recommends limiting the teal accent. | Candidate for a restrained light product or landing direction when the project's own brand/content supports cool neutrals and teal. | **Repository-authored candidate; MIT, pinned commit.** Its fit labels and usage notes are not independently validated user research, and the referenced sites were not opened in this review. Check all foreground pairs before use. |
| [UI UX Pro Max color catalog](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/colors.csv) | Each row records a product type and palette roles such as primary/on-primary, secondary/on-secondary, accent, background, foreground, card, muted, border, destructive, and ring. | Review-only candidate list for discovery; do not use a row to justify a proposed direction until the exact source commit and file version are pinned. | **Repository-authored catalog; MIT reported by repository, branch `main`, accessed 2026-12-06.** Product-type fit is not independent evidence. Some foreground pairs need contrast rechecking. |
| [Radix Colors scale](https://github.com/radix-ui/colors/blob/dbdb85470547c7d34b9001f48fddb08ded335979/src/light.ts) | Provides color families as ordered scales; the inspected blue scale runs from very light `blue1` through darker values to `blue12`. | Useful as a source of tonal steps to map into project roles after choosing a brand-appropriate hue. | **Repository color primitives; MIT, pinned commit.** It is not a finished product palette and does not decide which hue or step fits a particular user/task. |

The palette recipes in the next section are **Codex-authored synthesis**, not source palettes or proof of color harmony. They combine role values into six concept-only options for discussion. Their fit descriptions are hypotheses; the rows do not fully specify harmony families, chroma/value balance, or area distribution, so do not present them as polished visual directions. The three listed text-pair contrast ratios in each row were recalculated with the WCAG relative-luminance formula on 2026-12-06; this does not validate unlisted states, opacity, focus indicators, graphics, aesthetic fit, or the appropriateness of the direction. No semantic status colors are invented here: map them from the project's system or define and check them for the real states in the product.

## Sample color pairings

These six role-based recipes are **concept-only**: they are not production-ready token sets, implementation references, polished harmony studies, or approved brand palettes. Each row shows three checked text pairs: primary text/canvas, muted text/surface, and action text/action. The optional **counterpoint accent** column is one possible hue contrast to the palette's dominant chromatic color, usually its primary action; a neutral canvas has no meaningful opposite hue. The marker/canvas contrast ratio is only a pair check: it says nothing about whether the hue, saturation, lightness, or area feels balanced in the full screen. Do not force a complementary color into every palette or let a decorative accent take over attention from content or action. A real screen may also need link, border/divider, focus indicator, disabled, hover/active/selected, and semantic success/warning/error/info roles; these are deliberately **not provided by any recipe**. Never reuse a decorative accent as a selected, focus, or status color without a deliberate semantic mapping and checked pairs. Do not implement interactive components directly from a catalog recipe. For the target screen, first create a separate role map covering only the roles and states the actual UI needs; record each role, its project token or deliberately derived value, the foreground/background pair and relevant contrast result, the non-color cue where needed, and any unresolved role with its resolution action. Never guess missing roles. Keep that screen-specific map pending until its required checks are complete.

| Palette direction | Fits / style pairings to consider | Page / canvas | Surface | Main text | Muted text | Primary action / action text | Accent (unpaired highlight) | Counterpoint hue (sample) | Text / canvas · muted / surface · action pair · counterpoint / canvas |
|---|---|---|---|---|---|---|---|---|---|
| Calm natural: quiet, warm-neutral, supportive | Guided learning or content; editorial, functional minimal, playful learning; single-column or wizard | `#F6F4EF` | `#FFFFFF` | `#202522` | `#626A65` | `#355B4D` / `#FFFFFF` | `#D28A46` | `#B44969` | 14.16:1 · 5.57:1 · 7.62:1 · 4.66:1 |
| Clear structured: cool, restrained, high-clarity | Frequent scanning and operational tasks; product clarity; app shell, dashboard, master–detail | `#F5F8FC` | `#FFFFFF` | `#17223B` | `#5C687B` | `#3157C8` / `#FFFFFF` | `#128C7E` | `#C06A13` | 14.84:1 · 5.64:1 · 6.31:1 · 3.71:1 |
| Warm expressive: earthy surfaces with one energetic action | Creative or community-facing tasks when supported by brand/content; editorial or illustrative; cards, bento | `#FFF7EF` | `#FFFFFF` | `#352219` | `#6E5A4A` | `#B8472D` / `#FFFFFF` | `#DEA82F` | `#18786E` | 14.20:1 · 6.51:1 · 5.28:1 · 5.01:1 |
| Dark focused: deep canvas with bright but controlled interaction | Long-session tools, media or editing work where dark theme is justified; functional minimal; app shell, dashboard, canvas | `#111827` | `#1F2937` | `#F9FAFB` | `#AAB6C5` | `#7DD3FC` / `#111827` | `#FDBA74` | `#D56A50` | 16.98:1 · 7.13:1 · 10.64:1 · 5.07:1 |
| High-contrast editorial: light neutral, dark ink, red action | Brand-led storytelling or editorial content with a clear conversion action; editorial or grid-led; single-column, split-screen | `#F5F5F5` | `#FFFFFF` | `#171717` | `#575757` | `#BE123C` / `#FFFFFF` | `#FACC15` | `#177C68` | 16.44:1 · 7.23:1 · 6.29:1 · 4.68:1 |
| Playful violet: light lavender, deep plum, vivid purple action | Friendly learning or creative tasks when the product voice supports it; playful/illustrative; wizard, cards, modular grid | `#F8F4FF` | `#FFFFFF` | `#241644` | `#655B76` | `#5546B5` / `#FFFFFF` | `#F27A90` | `#84851E` | 15.22:1 · 6.34:1 · 7.17:1 · 3.62:1 |

The first three ratios were recalculated for the named text pairs using the WCAG relative-luminance formula on 2026-12-06. The fourth checks only the counterpoint marker against the page/canvas, calculated on 2026-12-08. These are pair checks, not a conformance claim; they do not cover all text sizes, other surfaces, transparency, hover/active/disabled states, focus indicators, charts, or other non-text components. Recalculate after changing a color or applying opacity. Use the applicable contrast criteria in the project's [responsive/accessibility baseline](responsive-accessibility.md); color must not be the only signal.

### Build a palette by role

For the evidence limits and full-screen review steps behind this workflow, use [color-palette-composition.md](color-palette-composition.md). The recipes below remain discovery prompts, not implementation-ready palettes.

1. Start from the product's existing brand and design tokens. If none exist, show two or three labeled sample directions rather than silently creating a brand. Never promote one of this catalog's six recipes to an implementation palette; make a separate, screen-specific role map and resolve its required roles first.
2. State the intended mood and choose a dominant chromatic family or neutral base from evidence. Name a hue-harmony hypothesis (analogous, complementary, split-complementary, triadic, or monochromatic) and why it suits this content/task; harmony names are starting points, not quality guarantees.
3. Build related tonal steps and tune hue, lightness, and chroma together. Keep the supporting and counterpoint hues visibly related to the anchor; avoid multiple equally saturated colors fighting for dominance. Use a complementary hue only when its contrast helps the design, and soften its saturation or lightness when a direct complement feels harsh.
4. Map the palette to screen roles and regions: background/surface layers, primary text, primary action and on-action, supporting surface, optional counterpoint region, and only the semantic states the product actually needs. State which regions use each hue and why. Do not force a 60/30/10 ratio; use area proportions only as a visual starting point. Do not reuse an ornamental counterpoint as a selected, focus, success, warning, or error color.
5. Review the full rendered screen for visual hierarchy, hue/temperature/chroma balance, and area distribution; separately check required foreground/background contrast pairs, states, and non-color cues. A contrast pass is not an aesthetic pass. Revisit the palette if the action, content, and decorative color compete or if removing color collapses the hierarchy.

USWDS demonstrates the useful distinction between a broad color family and a smaller set of role-based project tokens; its exact palette and naming belong to USWDS, not to every project. When borrowing a principle, map role intent into the destination project's tokens and re-check pairings, brand fit, and information density. Do not transplant a system's hex/token set as if it were project-approved. [USWDS color tokens](https://designsystem.digital.gov/design-tokens/color/overview/)

## How to present directions

For each direction, name the layout, style, and palette separately, and include a visible wireframe at minimum so the owner can compare before choosing. Use a rendered or clickable prototype when interaction or visual treatment materially affects the choice. Keep viewport and content assumptions comparable across options. If a visual artifact cannot be produced, explain why and do not call text-only options decision-ready. Then describe:

- Follow the optional art-direction fields in the [visual-language direction card](visual-language.md#direction-card); do not require a fixed signature motif.
- Why the combination fits the product, users, content, and task.
- What the user will notice first and how the primary action is found.
- How the layout changes on a phone and what the reading/focus order is.
- Which values are existing project tokens and which are recommendations.
- The main trade-off and the contrast/state checks still needed.

Do not call a direction "popular" as evidence that it fits. Do not turn a candidate recipe into the owner's global style unless the owner explicitly chooses it.
