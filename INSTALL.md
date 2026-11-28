# n8n Native Workflow Skills

Four portable skills for OpenCode with DeepSeek or another tool-capable model. Native n8n canvas workflows are the primary design preference. No MCP server, plugin hook, API key, model configuration, or third-party Python dependency is included or required to install the pack.

## Install

Extract the downloaded archive and open a terminal in this folder. Python 3 is required for the installer.

Preview global installation:

```sh
python3 install.py --global --dry-run
```

Install globally:

```sh
python3 install.py --global
```

Or install into one project (choose this instead of global):

```sh
python3 install.py --project /absolute/path/to/your/project
```

The installer refuses existing skill folders and does not modify provider/MCP/plugin configuration or AGENTS.md. For an update, back up the four existing abi-* folders and remove those specific folders before rerunning. To uninstall, remove only those four installed folders. Your existing n8n MCP remains separate.

Open a fresh OpenCode session and use:

> Load abi-n8n-native using the skill tool. Inspect the capabilities of my existing n8n MCP and describe how you would build native canvas workflows. Do not create or execute anything yet.

Confirm an actual skill-loading tool call. Then try a small test workflow in a non-production destination. This pack has no automatic enforcement hooks: instruction-following depends on the model, tool support, and project instructions. Your exact DeepSeek/OpenCode combination has not been runtime-tested.

If a skill is missing, check that the directory is `~/.config/opencode/skills/abi-n8n-native/SKILL.md` globally or `<project>/.opencode/skills/abi-n8n-native/SKILL.md` locally, and that skill-tool permissions allow loading it. Check your installed OpenCode version against https://opencode.ai/docs/skills/.

## Optional project routing

Append these instructions to your existing project AGENTS.md only if you want explicit routing. Do not replace existing project rules:

```text
For n8n tasks, load abi-n8n-native. Keep branching, integrations, and recovery
visible as native nodes. Use Code only for a focused, justified exception.
For backend source-code tasks, load abi-backend-engineering.
For failures, load abi-debugging; for requested reviews, load abi-code-review.
Discover actual tools and schemas rather than assuming tool names.
```

When another installed pack gives conflicting defaults, state this project's native-first preference explicitly. The backend skill does not move n8n orchestration into a backend service.

## Included skills

- abi-n8n-native: native node selection, MCP discovery, item lineage, tests, retries, and handoff.
- abi-backend-engineering: proportionate architecture, data integrity, APIs, and verification.
- abi-debugging: evidence-led diagnosis and focused corrections.
- abi-code-review: concrete defects and verification coverage.

Reference files are loaded only when needed. Optional agents/openai.yaml metadata can be ignored by OpenCode. The source references identify inspirations; the instructions are original synthesis and do not imply upstream endorsement.
