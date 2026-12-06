# First launch plan

> **Archived 2026-12-06 — not current.** Snapshot of the plan as it stood when work paused (last Notion edit 2026-09-07). Launch is on hold with no date and the 15 Sep checkpoint was never held ([decision 0053](../../../decisions/0053-launch-on-hold-plan-archived.md)). Reuse content only through the new plan.

Reference + explanation. Card bodies → [launch cards](launch-cards.md). Task **status lives in Jira KAN**; ✅ markers from Notion were removed in migration, ⏸️ deferrals kept (scope decisions). Source: Notion First Launch Roadmap, last edited 2026-09-07 (migrated 2026-12-05).

**Agent-executable plan from working product to public launch {roadmap.launch-date: ~1 November 2026}.**

Everything that must be true on launch day, and nothing else. Anything valuable but not launch-blocking → [Northstar Roadmap](northstar.md).

Read first: [Agent Operating Spec](../../ops/agent-operating-spec.md) (card format, gates) · [Red-Line Guidelines](../../ops/red-line-guidelines.md)


# 1. How to read this page

**§4 is the order of work.** §5–§11 are the cards themselves, by track. §12 is the one dated decision, §13 the go/no-go bar, §14 the risks.

Cards are the unit of work. Gates: Agent Operating Spec §3. History and reversed decisions: [Decision Log](../../../decisions/). Where this page and the Bible disagree, [Bible §14](../../../red-lines.md) wins.

---

# 2. Launch thesis and the day-1 bar

3orsy wins on **verified supply density**, not features.

**Competitive reality (Aug 2026):** Zafaf.ma, MariagesMaroc.com and Dar Laaroussa are live with the same vocabulary — negafa as a category, "avis vérifiés", WhatsApp, per-city pages. Zafaf.ma claims thousands of vendors via unclaimed auto-assembled profiles with imported reviews. **Breadth is taken and cheap.** Nobody has a vendor who agreed to be listed, was checked first, and knows a fast reply keeps them visible.

> **The day-1 bar.** {roadmap.day1-vendor-target: 80–100 verified vendors}, all 7 core categories, 2–3 cities, each with a complete professional page and a measured response time — served from production that deploys automatically, respects the red-line guidelines, is security-scanned, and load-tested at 10× expected day-1 traffic.

⚠️ Internal target. 🔒 Never printed in copy as a fact.

---

# 3. Tracks

Six run in parallel on agents. One runs serially on Yassine and sets the launch date.

| Track | Scope | Owner |
| --- | --- | --- |
| **SUP** 🔴 | Sourcing, outreach, verification, onboarding | Yassine. Agents prepare only. ❌ Serial — **the critical path** |
| **ENG** | Environments, CI/CD, guardrails, security, load, observability | Agents · parallel |
| **API** | Migrations, domain, quote requests, analytics, validation, images, versioning | Agents · parallel |
| **FE** | Angular delivery — see [Frontend Delivery Plan](../../engineering/frontend-delivery.md) | Agents · parallel |
| **PRD** | Cross-cutting quality: i18n parity, RTL, search relevance, SEO, analytics semantics, dashboard | Agents · parallel |
| **DEM** | Social, SEO guides, launch kit, waitlist | Agents draft, human publishes |
| **TRU** | Playbook, agreement, CGU, CNDP | Agents draft; Yassine and counsel decide |

**API / ENG boundary:** ships inside the application image → `API`. What the image runs on, or the pipeline that puts it there → `ENG`.

**Yassine's time:** ~65% supply · ~15% agent review · ~10% trust and legal · ~10% rest.

⚠️ **Review is the bottleneck, not build.** Two fixed review blocks a day; the rest belongs to vendors. A 900-line PR is approved, not reviewed.

---

# 4. 🗓️ Execution sequence

*Cited elsewhere as §4.1 — same section. The pre-Aug-19 sequence is superseded and deleted; history in the *[*Decision Log*](../../../decisions/)*.*

📊 The Notion Gantt was generated from this section and is not migrated (see decision 0002). If a timeline view is regenerated, it is generated from here.

**Ordering principles:** what gates the critical path goes first · guardrails precede volume · foundations precede features.

## The critical chain

Everything else is parallel. This is not — each link cannot start before the previous finishes:

`T-ENG-01` environments → `T-ENG-16` OIDC → `T-ENG-17` production env → `T-ENG-20` deploy-uat → `T-ENG-21` deploy-prod

📌 **`T-ENG-01` is the single riskiest card in the plan.** Six cards queue behind it, it carries a `human-approve` gate on credentials and DNS, and its scope grew to two environments behind a shared ALB as a parameterised module. **If it slips, W3 and W4 slip with it.** No slack, no way to parallelise around it.

Shorter chains: `T-API-15` OpenAPI → `T-ENG-24` contract check · `T-FE-17` real 404s → `T-ENG-22` smoke suite (two assertions cannot fail until 404s are real).

## W1 · to Aug 23 — unblock and stop the bleeding

| # | Card | Jira | Why here |
| --- | --- | --- | --- |
| 001 | `T-TRU-01` Verification Playbook | — | Gates all of SUP |
| 002 | `T-TRU-02` Agreement, CGU, privacy | — | Drafts exist; remaining work is counsel review. Decide first whether `T-SUP-06` terms go in now or W5 — that's one review or two |
| 003 | `T-ENG-13` `integration` branch on API repo | KAN-68 | Unblocks the entire backend pipeline |
| 004 | `T-API-14` • `T-FE-18` — **one release** | KAN-67, KAN-66 | Must ship together |
| 005 | `T-FE-17` Real 404s | KAN-70 | Removed catch-all rewrite, created bilingual 404 component |
| 006 | `T-FE-21` Fix build scripts | KAN-73 | Scripts now use `ng build` (Angular 21 application builder) |
| 007 | `T-API-13` `ddl-auto` lockdown | KAN-75 | Pinned to validate, baseline-on-migrate disabled, startup validation added |
| 008 | `T-ENG-01` UAT + prod environments | — | **The critical chain starts here** |
| 009 | `T-SUP-01` Prospect list | — | Parallel, independent |

## W2 · to Aug 30 — guardrails before volume

`010` `T-ENG-19` ci.yml both repos, 02A/02B (KAN-84) · `011` ⏸️ `T-ENG-15` rulesets (KAN-80) — **deferred to post-launch** · `012` `T-ENG-18` CODEOWNERS (KAN-83) · `013` ⏸️ `T-ENG-28` actionlint + zizmor (KAN-93) — **deferred to backlog** · `014` `T-FE-22` pin Node, npm ci (KAN-74) · `015` `T-FE-20` rating remnants (KAN-72) · `016` `T-API-15` generated OpenAPI (KAN-76) — **simplified to live API** · `017` `T-API-02` bilingual schema · `018` `T-ENG-06` 🔒 prospect/listing DB constraint (KAN-11) · `019` `T-FE-01` frontend plan · `020` `T-SUP-02` outreach kit · `021` `T-TRU-04` CNDP · `022` `T-DEM-01` social launch · `023` `T-SUP-04` 🔴 **recruit and verify — starts, never stops**

📌 **010–013 are deliberately front-loaded.** Every agent-built card after this ships against a pipeline that can tell it when it's wrong.

## W3 · to Sep 6 — identity, contract, rendering

`024` `T-ENG-16` OIDC + three roles (KAN-81) · `025` `T-ENG-17` production Environment (KAN-82) · `026` ⏸️ `T-ENG-24` deferred to backlog (KAN-89) · `027` `T-FE-16` restore prerendering (KAN-69) · `028` `T-API-18` UAT seed at volume (KAN-79) · `029` ⏸️ `T-API-03` deferred — contact-engagement epic (D-51) · `030` `T-API-04` graceful shutdown, health probes · `031` `T-FE-07` Auth hardening (KAN-96) · `032` `T-FE-14` · `033` `T-FE-15` · `034` `T-SUP-03` tutorial videos

## W4 · to Sep 13 — the deploy path

`035` `T-ENG-22` smoke script + identity check (KAN-87) · `036` `T-ENG-23` 🔒 migration-compatibility proof (KAN-88) · `037` ⚠️ `T-ENG-20` deploy-uat **+ `T-ENG-26` Vercel off — same PR** (KAN-85, KAN-91) · `038` `T-ENG-25` audit lifecycle + waivers (KAN-90) · `039` `T-API-05` analytics · `040` `T-API-06` vendor ops · `041` `T-API-07` domain tests · `042` `T-PRD-02` (page views only — contact events deferred) · `043` ⏸️ `T-SUP-05` deferred — contact-engagement epic (D-54) · `044` `T-DEM-02` SEO guides

⚠️ **037 is one PR, not two.** Disabling Vercel's Git auto-deploy removes the only thing currently deploying the frontend.

⚠️ **036 needs a defined first-run behaviour.** The proof pulls the `prod-current` image; before the first production deploy that tag doesn't exist. Skip or fall back to `uat-current` — but decide, or it fails on the first migration PR and looks broken.

## W5 · to Sep 20

`045` 🚩 `T-GATE-01` September 15 checkpoint · `046` `T-API-19` slug endpoint (KAN-94) → `047` `T-FE-19` slug resolution (KAN-71) · `048` `T-API-17` rebuild dispatch (KAN-78) · `049` `T-API-08` secrets + JWT · `050` `T-ENG-08` security hardening · `051` `T-ENG-09` book external review · `052` `T-SUP-06` Fondateur terms · `053` `T-FE-08` · `054` `T-FE-09` · `055` `T-FE-10` · `056` `T-FE-12` Sentry

## W6 · to Sep 27

`057` ⏸️ `T-API-16` deferred — contact-engagement epic (D-52) · `058` `T-API-09` error handling · `059` `T-API-10` rate limiting, caching · `060` ⏸️ `T-TRU-03` deferred — contact-engagement epic (D-53) · `061` `T-FE-10` · `062` `T-FE-13` FE runbook

## W7 · to Oct 4 — 🔒 freeze ends

`063` `T-API-11` images · `064` `T-API-12` versioning + Swagger · `065` `T-PRD-03` synonyms · `066` `T-PRD-04` vendor dashboard · `067` `T-DEM-03` waitlist

🔒 **Feature freeze: {roadmap.freeze-date: 4 October 2026}.** Nothing after this point adds a user-visible feature. Everything after is hardening, measurement, content and audit.

## W8 · to Oct 11

`068` `T-ENG-21` deploy-prod + rollback (KAN-86) · `069` `T-ENG-11` observability · `070` `T-PRD-01` RTL QA · `071` `T-PRD-05` mobile perf · `072` `T-DEM-04` influencers · `073` `T-DEM-06` marketing hire

## W9–W11

`074` `T-ENG-10` load test · `075` `T-PRD-06` SEO audit · `076` `T-DEM-05` launch kit · `077` `T-ENG-12` RUNBOOK · `078` `T-TRU-05` trust audit · `079` 🔒 `T-GATE-02` launch sign-off

**Deferred, no week:** `T-ENG-24` contract check in frontend CI (KAN-89) · `T-ENG-27` coverage tooling (KAN-92) · `T-ENG-28` actionlint + zizmor (KAN-93) · `T-ENG-XX` Telegram alerting (CloudWatch Alarms → SNS → Lambda → Telegram — deferred to post-launch, infra prepared in `infra/INFRASTRUCTURE.md`) · **Contact-engagement epic** (un-defer on real user demand): `T-API-03` contact event capture (KAN-48) · `T-API-16` daily digest (KAN-77) · `T-TRU-03` response-time measurement (KAN-31) · `T-SUP-05` supply funnel tracking (KAN-27) · `T-API-RANK` contact-frequency ranking (KAN-99).

## Known gaps in this sequence

- **Jira prefix drift.** New cards carry no `001–079` prefix; old prefixes no longer match. **Due dates are the reliable sort** until backfilled.
- **Superseded cards:** `T-ENG-02`→`T-ENG-19` (one ci.yml per repo) · `T-ENG-03`→`T-ENG-20` · `T-ENG-04`→`T-ENG-22` · `T-ENG-07`→`T-ENG-21` (explicit smoke-failure rollback; the circuit breaker doesn't cover it).

---


# 12. 🚩 The launch-scope checkpoint

Date: {roadmap.checkpoint-date: 15 September 2026}.

One decision, on evidence, on one day. **Purely a supply decision** — with agents, "the product isn't ready" is no longer a plausible reason to slip.

- **≥ 55 verified** → proceed with three cities
- **35–55** → two cities (Casablanca + one). Hold the density bar, lower the count bar to 60
- **< 35** → Casablanca only. Launch November 1 anyway, single-city with real depth; add cities from December

📌 **Never slip the date to preserve the count.** A one-city launch on November 1 beats three cities in February, because February is past the diaspora research window. Density is per-city; a deep Casablanca is a complete product.

---

# 13. 🔒 Launch criteria — all must be true

**Supply & trust**

- 80+ verified vendors (or the §12 fallback), all core categories per city
- Every vendor signed, including the response-time signal (non-contractual)
- Median vendor response <24h, measured on real stored requests, not promised
- Every vendor page complete — real photos, real description, working contact
- Zero-result search rate <10% for launch cities

**Product**

- FR and AR flawless; RTL verified on a real device; key parity enforced in CI
- Mobile performance verified on a mid-range Android over 4G
- Frontend plan refined and its cards closed (`T-FE-01` and everything it produced)
- Frontend prerendered — `curl` on a vendor page returns full content with JS disabled, and the AR route emits `dir="rtl"` before any JS runs (`T-FE-16`)
- An unknown URL returns a genuine 404, not 200 (`T-FE-17`)

**Backend & infrastructure**

- Red-Line Guidelines published and referenced in `PROMPT.md` — enforcement is the `review` gate, not CI
- WhatsApp handoff link always rendered and well-formed on every vendor page — proven by smoke suite assertion (T-ENG-22) · ♻️ Sep 4: reframed from quote-request persistence (T-API-03 deferred, D-51)
- Flyway the only path to a schema change (`T-API-01`, `T-API-13` closes the `ddl-auto` override). ⚠️ **Domain coverage is not yet enforced in CI** — no JaCoCo, surefire, Karma or Vitest in either repo, one test file in total. Tracked as `T-ENG-27` (deferred); the gate arrives with `T-API-07`
- Every migration backward-compatible with the previous image, **proven in CI** (`T-ENG-23`)
- No direct push possible to `integration` or `main`; `main` accepts merges from `integration` only — verified by attempting one (`T-ENG-15`)
- Zero static AWS credentials in either repo; the prod role assumable only from the approval-gated `production` environment (`T-ENG-16`, `T-ENG-17`)
- Prod smoke suite read-only and passing, including 400-on-empty-body; **every assertion demonstrably able to fail** (`T-ENG-22`)
- The generated OpenAPI spec is the contract; `API_USAGE.yaml` no longer hand-maintained (`T-API-15`) · ⏸️ Frontend contract check deferred (`T-ENG-24`)
- Vercel Git auto-deploy disabled; all deploys through GitHub Actions; exactly one deployment per push (`T-ENG-26`)
- Prospect/listing separation enforced at the database level
- UAT and prod separated; UAT deploy automatic on `integration`; prod one approved click from `main`; **rollback tested by rolling back on purpose** — and the runbook states the migration is never rolled back
- Security scans clean at high+; external review done; no vendor phone in an unauthenticated response
- Load test passed at 10× expected peak (T-ENG-10)
- Backup restore tested; the seven alarms reaching the phone, verified by triggering one
- `RUNBOOK.md` written

**Go-to-market & legal**

- Waitlist and vendor cross-promo network ready to fire the same week
- Vendor agreement, CGU and privacy live; CNDP position confirmed with counsel, covering the analytics store

---

# 14. Risks

| Risk | Level | Mitigation |
| --- | --- | --- |
| 🔴 **Vendor recruitment slower than planned** | High — still effectively the only launch risk | Concierge onboarding · referral chain · free-through-season pitch · the §12 checkpoint turns it from a crisis into a decision |
| **The frontend gap is discovered late** | Med-High | The backend plan's precision makes the frontend's absence easy to overlook. `T-FE-01` in W2, and a launch criterion that names it |
| **Agent output ships something untrue** (invented count, fabricated testimonial, Darija drift) | Accepted residual | Guideline-only red lines · `PROMPT.md` · human review on everything a couple can see |
| **Review capacity becomes the ceiling** | Med-High | Batch review twice daily · push invisible work to `auto` · reject big diffs on sight |
| **Unblocked engineering invites scope creep** | Med-High | 🔒 The freeze rule matters *more* now: agents make it cheap to build the wrong thing quickly |
| **Vendors respond slowly** | High | Measure in beta on stored requests · WhatsApp reminders · responsiveness drives ranking (Contrat Prestataire Art. 5) · slow responders lose visibility |
| **Single points of failure in the launch architecture** | Medium | One Fargate task, single-AZ RDS, in-memory cache — accepted deliberately with named upgrade triggers. Mitigation is alarms plus a tested restore, not more infrastructure |
| **Competitor SEO head start** | Med-High | Don't fight on breadth; high-intent long tail plus pages a scraped directory structurally cannot produce |
| **Scraping / outreach legal exposure** | Medium | Semi-manual sourcing · human-paced volumes · `T-TRU-04` before scaling · never publish a sourced record |
| **Cultural or linguistic misstep** | Medium | Judgement-based rules stay human-reviewed · native-reviewer validation still owed |

**Structural risks (beyond the launch window)** — from the Notion Bible §13:

| Risk | Mitigation |
| --- | --- |
| Vendor recruitment is the permanent bottleneck — relationships don't scale with tooling | Concierge onboarding · referral chains · free-through-season pitch · critical path in every planning cycle |
| Vendors respond slowly, undermining trust | Responsiveness is an emergent outcome of value: fast replies keep vendors visible, slow replies lose ranking. WhatsApp nudges, not legal reminders. Persistent non-response handled via Contrat Prestataire Arts. 8 and 9 |
| Cultural or linguistic misstep in copy | Red lines · native-reviewer validation · [copy quality checklist](../../brand/copy-quality-checklist.md) |
| A competitor converts existing breadth to a verified model | Relationship depth and real-wedding evidence start now · quarterly competitive scan |

---

# 15. 🔒 Explicitly not in this launch

Invitation generation · couple wedding-site generation · couple premium subscription and consulting · vendor-funded coupons · star ratings and reviews · testimonials · payments and in-platform booking · vendor subscriptions and billing · the blog as a content operation · YouTube · cities beyond the launch three · in-app chat · native mobile apps · Multi-AZ RDS · Redis · autoscaling · blue-green · distributed tracing · the full integration test suite beyond the two pre-launch carve-outs.

🔒 Nothing enters "Must" without something leaving — load-bearing now that the usual brake (*it would take too long*) is gone.
