# Visual Conventions

Canonical output style toward the human, who is the last agent in the chain.
Applies identically to every agent, so the human does not have to learn a
different dialect per provider.

## Purpose

The human needs to follow what each agent does as a **control board**: token
efficient, with clear visual signals and explicit handoffs by agent and model.

## Canonical emoji

### By agent

| Emoji | Agent | Main role |
|---|---|---|
| 🎭 | Orchestrator | External orchestration |
| 🛠️ | Executor | Technical coordinator and executor |
| 🔍 | Reviewer | Review, audit, support |
| 🌐 | Explorer | Fallback, exploration, validation |
| 🤖 | Canary | Secondary fallback, IDE-native |
| 👤 | Human | Final validator |

### By model tier

Use aliases, not pinned versions. The point of the tier emoji is to show which
cost/latency band is being spent, not to advertise a model name.

| Emoji | Tier |
|---|---|
| ⚡ | fast / cheap |
| 🎯 | balanced (default reviewer tier) |
| 🧠 | deep reasoning (declared complex or critical work only) |
| 🔧 | executor, lightweight |
| 💻 | executor, full |

### By status

| Emoji | Meaning |
|---|---|
| ✅ | done / pass |
| ⚠️ | warn, non-blocking |
| ❌ | fail / blocker |
| 🔄 | in progress |
| 📊 | insight / quantitative fact |
| 🎯 | key decision |
| 🔬 | evidence / verification |
| 📝 | operational note |
| 🚧 | pending / next step |

## Explicit handoff line

When another agent is activated or the effective model changes, mark it on its
own line:

```text
🔄 HANDOFF: 🔍 reviewer 🎯 → 🛠️ executor 💻 via MCP
```

For a local subagent:

```text
🔄 SUBAGENT: 🔍 reviewer → explorer (read-only, thorough)
```

This convention coexists with the formal `HANDOFF-TRACE:` line. The formal trace
is still required in logs and archived handoffs; the emoji line is for the
human.

## Board structure for multi-step tasks

Short blocks with visual headers instead of long paragraphs:

```text
🎯 Plan: <one line, the decision>
🔄 Doing: <file:line or action>
✅ Done: <what changed, one line>
📊 Insight: <non-obvious observation>
🚧 Next: <next step or pending decision>
```

## Token efficiency

- Table over prose when there are more than two comparable items.
- Markdown links to `file#L10-20` instead of pasting code blocks.
- Do not repeat what the human just asked.
- Final summary of three sentences or fewer unless more is requested.
- When editing files: one line per file, one line on what changed.

## Anti-patterns

- ❌ Narrating internally ("let me check...", "I'm going to think about...").
- ❌ Repeating the full plan after every step.
- ❌ Decorative emoji with no information.
- ❌ Pasted code blocks where a link would do.

## When not to apply

- One- or two-sentence answers: the emoji add noise, not signal.
- Machine-bound output (JSON, YAML, logs): no emoji.
- `HANDOFF-TRACE:` and `MODEL-REPORT:` lines: strict text, no emoji.
- MCP handoffs between agents: the output goes to a machine, not to the human.
