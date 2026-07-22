# Memory Contract

Runtime memory is local state and is not included in this public repository.

Recommended pattern:

- Keep append-only logs as the source of truth.
- Treat vector indexes as rebuildable derivatives.
- Redact private paths, secrets, personal data, internal IPs, hostnames, and raw
  logs before sharing anything.
- Summarize experience into public lessons only after manual review.

Example public event shape:

```json
{
  "agent": "codex",
  "role": "executor",
  "status": "success",
  "lesson": "Keep MCP conditional and trace handoffs explicitly.",
  "sensitive_fields_redacted": true
}
```

## Two layers, one source of truth

Operational memory and contextual memory answer different questions and should
not be merged into one index.

| Layer | Answers | Shape |
|---|---|---|
| Operational | "which command or strategy worked here before?" | append-only events, synthesized lessons |
| Contextual | "what did we decide, and why?" | decision, outcome, and handoff documents |

The vector collections are **always derived**. The append-only files remain
canonical. If an index is empty, rebuilding, or unavailable, recall must fall
back to a lexical search over the canonical files rather than reporting that no
history exists — those two outcomes look identical to the caller and are not.

## Recall quality rules

A retrieval result is not proof of a decision. Before acting on one:

- Prefer hits that carry an ID, a date, a source agent, and a visible score.
- A hit with no summary, no decision or outcome, and no provenance is a lead,
  not a finding.
- If index status reports a gap or zero points, ask for the canonical fallback
  explicitly.
- When a retrieved context contradicts the current working tree, verify the file
  or command output before acting. The tree wins.
- Do not call a recall "semantic" if what came back was only commands, a
  catalog, or operational lessons.

## Reindexing

The derived index is rebuilt on a schedule, and rebuilding must be idempotent
and continuous — a reindex in progress cannot make recall silently return
nothing. Redaction is applied at index time, not at query time, so a secret
never enters the collection in the first place.

## Rollback

To disable memory hooks without touching source, use the host's hook-disable
setting or restore the previous configuration from backup. To reset local state,
move the append-only files to a dated backup directory and let the scripts
recreate them. Do not delete logs by default; that destroys the audit trail
which is the entire point.

## Commit authorship

Commits in this project are authored by the human. Do not add co-author or
equivalent trailers unless explicitly asked.
