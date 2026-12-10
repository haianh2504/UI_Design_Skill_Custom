# Large and virtualized collections

Open this reference when a route displays a large table, feed, menu, tree, or other repeated collection and performance or usability is in question.

## Confirm the need and the right strategy

- Inspect actual and expected item counts, row complexity, filtering/sorting needs, pagination contract, device constraints, and measured interaction/scroll behavior.
- Consider server pagination, cursor loading, filtering, grouping, or reducing row complexity before client virtualization. Virtualization only limits mounted/rendered rows; it does not reduce network payload or server query cost.
- Add virtualization when profiling or product-scale evidence shows rendering the visible collection is the bottleneck and users benefit from continuous scrolling. Do not introduce it for a small or unmeasured list by default.
- Check the framework and existing table/list library before choosing a new dependency. Verify compatibility with the project's rendering mode and version.

## Preserve behavior and access

- Keep stable item keys and preserve sorting, filtering, selection, keyboard navigation, row actions, and links.
- Ensure focus does not disappear when a focused item leaves the rendered window; define how keyboard movement scrolls and mounts the next item.
- Keep DOM order aligned with reading order. Provide appropriate collection semantics and communicate total/visible counts where needed; do not fabricate ARIA roles when native table/list semantics fit better.
- Handle variable row heights, dynamic content, font loading, resize, and scroll restoration if they occur in the product. Test the actual cases rather than adding complexity speculatively.
- Consider find-in-page, browser zoom, screen-reader navigation, sticky headers, selection ranges, and print/export. If virtualization limits a required capability, choose pagination or a non-virtualized alternative.

## Review

Compare the chosen strategy on representative collection sizes. Review scrolling, keyboard/focus behavior, loading and empty states, filtering, and route restoration. Report the evidence and the capabilities that virtualization changes or cannot preserve.
