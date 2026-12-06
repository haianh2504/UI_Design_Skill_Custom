# Visual Language

Status: The Phase 2 visual workflow was approved by the owner. Research-based knowledge extension added 2026-12-06; pending owner review. This is design guidance, not an owner-approved global visual style or token set.

Open this file when proposing a visual direction, creating or redesigning a screen, designing a component, or reviewing visual hierarchy and consistency.

Use this as a decision guide, not a preset design system. First inspect the current project and its design context. Existing product rules and owner-approved decisions take precedence over examples in this file. Label new choices as AI recommendations until the owner approves them.

For concrete starting points to compare common layouts, visual styles, and color combinations, open [visual-pattern-catalog.md](visual-pattern-catalog.md). Its examples are candidates, not defaults.

## Workflow

1. **Read the project context.** Inspect relevant product documents, routes, real content, current UI, frontend source, and existing tokens or component rules. Follow [intake-brief.md](intake-brief.md); do not ask the owner to repeat information already present.
2. **State the visual problem.** Summarize the screen's user, primary task, content hierarchy, and any design constraints. Separate established facts from gaps and recommendations.
3. **Choose the right amount of exploration.** For a new screen or flow, or a substantial redesign, prepare the three or four visually distinguishable directions required by the intake brief. A small, clearly specified tweak can proceed without this gate.
4. **Make each direction visible.** For new screens/flows and substantial redesigns, include a visual artifact for every proposed direction so the owner can compare before choosing: a low-fidelity wireframe is the minimum; use a clickable or rendered prototype when interaction or visual treatment affects the decision. Keep the viewport and content assumptions comparable across directions. If a visual artifact cannot be produced, explain the concrete limitation and do not present the text-only options as decision-ready. Explain how layout, density, type roles, color roles, imagery, and motion support the product and task. Record project-fixed dimensions separately from proposed choices. Values such as fonts, colors, and spacing are project-specific proposals unless found in the source.
5. **Wait for the owner's choice before substantial implementation.** Preserve the selected direction in project context or handoff notes so implementation and later pages can follow it.
6. **Review the rendered result.** Use the available browser or visual evidence when possible. Report what was inspected and what remains unchecked; do not score or claim a visual check that did not happen.

## Knowledge base: why these choices work

Use these principles to explain and compare a design choice. They describe useful relationships, not a visual recipe. The evidence label matters: a UX article, a design-system example, and this repository's synthesis do not have the same authority.

### Evidence labels

- **UX guidance:** findings and practitioner guidance from sources such as Nielsen Norman Group. Use as evidence-informed guidance, not as a formal web standard or a guarantee that every user behaves the same way.
- **Accessibility standard:** normative requirements are linked from [responsive-accessibility.md](responsive-accessibility.md). Follow the specified WCAG conformance level and success criteria; do not relabel heuristics as requirements.
- **Design-system example:** a documented decision made for a named system (for example, Carbon spacing or GOV.UK question pages). Transfer the underlying rationale only when it fits the product, platform, users, and task. Do not transfer the token value or pattern as a universal default.
- **Repository synthesis:** a practical decision aid written here from multiple sources and project needs. Treat it as a hypothesis to test against the actual interface, not as externally established fact.

### Attention, grouping, and structure

**UX guidance:** visual hierarchy helps communicate what matters and where to look. It can be shaped by relative scale, contrast, position, spacing, and grouping. Decide the content priority first; then select visual cues that make the intended order perceptible. A strong color or decorative element can attract attention away from more important content, so check the rendered page rather than assuming the intended hierarchy worked.

**UX guidance:** proximity is one way to show that items belong together. Keep related content visually closer than separate groups when that relationship is intended. Whitespace can separate groups; a border, background, or shared container can make a relationship clearer when spacing alone is ambiguous. Neither whitespace nor enclosure is always superior: use the least complex treatment that makes the relationship understandable.

**Repository synthesis:** alignment and repeated structure help people compare items and understand which content shares a role. Check the actual edges, baselines, and reading order at the target size. Optical adjustment may be useful for a particular icon, glyph, or shape, but do not invent a pixel threshold or attribute it to a standard.

### Density and patterns follow the task

**Design-system examples:** Carbon distinguishes layouts for different experience types, and GOV.UK documents question-page patterns as one solution for particular service tasks. These examples support choosing structure from the user's task, not a rule that every workflow must be sparse or one-question-per-page.

Choose how much to show at once by considering what users need to read, enter, compare, monitor, or repeat. Guided, unfamiliar, or consequential tasks may benefit from clearer grouping and progressive disclosure. Frequent expert work or side-by-side comparison may benefit from denser layouts, provided hierarchy and controls remain understandable. Confirm the choice with the actual task and users when evidence is available; do not equate visual emptiness with simplicity or density with efficiency.

### Type and color communicate roles

**UX guidance:** distinguish information by importance and function. Define text roles before choosing values; check the real language, content, and available width. Long passages and short labels have different reading needs. Do not impose a universal line length, line-height ratio, font-size count, or type scale without a source that applies to the target context.

**Design-system examples:** Material and other systems use semantic roles to connect colors with purposes (such as a surface, an action, or text placed on a surface). This is a useful model for naming and checking relationships. Exact role names, palettes, pairings, and tokens belong to their system; use the project palette when one exists, and check contrast and non-color cues using the accessibility reference.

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
- Treat values or type scales from a design system as examples from that system. Check them against the project's existing stack, fonts, content, and responsive requirements before recommending them.

Review by checking whether headings, body text, labels, and data are distinguishable by role in the actual content and language. Do not impose a fixed number of typefaces, sizes, or a line-length target when the project or content calls for something else.

### Color and states

- Give colors clear jobs in the interface, such as brand emphasis, action, surface, supporting text, or status. Use the project's approved palette when available; otherwise label a proposed palette and explain its fit.
- Keep meaning and interaction clear when color is removed or hard to distinguish. Follow [responsive-accessibility.md](responsive-accessibility.md) for contrast, focus, target size, and other accessibility checks; do not duplicate its thresholds here.
- Use interactive and status colors consistently across related components. Do not assume every project needs one accent color or a particular light/dark mode.

Review whether color reinforces the hierarchy and whether meaning remains understandable without color alone. Use the project's accessibility checks for contrast and non-color cues.

### Images, icons, and motion

- Decide whether an image communicates content, supports a task, or is decorative. Choose it because it serves that purpose, not to fill empty space.
- Use real project assets when available. Mark placeholders clearly. Do not present generated imagery, sample records, or a visual reference as evidence of a real product, user, or capability.
- Keep icons coherent with the project's existing icon family and usage. Use labels or other context when an icon alone could be ambiguous.
- Use motion when it clarifies a state change, response, or meaningful transition. Treat decorative motion as an optional design choice and account for the project's motion and accessibility requirements.

### Consistency and distinctiveness

- Reuse the same visual treatment for the same purpose across related screens and states. Let layout and density vary when the task or content calls for it.
- Treat common AI-generated patterns as review signals, not banned components. Repeated cards, arbitrary gradients, decorative labels, excessive pills, or identical page structures are problems when they lack a product reason or weaken hierarchy.
- A direction should be recognizable and meaningfully different from its alternatives. Compare relevant dimensions using the prototype difference check below; do not force every dimension to change when project constraints already fix it.

### Prototype difference check

Before showing three or four directions, compare each pair in a small matrix. Use only dimensions relevant to the screen:

| Direction | Layout | Density | Type roles | Color roles | Imagery / motion | Project-fixed dimensions |
|---|---|---|---|---|---|---|
| A |  |  |  |  |  |  |
| B |  |  |  |  |  |  |

As a practical heuristic, a pair should differ in at least two meaningful dimensions, including one structural dimension such as layout, density, or type roles. A difference only in accent color or small decoration is usually too shallow. If project rules constrain most dimensions, explain the constraint and make the remaining available choices meaningfully different. This is a comparison aid, not an owner-approved style rule; the direction cards should make the trade-offs visible.

### Component states

For component design or redesign, identify the states that apply to the component and the requested flow. Consider resting, hover/focus, active/selected, disabled, loading, empty, success, and error where relevant; do not require every state for every component. Show or describe the applicable states and note briefly why an apparently relevant state does not apply. For forms, keep the label, input, help, and validation feedback visually connected. Follow [responsive-accessibility.md](responsive-accessibility.md) for the responsive and accessibility review of those states.

## Direction card

Use a compact card for each proposed direction so the owner can compare them:

```text
Name and status: AI recommendation / owner-approved
Visual thesis:
Why it fits this product, users, and task:
Layout and density:
Typography and color roles:
Imagery, icons, and motion:
Visual artifact: wireframe / rendered prototype / clickable prototype + location or preview
Project-fixed dimensions:
Prototype difference matrix:
Main trade-off:
References and transferable principles:
```

State any unresolved decisions. Never describe a proposal as an existing brand rule, token, or owner preference.

## Review checklist

Answer these questions for the scope actually reviewed. Tie each answer to a screenshot region, state, source, or project rule when available:

- What should the user notice or do first? Does the screen support that priority?
- Are related items grouped clearly, and does the density fit the task?
- Do type roles, color, imagery, and component treatments support the actual content and task?
- Are the proposed directions meaningfully different? If not, are project-fixed dimensions the reason?
- Are existing project rules and owner-approved decisions preserved?

Use the following AI-generated patterns as diagnostic signals, not bans: repeated identical cards where content does not call for them; decorative labels or metadata that add no meaning; a familiar palette/layout combination with no product rationale; and motion repeated without helping the interaction. For each signal, record **justified**, **fixed**, or **not present**. Add other observed patterns when useful; this is not an exhaustive defect list.

Record **what was checked** and **what was not checked**. State whether review used source inspection, a rendered page, screenshots, or measurements. If the rendered UI was not seen, say **visual not verified** and do not give it a visual score. Use [responsive-accessibility.md](responsive-accessibility.md) and [seo-baseline.md](seo-baseline.md) for their respective checks.

## Source roles and limits

Use [taste-and-examples.md](taste-and-examples.md) for the canonical reference-inspection process, source register, and reference status. None of those sources defines this owner's taste or a universal token set.
