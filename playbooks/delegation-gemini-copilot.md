# Playbook: direct delegation to explorer and canary CLIs

When and how the reviewer and the executor delegate straight to the explorer or
the canary CLI without a full handoff. Relevant when the executor is credit
constrained, or the task is research and validation with no new code to write.

## Principle

> The explorer and the canary stop being pure fallback when the executor is
> limited. The reviewer can invoke them directly as a subprocess for bounded
> tasks. The human sees the result; no formal handoff is created unless the
> output requires a decision.

## Delegation criteria

| Task | Delegate to | Mode |
|---|---|---|
| Research on practices, configuration, comparisons | 🌐 explorer | headless |
| Validating a technical decision already made | 🌐 explorer | headless |
| Review of existing code, pattern suggestions | 🤖 canary | headless |
| Analysis of a local diff or PR | 🤖 canary | headless |
| Writing new code | 🔍 reviewer, directly | — |
| Complex infra or pipeline work | 🛠️ executor | MCP |

## Headless invocation

Keep external CLIs in a read-only or plan approval mode. Never enable an
auto-approve flag for a delegated call.

```bash
# Explorer, bounded query, non-interactive
<explorer-cli> -p "<prompt>" --output-format text --approval-mode plan 2>&1

# Long context goes through stdin, not the argument list
echo "<long context>" | <explorer-cli> -p "<concrete question>" --output-format text --approval-mode plan 2>&1

# Canary, bounded query
<canary-cli> -p "<prompt>" 2>&1
```

Keep prompts to roughly 2000 words. Beyond that, use a formal handoff instead.

## When not to use a headless CLI

- The task requires acting on files (edit, create) → reviewer or executor.
- Context exceeds what fits in one prompt → formal handoff.
- The answer needs a human checkpoint before acting → present output and wait.
- It involves internal IPs, VPN routes, or credentials → **do not delegate to an
  external CLI at all**.

## Signal to the human

Mark every delegation on its own line:

```text
🔄 SUBAGENT: 🔍 reviewer 🎯 → 🌐 explorer (headless, research)
🔄 SUBAGENT: 🔍 reviewer 🎯 → 🤖 canary (headless, code review)
```

The result is folded into the answer directly; it does not generate a separate
file unless asked.

## Cost note

Sidecar CLIs typically run on a personal OAuth session or subscription rather
than on the system's metered credits, which is exactly why they are attractive
under quota pressure — and exactly why their output still needs review. Default
to the balanced model tier; reserve the deep-reasoning tier for work declared
critical or complex in the briefing.
