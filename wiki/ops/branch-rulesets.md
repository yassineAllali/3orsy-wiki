# Apply branch rulesets

How-to: put the four [CI/CD branching](../engineering/ci-cd.md#branching) rules on `integration` and `main` with GitHub rulesets. Deferred until rulesets are affordable (T-ENG-15 / KAN-80); until then the rules are kept by hand. Source: `3orsy-api/docs/RULESETS_SETUP.md` (2026-08-26), moved here 2026-12-06.

Do it once per repo, as repository admin: **Settings → Rules → Rulesets → New branch ruleset**. Status checks only appear in the picker after `ci.yml` has run once on the branch.

## One ruleset per branch
| Setting | `integration` | `main` |
|---|---|---|
| Name | `integration-branch-protection` | `main-branch-protection` |
| Enforcement | Active | Active |
| Target | pattern `integration` | pattern `main` |
| Restrict deletions | on | on |
| Require a pull request | on, 0 approvals, dismiss stale approvals, require approval of the most recent push | same |
| Require status checks, branch up to date | see below | see below |
| Block force pushes | on | on |
| Require linear history | on | on |
| Bypass list | **empty — nobody, founder included** | **empty** |

## Required status checks
- **`3orsy-api`:** `Build and Test` and `Dependency Audit` on both branches; `main` also `Enforce integration→main flow` (rule 3). Not `Migration Compatibility Proof` (conditional).
- **`3orsy-ui`:** job names in `ci.yml` are `check-branch` (the integration-only rule, PRs to `main`), `typecheck`, `test`, `security`, `i18n-parity`, `contract-check`, `build`, `workflow-lint`. Which of them are required: `UNKNOWN — needs owner`.

## Verify
Each must fail:
1. Direct `git push origin integration` → rejected.
2. PR to `integration` with a failing test → merge blocked.
3. PR from a feature branch to `main` → the integration-only check fails.
4. `git push --force origin integration` → rejected.

## Emergency changes
Never disable a ruleset or add a bypass. Go through the normal flow: feature branch → PR to `integration` → green → PR `integration` → `main`.
