Open this file when proposing a visual direction, designing a screen or component, or reviewing hierarchy; use its decision workflow, evidence labels, and review prompts.

# Visual Language

Status: Phase 2 workflow, research principles, and supplemental knowledge are approved within this file's evidence limits. Recommendations remain design guidance, not an owner-approved global visual style or token set.

Open this file when proposing a visual direction, creating or redesigning a screen, designing a component, or reviewing visual hierarchy and consistency.

Use this as a decision guide, not a preset design system. First inspect the current project and its design context. Existing product rules and owner-approved decisions take precedence over examples in this file. Label new choices as AI recommendations until the owner approves them.

For concrete starting points to compare common layouts, visual styles, and color combinations, open [visual-pattern-catalog.md](visual-pattern-catalog.md). Its examples are candidates, not defaults.

For palette decisions, open [color-palette-composition.md](color-palette-composition.md); it gives the detailed role-mapping and review workflow so color rules remain separate from the general visual hierarchy guidance here.

## Workflow

1. **Read the project context.** Inspect relevant product documents, routes, real content, current UI, frontend source, and existing tokens or component rules. Follow [intake-brief.md](intake-brief.md); do not ask the owner to repeat information already present.
2. **State the visual problem.** Summarize the screen's user, primary task, content hierarchy, and any design constraints. Separate established facts from gaps and recommendations.
3. **Choose the right amount of exploration.** Apply the skill's controlling direction-gate test: after project rules, product requirements, and approved decisions are applied, does a materially different hierarchy, layout, component arrangement, or shared interaction treatment still need to be chosen, or did the owner ask to explore? If not, follow the established patterns and skip the gate. A new screen/flow, new shared component, or substantial visual redesign is not an automatic trigger when existing rules determine the composition. When structural choices remain open, present at least five visually distinguishable layout/component directions first. Show fewer only when project constraints rule out further honest choices, identify which structure is already fixed, and state why. A small, clearly specified tweak can proceed without this gate.
4. **Make the layout/component stage visible, then pause.** Include a comparable grayscale or low-color wireframe for every proposed direction; use a clickable or rendered prototype when interaction affects the decision. Keep task, content, viewport, and critical states comparable. Describe hierarchy, reading/navigation path, component inventory and arrangement, relevant anatomy/variants, interaction, density, responsive intent, fit, and trade-off. Do not introduce palette options at this stage. If artifacts cannot be produced, explain the concrete limitation and do not call text-only options decision-ready. Wait for the owner's selection before palette exploration.
5. **Compare every viable palette on the selected structure, then pause again.** Once the owner selects a layout/component direction, present all palettes that pass topic fit, distinctness, approved-token, semantic-role, and contrast checks—normally six or more, with no arbitrary five-option cap. If fewer than six pass, show all of them and explain the constraints; if many pass, group them for scanning without hiding any. Apply each to the exact same structure, content, components, viewport, and states. Include a rendered study, semantic roles, palette axes, fit, trade-off, and unresolved checks; read [color-palette-composition.md](color-palette-composition.md). Wait for palette selection before substantial implementation. Preserve both approved decisions in project context or handoff notes.
6. **Review the rendered result.** Use the available browser or visual evidence when possible. Report what was inspected and what remains unchecked; do not score or claim a visual check that did not happen.

## Knowledge base: why these choices work

Use these principles to explain and compare a design choice. They describe useful relationships, not a visual recipe. The evidence label matters: a UX article, a design-system example, and this repository's synthesis do not have the same authority.

### Source-to-claim map

Use these direct links when explaining a source-backed principle. Each source supports only the limited claim listed here; broader recommendations remain repository synthesis and must be checked against the project's task and UI.

| Principle used in this file | Source to consult | Evidence boundary |
|---|---|---|
| Visual hierarchy and attention | [NN/g: Visual Hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) | UX guidance about hierarchy; not a fixed type scale or universal layout recipe |
| Typography roles, platform scaling, and font fallback | [Apple HIG: Typography](https://developer.apple.com/design/human-interface-guidelines/typography), [GOV.UK: Typeface](https://design-system.service.gov.uk/styles/typeface/) and [Type scale](https://design-system.service.gov.uk/styles/type-scale/), [Material 3: Applying type](https://m3.material.io/styles/typography/applying-type), and [MDN: `font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family) | Apple, GOV.UK, and Material document system-specific choices; MDN describes CSS fallback behavior. Use them to inform project checks, not to adopt their font, role names, or numeric scale wholesale. |
| Proximity and grouping | [NN/g: Proximity](https://www.nngroup.com/articles/gestalt-proximity/) | UX guidance about perceived grouping; the spacing/enclosure choice remains context-dependent |
| Layout density and grid choices | [Carbon: 2x grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines) | Carbon-specific layout guidance; does not establish density preference for another product's users |
| Task-specific question flow | [GOV.UK: Question pages](https://design-system.service.gov.uk/patterns/question-pages/) | A documented government-service pattern with context and exceptions, not a universal form rule |
| Semantic color roles | [Carbon: Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) and [USWDS: Using color](https://designsystem.digital.gov/design-tokens/color/overview/) | Design-system examples/guidance; role names, tokens, and values are system-specific |
| Paired foreground and surface roles | [Material 3: Color roles](https://m3.material.io/styles/color/roles) | Directly reviewed 2026-12-10. Role-pairing and consistent region-to-surface mapping are Material guidance; its 3:1 pairing statement is not the WCAG minimum for normal text. |
| Color harmony families | [Adobe: Colour Palette Guide](https://www.adobe.com/uk/creativecloud/design/discover/color-palette.html) | Practitioner guidance describing analogous, complementary, triadic, and split-complementary relationships; it does not establish a universal best palette or a UI area ratio |
| Hue, value, chroma and composition | [Harding University: Hue, Value, Chroma](https://sites.harding.edu/gclayton/Color/Topics/001_HueValueChroma.html) and [Palomar: Color](https://pressbooks.palomar.edu/art102/chapter/color/) | Art-education material about color dimensions and composition; it is not UI user research or a digital standard |
| UI palette scales and functional roles | [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette), [Carbon Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview), and [Primer Primitives](https://github.com/primer/primitives) | Official system examples; borrow role separation and layering rationale only, not their palette values as project defaults |
| Component states and behavior documentation | [Carbon: Component checklist](https://www.carbondesignsystem.com/getting-started/contributing/component-checklist) | Carbon documentation guidance; applicable states still depend on the actual component and task |

For source dates, evidence types, and limitations, see the [curated source register](taste-and-examples.md#curated-source-register). If a cited source page cannot be directly reviewed, mark its claim unverified and do not use it to support a specific rule.

### Evidence labels

- **UX guidance:** findings and practitioner guidance from sources such as Nielsen Norman Group. Use as evidence-informed guidance, not as a formal web standard or a guarantee that every user behaves the same way.
- **Accessibility standard:** normative requirements are linked from [responsive-accessibility.md](responsive-accessibility.md). Follow the specified WCAG conformance level and success criteria; do not relabel heuristics as requirements.
- **Design-system example:** a documented decision made for a named system (for example, Carbon spacing or GOV.UK question pages). Transfer the underlying rationale only when it fits the product, platform, users, and task. Do not transfer the token value or pattern as a universal default.
- **Repository synthesis:** a practical decision aid written here from multiple sources and project needs. Treat it as a hypothesis to test against the actual interface, not as externally established fact.

### Attention, grouping, and structure

**UX guidance:** visual hierarchy helps communicate what matters and where to look. It can be shaped by relative scale, contrast, position, spacing, and grouping. Decide the content priority first; then select visual cues that make the intended order perceptible. A strong color or decorative element can attract attention away from more important content, so check the rendered page rather than assuming the intended hierarchy worked.

**UX review prompt:** when hierarchy is hard to judge, squint at or lightly blur the rendered screen and note which region still dominates. Compare that result with the intended first task and content order; adjust scale, value/saturation contrast, spacing, grouping, or the actual content if a secondary image or card takes over. NN/g describes limits such as three type sizes and two large elements as best practices for simpler designs, not conformance thresholds; use them only as prompts when the project's own type system does not settle the question. Recheck with the real content, since an image's colors can change the hierarchy.

**UX guidance:** proximity is one way to show that items belong together. Keep related content visually closer than separate groups when that relationship is intended. Whitespace can separate groups; a border, background, or shared container can make a relationship clearer when spacing alone is ambiguous. Neither whitespace nor enclosure is always superior: use the least complex treatment that makes the relationship understandable.

**Repository synthesis:** alignment and repeated structure help people compare items and understand which content shares a role. Check the actual edges, baselines, and reading order at the target size. Optical adjustment may be useful for a particular icon, glyph, or shape, but do not invent a pixel threshold or attribute it to a standard.

### Density and patterns follow the task

**Design-system examples:** Carbon distinguishes layouts for different experience types, and GOV.UK documents question-page patterns as one solution for particular service tasks. These examples support choosing structure from the user's task, not a rule that every workflow must be sparse or one-question-per-page.

Choose how much to show at once by considering what users need to read, enter, compare, monitor, or repeat. Guided, unfamiliar, or consequential tasks may benefit from clearer grouping and progressive disclosure. Frequent expert work or side-by-side comparison may benefit from denser layouts, provided hierarchy and controls remain understandable. Confirm the choice with the actual task and users when evidence is available; do not equate visual emptiness with simplicity or density with efficiency.

### Type and color communicate roles

**UX guidance:** distinguish information by importance and function. Define text roles before choosing values; check the real language, content, and available width. Long passages and short labels have different reading needs. Do not impose a universal line length, line-height ratio, font-size count, or type scale without a source that applies to the target context.

**Design-system examples:** documented systems such as Carbon, USWDS, and Material 3 use semantic roles to connect colors with purposes (such as a surface, an action, or text placed on a surface). Material 3 also demonstrates pairing foreground roles with their intended fills and keeping surface roles attached to regions as layouts adapt. Use this as a role-mapping model, not as a mandate to adopt Material names or values. Check each project-specific text and non-text pair against the applicable WCAG criterion; Material's own 3:1 pairing language does not replace WCAG's 4.5:1 normal-text criterion. Exact role names, palettes, pairings, and tokens remain system-specific.

**Practitioner guidance:** color-wheel harmonies such as analogous, complementary, triadic, and split-complementary describe hue relationships that can help generate a coherent starting palette. They do not guarantee that a palette will look right in a particular UI. A direct complement creates strong contrast; a split-complementary set can retain contrast with a less binary relationship. These are options to judge in context, not a requirement to use the opposite hue.

**Repository synthesis:** make an aesthetic palette by solving mood, anchor hue, tonal steps, semantic roles, and full-screen composition together. Judge hue, value/lightness, chroma/saturation, and temperature in context; give a supporting or counterpoint hue a purposeful region when it adds grouping or rhythm. Avoid multiple saturated elements competing with the primary task. Do not treat 60/30/10 or any area ratio as a UI standard. Use the screen-specific workflow in [color-palette-composition.md](color-palette-composition.md), then separately check the rendered result for hierarchy and accessibility.

### Components express behavior, not just appearance

**Design-system example:** Carbon's component guidance records relevant states and behavior per component. Use the same idea to ask which states the real flow needs: for example, focus, selected, disabled, loading, empty, success, or error. The applicable set depends on the component and task. Do not add a decorative state gallery or require every possible state for a static element.

**Repository synthesis:** when reviewing a state, check both what changed visually and what it tells the user to do next. Keep state meaning consistent across related components; distinguish status with more than color when needed. Responsive behavior and accessibility criteria are covered in [responsive-accessibility.md](responsive-accessibility.md).

### Deconstruct references

When a reference is useful, describe three things separately: **what is observable**, **what principle may explain it**, and **whether that principle transfers to this product and task**. A screenshot proves only what is visible in that capture; source documentation proves only what the source documents. Record uncertainty and what not to copy in the example record in [taste-and-examples.md](taste-and-examples.md).

### Diagnose generic AI patterns

Treat familiar AI-generated patterns as prompts to inspect the rationale. A gradient, card grid, blur, pill, shadow, or centered hero can be appropriate when it communicates the product or supports the task. Flag repetition that has no content, interaction, brand, or project reason; do not ban the component by name.

## Visual decisions

### Hierarchy and composition

- Make the order of attention match the order of importance for the user's task. Use scale, position, contrast, alignment, and grouping as tools; no single tool has to carry the whole hierarchy.
- Group related information through proximity, alignment, shared regions, or other clear structure. Use borders, cards, dividers, and background changes when they clarify relationships, not as decoration by default.
- Select grids, widths, and spacing from the content and target screens. Reuse a project's existing scale when one exists. If none exists, propose a coherent scale only when it helps implementation and consistency; do not present a sample scale as a standard.
- Choose density to fit the task and users. Reading, exploration, data entry, and expert scanning can call for different amounts of information per screen.

Useful review questions: What should attract attention first, and does the rendered screen make that clear? Are related items easier to perceive as a group than unrelated items? Does the amount of visible information suit this task and audience? Support answers with a screenshot region, content example, or project rule; do not rely on a score or a visual impression alone. NN/g's discussion of hierarchy and grouping can help explain these choices; see the source register in [taste-and-examples.md](taste-and-examples.md).

### Typography

- Define type by role and hierarchy (for example, page title, section title, body, label, or data) before proposing exact values.
- Choose typefaces, weights, sizes, line spacing, and line lengths for the actual language, content, platform, and reading task. Keep a clear hierarchy and avoid adding type styles without a reason.
- Check the actual scripts and glyphs used by the project, including diacritics, numerals, and representative long strings. Inspect the rendered font stack: CSS may fall back per character when a font lacks a glyph, so a declared family name alone does not prove coverage. Include a suitable generic family in the stack and inspect the actual fallback; honor owner-approved starting preferences in [taste-and-examples.md](taste-and-examples.md), and do not invent other skill-wide font defaults. [MDN: `font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
- Treat values or type scales from a design system as examples from that system. Check them against the project's existing stack, fonts, content, and responsive requirements before recommending them.
- Check that text resizing and spacing adjustments do not clip, overlap, hide, or make content unusable. Follow the text-spacing and reflow checks in [responsive-accessibility.md](responsive-accessibility.md); do not duplicate their WCAG thresholds here.
- For decisions about one versus multiple families, role mapping, candidate pairings, and how to verify them, use [typography-and-font-pairing.md](typography-and-font-pairing.md). Its named pairs are test candidates, not skill-wide defaults.

Review by checking whether headings, body text, labels, and data are distinguishable by role in representative content and languages, at the actual widths and supported text sizes. Check line length and leading in context, including longer strings and enlarged text. Do not impose a fixed number of typefaces, sizes, or a line-length target when the project or content calls for something else.

### Color and states

- Choose palette colors from evidence in this order: current approved project tokens/brand rules; the product, audience, task, content and imagery; owner preferences; then color-harmony and contrast principles. State which palette family fits and why. Use a harmony relationship (such as analogous, complementary-inspired, or monochromatic) as a hypothesis, not a shortcut: tune temperature, value, chroma, and neutral undertone together for the actual screen. Do not default to familiar blue/purple, pick a hue from category stereotypes, or borrow a reference palette without checking its fit.
- Give colors clear jobs in the interface: canvas/surfaces, text, links, actions, semantic states, data, and an optional detail accent. Use the project's approved palette when available; otherwise label a proposed palette and explain its fit. Map roles before finalizing values, then check how colors sit beside real neighboring surfaces and content.
- Following the owner's preference, include a distinct standout detail accent when project tokens and topic fit allow it. Use it sparingly and consistently on small purposeful details—such as short rules, key-word underlines, small icons, or active markers—to punctuate the interface and add contrast. Keep it subordinate to the task and primary action; do not spread it across large surfaces or scatter it randomly. A single isolated dot is not enough to establish a useful accent role. If approved tokens cannot support a separate accent, do not invent one: state why and use the strongest suitable existing role.
- Do not use a decorative detail accent as focus, selected, success, warning, error, or another semantic state unless it is deliberately mapped to that role and its meaning stays unambiguous. Keep selection, focus, and status roles distinct, and define/check every actual foreground/background pair, including small text and icon details.
- Describe each proposed palette's harmony hypothesis, dominant family, supporting hue, detail-accent role, tonal range, semantic role assignment, and intended visual distribution. Compare colors in a representative rendered screen, not only as swatches; confirm that the hierarchy still works in grayscale and that no unrelated high-chroma blocks compete for attention.
- Keep meaning and interaction clear when color is removed or hard to distinguish. Follow [responsive-accessibility.md](responsive-accessibility.md) for contrast, focus, target size, and other accessibility checks; do not duplicate its thresholds here.
- Use interactive and status colors consistently across related components. Do not assume every project needs one accent color or a particular light/dark mode.

Review separately whether (a) hue, tonal, and saturation relationships create a coherent visual direction, (b) color distribution reinforces the hierarchy, and (c) interactive/status meaning remains understandable without color alone. Contrast compliance is necessary for relevant pairs but does not prove aesthetic harmony. Use the project's accessibility checks for contrast and non-color cues.

### Images, icons, and motion

- Decide whether an image communicates content, supports a task, or is decorative. Choose it because it serves that purpose, not to fill empty space.
- Use real project assets when available. Mark placeholders clearly. Do not present generated imagery, sample records, or a visual reference as evidence of a real product, user, or capability.
- Keep icons coherent with the project's existing icon family and usage. Use labels or other context when an icon alone could be ambiguous.
- Use motion when it clarifies a state change, response, or meaningful transition. Treat decorative motion as an optional design choice and account for the project's motion and accessibility requirements.

### Consistency and distinctiveness

- Reuse the same visual treatment for the same purpose across related screens and states. Let layout and density vary when the task or content calls for it.
- Treat common AI-generated patterns as review signals, not banned components. Repeated cards, arbitrary gradients, decorative labels, excessive pills, or identical page structures are problems when they lack a product reason or weaken hierarchy.
- A direction should be recognizable and meaningfully different from its alternatives. Compare relevant dimensions using the prototype difference check below; do not force every dimension to change when project constraints already fix it.

### Context-led art direction

Art direction gives a product a fitting visual character. It does not mean adding decoration to every screen or choosing an industry stereotype. Use one context brief: product domain, audience, primary task, typical usage (frequency and mode), scope (one screen, one flow, or a product-wide system), and established brand or design rules. Use information available in project sources; do not treat an undocumented promise or personality as a required input. A broad label such as “education,” “finance,” or “health” is not enough to select a style.

For a new direction or a substantial visual refresh:

1. State a short visual premise that connects a product quality or task need supported by the brief to the intended experience. Mark it as a recommendation when the project has not approved it; do not invent brand attributes.
2. Consider visual means that could express that premise or improve the task: composition and density, type roles, color relationships, imagery or illustration, surface and shape, data treatment, or motion and interaction. Use only the choices that earn their place for this scope; an expressive departure, decorative cue, or “signature element” may be absent.
3. Match the system to the product's scale. A focused screen can remain restrained or use contextually useful choices; a broader product should make any chosen character repeatable through relevant tokens and patterns rather than giving each page unrelated flair.
4. Keep established rules, content hierarchy, and interaction meaning intact. More expressive treatment is appropriate when it fits the audience and task; a quiet operational surface may be the more distinctive and useful choice. Keep motion optional, purposeful, and compatible with reduced-motion needs.
5. Explain which design choices carry the premise and what remains restrained. Do not present a familiar pattern, color association, reference brand, or visual flourish as proof of product fit.

For each direction, show enough of its context and visual system to make the choice reviewable: premise, fit to users/task/scope, restrained choices, layout and density, type and color roles, relevant imagery/motion, project-fixed dimensions, pairwise differences, and trade-offs. A title, short pitch, sequence sketch, and trade-off alone are not a complete direction card. Keep the comparison concise, but do not omit a dimension that is materially different or project-fixed. When a proposed typeface is used with non-English content, record the language/glyph check or explicitly mark it unchecked; see [typography-and-font-pairing.md](typography-and-font-pairing.md).

Use the owner's Functional Minimal preference as a starting point for most projects, not as a style ceiling. If the context supports another level of expression, recommend it with evidence and let the owner choose when the direction gate applies. If no expressive departure improves product fit or task clarity, keep the restrained direction and say why. Use the unrelated-product question as a diagnostic, not a pass/fail rule: if a premise could fit elsewhere, decide whether the restrained treatment still serves this product and task. If it does, retain it; if a more specific choice would improve fit, ground that choice in actual content or user work rather than adding arbitrary decoration. Extract principles from references, not their identity or distinctive composition.

### Prototype difference check

Before showing layout/component directions, use a compact matrix to compare how each makes the same task work. Keep the task objective, starting state, primary action/input, content amount, success criterion, feedback/completion state, viewport assumptions, and critical states comparable so reviewers are choosing a structural approach rather than different product functionality, better copy, or data. If experience models or product scope also vary, label the exercise as experience-model exploration and separate that decision from visual direction. Keep palette out of this stage by using grayscale/low-color artifacts.

| Direction | Hierarchy / reading path | Layout / navigation | Component inventory / arrangement | Primary interaction | Density / responsive intent | Fit | Trade-off |
|---|---|---|---|---|---|---|---|
| A |  |  |  |  |  |  |  |
| B |  |  |  |  |  |  |  |

As a practical acceptance heuristic, each layout direction should differ from its peers in at least three structural dimensions, including composition or component/interaction model. A difference only in hue, gradient, radius, or shadow does not count. Use grayscale and thumbnail checks at this stage: hierarchy, component arrangement, and focal action should remain distinguishable without hue. Palette-swap is not the layout-stage comparison because color is intentionally held neutral. If fewer than five viable structural options remain, name the constraints that eliminated others and ask whether to relax one or proceed with fewer; viability takes precedence over count. This is a skill acceptance heuristic, not a universal design law.

After the owner selects a structure, use a separate palette matrix. Hold information architecture, hierarchy, navigation, component placement, interaction flow, responsive order, task content, viewport, and states constant; compare every viable topic-fit palette, aiming for six or more, each differing on at least two substantive palette axes such as temperature, value/chroma, neutral undertone, surface model, and accent allocation. Name semantic roles, implementation risks, and actual unresolved checks for each. A one-hue substitution is not a materially different palette. Do not cap the visible set if more candidates pass; group a long list into families while keeping each palette individually reviewable. If fewer than six pass, show all viable options and explain why. Recheck that the colors preserve the selected hierarchy; structural change returns to the layout gate. If the current structure is approved and current, go directly to this stage; existing implementation alone is not approval.

### Component states

For component design or redesign, identify only the states that apply to the component and requested flow. Consider rest, hover, focus-visible, pressed, selected, disabled, loading, empty, success, and error; briefly note why an apparently relevant state does not apply. Keep pointer hover distinct from keyboard focus, and momentary pressed feedback distinct from persistent selected state.

For each applicable interactive state, specify a compact state contract: trigger; foreground, background, border, icon, and elevation/shadow treatment where present or changed; any required non-colour cue; and the provenance of each specified value. Reuse project tokens first, and label each value as source-backed, owner-approved, or proposed. Mark unchanged or inapplicable properties as such instead of inventing treatments. State how combinations that can occur resolve—for example, hover + focus-visible retains a clearly visible focus indicator in addition to the hover change; if they conflict, focus visibility takes precedence. Disabled/loading normally suppress hover and pressed feedback that implies the unavailable action can be activated, unless the established project pattern says otherwise. Do not make actions discoverable or status understandable through hover or colour alone. For colored hover/pressed states, consult [color-palette-composition.md#interactive-state-color-ramps](color-palette-composition.md#interactive-state-color-ramps): derive related but distinguishable tonal roles from the approved action color, preserve primary/secondary hierarchy, and keep decorative counterpoint and semantic-status colors out of interaction states unless the project explicitly assigns a separate interaction role to that value; do not infer such a role from its decorative/status use.

Describe transition intent only: which visual properties change, whether the change reverses on pointer exit or state exit, whether layout shift is prohibited, and the reduced-motion end state. When reduced motion is requested, preserve the same meaningful end state and information while removing or reducing non-essential movement; where motion conveys essential progress or status, provide a non-motion equivalent. Discrete hover, focus, and pressed changes may apply immediately under reduced motion. Exact duration, easing, sequencing, choreography, gesture physics, and motion-performance techniques belong to an implementation-level motion skill; cite existing project motion tokens as constraints instead of inventing replacements.

When a shared style override can affect multiple component variants or states, inspect each affected variant/state and each visible foreground/background, boundary, and focus-indicator pair in the rendered result; do not assume a base selector is safe for secondary, disabled, or feedback treatments. Follow [responsive-accessibility.md](responsive-accessibility.md) for contrast, focus visibility, non-colour cues, reduced motion, responsive behavior, and the evidence limits of those checks. For forms, keep the label, input, help, and validation feedback visually connected.

Before presenting a state prototype, verify that each selector targets the intended element and every referenced token resolves in that element's scope. When an authorized render is available, inspect the computed foreground, background, border, and focus treatment for each applicable state and combination; check each actual foreground/background, boundary, and focus-indicator pair against its state and adjacent surfaces. If rendered review is blocked, report source checks separately and do not claim the states were visually verified.

### Localized creative refinements

When the user asks to make named components “a little more creative,” “more polished,” or similarly expressive, treat that as a small visual refinement unless the request or source evidence calls for a broader redesign. Preserve the requested content, layout, and behavior. Add one or two visible, purposeful cues that strengthen hierarchy or clarify the action; for example, a restrained typographic highlight on a heading paired with a more distinctive primary-action shape or a meaningful arrow. These are options, not defaults. Reuse the project's color and type roles, and keep decoration subordinate to reading and task completion. Do not scatter unrelated accents, invent a product-wide palette, or add motion just for novelty. Check the changed components for wrapping, contrast, focus/hover treatment, target size, responsive fit, and reduced-motion behavior where relevant. Use the direction gate only if a material visual choice remains unresolved beyond this localized edit.

## Direction card

Use separate compact cards so the owner can compare one decision at a time. Layout/component card:

```text
Name:
Audience and task fit:
Hierarchy / reading path:
Layout and navigation:
Component inventory / arrangement / relevant anatomy:
Primary interaction and important states:
Density and responsive intent:
Neutral wireframe / artifact:
Project-fixed dimensions:
Structural differences from other options:
Main trade-off:
References and transferable principles:
```

Palette card (only after structure selection):

```text
Name and family:
Topic/audience fit:
Palette axes:
Standout detail accent: token, small placements, and checked pairs (or why none fits):
Semantic role map on the selected structure:
Representative rendered study:
Contrast pairs checked / unresolved roles:
Main trade-off:
```

State any unresolved decisions. Never describe a proposal as an existing brand rule, token, or owner preference.
For typography, “checked” means the actual content language and needed characters were rendered and inspected as described in [typography-and-font-pairing.md](typography-and-font-pairing.md); a font metadata/specimen lookup alone is not a rendered glyph check. Use “unchecked” when the check did not happen.

If an artifact includes a responsive layout or describes mobile trade-offs, inspect the narrow state it claims to support using [responsive-accessibility.md](responsive-accessibility.md) before presenting it. If it is only a desktop wireframe or has not been rendered, label that scope clearly; do not imply mobile behavior was checked.

## Review checklist

Answer these questions for the scope actually reviewed. Tie each answer to a screenshot region, state, source, or project rule when available:

- What should the user notice or do first? Does the screen support that priority?
- Are related items grouped clearly, and does the density fit the task?
- Do type roles, color, imagery, and component treatments support the actual content and task?
- If the direction could fit another product unchanged, does its restrained treatment still serve this product and task? If not, is any added character grounded in real content or user work?
- Is any expressive treatment doing useful work, or is it present only to make the screen look more decorated?
- Are the proposed directions meaningfully different? If not, are project-fixed dimensions the reason?
- Are existing project rules and owner-approved decisions preserved?

Use the following AI-generated patterns as diagnostic signals, not bans: repeated identical cards where content does not call for them; decorative labels or metadata that add no meaning; a familiar palette/layout combination with no product rationale; and motion repeated without helping the interaction. For each signal, record **justified**, **fixed**, or **not present**. Add other observed patterns when useful; this is not an exhaustive defect list.

Record **what was checked** and **what was not checked**. State whether review used source inspection, a rendered page, screenshots, or measurements. If the rendered UI was not seen, say **visual not verified** and do not give it a visual score. Use [responsive-accessibility.md](responsive-accessibility.md) and [seo-baseline.md](seo-baseline.md) for their respective checks.

## Source roles and limits

Use [taste-and-examples.md](taste-and-examples.md) for the canonical reference-inspection process, source register, and reference status. None of those sources defines this owner's taste or a universal token set.
