# OpenCode Engineering Pack

Four portable AI skills for OpenCode, including DeepSeek with tool calling and an existing n8n MCP connection.

The main rule: build actual n8n canvas workflows. Prefer native integrations, visible branches, and native transformations. A Code node needs a focused purpose and a clear reason native nodes are insufficient. Backend guidance must preserve that preference.

## Install from GitHub

Requires Node.js and npm compatible with the current [skills CLI](https://github.com/vercel-labs/skills). For this private repository, authenticate Git or GitHub CLI as an account with repository access first (`gh auth login` if needed).

Preview the available skills:

```sh
npx skills add NovaStrix/opencode-engineering-pack --list
```

Install all four for OpenCode across projects:

```sh
npx skills add NovaStrix/opencode-engineering-pack -g -a opencode --skill '*'
```

For a project-only installation, run the command inside that project and omit `-g`. To install only the n8n skill, replace `--skill '*'` with `--skill abi-n8n-native`.

Review the CLI's installation plan, especially if the same skill names are already installed. Use this method or the Python installer, rather than maintaining duplicate installations under different paths.

## Use in OpenCode

Start a fresh OpenCode session and say:

> Load abi-n8n-native using the skill tool. Use my existing n8n MCP to build native canvas workflows. Keep branching and integrations visible, and explain any Code-node exception. First inspect the available MCP capabilities.

Versions supporting explicit skill mentions also accept `@abi-n8n-native`. Confirm that OpenCode actually loads the skill; naming it in prose alone does not prove it was loaded. The skill supplies instructions; your existing MCP supplies the n8n tools.

| Skill | Purpose |
| --- | --- |
| `abi-n8n-native` | Native workflows, node discovery, item lineage, reliability, and validation |
| `abi-backend-engineering` | Proportionate architecture, API boundaries, and data integrity |
| `abi-debugging` | Evidence-led diagnosis and focused fixes |
| `abi-code-review` | Concrete defects, risks, and missing verification |

## Update

Check for upstream changes:

```sh
npx skills check
```

With a current CLI, update only this pack's globally installed skills:

```sh
npx skills update -g abi-n8n-native abi-backend-engineering abi-debugging abi-code-review
```

Review local modifications before updating. GitHub changes do not automatically update an installed copy.

## Alternative installation

Clone the repository and run the included standard-library Python installer:

```sh
gh repo clone NovaStrix/opencode-engineering-pack
cd opencode-engineering-pack
python3 install.py --global --dry-run
python3 install.py --global
```

See [INSTALL.md](INSTALL.md) for project installation and optional AGENTS.md routing. No provider configuration, MCP server, credentials, or enforcement hooks are bundled.

## Validation and sources

All four skill files passed format validation. The Python installer's dry-run, overwrite refusal, installation, and archive round-trip were checked. Two independent design exercises covered a simple scheduled spreadsheet summary and a concurrent checkout scenario. These exercises did not execute real workflows or benchmark DeepSeek. Your live n8n and OpenCode setup still requires a small integration trial.

Each skill links to its research sources. The instructions are original synthesis; upstream projects do not endorse this pack.

Installation behavior references: [OpenCode skills](https://opencode.ai/docs/skills/) and [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).
