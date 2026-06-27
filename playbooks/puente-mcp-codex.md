# Codex MCP Bridge

The MCP bridge is deliberately narrow.

## Use

- Configure `Claude -> Codex` or `Gemini -> Codex` only when another agent needs
  local filesystem access, commands, tests, or patch execution.
- Do not assume a bidirectional bridge.
- Do not expose a general-purpose filesystem server to every agent.
- Keep the command local to the clone and review `.mcp.json` before enabling it.

## Local adaptation

Edit `.mcp.json` after cloning. The public file uses a relative command:

```json
"command": "./scripts/codex_mcp.sh"
```

If your environment requires an absolute path, use your own path and do not
commit machine-specific config back to a public repo.
