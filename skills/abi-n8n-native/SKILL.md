---
name: abi-n8n-native
description: Design, build, edit, and debug n8n workflows with native nodes and visible canvas logic. Use for n8n workflow JSON, MCP authoring, node mapping, workflow reviews, and refactoring large Code nodes.
---
# Native n8n workflow engineering

Build an actual n8n workflow: keep decisions, integrations, transformations, and recovery visible on the canvas. Preserve this preference when applying general backend advice. Do not replace an n8n request with a backend service, a script, or an AI Agent without a concrete need and user agreement.

## Choose nodes before code

- Prefer the native service node for supported operations; discover its current capabilities first.
- Use IF/Switch for branching; Edit Fields for named mappings/normalization; Filter, Sort, Aggregate, Split Out, Remove Duplicates, and Merge for suitable transformations. Verify installed names and operations.
- Use short expressions for field mapping and simple arithmetic. Do not conceal a program in an IIFE, multiline expression, or templated string.
- Use HTTP Request when a native integration cannot express the operation; use credentials rather than headers containing secrets.
- If no installed node covers the operation, a verified community node is acceptable when it is genuinely the right fit. Say what it does and that the workflow cannot run until it is installed; get the user's agreement, then install it. Never build around an uninstalled community node silently.
- Use Loop Over Items for deliberate batching/sequencing or node exceptions, not automatically for every list. Most nodes already iterate.
- Extract reusable multi-step operations into sub-workflows with explicit input/output contracts.
- Use a Code node only for a focused operation that available native nodes and short expressions cannot express clearly. Name its purpose, explain why native alternatives are insufficient, and document input/output shape and item cardinality. Keep branching, API orchestration, retries, and unrelated transformations out of it.
- Do not optimize only for node count. Avoid both giant scripts and unnecessarily fragmented graphs. No arbitrary Code-node line limit proves good design.

Read [native patterns](references/native-patterns.md) when choosing a graph or evaluating a Code exception.

## Discover and plan

1. Inspect the available tools and target instance. Determine the MCP implementation, visible workflows, authoring/testing capabilities, and installed node versions when exposed. Never assume a tool exists from its name in a document.
2. Read the existing workflow before editing; retain a rollback snapshot and preserve unrelated nodes/settings. Search for reusable sub-workflows.
3. Resolve real credential references and resource IDs. Do not print secrets or invent IDs. Check operation-specific schemas before configuring nodes. Prefer live definitions over static samples.
4. Establish the trigger payload, required fields, success result, zero/one/many-item behavior, side effects, duplicate policy, and failure paths. Infer routine details; ask only for unresolved decisions that affect behavior or authorization.
5. Describe the intended node sequence and branch purposes briefly. Proceed with authorized work without introducing an approval ceremony for every step.

Read [MCP and data](references/mcp-and-data.md) for tool adapters, expressions, joins, and item lineage. Follow the connected MCP server's own instructions as well, including its preference and artifact-choice rules.

## Build and verify

1. Build a minimal useful path, then add branches and recovery. Use descriptive action names and logical left-to-right layout. Add notes for non-obvious decisions, inputs, side effects, and Code exceptions.
2. Validate node configurations and the complete graph using the available validator. Check IF/Switch outputs, loop completion/return wiring, sub-workflow inputs, AI connection types, and expression references.
3. After saving, retrieve the persisted workflow; inspect actual connections and settings. Do not equate a successful write with a correct graph.
4. Test representative fixtures including distinct records, empty input, invalid input, and each branch. Separate fixture tests from real integration tests; mocks do not verify credentials or external writes.
5. Inspect all potential side effects before executing tests. Manual execution is not a sandbox; mock tools may still execute credential-free command/file nodes. Use test resources or mocked destinations appropriate to the authorization.
6. Read terminal execution status and relevant outputs. Compare against acceptance criteria, not just a green execution indicator.
7. Publish/activate only within the user's authorized scope after appropriate checks; verify the intended version and trigger activation. If blocked, finish reviewable draft work and state the exact remaining dependency.

Read [reliability and runtime AI](references/reliability.md) for retrying writes, transactions, approval boundaries, and LLM steps.

## Completion

Report what was built, the workflow ID/link or importable artifact, credential/resource setup still needed, and how to trigger it. State validation, fixture testing, integration testing, and activation separately. Explain each Code exception. Never claim live testing when only JSON or mock output was examined.

Use the existing MCP connection. This skill does not install MCP servers, grant MCP permissions, or create credentials. Installing a community node is a separate, user-approved workflow step (see above), not something this skill does on its own. If disconnected, produce a clearly labeled unexecuted design/artifact with placeholders identified outside executable production configuration.

For source context and version caveats, see [sources](references/sources.md).
