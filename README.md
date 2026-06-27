# penta-agent

Sanitized public companion for the post "Multi-agent work in three spoonfuls".

This repository is not a dump of my local control plane. It is the public,
redacted shape of it: roles, routing, handoff contracts, a small MCP bridge
example, and a few skills that explain how I keep multi-agent work auditable in
daily tasks.

## What is included

- `AGENTS.md`: bootstrap rules for a workspace that uses this control plane.
- `router/routing.yaml`: role and routing policy for Codex, Claude,
  Gemini/Antigravity, Copilot, and the human checkpoint.
- `shared-references/arquitectura-multiagente.md`: the operating model.
- `playbooks/puente-mcp-codex.md`: a narrow MCP bridge pattern.
- `.mcp.json`: a local-only example that uses a relative command.
- `skills/`: small skills used as executable editorial and operational
  contracts.
- `scripts/agent/agy-bridge`: a defensive wrapper pattern for public exports to
  Antigravity.
- `memory/README.md`: the memory contract; runtime memory is intentionally not
  included.

## What is intentionally excluded

- Secrets, tokens, `.env` files, SSH material, cookies, credentials, and API
  keys.
- Local Codex, Claude, Gemini, VS Code, browser, or shell state.
- Private handoffs, raw logs, runtime memory, local traces, and model quota
  files.
- Home paths, internal IPs, hostnames, VPN details, and private project names.
- Any data from institutional, household, router, NAS, cloud, or home-lab
  workflows.

## Before you use it

This repo is a pattern, not a turnkey product. A careful cloner should edit:

- `AGENTS.md`: workspace root and human checkpoint rules.
- `.mcp.json`: command path and MCP server names.
- `router/routing.yaml`: providers, roles, model aliases, and fallback order.
- `scripts/agent/agy-bridge`: the command that calls your external agent.
- `skills/*/SKILL.md`: activation rules that match your real work.

Do not add private memory, `.env` files, local logs, screenshots, or raw session
transcripts to this repository.

## Quick check

```bash
python3 scripts/scan_secret_literals.py
bash -n scripts/agent/agy-bridge scripts/codex_mcp.sh
```

The scanner is intentionally conservative and incomplete. It is a guardrail, not
a substitute for manual review before publishing.

## Boundary

The public version keeps the thesis of the system: multi-agent work is not
opening more chats. It is imposing chain of command, permissions, evidence, and
small auditable contracts.
