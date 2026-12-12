# Color Palette Composition

Status: reusable design guidance synthesized from art/color education, UX guidance, accessibility standards, and design-system examples. It is not an approved brand palette or a claim that any named harmony is universally attractive.

Open this reference when proposing a palette, reviewing color hierarchy, or mapping colors to UI regions and states. Read `responsive-accessibility.md` for the full accessibility review.

## Evidence boundaries

- **Accessibility standard:** WCAG contrast and use-of-color criteria set measurable requirements. Passing contrast checks does not establish aesthetic harmony.
- **Design-system example:** Radix, Carbon, Primer, Material, and USWDS show ways to organize scales, layers, and semantic roles. Their token values and role choices belong to those systems.
- **Practitioner / UX guidance:** hue harmony, visual hierarchy, and composition principles help generate and review options. They do not prove user preference or prescribe a universal palette.
- **Repository synthesis:** the workflow below is a practical method for this skill. Treat each proposed direction as a hypothesis and inspect it on the actual screen.

## Palette workflow

1. **Establish the constraints.** Read project brand tokens, product context, actual screen content, states, existing UI, and user-provided visual references. Preserve approved values and owner preferences. For example, when the owner prefers plain white general backgrounds, keep the canvas and common reading surfaces white unless project-specific evidence conflicts; reserve tinted surfaces for purposeful grouping or state roles. Palette exploration is Stage 2: first get approval for layout and components, then identify and present every viable palette on that selected structure, normally six or more. Do not cap the list at five. For a palette-only request, treat the current approved layout/components as already selected and label the candidates as color studies, not full UI directions.
2. **Choose a visual anchor from context.** State the intended mood and primary hue or neutral foundation, and explain its connection to the product, audience, primary task, content, image material, usage environment, and current visual system. Select a harmony hypothesis (analogous, complementary, split-complementary, triadic, or monochromatic) only as a starting relationship. Check actual hue angles before naming a scheme; describe a loose relationship honestly as “complementary-inspired” or “warm/cool contrast.” Do not select a color just because it is associated with the product category; compare its temperature, value, chroma, and neutral undertone with the real content and surfaces.
3. **Tune the colors together.** Judge hue, lightness/value, chroma/saturation, and temperature in relation to one another and to adjacent surfaces. Do not select hues on a wheel and leave their tonal balance unresolved. A strong hue pair can still look muddy, harsh, or unbalanced when neighboring areas have similar value or both compete at high chroma.
4. **Build surface steps before decoration.** Define canvas, reading surface, tinted content surface, elevated/interactive surface, borders, and text. Tinted neutrals can connect surfaces to the palette. Make layers perceptible through value, enclosure, or both; do not depend on hue alone or transplant a source system's scale values.
5. **Map roles onto real regions.** Show where each token appears on the actual screen: header/navigation, progress or chapter context, long-form content, code/media, quiz/form, primary action, selected/focus, and only the semantic statuses the flow needs. Following the owner's preference, identify one standout **detail accent** when the project palette allows it: use it sparingly but consistently on small purposeful details such as short rules, key-word underlines, small icons, bullets, or active markers to create a crisp contrast point. Keep it distinct from state colors unless deliberately mapped. Check each detail on its actual background; do not rely on hue alone for meaning. If approved tokens or project context leave no suitable accent, explain the constraint rather than introducing an unrelated color.
6. **Keep task hierarchy intact.** The primary action should be easy to find. The detail accent should punctuate supporting details, not compete with the primary action, flood large surfaces, or scatter as unrelated decoration. Watch for a dark code block, saturated banner, selected answer, and CTA competing at the same visual weight. Do not impose 60/30/10 or another fixed area ratio on a UI; proportions are a composition choice that must be judged on the rendered screen.
7. **Review appearance and accessibility separately.** First inspect the full composition at representative viewports; compare grouping, hierarchy, tonal steps, temperature, chroma, and area distribution, including a grayscale view. Then check every actual text and non-text foreground/background pair, interaction state, keyboard focus, and non-color cue against the applicable accessibility criteria. Record exact tested pairs; a few successful pairs are not a conformance claim.

## Interactive state color ramps

Use this when a component changes color on hover or press. Treat the resting action color as the anchor for a small, role-based state ramp rather than choosing each state as an isolated swatch. If the project has no approved action-color role, propose and resolve one from screen context before deriving its states.

- Start with the approved primary-action role and its foreground. Derive hover and pressed candidates from the same approved action family or documented semantic progression; tune hue, value/lightness, chroma, and temperature together. A tonal step may change lightness while keeping hue and chroma coherent, but do not apply an unexplained generic darkening or invent unrelated hex values.
- Make hover perceptible as pointer feedback and pressed perceptibly distinct from hover as momentary activation feedback. Judge both steps beside the resting state and nearby secondary actions; no fixed hue, lightness delta, or palette formula guarantees a clear result.
- Keep focus as an independent focus-indicator role, outside the action-color ramp. Preserve the ring over hover/pressed and check it against the ring's actual adjacent surface as well as the component fill. Do not borrow a decorative counterpoint or success/warning/error color for hover or pressed merely to add contrast, unless the project explicitly assigns that value a separate interaction role; do not infer that role from its decorative/status use.
- Record the role, token/value, provenance, and text/border/focus pair for each applicable state. Mark unchanged or inapplicable properties; label unapproved state values as proposed. Check the actual rendered component and its surrounding hierarchy, then review palette harmony and accessibility as separate questions.

| State | Surface role and token/value | Foreground | Border or non-colour cue | Focus/adjacent surface | Provenance and role rationale |
|---|---|---|---|---|---|
| Rest | Primary action | On-action text/icon |  |  |  |
| Hover | Related action tone |  |  |  |  |
| Pressed | Distinct activation tone |  |  |  |  |
| Focus-visible | Keep the current action surface; use the separate focus role |  |  | Focus ring against its actual surrounding surface |  |

## Common failure patterns

- **Accent confetti:** a standout color is scattered across unrelated tiny elements with no repeated role or visual rhythm. Small details can be the intended use; make their placement consistent and purposeful rather than random or isolated.
- **Muted everywhere:** chroma is reduced from every hue at once and neighboring surfaces converge in value, leaving no visual anchor or rhythm.
- **Chroma collision:** multiple saturated areas compete with the task or primary action.
- **Role contamination:** a decorative counterpoint doubles as the selected, focus, success, warning, or error color and changes its meaning across the flow.
- **False harmony label:** the palette is called split-complementary or complementary without checking the actual hue relationship.
- **Token-only confidence:** swatches or isolated contrast ratios are presented as proof that the rendered screen works.

## Role map template

| UI region / state | Token and value | Foreground/background pair | Why this hue belongs here | Non-color cue / unresolved check |
|---|---|---|---|---|
| Canvas and reading surface | | | | |
| Supporting or counterpoint region | | | | |
| Standout detail accent (small repeated details) | | | | |
| Code / media surface | | | | |
| Primary action and on-action | | | | |
| Selected / focus | | | | |
| Required semantic statuses | | | | |

## Generate palette variety from axes

Choose a palette family before assigning hex values. These are independent design axes, not a checklist that every palette must maximize:

| Axis | Useful range | What it changes |
|---|---|---|
| Temperature | warm / neutral / cool / intentional warm-cool contrast | How surfaces relate to photography, brand tone, and emotional character |
| Value | light / dark / mixed light-dark regions | Reading conditions, media emphasis, and perceived depth |
| Chroma | quiet / moderate / expressive | How much attention color itself demands |
| Neutral undertone | paper / blue-gray / green-gray / brown-gray / near-white or near-black | Whether the interface feels editorial, technical, organic, tactile, or stark |
| Surface model | flat / bordered / tonal layers / elevated / image-led | How grouping, depth, and product imagery are carried |
| Accent allocation | one action family / action plus counterpoint / stable category accents | Whether color reinforces the primary action, brand rhythm, or known categories |
| Semantic separation | brand color doubles as action / brand kept separate from status and focus | Whether state meaning stays reliable when decorative colors vary |
| Data-color model | none / sequential / diverging / categorical | Whether charts need their own distinct and accessible color logic |

Candidate families can include warm paper with ink and a restrained clay/ochre action; cool mineral neutrals with blue or teal actions; botanical greens with a warm counterpoint; expressive violet/citrus learning accents; dark nocturne with remapped mint/amber data roles; civic white/ink with highly visible functional links/focus; photo-first commerce neutrals; monochrome tonal systems; or a deliberate light/dark editorial sequence. These labels help generate different hypotheses; they are not standards or defaults. Derive new combinations by changing multiple relevant axes rather than substituting one hue in an otherwise identical palette.

When both structure and palette are open, do not mix them into one round: first present at least five viable, structurally distinct layout/component options in neutral wireframes and wait for selection; then present every viable, topic-fit palette on the selected structure, normally six or more, and wait again. For palette options, hold hierarchy, navigation, component placement, interaction flow, responsive order, task content, states, and viewport constant. State family, at least two substantive axis positions, role strategy, topic fit, trade-off, and unresolved roles for each. Never treat a larger swatch count or a single-hue swap as palette variety. Following the owner's preference, map a distinct detail accent in each proposed palette where project tokens and context allow: show the small, repeated detail placements, explain their visual job, and check their actual foreground/background pairs. Use an existing token if one fits; do not force a new hue against approved constraints or assign the accent to state semantics by convenience. Viability takes precedence over count: if fewer than six credible palettes remain after fit, distinctness, brand, role, and contrast checks, show every viable option and explain which constraints ruled out more. If many pass, group them for readability but include each as its own selectable option; do not impose a cap. If project evidence fixes a stage, cite the approved current source, say which decisions it settles and what remains open, then continue only with the open stage. Existing implementation alone does not settle a stage.

For every proposed palette, record the required role families for the actual screen: surface layers; text and icons; links and visited links where relevant; primary/secondary actions and their rest/hover/pressed states; selection; focus; borders; disabled controls; semantic status; and data-viz roles when needed. Derive roles from project tokens first. Mark any missing roles as unresolved, and resolve or explicitly disclose them before an interactive prototype.

For a component-specific application, use [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette) as one example of assigning tonal steps to UI jobs, [Carbon Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) for one layered, role-based theme example, and [Primer Primitives](https://github.com/primer/primitives) for base scales separated from functional tokens. These sources help structure decisions; they do not choose the product's visual identity.

### Name roles before choosing values

Material Design 3 documents paired semantic roles such as `primary` / `on-primary`, `primary-container` / `on-primary-container`, `surface` / `on-surface`, and `outline` / `outline-variant`. Its guidance is useful for keeping a fill's intended foreground and surface layers explicit; its role names and mappings are Material-specific. Treat every proposed foreground/background pairing as a candidate that still needs to be checked against the applicable WCAG criterion. Material's page describes its own accessible pairs as a 3:1 minimum; do **not** apply that figure as the WCAG minimum for ordinary text. Use 4.5:1 for normal text, 3:1 for large text under WCAG 2.2 SC 1.4.3, and 3:1 for applicable non-text information under SC 1.4.11. The exact tested pairs and limits belong in the screen-specific role map, not in a broad palette label.

## Sources and limits

| Source | What it can support | Limit |
|---|---|---|
| [Harding University: Hue, Value, Chroma](https://sites.harding.edu/gclayton/Color/Topics/001_HueValueChroma.html) | Art-education explanation of hue, value, and chroma as distinguishable dimensions | Educational color-theory context, not UI research or an area-ratio rule |
| [Palomar: Color](https://pressbooks.palomar.edu/art102/chapter/color/) | Art-foundation discussion of color contrasts and extension/proportion in composition | Composition guidance, not a digital-interface standard |
| [Adobe: Colour Palette Guide](https://www.adobe.com/uk/creativecloud/design/discover/color-palette.html) | Practitioner vocabulary for common hue-harmony families | Harmony labels and the 60/30/10 heuristic do not guarantee UI quality or prescribe UI proportions |
| [IxDF: What is Color Harmony?](https://assets.interaction-design.org/literature/topics/color-harmony) | Practitioner/UX overview connecting hue, value, saturation, context, and tone | General explanatory article, not a formal standard or evidence for this product's taste |
| [NN/g: Visual Hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) | UX guidance for attention and hierarchy using visual properties | Does not establish a universal palette or fixed chroma count |
| [Radix Colors: Composing a Palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette) | Official design-system example of scales, tinted neutrals, and semantic UI roles | Radix-specific scale/role guidance; not a finished product direction |
| [IBM Carbon: Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Official example of role-based colors, neutral layers, and theme tokens | Carbon's values and assignments belong to Carbon/IBM |
| [Material Design 3: Color roles](https://m3.material.io/styles/color/roles) | Official example of paired `on-*` foreground roles, accent priority, and layered surface roles that can stay mapped to the same regions across breakpoints | Material's roles and contrast claims are system-specific; its stated 3:1 pairing minimum is not a substitute for WCAG text contrast criteria |
| [Primer Primitives](https://github.com/primer/primitives) | GitHub design-system example separating base scales and functional tokens | Primer naming, values, and mode choices are system-specific |
| [W3C WCAG 2.2, 1.4.3 Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | Normative contrast criteria for text and relevant non-text visuals | Contrast conformance says nothing about aesthetic harmony or user preference |
