# Workspace Bootstrap

Use this file as a starting point, not as a universal policy.

## Multi-agent startup rule

If a task mentions multi-agent work, MCP, Claude, Gemini, Copilot, routing,
handoffs, or penta-agent:

1. Use this repository as the source of truth for multi-agent behavior.
2. Read these canonical files before probing generic CLIs:
   - `router/routing.yaml`
   - `shared-references/arquitectura-multiagente.md`
   - `playbooks/puente-mcp-codex.md`
   - `.mcp.json`
3. Keep Codex as the local technical executor unless your own policy says
   otherwise.
4. Use Claude as the first reviewer or co-planner.
5. Use Gemini/Antigravity only through a sanitized handoff wrapper.
6. Keep Copilot as a canary or IDE-native helper, not as the final arbiter.
7. Keep the human as the final checkpoint for security, privacy, and acceptance.

## Antigravity delegation boundary

Create a task file first, then call:

```bash
scripts/agent/agy-bridge run --caller codex --mode review --timeout 60s --public-export path/to/task.md
```

Do not send secrets, `.env` files, SSH material, private logs, internal IPs,
local paths, or personal data to external agents.

## Human interaction

Ask for confirmation before destructive, privileged, privacy-sensitive, or
network-publishing operations.
