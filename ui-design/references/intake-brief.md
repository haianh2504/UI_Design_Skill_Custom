Open this file when starting any UI planning, design, implementation, redesign, component, or review task; use it to extract known inputs, gate missing required information, and keep assumptions and conflicts explicit.

# UI Design and Frontend Intake Brief

Open this file before planning, prototyping, implementing, redesigning, or auditing a frontend task.

## Purpose

Collect only the information needed for the requested task. First inspect the repository, source documents, screenshots, and references already supplied. Do not ask the owner to repeat information that is available in those materials.

The skill uses two context sources:

- **Project context:** source documents and UI-specific context derived from them, such as routes, pages, user flows, API/data relationships, constraints, and implementation notes.
- **Design context:** the skill's design references and knowledge, plus any project-specific screenshots or references supplied by the owner.

The owner does not need to arrive with a complete visual direction or design system. Use the project rules and product requirements to resolve routine choices; propose directions when they leave a material visual choice open or when the owner asks, label them as recommendations, and let the owner choose before substantial implementation.

## Required inputs

Infer each field from the request and project materials where possible. Ask only for required information that remains unavailable.

| Field | What to establish | When required |
|---|---|---|
| Task and target | What should be designed, built, redesigned, or reviewed; identify the screen, flow, component, or frontend scope | Every task |
| Product purpose and users | What the product/screen is for and who uses it | Every task, from source context when available |
| Main user goal | The primary action or outcome the screen/flow should support | Every screen or flow |
| Platform | Web, mobile web, iOS, Android, desktop, or a stated combination | Every visual design or implementation task; inspect the project first |
| Frontend source and stack | Repository/location, framework, styling approach, and component library if present | Required for code changes; inspect repository before asking |
| Authoritative project context | Available README, BRD/PRD, use cases, API contract, seed data, existing UI context files, and current frontend source | Required for project-based planning or implementation; use what exists, distinguish each source's authority, and identify missing sources |
| Current UI evidence | Screenshot, route, or source location for the existing interface | Required for redesign, component improvement, or audit of an existing UI |

For a broad task such as building the full frontend, identify the intended page/route scope and the project's current frontend state before planning. Do not infer a product decision from a technical document when that document does not specify it.

## Baseline quality goals

Responsive behavior and SEO are default goals for UI work; do not ask whether the owner wants them.

- Open `references/responsive-accessibility.md` when planning or reviewing responsive behavior or accessibility.
- Open `references/seo-baseline.md` when the page is public/indexable or the requested review includes SEO. Confirm the route's visibility and indexing intent from project context before applying page-level SEO rules.

- Design and implement every screen and component to work across relevant viewport sizes. Inspect the existing responsive rules and supported devices first. If project-specific breakpoints or browser targets are unavailable, propose them as recommendations and identify them as such.
- Determine SEO applicability in every task from project evidence. For public, indexable pages, include applicable search requirements in the design and implementation, such as semantic structure, page metadata, and indexing behavior supported by the project stack. For private/admin screens or isolated components where search indexing does not apply, note that SEO is not applicable to that surface and preserve any relevant parent-page considerations.
- Ask only for SEO-specific requirements or constraints that cannot be inferred from the project context and could materially change the result. Do not block work merely because the owner has not supplied SEO preferences.

## Important inputs

Use available values; if an important value is missing, proceed with a clearly labeled assumption or recommendation.

- Brand constraints, required copy, logo, and assets.
- Non-standard responsive targets or supported browser/device requirements beyond the responsive baseline.
- Accessibility requirements beyond the baseline.
- Page-specific SEO constraints not discoverable from the project (for example, indexing restrictions, locale, or metadata requirements).
- Motion preferences, localization, and content/data examples.
- When typeface choice or pairing is in scope, the content languages/scripts and representative text with relevant diacritics, numerals, or data; ask only if these are material and still unclear from project sources.
- Owner-provided good/avoid visual references and design preferences. These are helpful but not required; when absent, derive and label recommendations from project context. Ask the owner to choose directions only when a material choice remains unresolved or the owner asks to explore.

## Optional inputs

- Preferred fonts, colors, density, whitespace, component styles, or animation references.
- Existing design tokens or component guidelines.
- Analytics, user feedback, and known usability problems.
- A preference for a particular prototype format when multiple formats are practical.

## Ask rules

1. Extract answers from the current request and project materials first.
2. Do not present this brief as a form the owner must complete. If required information remains missing after inspecting the request, repository, and supplied materials, pause the dependent work and ask up to five concise, grouped questions in one message. Ask only about missing fields; do not ask questions whose answers are already in the sources.
3. If source documents conflict, identify the conflicting statements and their sources. For a document-analysis request, propose three resolution paths. Do not silently choose a product or API decision.
4. For an audit-only request, return evidence-based findings and three resolution paths; wait for the owner's choice before editing.
5. Apply the skill's controlling direction-gate test. A new screen/flow or substantial redesign does not trigger the gate by itself when project rules and product requirements determine the composition. When layout/component choices remain open, show at least five materially distinct options in comparable grayscale/low-color wireframes and wait for selection; do not show palettes yet. After selection, show every viable, topic-fit palette on the same structure—normally six or more, with no arbitrary cap—and wait again before substantial implementation. If fewer than six palettes pass fit, distinctness, brand, semantic-role, and contrast checks, show all that pass and explain why more were excluded; never manufacture duplicates. Small, explicitly requested tweaks can proceed directly. Do not ask for palette preferences before the structure is selected unless the owner already supplied brand constraints that bound the later palette stage.
6. After an implementation task, review the changed frontend against the approved context, fix in-scope issues, and report which checks actually ran.
7. Treat responsive behavior as a default requirement. Treat SEO as a default quality goal and apply concrete SEO requirements whenever the UI is public and indexable; for surfaces where indexing does not apply, state that clearly rather than omitting SEO consideration silently.

## Conditional question templates

Use these only for information that remains unknown after source inspection. Ask applicable questions together, up to five total; omit inapplicable questions.

1. **Task and scope:** “Which UI area should I handle, and what result do you want? If the scope is not clear from your request, name the pages, routes, or components.”
2. **Users and goal:** “The project materials do not identify the primary user or their goal for this UI. Who is it for, and what should that user be able to accomplish?”
3. **Platform and repository:** “Which platform should this UI support? If frontend code changes are requested and I cannot access the repository, where is the frontend source?”
4. **Existing UI evidence:** “For this redesign, component improvement, or review, which route, screenshot, or source file shows the current UI?” Ask only for existing-UI tasks when repository inspection cannot locate it.
5. **Project-specific constraints:** “Are there any must-follow brand, content, responsive, accessibility, or SEO constraints that are not documented in the project?” Responsive and SEO remain baseline goals even when no extra constraints are supplied.

Visual references and taste preferences are optional. If they are absent, do not ask the owner to invent them; derive and label recommendations from project context, and present directions only when the controlling gate test says a material choice remains unresolved or the owner asks to explore.

## No-invention rules

- Never present an AI design recommendation as an existing project token, brand rule, or owner preference.
- Do not invent product behavior, user facts, requirements, API fields, seed data, prices, analytics, or technical limits.
- Design values such as fonts, colors, type sizes, spacing, and motion may be proposed from the design context. Label proposals as proposals, explain their fit, and get the required approval before implementation.
- If a fact is absent from the source context, say it is unspecified and ask or present clearly labeled alternatives.
- Do not claim a build, accessibility check, responsive check, SEO check, browser review, or other verification passed unless it was actually performed.

## Brief summary template

```text
Task / mode:
Product and target users:
Primary user goal:
Platform:
Frontend repository and stack:
Authoritative source documents:
Existing UI evidence (redesign/review only):
Brand, non-standard responsive, accessibility, or page-specific SEO constraints:
Requested output:
Known conflicts or unresolved decisions:
```

Fill this summary from available evidence. Leave unavailable fields as `Unspecified` and apply the ask rules above.
