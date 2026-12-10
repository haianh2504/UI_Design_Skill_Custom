---
name: frontend-engineering
description: >-
  Build, maintain, and review frontend application architecture and runtime behavior, including rendering performance, data mutations, large lists, and technical SEO. Use when a task concerns frontend code structure, performance diagnosis, optimistic updates, virtualization, or rendering/indexing behavior. For visual direction and page/component design, use ui-design; use both when a task needs design and engineering decisions. Does not change backend contracts or deploy applications.
---

# Frontend Engineering

Use this skill for implementation and review of frontend systems: code structure, rendering and data flow, performance, resilient interaction states, large collections, and technical SEO. Work within the current repository, framework, product contracts, and user request. Make recommendations proportional to measured problems and actual requirements.

## Boundary with `ui-design`

- Use `ui-design` for product context, visual hierarchy, art direction, design tokens, responsive presentation, and accessible interaction design.
- Use this skill for frontend architecture, state/data flow, runtime behavior, rendering performance, technical indexing behavior, and code-level implementation quality.
- Use both when a feature needs both sets of decisions. Carry forward the approved design and behavior context; do not reopen settled visual choices or duplicate design review.
- This skill may implement UI behavior while preserving the established visual system. If the request requires a material visual decision, route that decision through `ui-design` before substantial implementation.
- Read backend-facing documents and API types only to understand the existing contract. Do not modify backend, schema, API contracts, or seed data unless the user separately asks for that work.

## Choose the work mode

| Mode | Use when | Main result |
|---|---|---|
| Frontend system map | The user asks how an existing frontend is structured or where a capability belongs | Source-grounded map of routes, rendering boundaries, state/data ownership, shared systems, and concrete constraints |
| Feature implementation | The user requests a frontend feature or behavior change | Scoped implementation that follows existing architecture and contracts, with relevant states and recovery behavior |
| Performance diagnosis | The user reports slowness, excessive rendering, large bundles, or poor loading responsiveness | Evidence for the bottleneck, a prioritized fix, and comparable before/after measurements when available |
| Technical SEO review | The user requests SEO implementation/review or rendering/indexing behavior is in scope | Route-level technical findings and changes grounded in actual rendering and indexing intent |
| Engineering review | The user requests architecture, maintainability, reliability, or code review | Findings ordered by impact with source evidence and concrete resolution paths |

For a pure UI design task, stay with `ui-design`. Do not turn a small feature into a broad architecture rewrite.

## Inspect before changing code

1. Read the request, repository guidance, package manifest and lockfile, framework version, scripts, routes, and relevant source. Inspect the closest existing feature, component, API client, query/cache layer, and state ownership.
2. Identify rendering boundaries (server/client or equivalent), data-fetching and mutation conventions, error/loading handling, test/build/lint commands, and any performance or SEO requirements already recorded.
3. Trace user-visible behavior to product and API sources. Preserve response shapes, authentication, cache invalidation rules, and established accessibility semantics; report conflicts instead of silently inventing a contract.
4. State a concrete hypothesis before a performance change. Use browser traces, framework profiling, bundle analysis, or existing telemetry where available. If no measurement is available, label the hypothesis and choose a low-risk, reversible change.
5. Prefer the smallest change that addresses the observed issue. Reuse installed dependencies and established patterns. Do not add a library, caching layer, client boundary, or abstraction without a demonstrated need.

## Load only the relevant engineering reference

- For slow rendering, rerender reports, bundle/loading cost, or performance review, read [rendering-performance.md](references/rendering-performance.md).
- For mutations, query/cache behavior, optimistic feedback, rollback, retries, or request races, read [data-mutations.md](references/data-mutations.md).
- For large, paged, or virtualized collections, read [large-collections.md](references/large-collections.md).
- For crawler access, rendering/indexing, technical metadata, canonical URLs, structured data, robots directives, or sitemaps, read [technical-seo.md](references/technical-seo.md). `ui-design` retains page-level content hierarchy, semantic presentation, and visual SEO review; do not duplicate those design checks here.

## Engineering principles

- Keep server state, URL state, form state, and transient presentation state in the smallest appropriate owner. Avoid mirroring the same value across stores unless the synchronization rule is explicit.
- Respect framework semantics and the project's versions. Verify current framework/library behavior in authoritative documentation when it is version-sensitive or uncertain.
- Preserve useful loading, empty, partial, success, failure, retry, and stale-data behavior for the requested flow. Do not add states that the product does not need.
- Treat accessibility and responsive behavior as part of runtime correctness when code changes affect focus, DOM order, navigation, or layout. Coordinate visual decisions with `ui-design`.
- Do not claim speed, SEO, or reliability improved without evidence appropriate to the claim. Separate source inspection, local measurements, automated checks, and live search-engine evidence.

## Verification and reporting

Use existing project checks that fit the task and the user's request. Do not add or run tests merely to satisfy this skill when the user did not ask for verification. For performance work, use the same route, data shape, device/CPU conditions, and interaction before and after where possible; report unavailable or noisy measurements. For technical SEO, distinguish source/rendered-output inspection from crawler or search-console evidence.

Report:

- Files/routes and behavior changed or reviewed.
- Root cause or engineering hypothesis and the evidence supporting it.
- Relevant rendering, state/cache, and contract decisions.
- Checks and measurements actually performed, with conditions and limits.
- Remaining risks, unresolved contract decisions, or follow-up work.

## Self-check

- [ ] Did I inspect the actual stack, versions, architecture, and relevant source before proposing a system change?
- [ ] Did I identify a real user or runtime problem rather than optimize by habit?
- [ ] Did I preserve existing product/API contracts and state ownership?
- [ ] Are pending, error, recovery, focus, and accessibility behaviors coherent for the changed flow?
- [ ] Did I keep design work with `ui-design` and avoid broadening the requested scope?
- [ ] Are performance and SEO claims limited to evidence actually collected?
