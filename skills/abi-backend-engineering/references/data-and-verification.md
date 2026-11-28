# Data, effects, and verification

Define a transaction around the business invariant, with explicit commit/rollback behavior. Use database constraints for uniqueness and integrity; application pre-checks alone are insufficient under concurrency. Choose locking/optimistic concurrency/isolation according to the conflicting operations. Do not hold database locks while making slow external calls unless the design explicitly requires it.

For retried requests, define an idempotency key scope and what happens if the same key carries a different payload. Persist the result or recovery state; consider the ambiguous commit case. Treat messages and payments as external effects with their own guarantees. Use an outbox when durable delivery justifies it; do not claim exactly-once delivery from retries alone.

For migrations, consider existing rows, deployment order, backward compatibility, backfill cost, and recovery. Test against the target engine where constraints/locking differ from in-memory substitutes. Do not introduce destructive production migration steps under a request to prepare code.

Separate domain unit tests, database/integration tests, and end-to-end tests according to the risk. Include invalid inputs, unauthorized resource access, duplicate delivery, and concurrent updates when relevant. Use isolated fixtures. A fake repository can verify orchestration but cannot prove database transaction or isolation behavior.

Use timeouts and bounded backoff for remote calls. Distinguish retryable transport failures from permanent business rejection. Log correlation IDs and useful context without payload secrets. For performance, measure query counts and representative latency before adding caching or asynchronous infrastructure.
