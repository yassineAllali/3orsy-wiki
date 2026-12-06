# CI/CD

Reference: branching, versioning, migrations, auth, environments, deployment, smoke suite, contract, concurrency, security gates, alerting. **Wins over [engineering standards](standards.md) on anything pipeline-shaped.** Rationale: [decision 0040](../../decisions/0040-ci-cd-design-session-codebase-audit.md) (D-5→D-34) and [0047](../../decisions/0047-ci-cd-security-gates-rationalized.md). Source: Notion CI/CD Specification, last edited 2026-09-03 (migrated 2026-12-05). The Aug 19 "verified state" audit table is history → decision 0040.

Repos: `3orsy-ui` (Angular 21.2, Vercel) · `3orsy-api` (Spring Boot 4.0.2 / Java 21, ECS Fargate).

## Branching
`feature/*` →PR→ `integration` →release PR→ `main` · `integration` → UAT auto · `main` → prod manual.

Hard rules (rulesets on both repos, no bypass list, founder included — rulesets are T-ENG-15, deferred post-launch):
1. No direct push to `integration` or `main`.
2. Green build required to merge into `integration`.
3. `main` accepts merges from `integration` only — status check on `head_ref == 'integration'`.
4. Linear history; force-push and deletion blocked.

Squash-merge to `main`. Prod **rebuilds** from `main`, so it is not the SHA that ran on UAT; safety rests on migrations and the smoke suite. Because prod rebuilds: `.nvmrc` + `engines` pin Node exactly; `npm ci` everywhere. Holding a card back at release means reverting it on `integration` first — you ship a prefix, not a selection.

## Versioning
- Image identity: `sha-<commit>` (what task definitions reference).
- Human alias: CalVer `26.8.3`, counter resets monthly, auto-applied on release merge.
- Pointers: `prod-current`, `uat-current`.
- ECR tag immutability on; lifecycle keeps 10 and **excludes** `prod-current` and `uat-current`, or the rollback target expires.

## Migrations
> Every migration must leave the database readable and writable by the immediately previous image. Additive only in one release; drop, rename, type-narrow or new `NOT NULL` without default split across two releases (N adds and dual-writes, N+1 removes). Migrations run as their own deploy step, before the service update — never on startup.

Flyway undo is Enterprise-only, so down-migrations are unavailable. **The migration is never rolled back** — written in `RUNBOOK.md` in those words.

CI proof, path-filtered to `db/migration/**`: throwaway Postgres → apply all migrations → pull `prod-current` → boot it with Flyway disabled → assert readiness → exercise one write path (`validate` checks structure, not semantics).

Also: `ddl-auto: validate` pinned, `baseline-on-migrate` dropped.

## AWS auth
OIDC, zero static cloud credentials. One role, `github-actions-deploy` (ECR push/pull, ECS update, migrate task), assumable from `repo:yassineAllali/3orsy-api:*`. Protection comes from: `deploy-uat.yml` triggers only on push to `integration` · `deploy-prod.yml` only on `workflow_dispatch` · no GitHub secrets for AWS. The three-role split was deferred (T-ENG-16) as defense-in-depth; revisit if the external security review (T-ENG-09) recommends it.

Only remaining static credential: `VERCEL_TOKEN` (no OIDC for Vercel CLI). Team-scoped; rotation in `RUNBOOK.md`.

## Environments
One shared ALB → two hostnames → separate target group, Fargate service, RDS, security group and log group per environment: `api.3orsy.ma` → prod · `api-uat.3orsy.ma` → UAT. Built so the split to two ALBs is one DNS record: distinct hostnames · infrastructure as a parameterised module · secrets namespaced `/3orsy/uat/*` and `/3orsy/prod/*` · workflows reference the ALB by variable.

UAT holds generated seed data (~500 vendors, ~5,000 contact records); production data is never copied to UAT (GDPR, and red line 25). Seed edge cases deliberately: apostrophe in a riad name · French number with spaces · long Arabic name · vendor with 0 photos · vendor with 20.

## Deployment
- **Backend UAT** (push to `integration`): build → ECR → migrate task → update service → smoke (write path) → move `uat-current`.
- **Backend prod** (`workflow_dispatch` on `main`): approval → build → ECR → record task-def revision → migrate task → update service → smoke (read-only). On smoke failure: retry once → `update-service` back to the recorded revision → Telegram. The ECS circuit breaker is not this — it cannot see an app that starts healthy and serves wrong content.
- **Frontend:** `"git": { "deploymentEnabled": false }` in `vercel.json` (or every push deploys twice) · `vercel pull → vercel build --prebuilt → vercel deploy --prebuilt` · rollback `vercel promote <previous-url>`, instant. Deploys are atomic.
- **Vendor save → rebuild:** backend debounces → `repository_dispatch` → same deploy workflow (not a Deploy Hook). Rollback must disable dispatch as a flag, or a vendor save un-rolls-back prod.
- Two frontend builds by design: the API origin is baked in at build time, so UAT and prod artifacts differ and cannot be promoted.
- No preview deployments. CI substitute: build → serve `dist/orsy/browser` → curl.
- Rendering: `/fr/*`, `/ar/*` prerendered; `workspace/*`, `admin` client-rendered and `noindex`. A vendor edit is live after a rebuild — UI says *publié dans quelques minutes*.

## Smoke suite
One bash + curl script, duplicated in both repos; a CI check asserts byte-identity. No dependencies — runs in both pipelines and on a laptop.

- **UAT (writes allowed):** everything below · category+city search returns results · no quote-record assertion while quote persistence is deferred ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)) · WhatsApp link well-formed · vendor detail renders live data.
- **Prod (read-only, never writes):** homepage 200 in FR and AR · `dir="rtl"` in the emitted HTML on the AR route · a real vendor page renders API data · `/**` returns a genuine 404 · `POST /api/v1/quote-requests` with an empty body returns 400 (proves route, CORS and origin without writing).
- Why read-only: a writing prod smoke would notify a real negafa about a wedding that doesn't exist.
- **Every assertion must be demonstrably able to fail.** Break each one once. Two of the original six could not fail.

## Cross-repo contract
API-first: the API stays compatible with the currently deployed frontend — additive first, old shape retained until the frontend moves, removal in a later release. The OpenAPI spec is generated from the live controllers and served at `/api-docs`; it is never committed ([decision 0068](../../decisions/0068-openapi-spec-served-live-never-committed.md)). `API_USAGE.yaml` is retired. The frontend CI check against it (T-ENG-24) is deferred to backlog ([decision 0050](../../decisions/0050-t-eng-24-contract-check-deferred.md)); when built, CI generates the spec at build time.

## Concurrency
PR builds `cancel-in-progress: true`. Deploys queue and coalesce, **never cancel** (mid-migration is the worst moment). Groups `deploy-uat-<repo>`, `deploy-prod-<repo>`.

## Security gates
- `CODEOWNERS`: `.github/**` · `infra/**` · `vercel.json` · `Dockerfile` · `smoke.sh` · `security-waivers.yaml` · `db/migration/**`. Agents may propose any change; a guardrail cannot disappear unseen.
- `production` GitHub Environment: deferred (T-ENG-17); OIDC + branch protection + manual dispatch suffice until the team grows or the security review says otherwise.
- Actions pinned to full commit SHA with a version comment, Dependabot bumping · `permissions: contents: read` at top level, elevated per job · `actionlint` + `zizmor` on `.github/**` (T-ENG-28, deferred to backlog).

**Dependency audit — a lifecycle, not a gate:**
1. Runs every build, runtime scope only (`--omit=dev`).
2. Fix exists → bot PR → green → merge → waiver removed.
3. No fix → waiver with a mandatory expiry in `security-waivers.yaml` (under CODEOWNERS): `id`, `package`, `reason`, `expires`, `approved_by`.
4. Expiry −7 days, still no fix → extend and escalate as critical.
5. A new unfixable finding blocks the prod deploy, not the build.

## Alerting
- Telegram interrupts, only these four: prod deploy succeeded · prod auto-rolled back · `integration` red · UAT unreachable. If a message produces no action, remove something.
- Daily digest (T-API-16): deferred with the contact-engagement epic ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)). When built: 3 lines timed to a review block (prod deploys today with CalVer · anything red · contacts yesterday), sent by the backend so DB credentials stay inside the VPC; at two Fargate tasks the scheduler needs a lock.
- `nightly.yml` = dependency audit and security scan only.

## Workflow inventory
Per repo: `ci.yml` · `deploy-uat.yml` · `deploy-prod.yml` · `nightly.yml`. `3orsy-ui` adds contract check · `repository_dispatch` trigger · build-serve-curl. `3orsy-api` adds migration proof · OpenAPI generation · `head_ref` check.

## Open
- `VERCEL_TOKEN` rotation cadence — `UNKNOWN — needs owner` (goes in `RUNBOOK.md`).
- First-run fallback for the migration proof when `prod-current` does not exist yet — skip or fall back to `uat-current`; undecided.
