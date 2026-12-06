---
id: "0051"
title: "T-ENG-28 Workflow linting deferred to backlog"
status: accepted
date: 2026-09-07
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# T-ENG-28 Workflow linting deferred to backlog

## Decision record

**Input:** founder decision during T-ENG-28 review. Assessed as overkill for current stage.

| # | Decision | Rationale |
| --- | --- | --- |
| D-57 | **T-ENG-28 deferred to backlog.** `actionlint`  • `zizmor` workflow security linting not required for launch | CODEOWNERS already gates workflow changes to founder review (T-ENG-18). Limited workflow surface area pre-launch. No external contributors. Automated linting adds value but is not launch-blocking. Can revisit when workflow complexity increases or if agent-generated security issues surface in practice |

**Activation triggers** (any one): External contributors join · Workflow security issue found in review · Post-launch when adding complex workflows (e.g., nightly jobs, scheduled tasks) · Third team member hired

**Changed:**

- [First Launch Roadmap](../wiki/roadmap/archive/launch-plan.md) §4 W2 section — `013` marked as ⏸️ deferred · §5 T-ENG-28 card marked deferred with activation triggers · §9-W11 deferred list updated
- Jira KAN-93 — labeled `deferred` + `backlog`, due date cleared, deferral comment added

**Not changed:** T-ENG-19 (baseline hardening) remains complete. CODEOWNERS protection (T-ENG-18) provides manual review gate on workflow changes.
