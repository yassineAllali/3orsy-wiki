---
id: "0048"
title: "T-ENG-18 CODEOWNERS implemented (KAN-83)"
status: accepted
date: 2026-09-04
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# T-ENG-18 CODEOWNERS implemented (KAN-83)

## Decision record

**Input:** Card T-ENG-18 was marked Done on September 3 but CODEOWNERS file was never created. Identified during session review — matches the "completion dump" failure pattern from Decision Log (an agent reporting success with a checkmark list, nothing verifying the claims).

| # | Decision | Rationale |
| --- | --- | --- |
| D-48 | **CODEOWNERS file created at `.github/CODEOWNERS`** | Standard GitHub location. Protected paths: `.github/**`, `infra/**`, `Dockerfile`, `presentation/src/main/resources/db/migration/` |
| D-49 | **Owner is `@yassineAllali` (GitHub username)** | Solo founder. Team/org syntax not available until GitHub Team tier |
| D-50 | **Enforcement is advisory only (GitHub Free).** Auto-enforces on Team upgrade | GitHub Free shows suggested reviewers in PRs but doesn't block. Enforcement activates automatically when upgrading — 5-minute activation documented in `docs/BRANCH_PROTECTION_STATUS.md` |

**What was delivered:**

- `.github/CODEOWNERS` with guidance comment for adding future sensitive files
- Paths adjusted to actual project structure (`presentation/src/main/resources/db/migration/` not generic `db/migration/`)
- Frontend repo already has CODEOWNERS (confirmed during grilling)

**Propagated to:** Jira KAN-83 (implementation comment added, transitioned to Done)

**Not changed:** No red line affected. D-26 (Aug 19) established the policy; this entry implements it.
