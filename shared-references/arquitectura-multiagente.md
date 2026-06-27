# Multi-agent Architecture

This is the sanitized public version of my local `penta-agent` operating model.
Private paths, runtime memory, credentials, hostnames, and local traces have
been removed.

## Roles

| Agent | Main role | Critical path |
|---|---|---|
| Codex | Local technical coordinator and executor | yes |
| Claude | First reviewer, auditor, and co-planner | yes, as reviewer |
| Gemini/Antigravity | Explorer, validator, and fallback | no, unless explicitly promoted |
| Copilot | Canary and IDE-native support | no |
| Human | Final checkpoint and acceptance | yes |

## Principle

Multi-agent work is not fan-out by default. Evaluate sidecars proactively, but
invoke them only when the task benefits from review, validation, exploration, or
handoff.

## Handoff paths

Preferred:

- `Claude -> Codex` through MCP when filesystem, commands, or tests are needed.
- `Gemini/Antigravity -> Codex` through MCP when the context is public or
  sanitized.

Controlled alternatives:

- `Codex -> Claude` through a concise CLI or file-based handoff.
- `Codex -> Gemini/Antigravity` through `scripts/agent/agy-bridge` with
  `--public-export`.
- `Codex -> Copilot` only as canary or support.

## Hard boundaries

- Do not expose secrets, `.env` files, SSH material, cookies, credentials,
  private logs, internal IPs, local paths, or personal data.
- Do not treat MCP as universal trust. Keep it conditional and narrow.
- Do not claim token savings, model superiority, or external validation unless
  you measured it in the current system.
- Treat vector memory as a rebuildable index, not as the source of truth.

## Minimal trace

```text
HANDOFF-TRACE: codex asks claude for review via CLI
MODEL-REPORT: {"agent":"codex","provider":"openai","model":"__default__","source":"self_report"}
MODEL-REPORT: {"agent":"claude","provider":"anthropic","model":"__default__","source":"self_report"}
```
