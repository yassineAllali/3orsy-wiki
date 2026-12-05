---
id: "0034"
title: "The API backlog merge (Bible v4.0, Roadmap v4.0)"
status: accepted
date: 2026-08-15
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# The API backlog merge (Bible v4.0, Roadmap v4.0)

## Decision record

**Input:** the August 2 API backlog (`BACKLOG.md`), re-read against the existing Notion set. The founder brainstorm and the July 31 launch roadmap were re-submitted alongside it but proved identical to material already absorbed, so neither changed anything on its own.

**What was adopted as written.** Every architecture decision in the API backlog that did not conflict with prior policy is now standing policy in Engineering Standards §2: ECS Fargate · RDS PostgreSQL 16 single-AZ · Flyway with `ddl-auto: validate` · S3 behind CloudFront with OAC · Parameter Store SecureString · Caffeine 15-minute cache on categories and regions · the 200/800/1600 WebP image pipeline · ECR keep-last-10 · CloudWatch → SNS → Lambda → Telegram · 7-day RDS backups · `/api/v1/` · dual AR/FR columns · HikariCP tuning · the four rate-limit tiers · 100% domain coverage with integration tests deferred.

**Conflicts resolved.**

| # | Conflict | Decision | Reason |
| --- | --- | --- | --- |
| D-1 | API backlog: `main` → UAT. Brainstorm and Engineering Standards: `integration` → UAT, `main` → prod | **`integration` → UAT, `main` → prod** | Two sources against one. A `main` that auto-deploys to UAT leaves no branch meaning "released" |
| D-2 | API backlog: on-demand UAT, spun up and torn down. Prior policy assumed a standing UAT | **Persistent through launch**; teardown scripts still built, teardown itself is a post-launch cost measure | Agents merge daily and the smoke suite needs a live target. A UAT that must be created first is a UAT that gets skipped |
| D-3 | API backlog placed quote-request tracking in the post-launch epic (P3) | 🚩 **P0** — `T-API-03` | Four existing commitments read from that table: red line #26, the measured 24h SLA, the one metric in Bible §12.4, and the monthly vendor value report. None of them survives a request that was never stored |
| D-4 | API backlog put load testing (P3) and the security epic (P1) below blocker level; the founder brainstorm marks both P0 | **Both P0** | A load test run after launch is a post-mortem. A marketplace holding couples' contact details and vendors' phone numbers does not launch on a P1 security posture |

**Structural changes.**

- **New `API` track** in the launch roadmap (twelve cards). `ENG` had been carrying platform and application work together; they have different gates. Boundary: if it ships inside the application image it is `API`, if it is what the image runs on or the pipeline that puts it there it is `ENG`.
- **New `FE` track, explicitly a placeholder.** ⚠️ The frontend has no task-level plan equivalent to the backend's. Rather than let the asymmetry pass unremarked, it is one card (`T-FE-01`, week 2) plus a launch criterion, so it cannot go quietly missing.
- **New `T-ENG-12`** — RUNBOOK and operational docs, week 10.
- **`T-ENG-05` widened:** the red-line suite now runs over backend output too — API responses, seed data, migration fixtures. A fabricated testimonial in a seed migration is a fabricated testimonial.
- **`T-TRU-04` widened:** the CNDP question now includes the analytics event store. The API backlog specified hashed IPs and search queries retained forever; indefinite retention of that pair is a question for counsel, not a default.
- **Roadmap §4 is new — a numbered execution sequence**, 001 to 050, mirrored to Jira as a summary prefix and a due date so the board reads top-to-bottom in the order the work happens.

**Not changed.** No red line was added, removed or weakened. §14 stands as it did in v3.0; D-3 makes red line #26 provable rather than aspirational, which is a mechanism change, not a policy change.
