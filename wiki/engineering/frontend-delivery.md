# Frontend delivery

Reference + explanation: how the frontend is deployed, indexed, secured and optimised — nothing else. Functional frontend work (forms, search UX, dashboard, empty states) lives in `3orsy-ui/CLAUDE.md`. Pipeline mechanics → [CI/CD](ci-cd.md), which wins where the two disagree. Source: Notion Frontend Delivery Plan (T-FE-01 output), last edited 2026-08-20 (migrated 2026-12-05) — older than the CI/CD page; check there first.

## Rendering
Full static prerendering (SSG) on Vercel: every route prerendered at build (~250 pages: vendors × 2 locales, qualifying landing pages × 2, static). Locale as route prefix (`/fr/`, `/ar/`). Angular per-route render modes in `app.routes.server.ts`: `/fr/*`, `/ar/*` → `RenderMode.Prerender`; `workspace/*`, `admin` → client-rendered, `noindex`.

- **Why SSG, not SSR:** at ~100 vendors SSR buys nothing a rebuild doesn't, and SSG gives the strongest property available on a one-task, single-AZ launch — **the site keeps serving when the API is down.** Only search and contact need a live backend. ISR is not available (Vercel ISR needs Next.js, SvelteKit, Nuxt, Astro or Gatsby).
- **Cost:** a vendor edit is live after a rebuild; the UI says *publié dans quelques minutes*, never a bare *enregistré*.
- **Timing:** SEO on a new domain takes weeks to months, so the crawlable site ships well before the SEO audit card.

## SEO
| Concern | Decision |
|---|---|
| Locale | `/fr/` and `/ar/` prefixes; per-locale HTML carries `lang`/`dir` in the emitted markup (enables hreflang) |
| Vendor URLs | Pure slug, e.g. `/fr/prestataires/negafa-lalla-fatima-casablanca`. Generated once at listing time, **immutable** (under SSG a slug is a file path baked into ~250 files) |
| AR paths | Latin transliteration (`/ar/casablanca/negafa`), Arabic in content — Arabic-script URLs percent-encode into unreadable strings in WhatsApp |
| Which pages exist | Density rule at build time, bar = 3: a city×category page exists only with ≥3 live vendors. Counts come from the API; **the client never counts vendors itself** (red line 2) |
| Sitemap | Generated from the same qualifying list as the routes |
| Below the bar | 301 to the parent city page, never a 404 |
| 404s | `/**` returns a real 404 |
| Structured data | `LocalBusiness`/`Service` on vendor pages, `ItemList` on landings. **Never `aggregateRating` or `review`** |
| Metadata | Canonical, OG and Twitter cards generated per page, not inherited from `index.html` |
| First surface | 7 pooled category pages + home + Casablanca combos that clear the bar; other cities appear on later rebuilds |

Because routes are generated from API data, a one-city and a three-city launch are the same build with zero code changes.

Defects found 2026-08-20 (check `main` before repeating): `index.html` shipped `hreflang="ar-MA" href="https://3orsy.ma/ar/"` to a URL that did not exist; meta/`og:`/`twitter:` descriptions promised "réponse sous 24 h", copy retired by the response-time reframe (fix: T-FE-08).

## Security
Engineering standards set headers on the API origin; every HTML page comes from Vercel — a different origin.

| Concern | Decision |
|---|---|
| Headers | `vercel.json`: strict CSP, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, HSTS, cache-control (immutable for hashed assets, must-revalidate for HTML) |
| CSP | `default-src 'self'` · no `unsafe-inline` for scripts · images from self + CloudFront · `connect-src` limited to the API origin per environment |
| Angular + CSP | Angular injects component styles at runtime, so a naive `style-src 'self'` blanks the site. Use `ngCspNonce` or a hash policy and prove it on UAT before production |
| Tokens | Both access and refresh tokens in httpOnly cookies with CSRF double-submit — as built in `main` (KAN-96, verified 2026-12-06 in `auth.interceptor.ts`); details in [engineering standards](standards.md#security). The original plan (access token in memory) was superseded |
| CSRF | A cookie-borne refresh token is CSRF-reachable: SameSite, CORS credentials locked per environment, CSRF handling on refresh |
| Refresh race | Concurrent 401s must trigger exactly one refresh, others queued (backend rotates refresh tokens) |
| Secrets | `environment.*.ts` holds URLs and flags only |

## Optimisation
| Concern | Decision |
|---|---|
| Fonts | Self-hosted and subset (Google Fonts embedding without consent has been litigated under GDPR; the audience is EU-resident). Keep `font-display: swap`; verify every Arabic character used in copy is in the subset (negafa uses plain kaf, [decision 0056](../../decisions/0056-negafa-arabic-spelling-plain-kaf.md)) |
| Images | `srcset` + `sizes` from the API's per-size URLs; never scale a 1600 px original in CSS; native lazy-load below the fold |
| Budgets | `angular.json` budgets so a bundle regression fails CI |
| Target | Lighthouse mobile ≥85 on home, a landing page and a vendor page, throttled 4G, real mid-range Android (T-PRD-05) |
| Observability | Uptime and Sentry only. No client analytics or CWV field data until the GDPR question (T-TRU-04) is answered |

## Build and deploy
- **Batch-fetch once, never per route.** Public endpoints cap at 100/IP/min; a ~250-route prerender fetching per page hits 429s and deploys a partially populated site that looks successful.
- Rebuild trigger: save → backend debounces → `repository_dispatch` (T-API-17); debounce matters during concierge onboarding.
- Rollback: `vercel promote <previous-url>`, but **"pause rebuilds" precedes "promote previous"** in `FE-RUNBOOK.md`.
- Vercel Git auto-deploy disabled; all deploys through GitHub Actions. No previews (founder decision).

## Backend dependencies
| # | What |
|---|---|
| X1 | `/api/v1/` served by the backend (T-API-14, shipped with T-FE-18) |
| X2 | Vendor `slug` field + resolve-by-slug endpoint, immutable, unique (T-API-19 → T-FE-19) |
| X3 | Live-vendor counts per city×category, queryable at build time — highest-leverage dependency; without it no landing pages generate |
| X6 | T-TRU-04 widened to GDPR, not just CNDP — gates self-hosted fonts and client telemetry |
| X13 | Refresh token as Secure/httpOnly/SameSite cookie + CSRF on refresh |
| X14 | Uptime check on the production static URL, same Telegram path as backend alarms |

## Frontend cards (T-FE-02 → T-FE-15)
All `review` gate unless noted. Gap cards T-FE-16 → T-FE-22 → archived [launch cards](../roadmap/archive/launch-cards.md) (re-plan decides what survives). Status in Jira.
- **T-FE-02 `/api/v1/` and slug cutover** (X1, X2). Done when: no `'/api/'` literal in `src/`; version from `environment.*.ts`; vendor page resolves by slug against the real API; old UUID routes redirect.
- **T-FE-03 Static prerendering and locale routes** — closed Aug 17 with its rendering and 404 clauses **unmet** (gaps → T-FE-16, T-FE-17, T-FE-21). Shipped: 18 locale routes, bilingual legal pages at `/{fr,ar}/legal/*`, `MetaService` with `isPlatformBrowser` guards, per-page meta/hreflang, `vercel.json` security headers.
- **T-FE-04 Density routes, sitemap, hreflang** (T-FE-16, X3). Done when: counts batch-fetched in one call; a 2-vendor combination generates no page or sitemap entry, a 3-vendor one does; sitemap and route list asserted equal by test; removing a city from API data changes zero lines of code; every hreflang target exists; below-bar URLs 301. Red line 2.
- **T-FE-05 Landing templates, structured data, metadata** (T-FE-04). Done when: unique `<h1>` and meta per page, no repeated boilerplate; valid `LocalBusiness`/`Service`/`ItemList`; no `aggregateRating`/`review`; Rich Results clean; category nouns untranslated; no page states a vendor or city count. Red lines 2, 3, 9.
- **T-FE-06 `vercel.json` CSP and headers.** Done when: full header set; strict CSP; policy proven on UAT before prod (screenshot in PR); no credential in the bundle.
- **T-FE-07 Auth hardening** (X13; delivered as cookie auth, KAN-96). Done when: refresh token never readable from JS; concurrent 401s trigger exactly one refresh (tested); failed refresh logs out cleanly once; no token logged.
- **T-FE-08 Performance** (T-API-11). Done when: no external font request and all Arabic copy renders in the self-hosted Cairo subset; `srcset`+`sizes` everywhere; lazy-load below the fold; bundle regression fails CI; Lighthouse mobile ≥85 on three hot paths; "réponse sous 24 h" removed from meta/OG/Twitter.
- **T-FE-09 Production go-live** — `human-approve`. Approval: T-FE-02–08 complete; founder visual QA in FR and AR; `robots.txt` permits crawling; sitemap submitted, Search Console verified; real-device check (mid-range Android + iOS Safari); first crawl confirmed. Red line 1.
- **T-FE-10 Testing infrastructure** — `auto`. Test runner; 80%+ line coverage on `core/`, `shared/`, critical `features/`; key-parity and RTL assertions in CI; main paths tested against a mocked API; CI gates on coverage. Not in scope: E2E.
- **T-FE-11 Seed data cleanup** — closed Aug 17; ratings/reviews neutralised to `'—'`/`0`; remnants → T-FE-20.
- **T-FE-12 Sentry** — free tier, source maps on deploy, environment-aware, no PII (user IDs only), alert on error spike.
- **T-FE-13 `FE-RUNBOOK.md`** — agent drafts, human verifies: deploy, rollback ("pause rebuilds → promote previous"), rebuild trigger, cache invalidation, logs, Sentry, locale verification.
- **T-FE-14 Vercel edge caching** — categories, regions, vendor list; TTL 5 min lists / 1 min detail; invalidation on save; never for authenticated endpoints or the quote request.
- **T-FE-15 Build-failure alerting** — `auto`. Vercel webhook → Lambda → Telegram; tested with an intentionally failing build.

## Accepted risk: no build-data guard
An unattended, event-triggered rebuild can publish an empty or partial marketplace over a working one if the API hiccups mid-build (atomic deploys protect against failed builds, not successful builds with bad data), and Google may de-index pages already crawled. Raised twice, declined twice. Mitigation if reconsidered: `if (liveVendorCount === 0) process.exit(1)`.
