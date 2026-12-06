---
id: "0047"
title: "CI/CD security gates rationalized (T-ENG-15, T-ENG-16, T-ENG-17)"
status: accepted
date: 2026-09-03
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# CI/CD security gates rationalized (T-ENG-15, T-ENG-16, T-ENG-17)

## Decision record

**Input:** grilling session on T-ENG-16 and T-ENG-17, reviewing existing infrastructure against card requirements.

| # | Decision | Rationale |
| --- | --- | --- |
| D-44 | **T-ENG-15 (branch rulesets) confirmed done.** KAN-80 → Done | Rulesets already applied to both repos. `enforce-integration-source` status check in `ci.yml` blocks PRs to `main` not from `integration`. Documentation ready at `docs/RULESETS_SETUP.md` |
| D-45 | **T-ENG-16 (three-role OIDC split) deferred indefinitely.** Single `github-actions-deploy` role is sufficient | OIDC already working — both `deploy-uat.yml` and `deploy-prod.yml` use OIDC with zero static AWS credentials. Workflow triggers enforce branch constraints (`integration` only, `workflow_dispatch` only). Real security comes from T-ENG-15 (blocks workflow tampering). Three-role split adds marginal defense-in-depth value. Revisit if T-ENG-09 security review recommends it |
| D-46 | **T-ENG-17 (production GitHub Environment) not required for launch.** KAN-82 → Done | Existing layers sufficient: OIDC (no static credentials), branch protection (T-ENG-15), manual `workflow_dispatch` trigger, no GitHub secrets in workflow. Solo founder would self-approve own deploys anyway. Human approval gate already exists: must manually trigger `workflow_dispatch` in GitHub UI |
| D-47 | ♻️ **CI/CD Specification §4 and §10 updated to reflect actual implementation** | The Aug 29 T-ENG-01 entry already noted single-role implementation; this formalizes it as the design, not a deviation. §10's GitHub Environment requirement removed as not-required-for-launch |

**What the existing infrastructure provides:**

- OIDC federation via `github-actions-deploy` role — zero static AWS credentials ✅
- Branch rulesets on both repos — no direct push, force-push blocked, `main` ← `integration` only ✅
- `deploy-uat.yml` triggers only on `push: [integration]` ✅
- `deploy-prod.yml` triggers only on `workflow_dispatch` — manual action required ✅
- No GitHub secrets in workflows — all AWS access via OIDC ✅

**Propagated to:** [CI/CD Specification](../wiki/engineering/ci-cd.md) §4, §10 · Jira KAN-80, KAN-81, KAN-82

**Not changed:** No red line affected. D-9 (Aug 19) described the three-role design as the spec; this entry records that the simpler implementation is now the accepted design. The security posture is unchanged — OIDC + branch protection + manual trigger provides equivalent protection.
