# penta-agent

Sanitized public companion for the post "Multi-agent work in three spoonfuls".

This repository is not a dump of my local control plane. It is the public,
redacted shape of it: roles, routing, handoff contracts, a small MCP bridge
example, and a few skills that explain how I keep multi-agent work auditable in
daily tasks.

Current operating profile: **v3.1**.

## What is included

- `AGENTS.md`: bootstrap rules for a workspace that uses this control plane.
- `router/routing.yaml`: role and routing policy for the executor, reviewer,
  explorer, canary, and the human checkpoint.
- `router/delegation_flags.yaml`: the flags that reorder the delegation chain,
  and what each one is and is not allowed to do.
- `router/model_routing.yaml`: model-ID anti-fragility — lead with the
  provider's default alias, never pin the "top" model.
- `shared-references/arquitectura-multiagente.md`: the operating model.
- `shared-references/drift-observability.md`: how degradation is made visible
  instead of comfortable.
- `shared-references/visual-conventions.md`: cross-agent output conventions for
  the human.
- `playbooks/puente-mcp-codex.md`: a narrow MCP bridge pattern.
- `playbooks/delegation-gemini-copilot.md`: when to delegate straight to an
  explorer or canary CLI, and when not to.
- `playbooks/sidecars-litellm.md`: the contract for cheap gateway-routed
  sidecars.
- `.mcp.json`: a local-only example that uses a relative command.
- `skills/`: small skills used as executable editorial and operational
  contracts.
- `scripts/agent/agy-bridge`: a defensive wrapper pattern for public exports to
  an external agent.
- `memory/README.md`: the memory contract; runtime memory is intentionally not
  included.

## What changed since the first release

The first public snapshot described profile `v3`, where the executor sat at the
top of the chain. Since then:

- **The chain grew a layer.** An orchestrator holds operational decision
  authority above the executor: `orchestrator -> executor -> reviewer ->
  explorer -> human`.
- **Cheap sidecars became first-class**, with the same evidence contract as
  every other external agent. They had been running untraced against models
  nobody had verified — which is the failure mode the contract exists to
  prevent.
- **Drift observability landed.** The board notifies on transitions, every check
  carries a `since`, and a degraded probe is explicitly distinguished from a
  downed provider.
- **Memory split into two layers** — operational and contextual — with the
  append-only files staying canonical and the vector index strictly derived.
- **Handoff locations were unified** to one archive, one inbox, one template
  directory.
- **Model IDs became anti-fragile**: routing leads with the provider's default
  alias, scheduled discovery marks retired IDs unavailable, and nothing breaks
  when a vendor deprecates a model.

## What is intentionally excluded

- Secrets, tokens, `.env` files, SSH material, cookies, credentials, and API
  keys.
- Local Codex, Claude, Gemini, VS Code, browser, or shell state.
- Private handoffs, raw logs, runtime memory, local traces, and model quota
  files.
- Home paths, internal IPs, hostnames, VPN details, and private project names.
- Any data from institutional, household, router, NAS, cloud, or home-lab
  workflows.
- Implementation of the dashboard, notifier, gateway bridge, and memory indexer.
  Those are machine-specific wiring; the publishable part is the contract.

## Before you use it

This repo is a pattern, not a turnkey product. A careful cloner should edit:

- `AGENTS.md`: workspace root and human checkpoint rules.
- `.mcp.json`: command path and MCP server names.
- `router/routing.yaml`: providers, roles, model aliases, and fallback order.
- `router/delegation_flags.yaml`: which flags your triage actually consumes.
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

The v3.1 corollary: the system is allowed to fail and fall back. It is not
allowed to do so silently.
