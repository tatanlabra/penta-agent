# Workspace Bootstrap

Use this file as a starting point, not as a universal policy.

## Multi-agent startup rule

If a task mentions multi-agent work, MCP, routing, handoffs, delegation, or
penta-agent:

1. Use this repository as the source of truth for multi-agent behavior.
2. Read these canonical files before probing generic CLIs:
   - `router/routing.yaml`
   - `router/delegation_flags.yaml`
   - `router/model_routing.yaml`
   - `shared-references/arquitectura-multiagente.md`
   - `playbooks/puente-mcp-codex.md`
   - `.mcp.json`
3. Keep the orchestration layer above the executor: the chat model driving the
   session holds operational decision authority, the executor carries it out.
4. Keep Codex as the local technical executor unless your own policy says
   otherwise.
5. Use Claude as the first reviewer or co-planner.
6. Use Gemini/Antigravity only through a sanitized handoff wrapper.
7. Keep Copilot as a canary or IDE-native helper, not as the final arbiter.
8. Keep the human as the final checkpoint for security, privacy, and acceptance.

Escalation order: `orchestrator -> executor -> reviewer -> explorer -> human`.

## Planning contract

Every plan must state, explicitly:

- skills activated
- skills evaluated and discarded
- the decision about context recall
- the decision about MCP
- the provider plan

Evaluating a sidecar does not authorize invoking it. Default posture is
balanced-proactive: always evaluate, invoke only on sufficient signal.

## Delegation boundary

Create a task file first, then call:

```bash
scripts/agent/agy-bridge run --caller codex --mode review --timeout 60s --public-export path/to/task.md
```

Cheap gateway-routed sidecars follow the same mode and evidence contract, and
are restricted to small, non-sensitive, off-critical-path tasks. See
`playbooks/sidecars-litellm.md`.

Do not send secrets, `.env` files, SSH material, private logs, internal IPs,
local paths, or personal data to external agents. If the sanitization preflight
rejects a briefing, rewrite it or keep the task local — do not bypass it.

## Handoffs

Write handoffs to one archive and look there first when recovering context. An
inbox directory is a mailbox, not storage: what lands there gets archived and
does not accumulate. Keep templates separate from real briefings.

Every handoff carries:

```text
HANDOFF-TRACE: <from-agent> asks <to-agent> (model: <model>) via <CLI|MCP|IDE>
```

## Evidence discipline

Do not claim token savings, model superiority, or external validation unless you
measured it in the current system. If there is no defensible measurement, the
field is `null`.

A degraded probe is not a downed provider. Fix the probe, not the routing.

## Human interaction

Ask for confirmation before destructive, privileged, privacy-sensitive, or
network-publishing operations.
