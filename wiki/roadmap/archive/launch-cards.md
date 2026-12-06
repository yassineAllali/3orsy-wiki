# First launch cards

> **Archived 2026-12-06 — not current.** Snapshot of the plan as it stood when work paused (last Notion edit 2026-09-07). Launch is on hold with no date and the 15 Sep checkpoint was never held ([decision 0053](../../../decisions/0053-launch-on-hold-plan-archived.md)). Reuse content only through the new plan.

Reference: one section per task card, by track. Status lives in Jira KAN (`jql: text ~ "T-ENG-01"`); deferrals ⏸️ are scope decisions and stay here. Card format → [agent operating spec](../../ops/agent-operating-spec.md). Source: Notion First Launch Roadmap §5–§11 (migrated 2026-12-05).

# 5. Engineering & Infra — `ENG`

## T-ENG-01 · UAT and production environments

- Agent · `human-approve` (credentials, DNS) · no dependencies · Engineering Standards §1 Stack, §2 Environments
- **Deliver:** Vercel projects (UAT + prod) · ECR with keep-last-10 lifecycle · ECS cluster + Fargate task (0.25 vCPU / 512 MB, port 8099) · ALB with HTTPS and HTTP redirect · RDS PostgreSQL 16 db.t3.micro reachable from ECS only · S3 behind CloudFront with OAC on `cdn.3orsy.ma` · IaC or documented setup in `infra/` · `docs/runbook-environments.md`
- **Done when:** both environments serve on distinct URLs · separate databases, no shared credentials · UAT holds seeded fictional vendors only · all secrets in Parameter Store, secret scan clean · S3 bucket not publicly readable
- 🔒 #25 · **Not in scope:** deploy automation

## T-ENG-06 · 🔒 Prospect/listing separation, in the database

- KAN-11 · Agent · `review` · depends on `T-API-01` · Bible §8, #21
- **Delivered:** Database migration V4 with `is_active` field defaulting to false · ACTIVATE_DEACTIVATE_VENDOR authority (ADMIN only) · 5-vendor limit for VENDOR role (unlimited for ADMIN) · Activate/Deactivate use cases and endpoints (`POST /{id}/activate`, `POST /{id}/deactivate`) · VendorLimitExceededException → 403 Forbidden · Dual repository methods (findActiveByFilters vs findAllByFilters) · Admin-only isActive field in UpdateVendorCommand with authorization check · Test coverage: 13/13 passing (4 CreateVendor + 3 Activate + 3 Deactivate + 3 UpdateVendor)
- **Done when:** prospects in a separate table with **no rendering path** · `listing.status = 'live'` constrained to require `verified_by IS NOT NULL AND agreement_signed_at IS NOT NULL AND vendor_approved_at IS NOT NULL` · `agreement_version` stored non-null beside `agreement_signed_at`, so an acceptance record proves **which text** was accepted (Contrat Prestataire Art. 12) · a test promoting a prospect straight to live **fails at the database level, not in application code** · shipped as a Flyway migration, covered by one of the two pre-launch integration tests
- **Why a constraint:** several agents edit in parallel. A convention holds only while every one of them remembers it

## T-ENG-08 · Security hardening

- Agent · `review` · depends on `T-ENG-19` · Engineering Standards §5 Security · **P0**
- **Done when:** dependency + container scanning blocking on high+ · secret scanning on every push · SAST on the backend · security headers (nosniff, frame-deny, HSTS 1y with subdomains) · CORS locked per environment, no wildcard · **no vendor phone number in any unauthenticated API response, asserted by test**

## T-ENG-09 · External security review

- Human · `human-only` · depends on `T-ENG-08`
- **Done when:** a freelance security engineer completes an OWASP-checklist pass; findings closed or accepted in writing
- **The W5 task is the booking.** The review itself lands in October

## T-ENG-10 · Load and failure-behaviour testing

- Agent · `review` · depends on `T-API-10`, `T-API-11` · **P0, not post-launch — a load test run after launch is a post-mortem**
- **Done when:** k6 or Artillery suite in `tools/load/` · baseline p50/p95 for search, vendor page, quote submission · passes at **10× expected day-1 peak** with photo-heavy payloads on a throttled mobile profile · **under overload, search degrades to cached results and the quote form loses zero submissions, proven by a chaos test that kills the downstream** (🔒 #26)

## T-ENG-11 · Observability and backups

- Agent · `review` · depends on `T-ENG-01` · Engineering Standards §8 Observability
- **Done when:** uptime check every minute alerting to Yassine's phone · structured JSON logs with a correlation ID per request · error tracking with new-error-type alerts · seven CloudWatch alarms routed SNS → Lambda → Telegram, **verified by triggering one** · one dashboard (quote requests/day, zero-result rate, p95, vendor page views) · daily automated backup · **one restore tested end to end.** An untested backup is a hope

## T-ENG-12 · RUNBOOK and operational docs

- Agent drafts, human verifies · `review`
- **Done when:** `RUNBOOK.md` covers deploy, rollback, reading logs, restarting the service, connecting to the database, rotating a secret, and one response procedure per alarm · `CLAUDE.md` updated with the Flyway workflow and analytics subdomain · incident-response steps written
- **Why W10:** a runbook first read during the incident it was written for is not a runbook

## T-ENG-13 · `integration` branch on `3orsy-api`

- KAN-68 · Created from `main` at commit `f5b2e28` (open api). Pushed to `origin/integration`.

## T-ENG-15 · Rulesets on both repos — ⏸️ DEFERRED TO POST-LAUNCH

- KAN-80 · **Blocker**: GitHub Team required ($4/user/month) for branch protection on private repos
- **Work completed**: Workflow fully documented in CLAUDE.md "Git Workflow & Branch Protection" section · CI enforces integration→main rule (rule #3 implemented in software)
- **Current approach**: Manual discipline + CI enforcement
- **Activation triggers** (any one): 3rd team member hired OR $200/month revenue OR funding secured
- **Estimated setup time**: 5 minutes using prepared documentation
- **Original spec**: no direct push to `integration`/`main` · green build required before merging to `integration` · `main` accepts merges from `integration` only · linear history · **no bypass list, including the founder**

## T-ENG-16 · OIDC provider + three scoped AWS roles

- KAN-81 · removes all static AWS credentials from GitHub

## T-ENG-17 · `production` Environment, one reviewer

- KAN-82 · makes the approval gate an IAM boundary, not a convention

## T-ENG-18 · CODEOWNERS on both repos

- KAN-83 · covers `.github/**`, `infra/**`, `vercel.json`, `Dockerfile`, `smoke.sh`, `db/migration/**`. Agents may propose any pipeline change; a guardrail cannot disappear unseen

## T-ENG-19 · `ci.yml`, one per repo (supersedes `T-ENG-02`)

- KAN-84 · `auto` · full design: [CI/CD Specification](../../engineering/ci-cd.md)
- **Delivered**: 4-job CI pipeline for API repository merged in PR #14 · All checks passing on integration branch
- **02A (`3orsy-ui`):** Angular lint, type-check, unit tests, build in both locales, FR/AR key parity, build-then-serve-then-curl assertions, **contract check against the API's generated OpenAPI spec**
- **02B (`3orsy-api`):** Maven compile, unit tests, **migration-compatibility proof**, generate + commit the OpenAPI spec, dependency audit, `head_ref == integration` check on PRs into `main`
- **Both:** `permissions: contents: read` at top level · actions pinned to full commit SHA · `cancel-in-progress: true` · smoke-script byte-identity check
- 🔒 #19 (key parity). Parity failure demonstrated by a deliberate failing commit, then reverted

## T-ENG-20 · `deploy-uat.yml`, both repos (supersedes `T-ENG-03`)

- KAN-85 · `auto` · depends on `T-ENG-01`, `T-ENG-19`, `T-API-04`
- **Done when:** merge to `integration` deploys frontend and backend to UAT and runs the full write-path smoke suite; a failing test blocks and reports · backend order is **migrate task → service update → smoke** · deploy concurrency **queues and coalesces, never cancels**
- 📌 `integration` → UAT, `main` → prod. Not the other way round

## T-ENG-21 · `deploy-prod.yml` + auto-rollback (supersedes `T-ENG-07`)

- KAN-86 · `human-approve` · depends on `T-ENG-20`, `T-ENG-22`, `T-ENG-16`, `T-ENG-17`
- **Done when:** manual dispatch from `main` → approval gate (founder the only reviewer on the `production` Environment) → build → ECR push → **record the current task-definition revision** → migration as its own ECS task → rolling service update with 30s graceful shutdown → read-only smoke suite → **on failure retry once, then `update-service` back to the recorded revision** → Telegram either way · CalVer tag applied · `prod-current` moved
- 🔒 **The migration is never rolled back.** Expand/contract guarantees the previous image runs against the newer schema. Written into `RUNBOOK.md` in those words, because the instinct at 2am is to undo it
- ⚠️ **The ECS circuit breaker is not the rollback.** It covers tasks that won't start or won't pass health checks, not an app that starts healthy and serves wrong content
- **Rollback proven by rolling back once, on purpose**, recorded in the runbook

## T-ENG-22 · Smoke suite — one script, two scopes (supersedes `T-ENG-04`)

- KAN-87 · `auto` · depends on `T-FE-17`
- **Form:** one bash + curl script, **duplicated in both repos with a CI check asserting byte-identity.** No dependencies — runs in both pipelines and on a laptop during an incident
- **UAT (full, writes):** everything in the prod list · a category+city search returns results · the quote form submits **and the record lands in the database** · the WhatsApp handoff link is well-formed · vendor detail renders live API data
- **Prod (read-only, no row ever written):** homepage 200 in FR and AR · `dir="rtl"` in **emitted HTML** on the AR route · a real vendor page renders API data · `/**` returns a genuine **404** · `POST /api/v1/quote-requests` with an empty body returns **400, not 404 or 405**
- 🚩 **Every assertion must be demonstrably able to fail.** Two of the original six could not, because the live `vercel.json` rewrote every URL to `/` and returned 200

## T-ENG-23 · 🔒 Migration-compatibility proof

- KAN-88 · boots the `prod-current` image against the new schema and exercises one write path. Pre-emptive by design: a migration that strands production is the one mistake with no survivable first instance

## T-ENG-24 · Contract check in frontend CI — ⏸️ DEFERRED TO BACKLOG

- KAN-89 · depends on `T-API-15`
- **Deferred Sep 7, 2026:** Manual coordination of API-frontend contract changes is acceptable for launch. Automated contract checking deferred to post-launch backlog

## T-ENG-25 · Dependency-audit lifecycle + waiver file

- KAN-90 · auto-PR when a fix exists · waiver with **mandatory expiry** when it doesn't · escalate as critical at expiry-minus-7-days · **blocks the prod deploy, not the build**

## T-ENG-26 · Disable Vercel Git auto-deploy

- KAN-91 · without it every push deploys twice. **Same PR as `T-ENG-20`**

## T-ENG-27 · Coverage tooling and gate — **deferred**

- KAN-92 · no JaCoCo, surefire config, Karma or Vitest anywhere; **one test file in total.** When picked up: a ratchet, not a fixed 100% target

## T-ENG-28 · `actionlint` + `zizmor` on `.github/**` — ⏸️ DEFERRED TO BACKLOG

- KAN-93 · **Deferred Sep 7, 2026:** Assessed as overkill for current stage. CODEOWNERS (T-ENG-18) gates workflow changes to founder review. Limited workflow surface area pre-launch. No external contributors.
- **Activation triggers** (any one): External contributors join · Workflow security issue found in review · Post-launch when adding complex workflows · Third team member hired
- **Original spec:** Static analysis of workflow files to catch script injection, over-permissions, and common security patterns. `actionlint` for general validation + `zizmor` for security-specific checks. Both linters run on PRs touching `.github/**`, fail on error-level findings, existing workflows pass or findings fixed

## T-ENG-05 · Red-line guidelines for agents

- **Delivered:** [Red-Line Guidelines for Agents](../../ops/red-line-guidelines.md) · `PROMPT.md` at repo root still to do (text ready in that page §7)
- **Guideline-only, zero automated enforcement**, for every rule — avoids pattern-matchers against free-form bilingual copy. Mechanize a rule only once it's actually violated (#28)
- **Still hard-enforced elsewhere:** FR/AR key parity (`T-ENG-19`) · sourced ≠ listed (`T-ENG-06`, DB constraint) · ranking never for sale (API schema) · UAT never contacts humans (`T-ENG-01`) · quote never silently dropped (`T-API-03`, `T-ENG-10`)

---

# 6. Backend — `API`

Granular checklists live on the Jira cards.

## T-API-01 · Flyway and versioned migrations

`flyway-core` wired · `init-db.sql` → `V1__initial_schema.sql` (7 tables) with a clean baseline · `ddl-auto: validate` · local seed data · workflow in `CLAUDE.md` · docker-compose init mount removed.

## T-API-02 · Bilingual schema migration

- `review` · depends on `T-API-01` · 🔒 #19
- **Done when:** `name_ar`/`name_fr` on regions and categories, `description_ar`/`description_fr` on vendors, existing values migrated into both · domain entities, JPA entities, DTOs and mappers updated · **both languages required, not nullable** · API returns both
- ⚠️ A nullable Arabic column is how Arabic quietly becomes secondary

## T-API-03 · ⏸️ Contact event capture — DEFERRED (Sep 4, D-51)

- Part of the **contact-engagement epic**. No week. Ships with T-API-16, T-TRU-03, T-SUP-05, T-API-RANK when user demand justifies the full epic.
- **Original scope:** quote request persistence. **Revised philosophy:** responsiveness is an emergent outcome of value, not an enforced obligation — vendors reply fast because fast replies keep them visible, not because a clock is watching. The WhatsApp link is the contact mechanism at launch; no server-side capture.
- **Un-defer trigger:** real user demand (couples asking for follow-up, vendors asking for contact stats).
- ♻️ Reverses D-3 (Aug 15). Logged in Decision Log Sep 4 2026.

## T-API-04 · Graceful shutdown, health probes, environment config

- `server.shutdown: graceful` with 30s phase timeout · Spring Boot Actuator exposing `health,info` · liveness (`/actuator/health/liveness`) and readiness (`/actuator/health/readiness`) probes, readiness including database check · health endpoints public for ALB/ECS checks, info endpoint requires authentication · JWT_SECRET_KEY now required (no insecure default) · graceful shutdown configuration verified

## T-API-05 · Analytics schema and service

- `review` · `analytics_events` partitioned monthly, indexed on event type / category / created_at, **hashed IP only** · analytics subdomain on the existing hexagonal pattern · `POST /api/v1/analytics/events` public, fire-and-forget, async, non-blocking · admin endpoints for top categories, regions, vendors and **zero-result searches** · batch inserts
- Zero-result searches are the supply map — they drive `T-SUP-05` weekly priorities
- ❓ Indefinite retention of hashed IPs + search queries is a CNDP question — route through `T-TRU-04` before it becomes the default

## T-API-06 · Transactional vendor operations, S3-first upload

- `review` · vendor creation is atomic — images to S3 first, then vendor and image metadata in one transaction, S3 compensation on DB failure · no orphaned vendors, no orphaned S3 objects
- Concierge onboarding means the founder uploads photos by hand. A half-created vendor is a phone call

## T-API-07 · Domain unit tests → 100%

- `auto` · every domain service method has a happy and a failure path · every value-object rule tested · every domain exception triggered by a test · 100% line coverage on the domain module via JaCoCo, **enforced in CI**, across auth, category, region, user, vendor, vendor image, quote request, storage
- Starts W4, finishes continuously. The gate goes into CI the day it first passes

## T-API-08 · Parameter Store secrets, JWT hardening

- `review` · `/3orsy/{env}/...` SecureStrings for database, JWT and AWS credentials, injected into the ECS task definition · nothing secret in `.env`, source or image · rotation procedure documented · unique cryptographically random 256-bit JWT key per environment · `jti` on every token · logout blacklists the token in a TTL cache

## T-API-09 · Error handling and request validation

- `review` · handlers for validation failures (field-level errors), malformed JSON, data-integrity violations, oversized uploads, missing multipart parts, AWS SDK failures — **no exception returns 500 unless genuinely unexpected** · custom validators for Moroccan phone format, price min ≤ max, image position · every write DTO validated at the controller layer before the domain sees it · every handler tested

## T-API-10 · Rate limiting, caching, connection pool

- `review` · Engineering Standards §5 Security, §6 Load · four rate-limit tiers with 429 + `Retry-After` + `X-RateLimit-*` · CAPTCHA on the quote endpoint · Caffeine cache on categories and regions at 15 min with eviction on write, invalidation tested · HikariCP tuned (max 15, min idle 5, leak detection 60s) with pool metrics on the health endpoint

## T-API-11 · Image pipeline and CloudFront delivery

- `review` · depends on `T-ENG-01` · every upload produces thumbnail (200px), medium (800px), large (1600px) WebP variants plus the original under a per-image prefix · a URL per size in API responses · public images served from CloudFront, not S3 presigned URLs · cache hit ratio above 80% · versioned paths so a cached image is never stale
- Processing must not block the upload response — show a processing state, not a spinner that lies

## T-API-12 · API versioning, Swagger, `API_USAGE.yaml`

- `review` · every endpoint under `/api/v1/`, old paths 404, security config and tests updated · `@Operation`, `@ApiResponse`, `@Schema`, `@Parameter` complete with examples · Swagger UI carries the bearer-token input · the generated spec matches `API_USAGE.yaml`
- **Why W7:** the path change has to land before the frontend stops moving

## T-API-13 · Pin `ddl-auto: validate`, drop `baseline-on-migrate`

- KAN-75 · `${SPRING_JPA_HIBERNATE_DDL_AUTO:validate}` is env-overridable — any environment can set `update` and bypass Flyway entirely. `baseline-on-migrate: true` hides drift rather than failing on it

## T-API-14 · 🚩 Serve `/api/v1`

- KAN-67 · controllers are `@RequestMapping("/api/vendors")`; no `/v1` anywhere. **Ships with `T-FE-18` in one release**

## T-API-15 · Generate the OpenAPI spec at build and commit it

- KAN-76 · `API_USAGE.yaml` is hand-maintained and duplicated by hand across both repos, and agreed with neither side of the `/api/v1` cutover. No check noticed

## T-API-16 · Daily digest — ⏸️ DEFERRED (Sep 4, D-52)

- KAN-77 · part of the contact-engagement epic. Depends on T-API-03 (contact events must exist first). No week.

## T-API-17 · Debounced `repository_dispatch` on vendor save

- KAN-78 · required by SSG: a vendor edit is not live until a rebuild completes

## T-API-18 · Generated UAT seed data at volume

- KAN-79 · ~500 vendors, ~5,000 quote requests. Makes 🔒 #25 structurally true

## T-API-19 · Vendor slug column, generation and lookup endpoint

- KAN-94 · W5 · unblocks `T-FE-19`, which had been waiting on backend work that existed as prose in a description and as no card at all

---

# 7. Frontend — `FE`

Architecture, conventions and the full card set: [Frontend Delivery Plan](../../engineering/frontend-delivery.md). **15 cards** (8 original + 7 added Aug 17) plus 7 gap cards from the Aug 19 audit.

**Settled:** Angular · Vercel · two environments · FR + MSA with tested RTL · mobile-first · every Bible §14 rule touching rendered copy · the MoSCoW freeze (Bible §6.3) · **AWS Paris (eu-west-3)** for the backend, closest to the diaspora audience.

## T-FE-00 · 🚩 Frontend Infrastructure (Vercel) — NEXT PRIORITY

- Agent · `human-approve` (Vercel account, DNS) · no dependencies
- **Deliver:** Vercel project setup for `3orsy-ui` · Production and Preview environments · DNS configuration (`3orsy.ma`, `www.3orsy.ma`) · Environment variables · Build configuration for Angular SSG
- **Done when:** Both UAT and Production Vercel deployments accessible · DNS pointing correctly · SSL certificates active · Build pipeline working
- **Why first:** Frontend deployment infrastructure must exist before any FE cards can be verified in production

## T-FE-01 · Refine the frontend delivery plan — DONE (Sep 4)

- Agent drafts, **human decides** · `review` · W2
- **Done when:** component and state architecture, Vercel build and preview setup, client testing approach, image and performance budget, client-side FR/AR parity wiring, and the `/api/v1` migration path are all decided and written up · work broken into `T-FE-*` cards with owners, gates and done-when clauses · each placed in the §4 sequence and mirrored to Jira · anything not launch-blocking moved to the Northstar Roadmap
- **Not in scope:** building any of it
- **COMPLETE Sep 4, 2026:** All 6 planning items resolved. CLAUDE.md contains FE Track Cards table with 15 cards (T-FE-02–T-FE-21). Infrastructure architecture documented Aug 17. Cards placed in §4 execution sequence and mirrored to Jira.

## Aug 17 cards

- **`T-FE-10`** testing infrastructure (COMPLETE Aug 22) — 26 test suites, 92.76% statements, 67.32% branches, 93.15% functions, 94.9% lines. Jest configured with coverage thresholds. Not in scope: E2E
- **`T-FE-11`** seed data cleanup — `vendors.seed.ts` free of fabricated ratings/reviews; `VendorReview` type deleted (🔒 #2, #3)
- **`T-FE-12`** Sentry — free tier, source maps uploaded, environment-aware, **no PII in payloads**
- **`T-FE-13`** `FE-RUNBOOK.md` — Vercel ops, rollback, rebuild triggers, Sentry alerts
- **`T-FE-14`** Vercel edge caching — categories, regions, vendor list; TTL 5min/1min; **never for authenticated endpoints**
- **`T-FE-15`** Vercel build-failure alerting — webhook → Lambda → Telegram

## 🚩 Aug 19 audit — two production-breaking defects, live on `main`

They **mask each other**; `T-FE-18` and `T-API-14` must ship in the same release.

| Defect | Effect |
| --- | --- |
| `environment.prod.ts` sets `apiUrl: '/api/v1'` (relative) | Prod calls `3orsy.ma/api/v1`, hits the catch-all rewrite, receives **HTML with a 200**, and the JSON parser fails. The deployed site cannot load a single vendor — in the least diagnosable way available |
| FE calls `/api/v1/*`; API controllers serve `/api/*` | `T-FE-02` was a unilateral frontend cutover to a version prefix the backend never implemented |

## Gap cards

Closed cards stay closed; each gap card cites the card whose done-when clause was not met, so the divergence is traceable rather than erased.

| Card | Gap | Cites |
| --- | --- | --- |
| `T-FE-16` Restore prerendering (KAN-69) | `angular.json` has `"prerender": false`. Production is client-rendered, not SSG — the "site keeps serving when the API is down" property does not exist and the SEO plan has no foundation | T-FE-03 |
| `T-FE-17` Real 404s (KAN-70) | `vercel.json` rewrites `/(.*)` → `/`. Every URL returns 200, including typos — the exact defect T-FE-03 was written to fix, reintroduced one layer down | T-FE-03 |
| `T-FE-18` 🚩 Production API origin (KAN-66) | see above | T-FE-02 |
| `T-FE-19` Slug resolution + UUID redirects (KAN-71) | the string `slug` appears nowhere in `src/`; lookup is still `/vendors/${id}` | T-FE-02 · needs `T-API-19` |
| `T-FE-20` Rating remnants (KAN-72) | seed data is clean, but `listing.component.html` still offers sort-by-rating and `workspace.component.ts` computes an average rating and review count over fields that are now `'—'` and `0` | T-FE-11 |
| `T-FE-21` Fix `build:ssr` / `prerender` scripts (KAN-73) **DONE Sep 3** | Fixed: scripts now use `ng build` (Angular 21 application builder handles SSR + prerender) | T-FE-03 |
| `T-FE-22` Pin Node, mandate `npm ci` (KAN-74) | no Node version pinned anywhere, and prod rebuilds from `main` | — |

📌 **The pattern matters more than any single item.** Each of these cards was closed by an agent reporting its own success with a checkmark list, and nothing verified the claims — the failure Bible §15.4 predicts. **A card is not complete until its done-when clause is expressed as a check:** in `ci.yml` if checkable from source or the build artifact, in the smoke suite if it needs a running system, or explicitly `manual-verify` if it needs human judgement.

---

# 8. Product — `PRD`

- **`T-PRD-01` Bilingual / RTL QA pass** — `review`. Every screen in FR and AR · RTL snapshot tests in CI · mixed-script strings verified in bidi · **the ݣ glyph in نݣافة confirmed against the actual Cairo font build** · final check on a real device is the human step (🔒 #19)
- **`T-PRD-02` Analytics instrumentation** — `auto`, depends on `T-API-05`. Searches, zero-result searches with the query, vendor page views, quote requests per vendor, all visible on the dashboard
- **`T-PRD-03` Search synonym index hardening** — `review`. Every listed spelling for negafa, caftan, traiteur, henné, dakka, mariage and salle resolves to the same results in both scripts · fixture test covers phonetic diaspora spellings · single source of truth, not duplicated across files
- **`T-PRD-04` Vendor mini-dashboard** — `review`, depends on `T-ENG-06`, `T-API-03`. A vendor sees their requests and edits their page; edits to a live listing cannot bypass the `T-ENG-06` constraints
- **`T-PRD-05` Mobile performance** — `review`, depends on `T-API-11`. Lighthouse mobile ≥85 on the three hot paths under throttled 4G, verified on a real mid-range Android
- **`T-PRD-06` SEO and structured data audit** — `review`. Every vendor page indexable with valid structured data · city/category landing pages generated · sitemap and hreflang correct for FR/AR · **no page renders a fabricated aggregate rating**

---

# 9. Supply — `SUP` · 🔴 the critical path

Agents research and draft. **Yassine does every interaction with a human being.** Nothing here is delegable the way engineering is, which is why the launch date is set here and nowhere else.

## T-SUP-01 · Prospect list — sourcing and qualification

- Agent researches → human decides who to contact · `review`
- **Deliver:** `data/prospects.csv` — handle, category, city, contact, follower count, portfolio quality note, last activity date, responsiveness signal
- **Done when:** 300+ qualified prospects across the 7 categories in Casablanca, each carrying three signals: **posted in the last 60 days · portfolio quality · do they reply to their own comments and DMs**
- 🔒 **#21: this file is a lead list.** Filtered by a human, contacted one by one. No record becomes a listing without verification, signature and vendor approval — enforced by `T-ENG-06`, not by anyone's memory
- ⚠️ Automated scraping violates Instagram and TikTok terms and can cost the accounts you're building an audience on. Semi-manual collection at human-paced volumes. Route the personal-data question through `T-TRU-04` before scaling
- **On the third signal:** a vendor who ignores their own DMs will ignore a quote request. It predicts response-time performance better than portfolio quality does

## T-SUP-02 · The outreach kit

- Agent drafts, human approves and sends · `review` (kit) / `human-only` (sending)
- **Deliver:** first-contact DM (FR + Darija) · WhatsApp follow-up · call script (Darija) · objection handling — *"Combien ça coûte ?"*, *"J'ai déjà Instagram"*, *"C'est qui derrière ?"*, *"Et si personne ne me contacte ?"* · public vendor FAQ (FR + AR) · onboarding checklist
- **Done when:** every asset passes the vendor-register check — **professional, singular, respectful; no wedding warmth, no *mabrouk***
- **Not in scope:** an agent sending any of it

## T-SUP-03 · Three tutorial videos

- Agent scripts, human films · `review`
- Three videos ≤90s, vertical, phone-shot, Darija: (1) what 3orsy is and who sees your page (2) what happens when a request arrives and how to answer (3) how to edit your page
- Phone-shot beats polished. Polished reads like an ad, and these are watched by someone deciding whether you're real

## T-SUP-04 · 🔴 Recruit and verify vendors

- 🔒 **human-only** · depends on `T-TRU-01`, `T-TRU-02`
- **Milestones:** 25–30 verified (end Aug) → 60+ across 2 cities (end Sep) → 80–100, all 7 categories per city (mid Oct)
- **Done when each vendor:** passed the playbook interview · references called · concierge page built from their photos · **approved their own page** · signed the agreement, including the response-time signal (non-contractual, Contrat Prestataire Art. 5) · promoted to live through the `T-ENG-06` path
- 📌 **Rejection rate is a health metric.** A process that rejects nobody isn't verifying. Log every rejection reason
- **Referral chain:** every onboarded vendor introduces two peers

## T-SUP-05 · Supply funnel tracking — ⏸️ DEFERRED (Sep 4, D-54)

- KAN-27 · Part of the contact-engagement epic. Metric was quote-request-based; without contact event capture it has no automated data source. September 15 checkpoint input is manual tracking by Yassine during early weeks.

## T-SUP-06 · Free-period and Fondateur terms

- Agent drafts, counsel reviews · `human-only`
- **Terms:** free through the first full wedding season — launch to **September 30, 2027**, paid from October 1, 2027, stated as a **definite date, not "for now"**
- **Reasoning:** a vendor listed in November gets requests from December, books in January–March, and those weddings happen June–September 2027. Only then have they seen the money
- **Fondateurs (first 100):** price lock 24 months post-paid-launch · permanent badge · monthly value report from day one · roadmap input
- 🔒 **Never:** better ranking · a verification shortcut · different treatment in the response-time measure · removing a bad reference. **Ranking is not for sale — not for money, not for loyalty, not for being early** (#22)
- 📌 The Contrat Prestataire already restates these terms exactly, so W5 is a review, not new drafting, and vendors signing in W2–W4 are not signing terms that later change

---

# 10. Trust & Legal — `TRU`

- **`T-TRU-01` 🚩 The Verification Playbook** — agent drafts structure, **human writes the judgement criteria**, `human-only`. Criteria checklist · evidence required · interview script · reference-check procedure · rejection policy · ban policy. **Do this first. It is the moat**, and it gates `T-SUP-04`. An agent can format it; only Yassine can decide what "good enough to list" means
- **`T-TRU-02` Vendor agreement, CGU, privacy policy** — agent drafts, counsel reviews, `human-only`. Must exist before vendor #1 signs. Includes the response-time signal (non-contractual) and the `T-SUP-06` terms
- **`T-TRU-03` Response-time measurement** — ⏸️ DEFERRED (Sep 4, D-53). Part of the contact-engagement epic. Depends on T-API-03.
- **`T-TRU-04`** 🚩 **CNDP / Loi 09-08 position** — 🔒 human-only · **Blocks `T-SUP-01` at volume** · researched Aug 21, 2026 against CNDP primary sources; the legal reading below is desk research by an agent, not counsel

**The regime, as it actually stands.** Loi 09-08 (dahir 1-09-15, 18 Feb 2009; décret 2-09-165, 21 May 2009) is still the text in force. An RGPD-alignment reform has been discussed for years; no final text adopted as of mid-2026, and the CNDP is actively enforcing the current law. It predates the RGPD and is modelled on directive 95/46/CE — which is why it keeps a **mandatory prior formality** the RGPD dropped, and imposes no general DPO obligation.

**Prior formality is not optional.** Every processing operation needs a declaration or an authorization *before* it runs. Forms: **F211** normal declaration · **F214** simplified (typologies pre-cleared by décision-cadre) · **F112** prior authorization (sensitive data) · **F113** simplified authorization · **F118** international transfer. The CNDP issues the declaration receipt within **24 hours** — but it can, within **8 days**, move your processing to the authorization regime if it judges the privacy risk manifest. Attachments include the form, evidence of consent where relied on, subcontracting extracts, and the identity, address and role of each person responsible for the processing.

**🚩 Transfers abroad are the sharper half, and the plan is already exposed.** Art. 43/44: transfer out of Morocco is **prohibited by default** unless the destination sits on the CNDP list (délibération n°236-2015, 18 Dec 2015). That list is: Allemagne, Autriche, Belgique, Bulgarie, Canada, Chypre, Danemark, Espagne, Estonie, Finlande, **France**, Grèce, Hongrie, Irlande, Islande, Italie, Lettonie, Liechtenstein, Lituanie, Luxembourg, Malte, Norvège, Pays-Bas, Pologne, Portugal, République Tchèque, Roumanie, Royaume-Uni, Slovaquie, Slovénie, Suède, Suisse.

- **AWS eu-west-3 Paris is fine.** France is listed. But Article 1 of the délibération conditions the whole list on *notifying the CNDP of the transfer under the appropriate regime* — listed ≠ silent
- 🚩 **Vercel is a US company. The United States is not on the list.** Same for **Sentry** (`T-FE-12`), **Telegram** (D-24 alerting), **GitHub** (if `data/prospects.csv` is committed), and Notion. Each is either an F118 file, a documented SCC, or express consent under art. 44
- 📌 **Sequencing trap:** F118 is only granted once the *underlying* processing already has an approved declaration or authorization. Declare first, transfer second. CNDP opinion on a transfer takes **2 months**, extendable once

**Prospects — why this blocks `T-SUP-01`.** A prospect list is squarely in scope; an Excel file of leads triggers the law on its own. Legitimate interest is an available basis, but 09-08 gives data subjects an **unconditional right to object to prospection** — no justification required — so the file needs a working opt-out and a suppression list, and outbound messages need a functioning unsubscribe path. Buying or sourcing a list from elsewhere does not transfer the obligation away.

**Sanctions.** Fines 20,000–200,000 MAD per infraction, with imprisonment of 3 months to 1 year available for some offences. Failing to declare is itself sanctioned.

**🚩 A declaration would be gated on registration.** A responsable du traitement under 09-08 is a natural or legal person. « 3orsy » as a bare nom commercial is **neither**, and the CNDP's own attachment list requires a document empowering the signatory to bind the personne morale. Two routes exist when the time comes — noted, not chosen:

1. **Register the Moroccan entity, then file.** Clean, and the entity is coming anyway. The filing waits on the registration timeline
2. **File as Yassine El Allali, personne physique**, and transfer the declaration to the company after registration. Faster; puts the founder's name on a public regulatory filing, which is what the Aug 21 contract decision deliberately removed

📌 **Internal documents may name « 3orsy » as the entity** per founder instruction (Aug 21) — registration in Morocco is planned. That convention holds for the Bible, the roadmap and the legal set. It does **not** hold for the CNDP filing itself, which needs a real declarant.

**What compliance would involve, whenever this is taken up:** determining the regime per processing operation (marketplace/CRM, prospects, analytics, quote requests) · F211 filed and the receipt number recorded · every cross-border flow inventoried against the 236-2015 list, with F118 or SCCs for each non-listed destination · a prospect opt-out and suppression mechanism · the Politique de confidentialité updated to cite the real receipt number (🔒 never invent one) · retention of hashed IPs + search queries resolved — the API backlog's "indefinite" sits badly against purpose limitation and against the policy's own 13-month figure

**Open, not decided:** whether desk research is sufficient here, or whether this is where `T-TRU-06` counsel should be spent first. Founder position as of Aug 21: no lawyer for now.

- **`T-TRU-05` Final trust audit** — agent compiles, human verifies, `human-only`, October. Every page complete, every badge accurate, every contact tested, response times re-verified on real requests
- **`T-TRU-06` Counsel review of the Contrat Prestataire** (KAN-95) — deferred post-launch

---

# 11. Demand — `DEM`

- **`T-DEM-01` Instagram + TikTok launch** — agent drafts, human publishes. 3 posts/week. `human-approve` on every post to a live account
- **`T-DEM-02` 2–3 SEO guides** — `review`. *"Combien coûte un mariage à Casablanca ?"* · *"Checklist mariage marocain"* · *"Organiser son mariage au Maroc depuis l'étranger"*. ⚠️ Competitors publish this genre already. Ours must be **better, not merely present**: prices grounded in real vendor quotes, structured by the real ceremony arc, never in the touristic register. **An agent will produce a competent generic guide by default — that is exactly the thing to reject**
- **`T-DEM-03` Launch waitlist** — `review`. Email capture and pre-launch landing state
- **`T-DEM-04` Micro-influencer outreach** — agent researches 5–8 candidates (10–100k, Moroccan wedding creators); **human opens every conversation.** Barter, don't pay
- **`T-DEM-05` Launch kit** — press note (FR), influencer briefs, **vendor cross-promo pack**. The cross-promo pack is the real hack: 80–100 vendors each posting their own page is 80–100 free distribution channels on day one
- **`T-DEM-06` Marketing hire (Achraf)** — 📌 hire for **distribution and relationships, not content production.** Agents draft content endlessly; they cannot build influencer relationships, work diaspora groups, or be a Moroccan voice on a live account

---
