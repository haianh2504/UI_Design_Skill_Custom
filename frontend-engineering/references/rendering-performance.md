# Rendering and performance

Open this reference when diagnosing excessive React renders, slow interactions, long tasks, bundle cost, or loading performance. A technique is not a goal: first locate the bottleneck and define an observable outcome.

## Establish a baseline

1. Reproduce the specific route and interaction with representative data and a documented viewport/device profile.
2. Identify the symptom: repeated component work, expensive computation, layout/paint, network delay, JavaScript download/parse cost, hydration, or main-thread contention.
3. Use React Profiler or framework profiling for component render cost; browser Performance tools for scripting/layout/paint and long tasks; and the project's bundle analyzer or build output for transfer/parse cost. Use existing telemetry if it provides comparable evidence.
4. Record the conditions and a useful measure before changing code. Do not infer a rerender problem solely from a render counter; React may render work that is cheap or discarded.

## Diagnose before optimizing

- Trace which state or prop changed and which component boundaries received the update.
- Check unstable object/function props, broad context subscriptions, state stored too high in the tree, repeated derived calculations, and list rendering only when profiling points there.
- Check request waterfalls, duplicated fetching, cache behavior, oversized client boundaries, expensive dependencies, and media/font loading when the trace points to network or startup work.
- Preserve readable data flow. Split a component or move state closer to its owner when that clarifies responsibility or reduces measured work; do not fragment components just to lower render counts.

## Choose a proportionate fix

- Prefer local state ownership, stable data boundaries, selective context subscriptions, and removing duplicated work before adding memoization.
- Use `memo`, `useMemo`, or `useCallback` only when measured repeated work or referential instability makes them useful. Confirm that comparison/caching overhead does not exceed the saved work, and avoid using memoization to conceal unclear ownership.
- Use transitions or deferred rendering when an update can remain interruptible and the interaction benefits from urgent input staying responsive. They do not make the underlying work cheaper.
- Reduce client JavaScript with the framework's supported server/client boundary, route-level splitting, or removal of unused dependencies when bundle evidence supports it. Preserve required interactivity and data access.
- Use image/font loading strategies and caching only in line with actual assets, privacy, freshness, and deployment constraints.
- Consider virtualization only under [large-collections.md](large-collections.md); do not use it as a substitute for pagination or data reduction when those better fit the product.

## Compare and report

Repeat the same interaction and representative data after the fix. Compare the measure tied to the problem (for example, interaction latency, commit duration, scripting time, long tasks, transferred JavaScript, or list scroll responsiveness). Note device, build mode, cache state, and sample limits. A development-mode profile, one run, or render count alone does not establish a user-visible performance gain.
