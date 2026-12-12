# Engineering standards

Reference: what must always be true about how 3orsy is built and shipped. Pipeline mechanics → [CI/CD](ci-cd.md), which wins on anything pipeline-shaped. Source: Notion Engineering Standards, last edited 2026-09-04 (migrated 2026-12-05).

Launch needs boring and automated, not bulletproof. Hardening is deferred deliberately (see Deferred).

## Stack
| Layer | Choice | Notes |
|---|---|---|
| Frontend | Angular 21.2 on Vercel | `yassineAllali/3orsy-ui`. SSG via per-route render modes → [frontend delivery](frontend-delivery.md) |
| Backend | Java 21 · Spring Boot 4 · Maven · hexagonal | Package `ma.orsy`, port 8099. Domain module has no framework imports |
| Compute | ECS Fargate — 0.25 vCPU, 512 MB, desired count 1 | Behind an ALB, HTTPS only. Region {engineering.aws-region: eu-west-3 (Paris)}, ~20 ms to the diaspora audience |
| Database | RDS PostgreSQL 16 — db.t3.micro, 20 GB gp3, single-AZ | Reachable from ECS only. Performance Insights on |
| Migrations | Flyway, versioned, run as a separate deploy step before the service update | `ddl-auto: validate`, pinned, not env-overridable. Expand/contract required ([CI/CD](ci-cd.md#migrations)) |
| Object storage | S3 behind CloudFront with Origin Access Control | `cdn.3orsy.ma`, 7-day cache, bucket never public |
| Images | Resized on upload to 200 / 800 / 1600 px WebP + original | API returns a URL per size; the client picks |
| Secrets | Parameter Store SecureString, injected at runtime | Namespaced per environment; never in the repo or the image |
| Cache | Caffeine in-memory, 15 min, categories and regions only | Evicted on write. Redis once there is a second task |
| Registry | ECR, lifecycle keeps 10, `prod-current` and `uat-current` excluded | Tag immutability on. Identity `sha-<commit>`, alias CalVer |
| Logs & alerts | CloudWatch JSON + correlation ID → alarms → SNS → Lambda → Telegram | 30-day retention prod, 7-day UAT |
| Backups | RDS automated, 7-day retention, 03:00–05:00 Morocco | Point-in-time recovery |
| API surface | `/api/v1/` on everything | Unversioned `/api/` returns 404 |
| Bilingual data | Dual columns (`name_ar`/`name_fr`, `description_ar`/`description_fr`), both required | Red line 19 |
| Comms | WhatsApp handoff | No in-app chat, ever |

Single-AZ, one task, in-memory cache, no read replica — all deliberate, each with an un-defer trigger.

### Bilingual API schemas (T-API-02, 2026-08-22)
The generated OpenAPI spec is the contract. All user-facing entities carry FR/AR fields, both NOT NULL and unique per category: Category (`nameFr`, `nameAr`, `isActive`, `imageUrl`), Region (`nameFr`, `nameAr`, `type: CITY`, `parentRegionId`), Vendor (`nameFr`, `nameAr`, `descriptionFr`, `descriptionAr`, `regions`, `phone`, `whatsapp`, `priceRange {min,max}`, `images`). Validation: names 2–200 chars required, descriptions ≤1000 optional. Migration `V2__add_bilingual_fields.sql`.

## Environments
| Env | Deploy trigger |
|---|---|
| UAT | Automatic on merge to `integration` |
| Prod | Manual dispatch from `main`, approval gate |

- The manual production gate is permanent policy: one person, no on-call rotation, real money behind a bad deploy.
- UAT is persistent through launch (agents merge daily; the smoke suite needs a live target). Teardown scripts exist so on-demand stays an option.
- UAT never touches production data and never contacts a real human: outbound channels blackholed at the environment boundary; generated seed data only (red line 25).

## Pipeline (only what CI/CD does not cover)
- Rolling deployment on ECS with a 30-second graceful shutdown.
- Health probes: `/actuator/health/readiness` (includes DB) for both the ECS container check and the ALB target group; `/actuator/health/liveness` is exposed but unused.
- FR/AR key parity is a permanent build gate.

## Testing
> ⚠️ **Draft pending the testing strategy** ([decision 0067](../../decisions/0067-testing-direction-all-code-tdd.md)): direction is solid tests for all code, API and frontend; TDD strategy to be defined. Until then, every code change is test-first: failing test, then code ([decision 0072](../../decisions/0072-test-first-until-tdd-strategy.md)).

- Domain coverage gate (JaCoCo) in CI: every domain service method gets a happy and a failure path; every value-object rule and domain exception a test. **Not in place** — `T-ENG-27`, deferred. Use a ratchet (floor = current, never decreases), not a fixed target.
- Integration tests are post-launch, with one pre-launch carve-out: the listing-status constraint (T-ENG-06), Testcontainers against real Postgres.
- Smoke suite → [CI/CD](ci-cd.md#smoke-suite). Load test → below.

## Security
Rate limits (bucket4j, Caffeine-backed), 429 with `Retry-After` and `X-RateLimit-*`:

| Surface | Limit |
|---|---|
| Failed logins | 5 per IP / 15 min |
| Registration | 10 per IP / hour |
| Public endpoints | 100 per IP / min |
| Authenticated endpoints | 300 per user / min |
| Quote endpoint | above, plus CAPTCHA |

An open quote form is a spam vector aimed at vendors' WhatsApp; flooding a vendor is the fastest way to lose one.

- **Headers and origins:** `X-Content-Type-Options: nosniff` · `X-Frame-Options: DENY` · HSTS one year incl. subdomains · cache-control on authenticated responses · CORS locked per environment, never a wildcard. (Frontend HTML is a different origin → [frontend delivery](frontend-delivery.md#security).)
- **Secrets:** Parameter Store only, different per environment, documented rotation.
- **JWT:** random 256-bit key per environment · `jti` on every token · logout blacklist in Caffeine with TTL = token lifetime.
- **Cookie auth (KAN-96):** httpOnly cookies replace localStorage. Access token 30 min (SameSite Lax dev / Strict prod) · refresh token 7 days, one-time rotation, SHA-256 hashed in DB · CSRF double-submit on mutations. Endpoints: `/auth/login`, `/auth/register` (set cookies, return `{username, csrfToken}`) · `/auth/me` · `/auth/refresh` · `/auth/logout`. Reuse of a revoked token revokes all tokens and alerts.
- **Scanning:** dependency and container scanning per the [CI/CD audit lifecycle](ci-cd.md#security-gates) · secret scanning every push · SAST on the backend · input validation on every write path · external OWASP review (book early; freelancers have lead times).
- **DDoS:** AWS Shield Standard; no WAF at launch.
- No vendor phone number in an unauthenticated API response, ever — asserted by a test.
- Security is launch-blocking.

## Load and failure behaviour
- Load-test at 10× expected peak on search, vendor page and the WhatsApp handoff, photo-heavy, throttled mobile. Record p50 and p95.
- Failure behaviour matters more than the number: under overload, search degrades to cached results and the WhatsApp handoff link is always rendered (red line 26).
- Image delivery is the likely first bottleneck: check CDN caching, responsive sizes and formats before optimising queries.
- HikariCP: max 15, min idle 5, 30 s timeout, 30 min max lifetime, leak detection 60 s; metrics on the health endpoint.
- Load testing is launch-blocking.

## WhatsApp is the contact channel at launch
Moroccan couples and vendors live on WhatsApp; a vendor replies there faster than in a dashboard. Responsiveness is an emergent outcome of value, not an enforced obligation: vendors who engage more rank higher. No measurement ladder, reminders or suspension threat based on speed alone.
- The WhatsApp link is always rendered and well-formed, asserted by the smoke suite (T-ENG-22).
- The link carries pre-filled context (vendor name, category, city).
- No server-side quote store at launch, no dead-letter queue, no quote-persistence integration test.
- **Contact-engagement epic** (backlog; un-defer on real user demand, as a whole): contact event capture · response-time measurement · daily digest · supply funnel tracking · contact-frequency ranking — T-API-03, T-API-16, T-TRU-03, T-SUP-05, T-API-RANK (KAN-48, 77, 31, 27, 99). See [decision 0049](../../decisions/0049-contact-engagement-epic-deferred-responsiveness-philosophy.md).

## Observability and backups
- Uptime check every minute → founder's phone; Vercel static URL on the same path.
- Error tracking with alerts on new error types · structured JSON logs with a correlation ID (MDC).
- CloudWatch alarms: ECS task count < 1 · ECS CPU or memory > 80% for 5 min · RDS connections > 50 · RDS CPU > 80% for 5 min · ALB 5xx > 5% for 5 min · ALB response time > 3 s for 5 min → Telegram within a minute.
- AWS Budget alert from day one, $100/month threshold.
- One dashboard: WhatsApp clicks per day (quote requests once the contact-engagement epic ships), zero-result search rate, p95, vendor page views.
- Monthly backup restore test. An untested backup is a hope.

## Scaling — priority order
Triggers are set after a baseline exists. Scale in this order: Redis caching → RDS t3.micro → t3.small → Multi-AZ → Fargate 1 → 2 → autoscaling.

| Metric | Threshold | Action |
|---|---|---|
| API p95 latency | > 500 ms sustained | Investigate, then Redis |
| DB connections | > 80% of max | Upgrade RDS |
| Fargate CPU | > 80% sustained | Add second task |

## Deferred, with un-defer triggers
| Deferred | Un-defer when |
|---|---|
| Multi-AZ RDS | Revenue exists, or a single-AZ outage costs more than the second AZ |
| Redis replacing Caffeine | A second Fargate task runs |
| Autoscaling | Sustained CPU above 70% at real traffic |
| Full integration and contract suite | Immediately post-launch |
| Load tests in CI | Post-launch; pre-launch on demand |
| On-demand UAT teardown | Post-launch cost measure |
| Blue-green, distributed tracing, real pentest | Post-launch hardening (list in the archived [northstar](../roadmap/archive/northstar.md); re-plan decides) |
| Coverage tooling and gate | `T-ENG-27` |

## Cost
Current estimate and breakdown → [infrastructure](infrastructure.md#cost). Two environments share one ALB, so UAT costs less than a second stack. Infrastructure can be hibernated when not developing ([decision 0044](../../decisions/0044-t-eng-01-aws-infrastructure-complete.md)).
