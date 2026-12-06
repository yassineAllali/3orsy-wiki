---
id: "0049"
title: "Contact-engagement epic deferred; responsiveness philosophy settled; red line #26 reframed"
status: accepted
date: 2026-09-04
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Contact-engagement epic deferred; responsiveness philosophy settled; red line #26 reframed

## Decision record

_Partially reverses D-3 in [0034](0034-the-api-backlog-merge.md) (T-API-03 elevated to P0). The rest of 0034 stands._

**Input:** founder decision during W3 task prioritisation. ♻️ Reverses D-3 (Aug 15) which elevated T-API-03 to P0.

### The philosophy — settled, do not relitigate

**Responsiveness is an emergent outcome of value, not an enforced obligation.** Vendors reply fast because fast replies keep them visible and bring more business — not because a clock is watching them. The mechanism is ranking (phase 1: contact-event frequency; phase 2: ratings and repeat contacts). No measurement ladder, no reminders, no suspension threat based on speed alone. Arts. 8 and 9 of the Contrat Prestataire remain the route for a vendor who never responds at all.

### Cards deferred — no week, stay in roadmap, ship as one epic on real user demand

| D# | Decision | Card | Jira |
| --- | --- | --- | --- |
| D-51 | **T-API-03 deferred.** Contact event capture not built at launch. WhatsApp is the sole contact channel. One card alone means nothing without the rest of the epic. | T-API-03 | KAN-48 — due date cleared |
| D-52 | **T-API-16 deferred.** Daily digest depends on contact events that don't exist at launch. | T-API-16 | KAN-77 — due date cleared |
| D-53 | **T-TRU-03 deferred.** Response-time measurement requires stored contact events. Ranking incentive replaces measurement obligation. | T-TRU-03 | KAN-31 — due date cleared |
| D-54 | **T-SUP-05 deferred.** Supply funnel metric was quote-request-based. Without contact events it has no automated data source. Same epic. | T-SUP-05 | KAN-27 — due date cleared |
| D-55 | **New card T-API-RANK: contact-frequency ranking.** Vendor ranking based on contact event volume (phase 1), later ratings and repeat contacts (phase 2). In roadmap, no week assigned. Picked up with the epic if time allows before Oct 4 freeze; otherwise post-launch. | T-API-RANK (new) | KAN-99 (new) |

**Un-defer trigger for the whole epic:** real user demand — couples asking for a follow-up mechanism, or vendors asking for contact stats. Not a calendar date.

### Scope of remaining cards at launch

- **T-PRD-02 analytics** — narrowed to page views only. Contact click not captured.
- **T-PRD-04 vendor dashboard** — page views only, not contact events.
- **Bible §12.4 "the one number"** — quote requests sent per week not automatically measurable at launch. Tracked manually by Yassine in early weeks.

### ♻️ Red line #26 reframed

**#26 was:** *"A quote request is never silently dropped, under any load condition."*

**#26 is now:** *"The WhatsApp handoff link is always rendered and well-formed — never hidden, broken, or conditionally absent."* Testable in the smoke suite.

- Previous framing assumed a server-side request store (T-API-03). Without it, there is no server-side promise to keep.
- New framing is what 3orsy can guarantee: the couple always sees a working way to reach the vendor.
- Hard-enforcement owner: smoke suite (T-ENG-22), not T-API-03.

**Propagated to:** [Red-Line Guidelines for Agents](../wiki/ops/red-line-guidelines.md) §2.6 #26 · [3orsy Bible](../red-lines.md) §14 #26 and §6.5 · [First Launch Roadmap](../wiki/roadmap/archive/launch-plan.md) §13 launch criterion · Jira KAN-48, KAN-31, KAN-77, KAN-27 (due dates cleared)

**Not changed:** Contrat Prestataire Art. 5 (non-contractual responsiveness signal) and Arts. 8/9 (persistent non-response as grounds for suspension) — both valid and unchanged.
