Open this file when designing or reviewing the content and page-level presentation of a public web page that may be indexed, or when the user requests a UI-facing SEO review. For rendering, crawler access, indexing directives, metadata implementation, canonical URLs, sitemaps, and structured data code, use `frontend-engineering` and its technical SEO reference.

# SEO Baseline for UI Work

Status: Draft for owner review. This is a page-content and presentation baseline, not a complete SEO strategy or a promise of search ranking.

## Establish whether page-level SEO applies

1. Inspect route purpose and project guidance to determine whether the page is public and intended for indexing, public but intentionally excluded, or private/authenticated. Treat unknown intent as an open product decision; do not infer it from visual design.
2. Apply the content checks below to public/indexable pages. For private or non-indexable application surfaces, direct search discovery is not the goal; keep page titles, semantics, and navigation clear for users and assistive technology.
3. Do not change robots, canonical, sitemap, route rendering, or structured-data behavior as a visual-only change. Route technical implementation work to `frontend-engineering` and follow the product's indexing intent.

## Page content and presentation

- Page content communicates its subject and purpose in visible text; headings describe the content hierarchy rather than serving only as visual styling.
- Recommend a unique, concise document title that accurately describes the page. Search engines may derive title links from multiple sources; do not promise that results will exactly match the `<title>`. [Google: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- A meta description may summarize the page, but search engines may generate snippets from page content instead. Treat it as a useful summary, not guaranteed search-result copy.
- Use descriptive internal links and meaningful link text. Important public content should be discoverable through ordinary links, not only through controls requiring a particular user interaction.
- Keep content accuracy, accessibility, responsive behavior, and the user's primary task ahead of SEO phrasing or decorative hierarchy.

## Scope and evidence

- UI review can assess visible content hierarchy, proposed title/description copy, semantic link intent, and whether the page communicates its purpose.
- Source inspection of rendered output, crawler behavior, canonicalization, robots directives, sitemaps, structured data, or search-console status is a technical SEO task; route it to `frontend-engineering`.
- Do not claim improved rankings, indexing, snippets, rich results, or traffic from visual review or source inspection alone.

## Research source

- [Google Search Central: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
