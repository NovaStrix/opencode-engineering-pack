# MCP discovery and item semantics

## Tool adapters

Official instance MCP can expose node discovery/schema tools, workflow builder/SDK references, validation, create/update, details, test, execution, and publishing tools. Community czlonkowski MCP commonly exposes get_node, validate_node, validate_workflow, and n8n_* management tools. These are examples, not guaranteed names or signatures. List available capabilities and read their current schemas first. Distinguish instance MCP from a workflow's MCP Server Trigger.

Use the connected server's required representation: SDK source, workflow JSON, and API payloads are not interchangeable. Tool access and preview results do not prove edit or execution permission. Record unavailable capabilities honestly. If multiple servers exist, identify the intended instance and use one unambiguous write route.

## Data semantics

- Inspect actual trigger output: a Webhook commonly puts incoming JSON under body, whereas other triggers use different shapes. Do not apply body universally.
- $json reads the current input item. $('Source').item reads the corresponding upstream item through lineage, not necessarily the first item.
- Use .first() only when deliberately selecting a singleton or first record. Never use it merely to silence a pairing error.
- Preserve pairedItem when Code creates new items from multiple inputs and downstream nodes need lineage. Check Code execution mode and return shape.
- After filters, joins, splits, aggregation, and Code, verify zero/one/many outputs and where identifiers now live.
- Match joins by stable keys unless positional pairing is explicitly valid. Test reordered data, duplicate keys, and unmatched records.
- Confirm a referenced branch executed. Do not mask an unexecuted-node error with a null fallback that itself requires reading that node.
- Declare explicit timezone/date parsing and numeric conversion where external strings enter business logic. Keep missing, zero, false, and empty string distinct.
- Read AI sub-node expression semantics: some resolve only the first input item. Isolate per-item processing where required and test two distinct users.

Use recognizable names and update references when renaming. Validate serialized expression syntax against the chosen authoring mechanism; do not blindly add or remove an equals prefix.
