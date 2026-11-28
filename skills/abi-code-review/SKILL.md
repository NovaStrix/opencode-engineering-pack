---
name: abi-code-review
description: Review backend code changes or n8n workflows for concrete correctness defects, data integrity, authorization, and verification gaps. Use for requested reviews and pre-delivery checks of substantive changes.
---
# Review and verification

Read the change, relevant callers, data contracts, and tests. Prioritize reproducible bugs and meaningful risks over style preferences. Respect the existing architecture. Do not label a theoretical possibility as a confirmed defect.

Inspect applicable boundaries: validation; resource ownership; error propagation; transaction scope; duplicate/retry behavior; concurrency; external effects; migration compatibility; dependency versions. For every finding explain the trigger, expected/actual consequence, location, and smallest useful correction. Rank by impact; include uncertainty and evidence.

For n8n also check native-node use, operation schemas, resource references, branch/loop wiring, item lineage/cardinality, and persisted connections. Ask whether each Code node has a focused documented necessity. Detect scripts hidden in expressions or fragmented across many Code nodes. Do not recommend splitting atomic database operations into independent nodes for appearance alone.

Distinguish static review, mock tests, integration tests, and activation. Verify final execution status, not only the start response. Check that the reviewed/tested version is the one being delivered. Never infer runtime correctness from valid JSON, lint, a successful save, or an author's claim.

Report findings first with concrete evidence, followed by coverage and remaining risks. If no actionable defects are found, say so without claiming exhaustive correctness. A review request alone does not authorize fixing, publishing, or sending notifications.

Source context: [references/sources.md](references/sources.md).
