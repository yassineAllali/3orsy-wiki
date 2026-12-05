---
id: "0041"
title: "Three decisions closed after the CI/CD session"
status: accepted
date: 2026-08-19
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Three decisions closed after the CI/CD session

## Decision record

| # | Decision | Rationale |
| --- | --- | --- |
| D-32 | **Counsel review of the legal set is deferred, not skipped** | Founder: *"we created a first version that I found enough for now."* The three documents were drafted end-to-end in the Aug 15 grilling session and shipped as production text, not placeholders. Tracked as `T-TRU-06` (KAN-95) with named un-defer triggers so it cannot sit indefinitely: vendors start paying (Oct 2027) · a legal entity is registered · a dispute arises · vendor count passes ~300 · `T-TRU-04` returns a CNDP answer requiring changes. **Not launch-blocking** |
| D-33 | **Vendor slugs are generated from the French name** | Founder: Moroccans browse in French. Recorded as a browsing-behaviour fact, **not** a cultural or brand decision — an earlier framing of it as a cultural question was wrong and is corrected here. Red line #19 is untouched: the Arabic build renders fully in Arabic with RTL; only the URL segment is French. One slug serves both `/fr/` and `/ar/`, with `hreflang` distinguishing them — a second Arabic-transliterated slug would split indexing for one vendor. `T-API-19` (KAN-94) |
| D-34 | ✅ **`T-SUP-06` needs no second drafting pass** — the question raised during Aug 19 sequencing was already answered | The Aug 15 entry above records that the Contrat Prestataire **already restates the Fondateur terms exactly** as decided in Bible §9.5 — price lock 24 months post-paid-launch, permanent badge, monthly value report, roadmap input, and the never-list (no better ranking, no verification shortcut, no SLA exemption, no reference removal), plus free through Sept 30 2027 and paid from Oct 1 2027 with 60-day advance notice on price. W5's `T-SUP-06` is therefore a **confirmation card, not new drafting**, and vendors signing in W2–W4 are not signing terms that later change |

📌 **`T-TRU-04` is unaffected by D-32 and remains open.** Deferring document review is a different thing from the CNDP declaration. The privacy policy asserts Loi 09-08 compliance on a conservative reading and cites no receipt number because none exists — filing the actual declaration is still a real, separate action, and it still blocks `T-SUP-01` at volume.
