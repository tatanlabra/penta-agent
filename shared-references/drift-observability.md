# Drift Observability

The system is allowed to fail and degrade to a fallback. What it is not allowed
to do is fail silently.

A fallback that works without leaving a trace is the real failure, because the
system keeps "running" while deciding on stale or wrong inputs. Everything below
exists to make degradation visible instead of comfortable.

## The problem this solves

The first version of the board was pull-only. It detected drift correctly and
nobody found out, because looking at it required already suspecting something
was wrong. Detection without delivery is not observability.

## Rules

**Notify on transitions, not on state.**
A scheduled refresh regenerates the board and raises a desktop notification only
when a check changes colour (`green -> yellow|red` at critical urgency; recovery
closes the notice). Notifying on state means the same problem alerts on every
tick until people mute the channel.

**Give each check a stable replace-id.**
Tag notifications per check so one recurring problem updates its own notice
instead of stacking new ones.

**Every check carries a `since`.**
A red that has been red for three weeks is a different fact from a red that
turned five minutes ago. Without `since` they render identically and the older,
worse one looks routine.

**A degraded probe is not a downed provider.**
`status: degraded` marks failures of the measurement environment — the probe was
OOM-killed, timed out, or the binary was missing. It must not block the model.
Only a real provider rejection blocks. The corrective action is the opposite in
each case: fix the probe, or fix the routing. Conflating them makes the system
route around a provider that was never broken.

**Measure the fallback rate.**
Count selections served by fallback over a rolling window. A fallback rate that
climbs quietly is the earliest signal that a primary path is rotting.

**Append the board to a time series.**
One append per refresh, recording which checks are not green and since when. A
board without history cannot distinguish a blip from a trend.

## Minimal check shape

```json
{
  "check": "agent_<provider>",
  "status": "green",
  "since": "2026-07-21T00:00:00Z",
  "detail": "discovery fresh, probe ok"
}
```

`status` is one of `green`, `yellow`, `red`, or `degraded`. Only the first three
describe the subject of the check; `degraded` describes the measurement.

## What is not included here

The local implementation — refresh service, notification helper, renderer, and
data collector — is machine-specific and stays out of this repository. The part
worth publishing is the contract, not the wiring.
