# Northstar roadmap — post-launch to 2028

> **Archived 2026-12-06 — not current.** Snapshot of the plan as it stood when work paused (last Notion edit 2026-09-07). Launch is on hold with no date and the 15 Sep checkpoint was never held ([decision 0053](../../../decisions/0053-launch-on-hold-plan-archived.md)). Reuse content only through the new plan.

Explanation: direction and ordering logic after launch, so a later decision is made against stated intent. **Nothing here is committed, and nothing may be pulled into launch scope** (the freeze rule wins). P0–P3 markers carry over from the founding brainstorm; 🔺 = raised since. Source: Notion Northstar Roadmap, last edited 2026-08-20 (migrated 2026-12-05). Horizon dates assume the original launch date — see [launch plan](launch-plan.md).

## The northstar
> Dominate Moroccan wedding services on premium quality: the best software, the most trustworthy supply, real client service, and Moroccan warmth as an operating standard rather than a decoration.

| Pillar | Target state | True when |
|---|---|---|
| Quality supply | The best vendor in every category in every city served is on 3orsy, and mentions it in their own marketing | Vendors ask to join unasked, and rejection rate stays meaningfully above zero |
| Quality software | Fast, bilingual, mobile-first, boringly reliable | p95, uptime and zero-result rate are boring for four consecutive quarters |
| Quality client service | A real person answers, in Darija, and fixes it — both sides | Couple satisfaction and vendor retention hold through the first paid renewal |
| Moroccan warmth | Feels written by someone who has been to thirty of these weddings | Couples send it to their cousin unprompted |

**The test for every decision:** does this make a couple more confident, or does it only make a number go up?

## Horizons
- **H1 — Prove** (Nov 2026 → Jun 2027): the first wedding season end to end. Does a couple who found a vendor here get married well?
- **H2 — Monetise & deepen** (Jul 2027 → Jun 2028): will vendors pay, and will couples come back for the second event?
- **H3 — Own the category** (Jul 2028 →): is 3orsy the default way a Moroccan wedding gets organised?

## H1 — Prove
One goal: reach June 2027 with real weddings that happened well, documented.

**The first season loop** — the most valuable H1 asset is evidence:
- Follow every couple to the wedding (light WhatsApp cadence: after contact, after booking, the week before, the week after).
- Collect real reviews only after real weddings; named, dated, consented testimonials until stars have volume behind them.
- Real-wedding photo features `P1` crediting every 3orsy vendor involved — content, SEO, proof and vendor reward at once.

**Product**
- Favourites/shortlist, then side-by-side comparison.
- Multi-event planning surface `P1` — the arc with a vendor stack per event, made visible in the UI.
- Reviews & ratings, gated on volume and verified booking.
- Vendor dashboard v2 — portfolio management, response-time stats, the monthly value report in-product `P1` (a habit before the invoice).
- Availability signal `P2` (even coarse — "juillet 2027 complet"); test with Fondateurs first.
- Search quality — synonyms hardened, phonetic tolerance, Arabic/Latin equivalence.
- PWA `P2` before a native app.

**Demand**
- YouTube `P1`, primary channel — "organiser son mariage au Maroc depuis la France" is a 15-minute answer.
- The blog as a real operation `P2` — must beat competitors' content, written from real vendor conversations, never touristic. 2–3 SEO guides at launch.
- TikTok and Instagram at cadence, owned by the marketing hire.
- Micro-influencer partnerships — barter, not fees.
- The diaspora channel: Facebook groups, French and Belgian Moroccan community spaces, associations, wedding fairs in Paris, Brussels, Amsterdam.

**Team** — every role is something agents cannot do:
- Marketer (Achraf) — distribution and relationships, not content production; gates the launch demand plan.
- Vendor success / conversion, part-time, Moroccan hours (~Q1 2027) — never the verifier (red line 24).
- Wedding consultant `P3` 🔺 (~Q2 2027) — improves verification, categories and content; prerequisite for consulting. The hire most likely made too late.
- Second engineer — deferred; review capacity, not build capacity, is the ceiling, so a second reviewer may be worth more.

**Infrastructure hardening** — cheap to build with agents, therefore easy to over-build. Ship each item when an incident or metric asks: staging mirroring prod · blue-green/canary · autoscaling on hot paths · tracing · error budgets and incident procedure · quarterly restore drills · a real pentest · load testing in CI.
- Coverage tooling and gate (KAN-92, T-ENG-27): a ratchet, then diff coverage ≥80% on changed lines.
- Considered and not built at launch, with triggers: Playwright visual regression (when "looks right" must be asserted) · two full stacks with separate ALBs (traffic or isolation) · build-once-promote-by-digest (byte identity) · digest as a scheduled ECS task (if it grows into reporting) · scheduler lock on the digest (second Fargate task) · reusable workflows (three or more repos) · SLSA provenance (a supply chain worth attesting).

## H2 — Monetise & deepen
- **Vendor subscriptions** — the main revenue line; model, free period and tier levers → [business model](../../business/business-model.md). Search ranking is never a paid feature.
- **Couple-side services** — consulting `P2` → `P1` with the consultant hire; reconciliation and the two conflicts → business model.
- **Invitations and couple sites** `P3` — the only features in front of the guests (hundreds per wedding; the cheapest acquisition channel). Moroccan-native or not at all: bilingual with working RTL, zellige motifs, **multi-event invitations** (lhenna and l3ars have different guest lists). Default free.
- **Coverage** driven by zero-result data; likely order Tanger · Fès · Agadir · Tétouan. A city opens only with real depth (density rule).
- **Diaspora as a market** `P3` — vendors in France/Belgium serving weddings held there; a different legal regime (GDPR). Investigate, don't assume.
- **Trust at scale:** a verification team trained on the playbook · periodic re-verification `P1` · a published, appealable ban policy · a public transparency page on what verification means. If "verified" becomes a rubber stamp at signup, 3orsy is a directory with better typography.
- **Counsel review of the legal set** (KAN-95, T-TRU-06) — un-defer on the first of: vendors start paying · a legal entity is registered · a dispute arises · ~300 vendors · T-TRU-04 requires document changes. T-TRU-04 (the CNDP filing) is **not** deferred; it blocks T-SUP-01 at volume.

## H3 — Own the category (directional)
- The wedding OS `P3` — budget, guest list, seating, per-event timeline, shared family access; credible only once the vendor stack is unquestioned.
- Vendor tooling beyond the listing `P2` — calendar, quote templates, contracts, deposit tracking.
- Payments and deposits — currently *no commission, no payment processing*, a positioning asset. Revisit only if couples ask for deposit protection; changing it changes what 3orsy is.
- Full-service planning, staffed by the consultant function.
- National coverage with the density rule intact.
- Adjacent occasions `P3` (aqiqa, circumcision, khotoba parties) — default no; the fastest way to stop being *the wedding* company.
