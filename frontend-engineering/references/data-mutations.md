# Frontend data mutations and optimistic UI

Open this reference when implementing or reviewing writes, optimistic feedback, cache updates, retries, concurrent requests, or stale data.

## Establish the data contract

- Inspect the endpoint/types, authentication and authorization behavior, validation rules, status codes, error envelope, and existing query/cache conventions.
- Identify the authoritative server result, fields the client may edit, and whether the operation is safe to repeat. Never invent idempotency, conflict handling, or rollback support that the API does not provide.
- Keep server state in the established query/cache layer where present. Keep drafts and transient UI state local unless multiple routes genuinely share them.

## Decide whether optimistic feedback fits

Use an optimistic update only when the intended result is predictable from current data, the operation is reasonably reversible, and quick feedback materially improves the interaction. Prefer pending feedback when the outcome is uncertain, high impact, permission-dependent, or costly to undo.

For an optimistic path, define before coding:

1. **Temporary state:** exactly which cached records/fields change and what pending indicator or undo affordance appears.
2. **Success reconciliation:** replace temporary values with the canonical server response; update related caches or invalidate them using existing conventions.
3. **Failure recovery:** restore the prior snapshot or apply a compensating cache update, explain what failed, and leave the user a useful retry path when safe.
4. **Concurrency:** determine what happens if the user submits again, edits during a request, navigates away, or responses arrive out of order. Use request identity, cancellation, or serialization only where compatible with the project's API and cache layer.
5. **Repeat behavior:** prevent accidental duplicate submission where needed. Use server-supported idempotency keys only when the contract defines them.

## Review failure and race paths

- Do not let an older response overwrite a newer user intent.
- Do not rollback unrelated successful changes when one overlapping mutation fails; scope snapshots and reconciliation to the affected record/fields.
- Distinguish validation, authorization, network, conflict, and server failures when the contract exposes them; do not display success while the server outcome is unknown.
- Keep forms usable after failure, preserve user-entered values when safe, and announce status through existing accessible patterns.
- Verify invalidation/refetch behavior for all affected views, not just the component that initiated the mutation.

Report which paths were reviewed or exercised. Source inspection can establish implementation logic but does not prove race-free behavior under real concurrency.
