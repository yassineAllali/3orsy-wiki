---
id: "0040"
title: "CI/CD design session (28 decisions) + codebase audit"
status: accepted
date: 2026-08-19
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# CI/CD design session (28 decisions) + codebase audit

## Decision record

**Input:** a founder grilling session on the CI/CD plan, one question at a time, plus a direct inspection of both repos at `main`. **Deliverable:** [CI/CD Specification](../wiki/engineering/ci-cd.md), which supersedes Engineering Standards §4 and §13. **Jira:** 29 cards, KAN-66 → KAN-94.

### The decisions

| # | Decision | Rationale |
| --- | --- | --- |
| D-5 | **Release-PR model.** `integration` accumulates work; a release PR promotes to `main` | The release diff is a free second review checkpoint for the only reviewer |
| D-6 | **Squash-merge into `main`, prod rebuilt from `main`** | Byte identity was traded for a readable one-commit-per-release history. Safety moves onto D-7 and the smoke suite — which makes build reproducibility load-bearing (`T-FE-22`) |
| D-7 | 🔒 **Every migration must be backward-compatible with the previous image. Expand/contract. Migrations run as a separate deploy step, never on startup** | Flyway undo (`U__`) is Enterprise-only; the Teams tier was discontinued May 2025. Down-migrations are unbuyable at this scale. Without this rule, rollback silently does not exist for exactly the deploys that are risky |
| D-8 | **Enforced by proof, not pattern-matching** — CI boots the `prod-current` image against the new schema and exercises a write path | Founder chose the strongest option over a destructive-DDL linter. `validate` checks structure, not semantics — hence the write path |
| D-9 | **OIDC federation with three scoped AWS roles; prod assumable only inside the `production` environment** | Zero static cloud credentials in repos that agents can write to. Converts the approval gate from a convention into an IAM boundary |
| D-10 | **CalVer image tags `26.8.3`** — year.month.counter, counter resets monthly, auto-applied. Identity is `sha-<commit>` | ♻️ Reverses the Aug 17 semver decision. Semver communicates compatibility to external consumers; there is one consumer and 3orsy controls it. CalVer self-documents during an incident and removes the only human decision in the release path |
| D-11 | **Auto-rollback on prod smoke failure**, one retry, to a task-def revision recorded before the update | One Fargate task, no on-call rotation. Prod broken overnight costs more than an occasional unnecessary rollback, and an unnecessary rollback returns you to a state that worked ten minutes ago |
| D-12 | 🔒 **The migration is never rolled back** | Expand/contract guarantees the previous image runs against the newer schema. The 2am instinct is to undo it; doing so leaves no working image and a half-reverted schema. Written into `RUNBOOK.md` in those words |
| D-13 | **Restore SSG via Angular per-route render modes** | ~250 pages changing a few times a day is squarely SSG. ISR — the modern middle ground — requires a Vercel-supported framework; Angular is not one |
| D-14 | **Green build required before merging to `integration`. No direct push to `integration` or `main`. `main` accepts merges from `integration` only** | Founder framing: *"make mistakes doesn't mean skip failing CI… improve our automated pipeline that gives feedback and doesn't let the agent continue in a bad route."* The pipeline is the steering signal, not a gate on a person |
| D-15 | **All deploys through GitHub Actions; Vercel Git auto-deploy disabled** | Founder: *"avoid direct deployment using Vercel to have a well atomic deployment mechanism."* One mental model, one trigger surface |
| D-16 | **Two frontend builds, UAT and prod; smoke asserts the API origin in each** | Under SSG the API origin is baked in at build time, so promotion between environments is impossible. The assertion is the compensating control — and is exactly what would have caught the live production defect |
| D-17 | **Prod smoke is read-only.** UAT proves the write path | A writing prod smoke test would notify a real negafa about a wedding that doesn't exist and pollute quote-requests-per-day, the one metric Bible §12.4 names. Wiring is still proven: `POST /api/v1/quote-requests` with an empty body must return 400 |
| D-18 | **Shared ALB, separate target group / Fargate service / RDS / log group per environment**, built as a parameterised module | ~$15–20/month over one environment vs ~$35–40 for two full stacks. Splitting later is one DNS record |
| D-19 | 🔒 **UAT holds generated seed data at realistic volume. Production data is never copied to UAT** | Quote requests hold EU couples' names, phone numbers and wedding dates — copying them is GDPR processing without a stated purpose. An anonymisation script was rejected: one missed column and you believe UAT is clean when it isn't. Makes red line #25 structurally true |
| D-20 | **API-first contract rule**, mirroring D-7 one layer up. The generated OpenAPI spec is the contract; `API_USAGE.yaml` is retired | The hand-maintained file was byte-identical in both repos and agreed with neither side of the `/api/v1` cutover |
| D-21 | ⚠️ **Pre-launch exception:** contract changes may be hard cutovers until UAT exists (`T-ENG-01`, W4), then never again | Founder: *"this part is now just an exception as everything is still in local dev — when everything is in place, never do the same"* |
| D-22 | **PR builds cancel in progress; deploys queue and coalesce, never cancel** | Cancelling mid-migration is the worst possible moment — Flyway may hold a lock, or a non-transactional migration is half-applied |
| D-23 | **Interrupts are only what the founder must act on**, plus a three-line daily digest | *If the channel ever produces a message that isn't acted on, it is miscalibrated and something should be removed* |
| D-24 | **The daily digest is sent by the backend, not by CI** | Keeps production database credentials inside the VPC. The alternative required exposing RDS or running a bastion. `nightly.yml` shrinks to audit and scanning |
| D-25 | **Dependency audit is a lifecycle, not a gate:** detect → auto-PR if fixable → expiring waiver if not → escalate at expiry-minus-7-days. **A new unfixable finding blocks the prod deploy, not the build** | Founder-designed. Agents are never blocked for something they cannot fix; the accept-the-risk decision lands where a human is already present. The expiry converts *we accepted this* into *we accepted this until October* |
| D-26 | **`CODEOWNERS` on the pipeline surface** — `.github/**`, `infra/**`, `vercel.json`, `Dockerfile`, `smoke.sh`, `db/migration/**` | A PR that removes a check passes the CI it just edited. Agents may propose any pipeline change; what is blocked is a guardrail disappearing unseen. Founder: *"a good philosophy to use with agents"* |
| D-27 | **One bash+curl smoke script, duplicated in both repos with a byte-identity check** | No dependencies means it runs in both pipelines and on a laptop during an incident. `API_USAGE.yaml` is the counter-example of unenforced duplication |
| D-28 | **No preview deployments** | Validation loop is merge → UAT. Partial substitute in CI: build → serve → curl |
| D-29 | **Coverage tooling deferred** (`T-ENG-27`) | Verified: no JaCoCo, no Karma/Vitest, one test file total. Recommended when picked up: a ratchet, not a fixed 100% target, which incentivises tests written to reach a number |
| D-30 | ♻️ **Feature freeze moved October 1 → October 4** | The old date contradicted W7, which contains three user-visible cards. A freeze everyone quietly works around is worse than an accurate one three days later |
| D-31 | **Closed cards are never reopened.** Gaps become new cards citing the original and explaining the divergence | Founder: agile iteration and continuous improvement. Agents are not blocked from acting; the pipeline gives the feedback |

### What the audit found

Both repos cloned and inspected. **Two production-breaking defects were live on `main`, masking each other:** `environment.prod.ts` used a relative `apiUrl`, so every production API call returned HTML with a 200; and the frontend had cut over to `/api/v1/*` while the backend still served `/api/*`. The deployed site could not load a single vendor.

**Three closed cards had unmet done-when clauses.** `T-FE-03` claimed SSG with `prerender: false` shipped; `T-FE-02` claimed slug resolution with the string `slug` absent from `src/` entirely; `T-FE-11` left sort-by-rating and workspace rating stats live. Each was closed by an agent reporting its own success with a checkmark list, and nothing verified the claims.

📌 **The mechanism that allowed it:** `vercel.json` rewrote every URL to `/`, returning 200. Two of the six smoke assertions therefore **could not fail**. An assertion that cannot fail is not a test.

📌 **The structural fix, and the thing to carry forward:** *a card is not complete until its done-when clause is expressed as a check* — in `ci.yml` if it is checkable from source or the build artifact, in the smoke suite if it needs a running system, or explicitly marked `manual-verify` if it needs human judgement. That converts founder review from checking everything shallowly to checking the few things only a human can judge.

### Consistency with the August 16 reversal

D-8 and D-20 add mechanical CI enforcement, which sits near the Aug 16 decision that a red line stays guideline-only until actually violated in practice (Bible §14 rule #28). **They do not contradict it, for two different reasons.** The contract rule *was* violated in practice, on Aug 18, by the unilateral `/api/v1` cutover — rule #28 is satisfied exactly as written. The migration rule is enforced pre-emptively because it is the one class of mistake that **cannot be undone by rolling back**; the Aug 16 reasoning ("mechanize a rule later only if it's actually violated") assumes a first violation is survivable, and here it is not. Neither is a pattern-matcher against free-form bilingual copy, which is what Aug 16 rejected.

### Not decided — carried forward

- **`T-SUP-06` Fondateur terms in the vendor agreement now, or in W5** — determines whether counsel reviews once or twice, and whether the first vendors sign terms that later change
- **`VERCEL_TOKEN` rotation cadence** — the one static credential remaining after D-9; needs a `RUNBOOK.md` entry
- **Slug source language** (`T-API-19`) — FR or AR name as the slug source is an SEO decision, not an implementation detail
- **Jira sequence-prefix backfill** — new cards carry no `001–079` prefix and old prefixes no longer match Roadmap §4.1. Due dates are the reliable sort until fixed
