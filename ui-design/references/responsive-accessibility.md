Open this file when designing, implementing, or reviewing responsive behavior or accessibility; use its viewport loop, measurable checks, and evidence limits.

# Responsive and Accessibility Baseline

Status: Draft for owner review. This reference combines the owner's proposed visual QA loop with measurable responsive checks and a source-grounded accessibility baseline. It does not claim WCAG conformance from screenshots alone.

## Purpose

Use this file when designing, implementing, or reviewing a responsive web interface. Responsive behavior is a baseline for all UI work. Accessibility is part of the design and review baseline; automated checks and screenshots support, but do not replace, keyboard and assistive-technology review.

## Responsive review loop

This correction loop applies only when implementation or corrections are requested and authorized. For audit-only work, record findings and wait for the user's choice; do not fix or edit.

1. Inspect the relevant project guidance and current implementation. Reuse its viewport targets, design tokens, supported browser/device list, and existing checks where present.
2. After a meaningful batch of UI changes, open the actual page in an available browser and capture the same stable page state at **375 px, 768 px, and 1440 px CSS viewport width**. These are the owner's practical review widths, not WCAG conformance thresholds. Use the available browser automation or browser-control tool; do not require a specific MCP or browser product when an equivalent is available.
3. Inspect every capture at readable scale. Check the primary content and action, navigation, text wrapping, images, controls, dialogs, and the state changed by the task. A screenshot saved to disk is not evidence that it was visually inspected.
4. Record concrete failures, order them by severity, and fix the single highest-severity finding in that iteration. Do not add unrelated polish while a more serious issue remains.
5. Re-capture the affected viewports and inspect the correction plus nearby layout. Repeat until the acceptance criteria pass or **five correction rounds** have been used. After round five, stop and report remaining findings, affected viewports, and any verification limits; do not loop indefinitely.

## Opening and inspecting the real page

- Check for an existing app URL or browser tab before starting a server. If the app is not running, inspect the repository's own setup instructions and scripts; use the established development command only when available and permitted. Do not install dependencies or relax browser/network protections as an improvised workaround.
- Use whichever browser-control capability the host exposes, such as the Codex in-app browser or Chrome, when it is authorized for the target URL. The skill instructions describe the review; they do not create or unlock browser capabilities.
- Open the exact route and state being changed. Set CSS viewport widths explicitly, then capture and inspect the rendered page at each width. For tablet-specific work, inspect the relevant orientation if the tool supports it.
- Combine visual review with simple browser measurements when available. For example, compare document scroll width with viewport width to flag horizontal overflow, and inspect element rectangles as leads for possible overlap. Measurements can produce false positives for intentional scroll areas or layered UI, so confirm the issue against the screenshot and task.
- Exercise the changed interaction, not only the initial screen. Check relevant keyboard and pointer actions and inspect the resulting error, success, or completion state.
- If a browser tool rejects the URL or the local app cannot be reached, stop direct access there. Do not bypass the restriction by changing URL schemes, switching to an alternate browser surface, using raw browser commands, or routing the blocked page through Muse.ai. Ask the user for a screenshot or an authorized HTTP(S) preview. Muse.ai may independently review that user-provided or otherwise authorized evidence only if its own access policy permits. Share only the context files needed for that review (such as the project README/brief, relevant UI and typography references, the exact prototype, and the screenshot or permitted preview); do not share the whole repository by default. If no permitted rendered evidence is available, mark visual checks blocked and report source-only checks separately.

## Measurable responsive acceptance checks

- No unintended page-level horizontal overflow at the three review widths. A code sample, data table, or other genuinely two-dimensional content may use a clearly bounded local scroll region when preserving its structure is necessary; the rest of the page must still reflow. Page-level width alone is not enough: inspect cards, diagrams, and other nested regions for content clipped by fixed sizing or `overflow: hidden`.
- No text, image, control, or focus indicator is clipped, overlaps another element, or becomes unreadable at the tested widths.
- Text wraps without colliding with adjacent content; images retain their intended aspect ratio and do not appear broken or stretched.
- Primary actions remain visible or reachable, distinguishable from neighboring actions, and operable. Where project tokens define spacing and target sizes, use them. Do not invent project tokens to satisfy this check.
- Navigation, columns, dialogs, and content order adapt without hiding required information or making the primary task unavailable. At breakpoints that visually reorder regions with CSS `order`, grid placement, or similar rules, compare the visual sequence with DOM/accessibility-tree and keyboard order; keep the primary task sequence understandable, or document why a difference is intentional.
- Inspect one high-risk state in addition to the default state when the change affects it (for example, validation error, long content, loading, empty, or success). Do not repeat unaffected flows at every viewport without a reason.
- Check reflow at a **320 CSS-pixel equivalent** where assessing WCAG 2.2 Success Criterion 1.4.10. This is a separate accessibility check, not a replacement for the owner's 375/768/1440 review widths. WCAG permits exceptions for content that genuinely requires two-dimensional layout. [W3C: Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)

## Accessibility checks

Use **WCAG 2.2 Level AA as a proposed review target**, subject to owner approval and any applicable project or legal requirements. Do not claim conformance from an automated scan alone.

- **Keyboard:** complete the primary flow using a keyboard; focus order follows the task, focus is visible, and interactive controls can be reached and activated without a pointer.
- **Focus visibility and obstruction:** sticky bars, dialogs, or overlays do not hide the focused control; a visible keyboard focus indicator remains distinguishable.
- **Names and semantics:** controls expose an accessible name and correct role/state; form fields have programmatic labels; headings and landmarks convey page structure. Do not use placeholder text as the only label.
- **Contrast and color:** normal text meets at least **4.5:1** contrast and large text at least **3:1** under WCAG 2.2 SC 1.4.3. Do not use color alone to communicate status, selection, errors, or required action. Check non-text control boundaries and focus indicators against applicable WCAG criteria.
- **Target size and separation:** check WCAG 2.2 SC 2.5.8's minimum target-size rule of **24 × 24 CSS pixels** or a documented exception. Also inspect whether adjacent actions have distinct visual and hit areas; do not interpret the criterion as a universal 44-pixel requirement.
- **Zoom and reflow:** content remains usable when text is enlarged and at the WCAG reflow condition described above; fixed elements do not obscure content or focus.
- **Text spacing:** no content or functionality is lost when users apply the text-spacing adjustments specified by WCAG 2.2 SC 1.4.12. Those values are an override test, not required default typography values. [W3C: Understanding Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
- **Images and media:** informative images have an appropriate text alternative; decorative images do not add redundant announcements. Provide captions or alternatives where the content requires them.
- **Motion:** respect reduced-motion preferences and ensure movement does not carry essential information without another way to perceive it.
- **Automated checks:** use the project's available accessibility checks (for example, axe integration with Playwright) when appropriate. Review every reported issue and record exceptions rather than suppressing broad regions. Automated tools catch common detectable issues but cannot establish accessibility by themselves. [Playwright: Accessibility testing](https://playwright.dev/docs/accessibility-testing)

## Evidence and reporting

For each review, record:

- Browser/tool and viewport widths checked.
- Screenshot paths or other evidence locations for the reviewed states.
- Findings by severity; when authorized corrections are made, the highest-severity finding fixed in each round and the number of rounds used.
- Keyboard and automated accessibility checks actually performed.
- Remaining issues, exceptions, unsupported environments, and anything not verified.

Never report a visual, responsive, or accessibility check as passed unless it was actually performed. Screenshots can show layout problems; they cannot prove keyboard usability or full WCAG conformance.

## Research sources

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C WAI: Understanding SC 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- [W3C WAI: Understanding SC 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
- [Playwright: Accessibility testing](https://playwright.dev/docs/accessibility-testing)
- [Playwright: Screenshots](https://playwright.dev/docs/screenshots)

The browser tool is an implementation choice. Select it from the host's available and authorized capabilities; keep the review procedure usable when screenshots, image inspection, or browser automation are unavailable, and report the resulting limits.
