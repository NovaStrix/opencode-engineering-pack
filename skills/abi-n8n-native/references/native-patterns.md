# Native workflow patterns

Treat these as design examples, not copy-paste node schemas. Look up installed definitions.

| Need | Preferred visible construction |
| --- | --- |
| Validate order input | Trigger → Edit Fields normalization → IF required fields/types/ranges → valid/invalid branches |
| Categorize fixed values | Switch with explicit cases and fallback |
| Filter eligible products | Read products → Filter active/in-stock → Sort by known rank → limit using supported native operation |
| Sum basket lines | Edit Fields line subtotal → Aggregate suitable fields → short sum expression or supported aggregation |
| Match product details | Merge by stable product ID; explicitly choose unmatched and duplicate-key behavior |
| Process paginated API | HTTP pagination when supported; otherwise bounded pagination loop with termination and rate-limit handling |
| Reuse an operation | Execute Sub-workflow with declared input fields and a normalized final result |
| Notify on failure | Relevant error output → classify/recover; workflow-level Error Trigger handler for unhandled failures |

Do not add Merge simply to connect mutually exclusive IF branches. Determine whether synchronization, a join, concatenation, or mere continuation is intended; test empty branches. A NoOp is not a join or synchronization primitive.

For checkout: validate input → load authoritative basket/products → verify availability/prices → perform a database operation that atomically claims the idempotency key and updates required state → notification → record notification outcome. Use a database node invoking a reviewed transaction/stored procedure when atomicity requires it. Do not turn the whole flow into JavaScript. Do not split a transaction across separate nodes unless shared-transaction semantics are verified. A series of spreadsheet writes is not atomic.

If the available store cannot meet the requested concurrency guarantees, explain the gap and propose a suitable data-store/transaction option. Do not pretend a workflow-level dedup node prevents concurrent delivery across executions.

A legitimate Code exception: parse an unusual binary/text format unsupported by installed nodes, with one documented input and output. Prefer a native parser if available. Test failure behavior and multi-item output. Several short Code nodes that together implement the whole business process still violate the native-first intent.

For recommendations, keep fixed scoring, filtering, and stock eligibility deterministic. AI may interpret natural-language intent where needed, but an agent is not a replacement for explicit branches or authoritative price/stock checks.
