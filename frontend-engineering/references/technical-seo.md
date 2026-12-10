# Technical SEO and rendering

Open this reference when technical implementation of crawler access, indexing directives, rendering, route metadata, canonical URLs, structured data, or sitemaps is requested. For page hierarchy, visible content, semantic presentation, and design review, use `ui-design` and its SEO baseline.

## Establish route intent first

For each relevant route, determine whether it is public and indexable, public but intentionally excluded, or private/authenticated. Treat unknown intent as a product decision. Inspect route configuration, auth boundaries, metadata generation, rendering mode, robots directives, canonical behavior, and existing deployment conventions before changing them.

## Implementation review

- **Rendering:** determine whether required content and links are present in the initial HTML, server-rendered output, or client-rendered output. Check framework behavior for the installed version. Do not assume all crawlers execute JavaScript the same way.
- **Metadata:** generate accurate, route-specific titles and descriptions from verified content. Avoid duplicate, stale, or user-specific metadata leaking across routes or caches.
- **Canonical URLs:** follow the project's URL and localization policy. Use absolute canonical URLs from trusted deployment configuration; do not infer production hostnames from a local environment.
- **Indexing controls:** robots.txt controls crawling, not dependable deindexing. Use `noindex` only for an intentional index exclusion, ensure crawlers can see the directive, and use authentication for private content. Do not alter these controls as a cosmetic cleanup.
- **Sitemaps:** include only canonical, intended indexable URLs and follow framework/deployment ownership for generation. Do not include authenticated or explicitly excluded pages.
- **Structured data:** add markup only for eligible, visible, accurate content and the applicable search-engine rules. Validate syntax and report that eligibility does not guarantee a rich result.
- **Links and hydration:** important public routes should be reachable through crawlable links; verify that hydration does not replace or hide meaningful content, metadata, or links unexpectedly.

## Evidence and limits

Separate source inspection, local rendered HTML/browser review, automated structured-data checks, crawler fetches, and Search Console/indexing evidence. Do not promise rankings, indexing, snippets, or rich results based on source changes alone. Check current authoritative framework and search-engine documentation when implementation details or eligibility rules are version-sensitive.
