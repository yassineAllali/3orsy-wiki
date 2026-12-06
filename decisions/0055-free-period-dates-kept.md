---
id: "0055"
title: "Free-period dates kept despite the launch delay"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: [pricing.free-end, pricing.paid-start]
---

# Free-period dates kept despite the launch delay

## Context

The vendor free period (until 30 September 2027, paid from October 2027) was reasoned from a November 2026 launch giving vendors one full wedding season free. Launch is now on hold ([0053](0053-launch-on-hold-plan-archived.md)).

## Decision

The dates stay as stated in `facts.yaml` and the Contrat, whatever the new launch date.

## Consequences

- If launch slips far, vendors get less than a full season free; the business-model reasoning no longer fully holds and the new plan should flag it rather than silently change the dates.
