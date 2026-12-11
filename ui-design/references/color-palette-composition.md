# Color Palette Composition

Status: reusable design guidance synthesized from art/color education, UX guidance, accessibility standards, and design-system examples. It is not an approved brand palette or a claim that any named harmony is universally attractive.

Open this reference when proposing a palette, reviewing color hierarchy, or mapping colors to UI regions and states. Read `responsive-accessibility.md` for the full accessibility review.

## Evidence boundaries

- **Accessibility standard:** WCAG contrast and use-of-color criteria set measurable requirements. Passing contrast checks does not establish aesthetic harmony.
- **Design-system example:** Radix, Carbon, Primer, Material, and USWDS show ways to organize scales, layers, and semantic roles. Their token values and role choices belong to those systems.
- **Practitioner / UX guidance:** hue harmony, visual hierarchy, and composition principles help generate and review options. They do not prove user preference or prescribe a universal palette.
- **Repository synthesis:** the workflow below is a practical method for this skill. Treat each proposed direction as a hypothesis and inspect it on the actual screen.

## Palette workflow

1. **Establish the constraints.** Read project brand tokens, product context, actual screen content, states, existing UI, and user-provided visual references. Preserve approved values and owner preferences. For example, when the owner prefers plain white general backgrounds, keep the canvas and common reading surfaces white unless project-specific evidence conflicts; reserve tinted surfaces for purposeful grouping or state roles. If direction is missing, propose two or three visibly distinct options and label them as recommendations.
2. **Choose a visual anchor from context.** State the intended mood and primary hue or neutral foundation, and explain its connection to the task. Select a harmony hypothesis (analogous, complementary, split-complementary, triadic, or monochromatic) only as a starting relationship. Check actual hue angles before naming a scheme; describe a loose relationship honestly as “complementary-inspired” or “warm/cool contrast.”
3. **Tune the colors together.** Judge hue, lightness/value, chroma/saturation, and temperature in relation to one another and to adjacent surfaces. Do not select hues on a wheel and leave their tonal balance unresolved. A strong hue pair can still look muddy, harsh, or unbalanced when neighboring areas have similar value or both compete at high chroma.
4. **Build surface steps before decoration.** Define canvas, reading surface, tinted content surface, elevated/interactive surface, borders, and text. Tinted neutrals can connect surfaces to the palette. Make layers perceptible through value, enclosure, or both; do not depend on hue alone or transplant a source system's scale values.
5. **Map roles onto real regions.** Show where each token appears on the actual screen: header/navigation, progress or chapter context, long-form content, code/media, quiz/form, primary action, selected/focus, and only the semantic statuses the flow needs. Give the counterpoint a meaningful but subordinate region when it adds rhythm. Do not place decorative colors into selected, focus, success, warning, or error roles by convenience.
6. **Keep task hierarchy intact.** The primary action should be easy to find. Watch for a dark code block, saturated banner, selected answer, and CTA competing at the same visual weight. Do not impose 60/30/10 or another fixed area ratio on a UI; proportions are a composition choice that must be judged on the rendered screen.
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

- **Counterpoint confetti:** a high-contrast or highly saturated opposite hue appears only as a tiny dot, so it reads as decoration rather than contributing to the composition.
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
| Code / media surface | | | | |
| Primary action and on-action | | | | |
| Selected / focus | | | | |
| Required semantic statuses | | | | |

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
