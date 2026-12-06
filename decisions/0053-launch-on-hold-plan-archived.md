---
id: "0053"
title: "Launch on hold, old plan archived, fresh plan pending"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: [roadmap.launch-date, roadmap.freeze-date, roadmap.checkpoint-date, roadmap.day1-vendor-target]
---

# Launch on hold, old plan archived, fresh plan pending

## Context

The launch plan targeted a public launch around 1 November 2026, with a 15 September launch-scope checkpoint and a 4 October feature freeze; it was last edited 2026-09-07. Work then paused. As of 2026-12-06 3orsy has not launched, has no launch date, and the checkpoint was never held.

## Decision

- Launch is **on hold with no date**.
- The old launch plan, its task cards and the Northstar roadmap are archived as a dated snapshot in `wiki/roadmap/archive/`. Nothing in them is current; they are input for the new plan, not instructions.
- The four plan facts (`roadmap.launch-date`, `roadmap.freeze-date`, `roadmap.checkpoint-date`, `roadmap.day1-vendor-target`) are retired, never reused.
- A **new plan** is built from scratch after this migration merges: based on deep research, with a clear inventory of what is already done (from Jira KAN and the code in `main`) and what is left, continuing what has been built.
- The red-line human-only item "the September 15 scope decision" becomes "launch-scope decisions: launch date, cities, what enters or leaves launch scope".

## Options considered

- Keep the plan live with dates removed — rejected: old sequencing stays mixed with current content.
- Keep reusable parts (thesis, criteria, risks) live — rejected: the whole plan is to be redefined and rediscussed.

## Consequences

- Until the new plan exists, the wiki has no current roadmap; Jira holds what was in flight.
- Launch criteria that depended on deferred work (response-time median, branch rulesets, alarms to phone) are not carried forward automatically; the new plan decides.
- The free-period dates are unaffected ([0055](0055-free-period-dates-kept.md)).
