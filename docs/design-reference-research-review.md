# UI design reference research and prototype review

**Reviewed:** 2026-12-10
**Scope:** Verify current source guidance, record Muse's input, apply selected principles to the UI design references, and exercise the resulting prototype directions. The examples and prototype are research studies, not product approval.

## Sources checked

- [W3C WCAG 2.2, Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): normal text requires 4.5:1 and large text 3:1; ratios are not rounded up. This criterion is not a complete accessibility review.
- [Material 3 color roles](https://m3.material.io/styles/color/roles): semantic foreground and container roles, including `on` roles for foreground content; its role guidance and contrast claims are kept distinct from WCAG text-conformance thresholds. Same-purpose surface regions should retain their role meaning as layout changes.
- [Nielsen Norman Group, Visual Hierarchy in UX](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/): hierarchy can be expressed through contrast, scale, and grouping. The squint/blur check is a qualitative review prompt; numeric suggestions are heuristics, not pass/fail thresholds.
- Three Dribbble shots were visually inspected as portfolio inspiration: [language learning dashboard](https://dribbble.com/shots/26946131-Language-Learning-Dashboard), [Wonderkids education landing page](https://dribbble.com/shots/24948322-Wonderkids-Education-Landing-Page-UI-Kit), and [SaaS analytics dashboard](https://dribbble.com/shots/27663724-SaaS-Analytics-Platform-Dashboard). Their layouts provide visual examples only, not evidence of usability, accessibility, or product outcomes.
- Muse's research supplied the source leads and suggested paired semantic roles, stable surface-region meaning across breakpoints, and a hierarchy squint check. I verified those points against the cited primary/reference pages and kept the limits above. Muse's more prescriptive suggestions were not adopted as universal rules.

## Changes made

- `ui-design/references/color-palette-composition.md`: added semantic role pairing guidance and a clear distinction between Material role guidance and WCAG text thresholds.
- `ui-design/references/visual-language.md`: added the hierarchy squint check and source-supported caveats.
- `ui-design/references/visual-pattern-catalog.md`: added guidance to preserve the meaning of surface regions as a layout reflows, presented as an example rather than a mandate.
- `ui-design/references/taste-and-examples.md`: added three inspected candidate examples with visible evidence, possible transfer, trade-offs, and explicit limits on what portfolio pages establish.
- [Research-inspired UI directions](../prototypes/research-inspired-ui-directions.html): created three original studies for a learner home, editorial lesson, and SaaS workspace. Each records its surface/action roles and hierarchy premise and links to the cited references. These are illustrative, not selected product directions.

## Checks performed

- `git diff --check`: passed.
- Python's standard-library HTML parser: prototype parsed successfully.
- Browser interaction: all three study controls switched correctly by click. Keyboard `Home`, `ArrowRight`, and `End` also selected the expected study and updated its pressed state.
- Responsive layout sampling: browser zoom was used to expose CSS viewport widths of 512px and 731px. All three studies stayed within their containing width, and no non-scrollable descendant reported horizontal overflow at either sample. This is a browser CSS-width sample, not testing on physical devices.
- Contrast calculation: checked primary text/action pairs, muted text on card surfaces, selected navigation, status chips, metric deltas, and reference links. Every checked text pair measured at least 4.5:1. This calculation does not cover every visual state, graphical object, focus treatment, or real rendered font weight.
- Resource links in the skill/references and the visual rendering at those sample widths still require a fresh full skill-creator validator run if that validator becomes available. Screen-reader output, device testing, and usability with target learners were not assessed.

## Result

The skill's source-to-design path produced three distinct task-appropriate visual studies and passed the limited parsing, interaction, width, and sampled text-contrast checks above. Treat this as a scoped design application check, not proof of general skill behavior or accessibility conformance. No portfolio engagement metric was used as evidence of design quality.
