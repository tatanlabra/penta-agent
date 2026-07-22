# Multi-agent Architecture

This is the sanitized public version of my local `penta-agent` operating model.
Private paths, runtime memory, credentials, hostnames, and local traces have
been removed.

Operating profile: `v3.1`. Previous public snapshot described `v3`, where the
executor sat at the top of the chain. It no longer does.

## Roles

| Agent | Main role | Critical path |
|---|---|---|
| Orchestrator (chat model inside the IDE extension) | Task orchestration and operational decision authority | yes |
| Codex | Local technical coordinator and executor, on the orchestrator's instruction | yes |
| Claude | First reviewer, auditor, and co-planner | yes, as reviewer |
| Gemini/Antigravity | Explorer, validator, and fallback | no, unless explicitly promoted |
| Copilot | Canary and IDE-native support | no |
| Cheap sidecars (gateway-routed) | Small, non-sensitive, auxiliary tasks | no |
| Human | Final checkpoint and acceptance | yes |

Escalation order:

```text
orchestrator -> codex runtime -> claude -> gemini -> human
```

"Coordinator" for Codex means technical and local only: prepare diffs, run
commands, keep a log, open handoffs. It does not replace the decision authority
of the human or of the orchestrator.

Copilot only enters with an explicit `copilot_canary` flag, a benchmark, or a
specific smoke test.

## Principle

Multi-agent work is not fan-out by default. Evaluate sidecars proactively, but
invoke them only when the task benefits from review, validation, exploration, or
handoff. Evaluating does not authorize fan-out.

## Handoff paths

Only the executor exposes an MCP server. Nobody else does.

Preferred:

- `Claude -> Codex` through MCP when filesystem, commands, or tests are needed.
- `Gemini/Antigravity -> Codex` through MCP when the context is public or
  sanitized.

Controlled alternatives:

- `Codex -> Claude` through a concise CLI push or a file drop in the handoff
  inbox.
- `Codex -> Gemini/Antigravity` through `scripts/agent/agy-bridge` with
  `--public-export`. Never by mounting the private repository.
- `Codex -> Copilot` only as canary or support.
- `Claude/Codex -> cheap sidecars` through a gateway bridge, same mode and
  evidence contract as `agy-bridge`. Small non-sensitive tasks only, outside the
  critical path. See `playbooks/sidecars-litellm.md`.

### Handoff inbox

Three locations with one rule each, because ambiguity here is what makes
previous work impossible to find:

```text
_handoff/              ephemeral inbox: agents drop the briefing here
<central archive>/     the single home of consumed handoffs
tasks/handoffs/        reusable templates only
```

- Write new handoffs directly into the central archive; look there first when
  recovering prior context.
- The inbox is a mailbox, not storage. What lands there gets archived and does
  not accumulate.
- Exception: a handoff that documents the state of its own repository travels
  versioned with that repository, and says so explicitly.

Mandatory trace:

```text
HANDOFF-TRACE: <from-agent> asks <to-agent> (model: <model>) via <CLI|MCP|IDE>
MODEL-REPORT: {"agent":"<agent>","provider":"<provider>","model":"<effective-model>","source":"self_report"}
```

## Routing and flags

Base rule: `penta_agent_ops`. Default fallback: the explorer/validator agent.

Flags consumed by triage:

- `need_independent_provider`
- `quota_pressure`
- `high_risk`
- `friction_detected`
- `latency_sensitive`
- `reviewer_saturated`
- `copilot_canary`

Key effects:

- `penta_agent_ops` keeps `human_checkpoint` on by default for the sensitive
  baseline.
- `high_risk` or `need_independent_provider` reinforce that checkpoint and must
  state the reason.
- `friction_detected` raises the executor's reasoning effort and forces an
  outgoing review to the reviewer, without moving heavy execution elsewhere.
- `quota_pressure` puts the explorer ahead of the canary, and can be raised
  automatically from observed local quota pressure.
- `latency_sensitive` excludes the canary.
- `reviewer_saturated` is only for when the reviewer genuinely cannot keep up.
  It is not the normal answer to friction.

Declared complexity drives model tier: simple and medium tasks use the balanced
model; complex or critical tasks may use the deep-reasoning model when the
router or the log justifies it. Complexity must be recorded by rule, flag, or
log entry — never inferred from cost or personal preference.

## Hard planning rules

Every plan must state:

- skills activated
- skills evaluated and discarded
- the decision about context recall
- the decision about MCP
- the provider plan

Plus:

- Context recall activates proactively when local history is likely and there is
  no sensitive signal.
- MCP-first stays scoped to `reviewer/explorer -> executor` when filesystem,
  commands, tests, or local editing are needed. It is not a universal baseline.
- The canary does not count as an independent provider.
- Distinguish `planning sidecars` (recall, research, second opinion, route
  validation) from `execution sidecars` (review, QA, validator, canary).
- Default posture is balanced-proactive: always evaluate, invoke only on
  sufficient signal.

## Model ID anti-fragility

Do not pin a provider's "top" model in docs or scripts. Routing leads with the
provider's own default alias and only falls back to concrete versions if that
default fails. Concrete IDs are validated by scheduled discovery and reflected
into the agent catalog. When a provider retires an ID, discovery marks it
unavailable and the router continues with the rest instead of breaking.

See `router/model_routing.yaml`.

## Hard boundaries

- Do not expose secrets, `.env` files, SSH material, cookies, credentials,
  private logs, internal IPs, local paths, or personal data.
- Do not treat MCP as universal trust. Keep it conditional and narrow.
- Do not claim token savings, model superiority, or external validation unless
  you measured it in the current system. If there is no measurement, the field
  is `null`.
- Treat vector memory as a rebuildable index, not as the source of truth.
- A degraded probe is not a downed provider. See
  `shared-references/drift-observability.md`.

## Minimal trace

```text
HANDOFF-TRACE: codex asks claude for review via CLI
MODEL-REPORT: {"agent":"codex","provider":"openai","model":"__default__","source":"self_report"}
MODEL-REPORT: {"agent":"claude","provider":"anthropic","model":"__default__","source":"self_report"}
```
