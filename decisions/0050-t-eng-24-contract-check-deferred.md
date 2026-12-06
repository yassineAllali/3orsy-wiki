---
id: "0050"
title: "T-ENG-24 Contract check deferred to backlog"
status: accepted
date: 2026-09-07
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# T-ENG-24 Contract check deferred to backlog

## Decision record

**Input:** founder decision during task review. T-ENG-24 (frontend CI contract check against generated OpenAPI spec) deferred to post-launch backlog.

| # | Decision | Rationale |
| --- | --- | --- |
| D-56 | **T-ENG-24 deferred to backlog.** Automated contract checking between frontend and backend not required for launch | Manual coordination of API-frontend contract changes is acceptable pre-launch. T-API-15 (generated OpenAPI spec) still proceeds — the spec exists, the automated check against it is deferred. No repeat of the Aug 19 `/api/v1` incident expected given current team size and review process |

**Changed:**

- [First Launch Roadmap](../wiki/roadmap/archive/launch-plan.md) §4 W3 section — `026` marked as deferred · §5 T-ENG-24 card marked deferred with rationale · §9-W11 deferred list updated · §13 launch criteria reworded to note deferral
- Jira KAN-89 — labeled `deferred` + `backlog`, due date cleared, deferral comment added

**Not changed:** T-API-15 (OpenAPI spec generation) remains in plan. The generated spec becomes the canonical contract reference; only the automated CI assertion is deferred.
