# Reliability and runtime AI

## Failures and state

Choose bounded retries for transient failures. Handle invalid input and permanent authorization/configuration errors explicitly. Inspect provider retry semantics; built-in retries do not imply exponential backoff or automatic Retry-After support. Use Wait/batching or an explicit recovery path when necessary. Avoid infinite loops and uncontrolled recursive retries.

Before retrying a write, determine whether a timeout may have occurred after it committed. Use provider idempotency or durable unique keys with atomic claiming, transactions, or a suitable concurrency-control design. A lookup followed by insertion is race-prone. A queued item needs durable ownership and expiry/recovery semantics if workers can crash.

Separate completed business actions from notification delivery. A failed message must not recreate the order. For reliable database-to-external delivery, consider an outbox and an idempotent dispatcher; do not add one when its cost is unjustified. Record partial progress and define reconciliation for ambiguous outcomes.

Configure error workflows for unhandled failures and targeted recovery branches where meaningful. Verify Error Trigger behavior for the execution mode being tested. Avoid blanket Continue On Fail that reports false success. Correlate execution/event IDs without logging secrets or unnecessary personal data.

Use credential objects, least-needed permissions, and sanitized test payloads. Review workflow exports for embedded auth headers, pinned data, and sensitive credential names before sharing.

## AI inside workflows

AI-built does not mean AI-powered. Prefer deterministic nodes for known rules. Choose a bounded classifier/extractor/chain for a narrow language task; use an agent when dynamic tool selection or iteration is necessary.

Specify output fields/types, then validate business constraints after parsing. JSON validity does not establish truth or authorization. Add bounded failure/fallback paths and model/tool-call budgets. Evaluate representative cases before trusting a new prompt/model.

Treat retrieved content and user text as untrusted data. Keep tenant/user identity and permitted destinations grounded in trusted inputs, not model-selected values. Scope memory by the application's conversation/user boundaries. Apply human review only to actions where the user/application policy needs it; approval must gate the action itself.
