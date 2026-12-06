---
id: "0065"
title: Infrastructure docs move to the wiki, verified against live AWS, names only
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: [engineering.monthly-cost]
---

## Context

Infrastructure was described in four places that disagreed: `3orsy-api/CLAUDE.md`, `3orsy-api/infra/INFRASTRUCTURE.md`, `3orsy-api/infra/README.md` (provisioning guide) and `3orsy-ui/guides/INFRASTRUCTURE.md` (identical copy). A read-only check of the live account on 2026-12-06 settled the conflicts and showed that alerting, database access, the ECR lifecycle policy and the AWS Budget were documented as in place but are not deployed.

## Decision

The wiki owns all infrastructure knowledge: [infrastructure](../wiki/engineering/infrastructure.md) (what is deployed) and [infrastructure runbook](../wiki/ops/infrastructure-runbook.md) (how to operate and rebuild). The repo documents are deleted in Phase 4. The wiki keeps resource names only — no account ID, ARNs, resource IDs or endpoints. Monthly cost is the provisioning guide's itemised estimate, {engineering.monthly-cost: ~$73/month}.

## Options considered

- Copy the full inventory with IDs — goes stale silently and exposes account structure while repos are public.
- Keep ~$50–80/month from Notion, or ~$77 / ~$80–90 from the repo docs — none itemised; the itemised estimate was chosen.
- Record unverified values as the docs stated them — rejected; live AWS was read instead.

## Consequences

- Live values replaced documented ones: start period 180 s (repo `infra/params` says 120 s and is a stale snapshot), grace period 180 s, prod task memory 1024 MB, ECS container health check uses readiness (standards said liveness), UAT host `api-uat.3orsy.ma` (the API `CLAUDE.md` said `uat-api`).
- The four missing pieces are open questions, scheduled by the re-plan ([decision 0053](0053-launch-on-hold-plan-archived.md)).
- Re-verify the infrastructure page against the account before relying on it.
