---
name: handoff-protocol
description: Structured briefings for handing work from one agent to another without dumping all context.
---

# Handoff Protocol

## Activate When

- The agent that continues the work changes.
- A deliverable moves to human review.
- A reviewer needs enough context to audit a decision without taking over the
  whole session.

## Required Fields

- `metadata`: origin, destination, transport, model, timestamp.
- `immutable_decisions`: what should not be re-litigated.
- `artifacts`: files, diffs, outputs, or links.
- `essential_context`: compact context only.
- `task`: what the receiver must do.
- `verification`: how to decide whether the handoff succeeded.
- `risks`: sensitive data, uncertainty, or blockers.

## Trace Line

```text
HANDOFF-TRACE: <origin> asks <destination> via <transport>
```
