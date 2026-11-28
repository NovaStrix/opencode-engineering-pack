# Research provenance

Original synthesized instructions, reviewed 2026-11-28. Native-first is the user's deliberate preference. Do not blindly adopt upstream defaults that hide business logic in code or always select an agent. Tool names, schemas, and feature availability change; the installed instance is authoritative. No upstream endorsement is implied.

- https://github.com/n8n-io/skills — official configuration/lifecycle guidance.
- https://github.com/czlonkowski/n8n-skills — community MCP validation patterns.
- https://github.com/tmolavi/n8n-agent-skills — heterogeneous MCP capability routing.
- https://github.com/masteranime/n8n-claude-skills — advertised checkpointing patterns; implementation was not fully audited.
- https://docs.n8n.io/data/data-mapping/data-item-linking/item-linking-errors/ — item lineage, not first-item selection.
- https://docs.n8n.io/data/data-mapping/data-item-linking/item-linking-code-node/ — pairedItem.
- https://docs.n8n.io/flow-logic/looping/ — implicit iteration and exceptions.
- https://docs.n8n.io/integrations/builtin/rate-limits/ — retries and batching.
- https://docs.n8n.io/connect/connect-to-n8n-mcp-server/mcp-server-tools-reference.md — discovery, mocks, execution and publishing behavior.
- https://docs.n8n.io/advanced-ai/evaluations/overview/ — runtime AI evaluation.
- https://opencode.ai/docs/skills/ — loading and skill locations.
