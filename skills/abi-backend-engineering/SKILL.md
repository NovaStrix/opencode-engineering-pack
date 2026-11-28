---
name: abi-backend-engineering
description: Implement and refactor backend services, APIs, database operations, and workers with proportionate architecture and meaningful verification. Use for backend source-code tasks; preserve native workflows when the user requests n8n.
---
# Practical backend engineering

Start by reading project instructions, dependency versions, nearby implementations, schemas/migrations, and existing tests. Preserve established conventions unless they cause the actual problem. Do not choose a new framework or architecture merely because this skill mentions one.

## Design for the task

Define observable behavior, input/output contracts, authorization boundaries, and failure semantics. For small CRUD work, use straightforward validated handlers and data access. Add service functions and feature modules when business operations need reuse. Introduce ports/adapters, repositories, domain models, or events only where they reduce real coupling or protect important invariants. Prefer composition and explicit dependencies over deep inheritance and global mutable state.

Keep HTTP/framework objects at the edge where useful: pass typed data into business operations and translate results/errors back to transport responses. Keep calculations deterministic and I/O explicit. Validate external data at boundaries; enforce ownership/tenant checks for the requested resource, not just authentication.

Read [data and verification](references/data-and-verification.md) for database writes, external calls, migrations, and tests.

## Implement and finish

Build a focused vertical slice. Use existing libraries and lockfiles; verify version-specific APIs before relying on them. Apply parameterized queries, safe secret handling, and bounded input/pagination. Preserve API compatibility or document an intentional change. Avoid unsolicited infrastructure and abstractions.

Run checks appropriate to the change: relevant tests, types/lint, migration checks, and integration tests when needed. Test behavior and failure paths rather than mirroring implementation. Do not fabricate passing results or require new tests for trivial low-impact edits. Explain material trade-offs and unresolved dependencies.

For n8n tasks, apply these correctness principles through native nodes and suitable database operations. Do not transplant a backend into Code nodes or move the workflow to a service without a concrete requirement and user agreement.

Source context: [references/sources.md](references/sources.md).
