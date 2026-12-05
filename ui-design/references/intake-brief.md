# UI Design and Frontend Intake Brief

Open this file before planning, prototyping, implementing, redesigning, or auditing a frontend task.

## Purpose

Collect only the information needed for the requested task. First inspect the repository, source documents, screenshots, and references already supplied. Do not ask the owner to repeat information that is available in those materials.

The skill uses two context sources:

- **Project context:** source documents and UI-specific context derived from them, such as routes, pages, user flows, API/data relationships, constraints, and implementation notes.
- **Design context:** the skill's design references and knowledge, plus any project-specific screenshots or references supplied by the owner.

The owner does not need to arrive with a complete visual direction or design system. Propose those from the two context sources, label them as recommendations, and let the owner choose before substantial implementation.

## Required inputs

Infer each field from the request and project materials where possible. Ask only for required information that remains unavailable.

| Field | What to establish | When required |
|---|---|---|
| Task and target | What should be designed, built, redesigned, or reviewed; identify the screen, flow, component, or frontend scope | Every task |
| Product purpose and users | What the product/screen is for and who uses it | Every task, from source context when available |
| Main user goal | The primary action or outcome the screen/flow should support | Every screen or flow |
| Platform | Web, mobile web, iOS, Android, desktop, or a stated combination | Every visual design or implementation task |
| Frontend source and stack | Repository/location, framework, styling approach, and component library if present | Required for code changes; inspect repository before asking |
| Authoritative project context | Available README, BRD/PRD, use cases, API contract, seed data, and relevant existing UI context | Required for project-based planning or implementation; use what exists and identify missing sources |
| Current UI evidence | Screenshot, route, or source location for the existing interface | Required for redesign, component improvement, or audit of an existing UI |

For a broad task such as building the full frontend, identify the intended page/route scope and the project's current frontend state before planning. Do not infer a product decision from a technical document when that document does not specify it.

## Important inputs

Use available values; if an important value is missing, proceed with a clearly labeled assumption or recommendation.

- Brand constraints, required copy, logo, and assets.
- Responsive targets, supported browsers/devices, and accessibility requirements beyond the baseline.
- SEO goals or constraints for the specific pages.
- Motion preferences, localization, and content/data examples.
- Owner-provided good/avoid visual references. These are helpful but not required because the skill maintains its own design context.

## Optional inputs

- Preferred fonts, colors, density, whitespace, component styles, or animation references.
- Existing design tokens or component guidelines.
- Analytics, user feedback, and known usability problems.
- A preference for a particular prototype format when multiple formats are practical.

## Ask rules

1. Extract answers from the current request and project materials first.
2. If required information remains missing, pause the dependent work and ask up to five concise, grouped questions in one message. Ask only about missing fields.
3. If source documents conflict, identify the conflicting statements and their sources. For a document-analysis request, propose three resolution paths. Do not silently choose a product or API decision.
4. For an audit-only request, return evidence-based findings and three resolution paths; wait for the owner's choice before editing.
5. For a new screen/flow or substantial redesign, show three or four visually distinguishable prototype directions and wait for the owner's selection before coding. Small, explicitly requested tweaks can proceed directly.
6. After an implementation task, review the changed frontend against the approved context, fix in-scope issues, and report which checks actually ran.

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
Brand, responsive, accessibility, or SEO constraints:
Requested output:
Known conflicts or unresolved decisions:
```

Fill this summary from available evidence. Leave unavailable fields as `Unspecified` and apply the ask rules above.
