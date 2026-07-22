---
name: recall-context
description: Recover prior local context — decisions, handoffs, and patterns — before redoing work that already has history.
---

# Recall Context

Recover enough context to continue a task without reconstructing an entire
conversation.

## Activate When

- The request refers to prior work: "what we did", "how we solved it", "last
  time".
- The area has a high probability of local history.
- Architecture decisions or adopted patterns are needed and are not written down
  anywhere canonical.

## Do Not Activate When

- The canonical memory files already contain the answer.
- The task is genuinely new, with no applicable history.
- The data involved is sensitive — private addresses, credentials, VPN, tokens.
  Do not run broad searches over it.
- The query is too abstract to yield identifiable technical keywords.

## Protocol

1. **Check canonical memory first.** If the topic is already summarized there,
   use that to narrow the query instead of searching wide.
2. **Extract two to four specific technical keywords** — file names, functions,
   commands, error strings. Avoid generic terms like "code" or "error".
3. **Query the contextual layer**, then the operational layer. Classify what
   came back honestly:
   - *semantic context*: a result with summary, decision or outcome, agent,
     date, and provenance.
   - *canonical context*: the semantic layer returned nothing useful, but the
     event was recovered from the append-only source.
   - *operational only*: commands and lessons. Use it for strategy, not as
     historical decision.
4. **Judge quality before trusting it.** A hit with no summary, no outcome, and
   no provenance is a lead, not proof. If index status reports a gap or zero
   points, request the canonical fallback — do not conclude that no history
   exists.
5. **Fall back to raw session transcripts** only for exact textual evidence, or
   when the layers above return nothing applicable. Exclude internal reasoning
   blocks.
6. **Rank and present**: contextual decision → canonical evidence → operational
   lesson → transcript fragment. Keep transcript fragments short and few.
7. **Decide what to do with it.** Relevant context gets folded into the task.
   Undocumented key decisions should be promoted into canonical memory. Context
   that contradicts the current working tree gets flagged explicitly — and the
   tree wins until verified.

## Quality Control

- Never surface internal reasoning blocks or token accounting.
- Too many results means the query was too broad; add a keyword or bound the
  time range.
- Do not call a recovery "semantic" if only commands or catalog entries came
  back.
- Never reproduce private addresses, credentialed paths, or tokens in the
  output.
