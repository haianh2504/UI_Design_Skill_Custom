# Palette Variety and Prototype Research

Draft for owner review · Research date: 2026-12-11. This note records the Muse collaboration, directly inspected portfolio examples, facts versus design inferences, and the self-review criteria used for the five-direction demonstration. Engagement figures are observations from the Dribbble search listings on this date; they are not evidence of usability, accessibility, conversion, or product success. No new global palette or visual style is owner-approved by this research.

## Owner clarification — 2026-12-12

The owner clarified that “more than five” means the skill should present **all** palettes the AI judges suitable for the specific project and selected structure. The current gate therefore aims for six or more viable palettes, has no arbitrary presentation cap, and allows grouping for readability only if every candidate remains individually selectable. If fewer than six survive project-fit, distinctness, approved-token, semantic-role, and contrast checks, present all that pass and explain the constraints. This updates the earlier “at least five palettes” wording recorded below; it does not imply showing every possible palette family by default or manufacturing weak variants.

## Owner-requested staged workflow update — 2026-12-12

The owner requested a sequential exploration process: (1) propose at least five layout/component directions first, then stop for a choice; (2) after selection, propose at least five topic-fit palette directions applied to that exact structure, then stop for a palette choice before implementation. The layout/component and palette stages must not be collapsed into one comparison.

The earlier [`five-ui-directions.html`](../prototypes/five-ui-directions.html) remains an illustrative product UI created with the skill, not a depiction of the skill's own interface. It varies layout and palette at once and therefore documents the earlier combined-comparison iteration; it does not model the newly requested sequence.

### Muse cross-review

Muse judged the sequential gates implementable and said they reduce the risk that palette changes disguise repeated structures. It flagged ambiguity in “at least five,” distinctness, and when existing constraints settle a stage. Integrated safeguards:

- Viability takes precedence over count. Never pad with duplicates, straw men, inaccessible candidates, or choices that violate constraints. If fewer than five viable candidates remain, show them, explain which constraint eliminated the rest, and ask whether to relax a named constraint or proceed with fewer.
- A gate is settled only by an approved, current project source. Cite it, list the decisions it resolves and what remains open; an existing implementation or brand color alone does not establish approval or resolve semantic states/contrast.
- Freeze hierarchy, reading order, navigation, component placement/anatomy, interaction flow, and responsive order during palette comparison. If palette application needs a structural change, reopen layout selection.
- Keep accessibility, keyboard/focus order, content parity, responsive behavior, and implementation/reuse cost visible in the layout comparison. For palettes, vary at least two substantive axes and check actual color roles/pairs on the selected structure.
- A layout-only request ends after layout selection; palette-only work uses the approved current structure. Silence is not approval. Palette selection does not implicitly approve typography, imagery, iconography, shape, or motion that remains a material open decision.

These are recommendations for this skill's workflow, not universal design laws. Muse reviewed the workflow summary and wording, not an interactive prototype of the two-gate process.

### Owner clarification on color guidance — 2026-12-12

The owner clarified that the desired change belongs in the skill's general palette-selection rules, not as a one-off palette added to the staged prototype. The prototype's Expressive Violet option was restored after the earlier misinterpretation. The general skill now prioritizes approved project palette/tokens and contextual fit, then asks the designer to consider one distinct detail-accent role where it fits: use it consistently on small purposeful details to add contrast, check the actual pairs, and avoid assigning it to semantic states by convenience. Do not force a new hue against approved constraints.

## Muse collaboration

Muse recommended improving the direction-generation method rather than merely adding more swatch combinations. It proposed varying composition and reading path, interaction model, information density, typography and imagery, surface model, and palette character. It also recommended asking for four or five directions only when exploration is requested or a meaningful decision is open, and offering fewer when project evidence makes additional directions artificial.

Muse's palette framework starts with these axes before choosing hex values:

- temperature and neutral undertone;
- lightness/value and chroma;
- surface model and layering;
- allocation of primary and counterpoint accents;
- separation of semantic status roles;
- separate categorical/sequential data colors when charts need them.

Suggested candidate families include warm paper, cool mineral, botanical/earthy, expressive violet/citrus, dark nocturne, civic high-clarity, photo-first commerce, monochrome, and mixed editorial. They are exploration prompts, not defaults or a requirement that every palette contain a complementary accent.

For a fair prototype set, Muse advised holding the user's task, core content, viewport, and critical states comparable, while changing at least three relevant dimensions, including composition or interaction. Palette-swap, grayscale, and thumbnail checks help reveal whether directions actually differ. Likes and views can be recorded as a signal of portfolio attention, not as quality evidence.

Muse also surfaced popular Behance candidates (Cargo TMS and Talkie Learning) and additional Dribbble candidates. The Behance pages required a CAPTCHA in this browser and no engagement figures from them are included. Unverified Muse-reported Dribbble counts were omitted unless independently observed in a Dribbble search listing below.

## Directly inspected portfolio candidates

All engagement counters below were visible on Dribbble result listings on 2026-12-11. The linked shot pages were opened for inspection, and the visual notes are limited to the visible portfolio images, page text, or palette metadata. They are not audits of released products.

### Mondly learning dashboard — Outcrowd

- **URL:** [Dribbble shot](https://dribbble.com/shots/23949154-Mondly-UX-UI-Dashboard-Design-for-Language-Learning-Platform)
- **Observed listing engagement:** 1.1k likes and 499k views (Dribbble search listing, 2026-12-11).
- **Visible evidence:** a light dashboard with progress metrics, a featured personalized lesson, course progress, points/badges, and a prominent continue-learning action; the creator describes personalized paths and gamification.
- **Design inference:** group course progress and rewards as supporting information while leaving one lesson action visually prominent.
- **Trade-off and limit:** gamification modules may compete with the next lesson. This is a portfolio concept; no product use, accessibility, or outcome was checked.
- **Do not copy:** identity, motif, exact screen arrangement, or implied performance.

### Finance Dashboard & Mobile Banking App — Nixtio

- **URL:** [Dribbble shot](https://dribbble.com/shots/27608522-Finance-Dashboard-Mobile-Banking-App-UI-Design)
- **Observed listing engagement:** 496 likes and 92.4k views (Dribbble search listing, 2026-12-11).
- **Visible page evidence:** the shot is titled as a finance/mobile banking dashboard. The page description mentions accounts, transactions, analytics, and insights; its palette metadata lists `#C62907`, `#190202`, `#640503`, `#F9F8F8`, `#E18F69`, `#D3B09C`, and `#5E5751`.
- **Design inference:** an earthy red and warm-neutral set can be a direction distinct from the usual blue finance palette, but the values still need role assignment and contrast checks in the actual interface.
- **Trade-off and limit:** the listing and palette metadata do not establish how the colors map to actions, status, or readable content, nor whether it is a shipped product.
- **Do not copy:** the portfolio palette as a ready-made token set or assume red is appropriate for financial status/action semantics.

### E-commerce App Design — Anastasia Golovko / Tino

- **URL:** [Dribbble shot](https://dribbble.com/shots/25613513-Ecommerce-App-Design)
- **Observed listing engagement:** 705 likes and 293k views (Dribbble search listing, 2026-12-11).
- **Visible evidence:** a product-first mobile shopping composition with product imagery and a dark green/light neutral palette with vivid lime accents; the page lists palette metadata including `#070D05`, `#E6E6E5`, `#324924`, `#A1A69E`, `#5C5F57`, `#20FC00`, `#B68140`, and `#4DA834`.
- **Design inference:** product imagery can carry much of the color while a restrained shell supports scanning; vivid accents should be tested against product photos so they do not compete with the item.
- **Trade-off and limit:** the lime accents and bright product areas compete in the shown composition; actual purchase behavior, responsive details, and contrast were not tested.
- **Do not copy:** brand, product imagery, exact layout, or assign roles to colors based on palette metadata alone.

### Dark Minimalist Editorial Portfolio — LAIN UI/UX

- **URL:** [Dribbble shot](https://dribbble.com/shots/27550614-EM-Dark-Minimalist-Editorial-Personal-Portfolio-Website-Design)
- **Observed listing engagement:** 147 likes and 110k views (Dribbble search listing, 2026-12-11).
- **Visible evidence:** a dark portfolio image with large asymmetric typography, portrait imagery, and stacked project modules. Palette metadata includes `#040505`, `#3F433E`, `#9B9E9C`, `#F1F1EF`, and `#7C817C`.
- **Design inference:** editorial hierarchy and image/typography balance can create a distinct art direction without increasing component decoration.
- **Trade-off and limit:** dark text/surface combinations and long-form scan order need separate contrast, readability, and mobile checks. A portfolio image proves none of these.
- **Do not copy:** the specific type treatment, portrait, layout, or use dark mode in unrelated products by default.

## Prototype set and acceptance checks

[`../prototypes/five-ui-directions.html`](../prototypes/five-ui-directions.html) presents five illustrative directions for one language-learning check. Each keeps the same A2 Saturday-hike invitation, prompt, three answer choices, radio input, check-answer action, feedback rule, completion action, and unit step. The directions vary in composition/reading path, information grouping, density, type character, surface model, and palette strategy.

Muse's independent review found the first draft promising but only conditionally distinct and not fully fair: the reading/annotation, speaking, progress journey, and social response concepts changed the product activity as well as appearance. In response, the prototype now locks the primary learning objective, starting step, input method, success criterion, feedback, and next action. It also separates the tabbed review harness from the simulated learning surface. This is a concrete example of the value of the task-invariant rule. Muse reviewed the concept summary, not the rendered artifact, so browser and keyboard findings below remain Codex's checks rather than Muse-verified facts.

The skill's four-to-five direction gate applies when the owner requests exploration or a material visual choice remains unresolved. It does not require five options for a small edit or a decision already settled by project constraints. Color-only comparison is a distinct activity: hold layout and content fixed and label those as palette studies.

Self-review checklist for prototype sets:

1. Confirm all alternatives solve the same named user task and retain the objective, starting state, input, content amount, success criterion, feedback/completion, viewport assumptions, and critical states.
2. Confirm each direction differs across at least three relevant dimensions, including composition or interaction; reject mere color swaps as full prototype options.
3. Label audience/task fit, palette strategy, structural signature, and one real trade-off for every option.
4. Test the page at desktop and narrow widths, keyboard focus/navigation, and representative contrast pairs; document scope and limitations.
5. Treat portfolio engagement as visibility only and keep owner approval separate from research examples.

## Self-review performed

- **Muse concept critique:** identified task-model mixing in the first draft and a potentially weak Quiet Focus/Study Circle pair. The social-response activity was removed; each option now uses the same one-question single-select task. In a follow-up summary review, Muse agreed that this resolves the fairness concern and called out radio/feedback state isolation as the remaining check. Muse saw summaries only, not the rendered page.
- **Rendered desktop review:** all five panels were opened in the browser at the current desktop viewport. Their composition, density, and surface/palette character are visibly distinct; the live screenshot and DOM showed the same prompt and answer options across panels.
- **Interaction review:** keyboard ArrowRight switches tabs and updates the selected panel; selecting the correct response enables Continue and announces feedback. I selected the correct answer on Quiet Focus, switched to Field Notes, verified its radio and feedback state remained untouched, then switched back and verified Quiet Focus retained its independent answer and feedback. Each cloned radio group receives a panel-specific name, each feedback/continue state belongs to its own quiz, and inactive panels use the `hidden` attribute; the browser accessibility tree exposed only the active panel. Other choices and incorrect-answer behavior have explicit feedback code but were not manually exercised. The tabs follow a roving-tabindex pattern with Left/Right/Home/End handlers.
- **Representative contrast calculations:** CSS text/palette pairs were calculated with the WCAG relative-luminance formula. Secondary text versus main canvas and white button text versus action fill measured: Quiet Focus 4.97:1 / 6.35:1; Field Notes 5.00:1 / 5.74:1; Learning Path 5.07:1 / 6.86:1; Night Studio 8.70:1 / 14.20:1; Soft Canvas 5.23:1 / 6.82:1. These sample pairs clear WCAG AA text thresholds for normal text, but are not a complete contrast matrix or conformance audit. Other states, adjacent non-text contrast, browser zoom, screen readers, and responsive rendered views remain unchecked.
- **Source and markup checks:** `git diff --check` passed; an HTMLParser check found unique IDs, five linked tab/panel pairs, and five direction panels. The server returned HTTP 200 and the browser accessibility tree exposed the quiz fieldset, radio labels, buttons, and panel names. The mobile breakpoints are present in CSS but were not visually inspected at a narrow viewport.
