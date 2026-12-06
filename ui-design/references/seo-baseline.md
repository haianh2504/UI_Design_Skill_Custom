Open this file when designing, implementing, or reviewing a public web page whose content may be indexed by search engines, or when SEO is part of the requested review.

# SEO Baseline for UI Work

Status: Draft for owner review. This is a UI-facing baseline, not a complete SEO strategy and not a promise of search ranking.

## Scope the page before applying SEO

1. Inspect the project's routes, page metadata, access rules, rendering approach, and SEO guidance before making recommendations.
2. Classify each relevant route as public and indexable, public but intentionally excluded from indexing, or private/authenticated. Treat unknown visibility or indexing intent as an open product decision; do not infer it from the visual design.
3. Apply the checks below to public/indexable pages. For private or non-indexable application surfaces, record that direct SEO work is not applicable and check that page titles, semantics, and navigation still support users and assistive technology.
4. Do not change robots, canonical, sitemap, routing, or server-rendering behavior as a visual-only change unless the user explicitly authorizes that implementation scope.

## UI and content checks for public pages

- Page content communicates its subject and purpose clearly in visible text; headings describe the content hierarchy rather than serving only as visual styling.
- The document title is unique, concise, and accurately describes the page. Search engines can derive title links from multiple sources, so do not promise that the displayed result will exactly match the `<title>`. [Google: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- A meta description may summarize the page, but Google may generate a snippet from page content instead. Treat it as a useful summary, not guaranteed search-result copy. [Google: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- Use descriptive internal links and meaningful link text. Important public content should be reachable through ordinary links, not only through controls that require a specific user interaction.
- Keep useful content available to crawlers in the rendered page. For JavaScript-rendered applications, verify the actual rendered output with the appropriate Search Console tools when available; do not assume that all crawlers process client-rendered content identically. Google describes crawling, rendering, and indexing as separate stages. [Google: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- Add structured data only when the page's visible content and type qualify under the relevant search-engine guidelines. Valid markup makes a page eligible for some search features; it does not guarantee a rich result. [Google: Structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

## Indexing controls: do not confuse the mechanisms

- `robots.txt` controls crawler access and crawl behavior; it is not a reliable way to keep a URL out of search results.
- Use `noindex` when the intended outcome is to keep an accessible page out of the index, and ensure crawlers can access the directive. Use authentication for genuinely private content; indexing directives are not access control.
- Use canonicalization for duplicate or equivalent URLs according to project routing and content rules. Do not use `noindex` as a substitute for choosing a canonical URL.
- Treat these as project-level technical decisions. Inspect existing implementation and authoritative product requirements before changing them. [Google: robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro) [Google: noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) [Google: canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)

## Review evidence and limits

- For UI-only review, check visible content hierarchy, meaningful page titles/metadata where source is available, semantic links, and whether required public content appears in the rendered page.
- For implementation review, inspect the actual framework, route metadata, rendered HTML, robots/canonical configuration, and available Search Console or Rich Results evidence when relevant.
- Do not claim improved rankings, indexing, rich results, or search traffic from a visual review or source inspection alone. Report what was checked and what requires live search-engine verification.
- SEO does not override accessibility, responsive behavior, content accuracy, or the user's primary task.

## Research sources

- [Google Search Central: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Google Search Central: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Google Search Central: robots.txt introduction](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google Search Central: Block Search indexing with `noindex`](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Google Search Central: Canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Central: Structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
