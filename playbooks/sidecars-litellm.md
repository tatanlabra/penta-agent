# Playbook: cheap sidecars behind a local gateway

Small, cheap models routed through a local gateway (LiteLLM or equivalent) are
**first-class sidecars**, held to the same auditable contract as any other
external agent.

They existed before that was true, and that was the problem: the gateway was
running, the API keys were configured, and delegations went out with no trace at
all. The low-level helper wrote the prompt to a temp file and discarded it, the
gateway was excluded from scheduled discovery, and the catalog listed those
models with `observation_count: 0`. Untraced delegations against models nobody
had ever verified.

## When to use them

Small, non-sensitive, short-context tasks where the result is auxiliary evidence
and not a decision:

| Alias | Use |
|---|---|
| `cheap` | Summaries, classification, extraction |
| `cheap-code` | Shallow code review, explaining errors |
| `cheap-reasoner` | Bounded reasoning, only when the primary agent asks |
| `<vendor>-long` | Long context, manual use |
| `cheap-<vendor>-stable` | Stable fallback if the newer fast model fails |

Keep aliases stable and let them resolve to concrete models through routing, so
retiring a model does not mean editing every playbook.

**Do not** use them for architecture decisions, final patches, anything on the
critical path, or anything touching internal data (IPs, VPN, credentials,
`.env`, personal or institutional data).

## How to invoke them

Always prefer the auditable bridge over calling the gateway directly:

```bash
scripts/agent/litellm-bridge run \
  --caller <agent> --mode review --model cheap-code task.md
```

Modes: `plan | review | patch | test | explain` — the same contract as
`agy-bridge`.

Each run leaves persistent evidence under `.agents/runs/<run_id>/`:

```text
request.md   prompt actually sent, after the sanitization preflight
result.md    model response
status.json  run_id, caller, mode, model, status, exit_code, timings
stderr.log   raw error, if any
redact.log   preflight output
```

Returned status: `success` | `partial` | `blocked`.

The redaction preflight runs **before** every call. These are external
providers, and a secret that leaves does not come back. If the preflight rejects
the prompt, the run ends as `blocked` and nothing is sent.

The low-level helper still exists — the bridge itself uses it — but it must not
be called directly for real delegations, because it leaves no evidence.

> `scripts/agent/litellm-bridge` is not included in this repository. The
> contract is the publishable part; the wiring is machine-specific. Use
> `scripts/agent/agy-bridge` as the reference shape.

## Automatic verification

The gateway participates in scheduled model discovery, so every alias is probed
on its own against the local endpoint — a loopback probe, no quota spend — and
the result shows up on the board as a per-provider check. If a vendor stops
responding, it is visible there and it notifies, like any other provider.

```bash
python3 scripts/model_router.py discover --provider <gateway>
python3 scripts/model_router.py select --provider <gateway> --role reviewer --json
```

## On rejecting a provider

Not every available model deserves integration. A provider was evaluated and
left out because it has no public API: the only access was community clients
hitting the private web-client endpoint with the account's personal
credentials.

The reasoning generalizes:

- Using personal credentials against an undocumented endpoint risks the account
  and contradicts the data-safety rules.
- It breaks on every web-client change, with no stability or deprecation
  contract.
- There is no API key to store, because no such thing is issued.

Record the re-evaluation condition — here, an official API with its own key —
and revisit it during periodic audit rather than relitigating it ad hoc.

See `playbooks/delegation-gemini-copilot.md` for the explorer and canary paths.
