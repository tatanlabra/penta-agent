# Handoff Template

```yaml
metadata:
  from: codex
  to: claude
  via: CLI
  model: __default__
  timestamp: YYYY-MM-DDTHH:MM:SSZ

immutable_decisions:
  - Codex remains the local executor.
  - Do not request private files or credentials.

artifacts:
  - path: public/path/to/file.md
    note: sanitized public artifact

essential_context:
  - What changed.
  - What was rejected.
  - What still needs review.

task:
  - Review claims and risks.

verification:
  - Report findings with file and line references.

risks:
  - No private data should be requested.
```

HANDOFF-TRACE: codex asks claude for review via CLI
