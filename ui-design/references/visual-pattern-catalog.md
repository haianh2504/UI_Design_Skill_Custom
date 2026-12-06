# Visual Pattern Catalog

Status: Draft for owner review. This is a practical menu of layout patterns, visual styles, and sample color pairings. None is a default for the owner or a replacement for project-specific UI evidence.

Open this file when comparing common visual styles, selecting a starting layout, or proposing color palette directions.

## Use the catalog as a set of choices

Treat **layout**, **visual style**, and **color palette** as related but separate decisions. A dashboard can use an editorial type style and a warm palette; a bento layout can use a restrained corporate style. Choose from the user's task, content, product, audience, existing interface, and brand constraints. Explain the fit and trade-off, then let the owner select among distinct directions before substantial implementation.

The names below are useful shorthand, not a complete or universal taxonomy. A trend list is not proof of broad adoption or a reason to apply a style. Current trend coverage discusses bento grids, dark themes, glass effects, expressive typography, and neo-brutalist treatments, while also noting mobile, performance, contrast, and reading-order trade-offs ([Netguru, updated 2026-10-16](https://www.netguru.com/blog/modern-web-design-trends); [S Evans Design, accessed 2026-12-06](https://www.sophie-evans.com/blog/web-design-trends-worth-keeping)). Treat those as editorial examples, not adoption measurements.

## Layout patterns

| Pattern | Useful when | Structure | Watch for |
|---|---|---|---|
| Single-column content | Reading, lessons, forms, focused tasks | One main reading/action column with clear headings and a supporting rail only when useful | Long unbroken pages; burying the primary action |
| Split-screen | Sign-in, onboarding, comparison, or a short explanation paired with a task | Two related regions, such as message + form or preview + controls | Narrow screens need a deliberate stacking order; avoid making both sides compete equally |
| App shell | Repeated navigation across a multi-page product | Header and/or side navigation around a stable content area | Navigation should collapse without hiding the current location or primary task |
| Master–detail | Selecting records, messages, lessons, or products and inspecting one | List/search pane plus selected-item detail | On mobile, define list-to-detail navigation and a clear way back |
| Dashboard | Monitoring several related metrics or operational tasks | Summary, trends, filters, and prioritized data sections | Do not give every metric equal weight; state units, time range, and data freshness |
| Step-by-step form or wizard | A task has dependencies, several decisions, or meaningful validation stages | One step or a small related group at a time, with progress and back/continue actions | Avoid unnecessary steps; preserve answers and explain errors in context |
| Card grid | Comparing a collection of items with repeated fields | Repeated cards with consistent image, title, summary, and action roles | Cards are not automatically clearer than a list; keep comparison fields aligned |
| Bento / modular grid | A landing or overview page has several distinct highlights with unequal importance | A grid of mixed-size regions, each with one clear message or task | Bento is a layout pattern, not a complete visual style. Set mobile and DOM reading order deliberately; do not fill tiles just to complete a grid |
| Canvas with inspector | Creating or editing an object where the result must remain visible while controls change it | Large work area plus contextual tools/properties | Provide keyboard access and a usable narrow-screen mode; avoid squeezing the work area between permanent panels |

Start with the structure that makes the user's task easiest to understand. Use cards, sidebars, grids, and panels only when their grouping or comparison role is clear.

## Common visual styles

| Style direction | Visual cues | Often fits | Trade-offs and checks |
|---|---|---|---|
| Functional minimal | Restrained surfaces, clear type hierarchy, purposeful spacing, few decorative effects | Focused tools, forms, content-heavy products | Minimal chrome can hide navigation, state, or affordances; verify discoverability |
| Corporate / product clarity | Stable grids, legible type, consistent controls, measured brand accents | B2B tools, services, enterprise products | Can look generic if hierarchy and product-specific content are weak |
| Editorial / typographic | Strong headline scale, considered text columns, asymmetric composition, image or pull-quote rhythm | Publishing, learning, portfolios, storytelling | Test long titles, dense text, localization, and small screens; avoid oversized type that displaces the task |
| Swiss / grid-led | Visible alignment, disciplined columns, clear type roles, high information order | Documentation, catalogs, structured content | A rigid grid can feel cold or constrain irregular content; adapt it where reading order requires |
| Neo-brutalist | Hard borders, flat high-contrast blocks, blunt type, offset shadows, deliberately raw details | Distinctive brands, playful campaigns, portfolios | Use selectively. Check text contrast, focus, density, and conversion flows; roughness does not excuse unclear controls |
| Glass / translucent layers | Transparent surfaces, backdrop blur, luminous edges or gradients | A small number of overlays or ambient surfaces over a known background | Text contrast changes with whatever sits behind the surface; provide opaque fallbacks and avoid stacking blur everywhere |
| Soft depth / neumorphic | Low-contrast raised or inset surfaces, soft shadows | Limited decorative or tactile demos where shape remains clear | Often weak for contrast and control affordance; avoid making essential controls depend on subtle shadows |
| Playful / illustrative | Friendly shapes, expressive color, custom illustration, softer geometry | Learning, family, community, or approachable consumer tasks | Keep illustrations subordinate to the task; check content tone, asset cost, and consistent component behavior |
| Dark interface | Dark surfaces with intentionally tuned text, borders, and accents | Long-session tools, media workflows, or a product with a real dark-theme need | Dark mode is a theme, not a full style. Re-tune elevation, muted text, charts, images, focus, and semantic colors instead of inverting every value |

Combine styles only when their roles are clear. For example, an editorial layout can use restrained corporate controls; a bento layout can use playful color. Avoid layering multiple signature effects just to make a direction look different.

## Sample color pairings

These role-based recipes are starting points for comparison, not approved brand palettes. Each row shows a surface and foreground relationship plus a primary/action color. Use the accent for limited emphasis or decoration; do not use it for text unless that exact foreground/background pair passes contrast checks. Add semantic success, warning, and error colors from the project's existing system rather than guessing them.

| Direction | Page / canvas | Surface | Main text | Muted text | Primary action | Action text | Accent | Main text / canvas | Muted text / surface | Action text / action |
|---|---|---|---|---|---|---|---|---:|---:|---:|
| Calm, natural | `#F6F4EF` | `#FFFFFF` | `#202522` | `#626A65` | `#355B4D` | `#FFFFFF` | `#D28A46` | 14.16:1 | 5.57:1 | 7.62:1 |
| Clear, trustworthy | `#F5F8FC` | `#FFFFFF` | `#17223B` | `#5C687B` | `#3157C8` | `#FFFFFF` | `#128C7E` | 14.84:1 | 5.64:1 | 6.31:1 |
| Warm, expressive | `#FFF7EF` | `#FFFFFF` | `#352219` | `#6E5A4A` | `#B8472D` | `#FFFFFF` | `#DEA82F` | 14.20:1 | 6.51:1 | 5.28:1 |
| Dark, focused | `#111827` | `#1F2937` | `#F9FAFB` | `#AAB6C5` | `#7DD3FC` | `#111827` | `#FDBA74` | 16.98:1 | 7.13:1 | 10.64:1 |

Contrast ratios above are calculated for the named pairs using the WCAG relative-luminance formula. They do not validate every text size, transparency, hover state, focus indicator, chart, or non-text component. Recalculate after changing a color or applying opacity. WCAG AA calls for at least 4.5:1 for normal text and 3:1 for large text; color must not be the only signal. See [USWDS color guidance](https://designsystem.digital.gov/design-tokens/color/overview/) and the project's [responsive/accessibility baseline](responsive-accessibility.md).

### Build a palette by role

1. Start from the product's existing brand and design tokens. If none exist, show two or three labeled sample directions rather than silently creating a brand.
2. Choose page and raised surfaces, then main and muted text. Test the intended text pairings first.
3. Assign one primary action color and use it consistently. Reserve accent color for a smaller number of meaningful highlights.
4. Add semantic status colors only for real states, and pair each with text, iconography, or another non-color cue.
5. Preview the palette on the actual screen, in relevant states, and at the project's supported contrast settings before implementation approval.

USWDS demonstrates the useful distinction between a broad color family and a smaller set of role-based project tokens; its exact palette and naming belong to USWDS, not to every project. [USWDS color tokens](https://designsystem.digital.gov/design-tokens/color/overview/)

## How to present directions

For each direction, name the layout, style, and palette separately. Show a small screen-sized sketch or prototype when practical, then describe:

- Why the combination fits the product, users, content, and task.
- What the user will notice first and how the primary action is found.
- How the layout changes on a phone and what the reading/focus order is.
- Which values are existing project tokens and which are recommendations.
- The main trade-off and the contrast/state checks still needed.

Do not call a direction "popular" as evidence that it fits. Do not turn a candidate recipe into the owner's global style unless the owner explicitly chooses it.
