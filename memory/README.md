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
