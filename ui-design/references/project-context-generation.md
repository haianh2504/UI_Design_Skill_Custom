Open this file when analyzing business/project sources to create or update frontend UI/UX context files; use it to trace requirements, APIs, and seed records into actionable frontend documentation.

# Project Context and Frontend Documentation

## Source intake and authority

Inspect the project before asking the owner for files or facts. Search for common names and case variants, including `README.md`, BRD/PRD, `USE_CASES.md` or `use_cases.md`, `API_CONTRACT.md` or `api_contract.md`, `SEED_DATA.md` or `seed_data.md`, existing UI documents, and the current frontend source. Follow repository conventions for where files live.

Use each source for the facts it can establish:

- README and BRD/PRD: product purpose, users, constraints, platform, and stated business goals.
- Use cases: actor goals, triggers, preconditions, and expected outcomes.
- API contract: endpoint, method, auth, request, response, errors, pagination, and other documented integration behavior.
- Seed data: realistic existing records, value shapes, relationships, and examples for UI content and states. Seed data is evidence; it does not authorize changing the seed or database.
- Frontend source: implemented routes, components, stack, current interactions, and existing design conventions.

Record the actual file paths and distinguish source-backed facts, derived mappings, recommendations, assumptions, and unresolved decisions. If sources conflict, cite both, explain the frontend impact, and provide three resolution paths. Do not invent business rules, endpoints, fields, records, or page behavior.

## Build a traceable frontend map

For each applicable use case, connect:

`role and goal → workflow → page/route → user action and UI state → API operation/data → representative seed record → visible result`

Not every link will exist in every project. Mark missing or undocumented links as open decisions instead of filling them with guesses. Preserve API status/error semantics and map them to UI states only when the contract or product source supports that mapping.

## Create or update the right documentation package

When the owner asks for a UI context/document package, create or update files in the repository's established documentation location. Reuse existing files and conventions; do not create duplicate inventories. Produce only the artifacts that match the requested scope:

| Artifact | Suggested structure | Detail to include |
|---|---|---|
| `README_UI.md` | One entry-point file | Source inventory and authority; product/users; route and workflow index; links to the detailed layout, component, and roadmap packages; conflicts and open decisions |
| `ui_layout_spec/` | `README.md` index plus one file per page/route or cohesive flow under `pages/` | Per page: user/goal, entry and navigation, information hierarchy, regions and component placement, content/data examples, UI states, responsive behavior, accessibility, applicable SEO, source traceability, and unresolved decisions |
| `UI_COMPONENTS_SPEC/` | `README.md` index, `foundations.md`, and one file per applicable reusable component under `components/` (optional category folders for a large library) | Foundations: sourced or proposed tokens and visual rules. Per component: purpose, anatomy, visual hierarchy, variants, sizing, interaction, applicable states, responsive behavior, accessibility, content/data constraints, composition examples, and source/decision status. For React/TypeScript projects, follow [react-typescript-components.md](react-typescript-components.md). |
| `roadmap_frontend_implementation/` | `README.md` index plus one file per milestone under `milestones/` | Milestone order and dependencies; each milestone's goal, scope, source traceability, prerequisites, concrete deliverables/files, acceptance criteria, relevant API/data/seed usage, verification, and handoff prompt when useful |

For a broad request to prepare a detailed, build-ready UI/UX context for a full frontend, default to creating all four packages above: the `README_UI.md` entry point, per-page layout files, component foundations and specs, and per-milestone roadmap files. Derive page, component, and milestone boundaries from the project; do not force a generic fixed list or arbitrary number. For a narrow request, create only the relevant artifacts. If an existing flat `ui_layout_spec.md` or `roadmap_frontend_implementation.md` is present, preserve its information while organizing it into the detailed package and make the index link to the resulting child files; do not silently discard source content.

### Component design is a first-class deliverable

Do not treat a component list or a checklist of states as a complete component specification. Derive reusable components from repeated UI needs in the use cases and current interface, then document each component's structure, visual roles, variants, behavior, content/data needs, and relevant states. Include interaction and composition examples that show how components work together in real pages. Keep existing system rules separate from proposed design decisions, and do not invent a project-wide token system when none exists. Create only components supported by the product workflows; a component catalog is not a request to implement every component in code.

Each index and child document should name its purpose and link claims to source paths and sections where practical. Label derived decisions and AI recommendations; keep unresolved decisions visible. Avoid copying entire business/API documents into UI files. Keep the entry point concise and put page-, component-, and milestone-level detail in the corresponding child files.

## Use seed data instead of unnecessary mock data

- When seed data is available, use representative existing records and relationships to ground tables, cards, forms, detail views, filters, and prototypes. Cite the seed source in the generated UI document.
- Do not fabricate mock records that duplicate available seed data. Do not edit, regenerate, or treat seed data as permission to change database behavior.
- If seed data does not cover a needed UI condition, record the missing condition. Use a synthetic example only when needed to explain a shape or edge case, and label it clearly as illustrative rather than project data.
- Do not expose credentials, secrets, or sensitive personal data in generated docs or prototypes. Use non-sensitive fields or redact values while retaining the documented shape.

## Completion check

Before handing off, verify that:

- Each generated file serves a requested or necessary frontend purpose, is indexed from its package README, and follows repository naming/location conventions.
- Detailed page, component, and milestone content lives in child files rather than being compressed into an overview document.
- The page/flow/API/data mappings can be traced to the source inventory.
- Seed examples are real source examples or explicitly labeled illustrations.
- Conflicts, missing information, recommendations, and project facts are clearly distinguished.
- No backend, API, schema, or seed source was changed as part of document generation.

Report the files created or updated, sources inspected, mappings established, unresolved decisions, and any source categories that were unavailable.
