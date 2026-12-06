---
id: "0043"
title: "Documentation restructure, phase 1: keys and the response-time domain"
status: accepted
date: 2026-08-21
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Documentation restructure, phase 1: keys and the response-time domain

## Decision record

**Input:** a full read of all 30 workspace pages. The recurring failure is not quality but restatement — a fact stated in prose in several places receives an amendment in some of them. The Aug 15 SLA amendment was still live in eight places six weeks later.

| # | Decision | Rationale |
| --- | --- | --- |
| D-35 | **Stable keys replace prose restatement.** Every load-bearing fact has one owner page and one permanent key `PAGE.domain.fact`; everywhere else references it and never restates the value | Section numbers drift and prose paraphrases are unsearchable — which is exactly why the Aug 15 propagation missed six pages. Keys are never renamed; a dead key is worse than an ugly key. → [🔑 Key Index](../facts.yaml) |
| D-36 | **The index is generated, not maintained.** `tools/docs/build-key-index.mjs` walks the workspace, extracts declarations and references, and exits 1 on a duplicate declaration or a dead key | A hand-maintained index drifts, which rebuilds the problem it was written to fix. `API_USAGE.yaml` is the counter-example; `smoke.sh` byte-identity is the model |
| D-37 | **Response-time escalation is regrounded on Contrat Prestataire Art. 8 and Art. 9, never Art. 5.** The Verification Playbook's three-strike ladder stays as an *internal* trigger for opening a conversation, not a rule the vendor is told about | Art. 5 disclaims any breach mechanism; Art. 8 obliges a reply *« dans un délai raisonnable »* and Art. 9 permits suspension for *« manquement grave ou répété »*. Deleting the ladder outright would leave no route to remove a vendor who never answers, and that cost lands on couples. ⚠️ Drafter's reading of Arts. 5/8/9, not counsel's — `T-TRU-06` remains deferred |
| D-38 | **The interview script no longer tells vendors the 24h reply is contractual.** *« c'est dans le contrat »* is removed; the script states the measure, the ranking effect, and the internal ~24h reference | Art. 5 says the opposite and Arabic controls on conflict. A vendor who signs on that sentence and later reads the contract has been sold something it does not contain. The honest version also answers the outreach kit's own objection instead of creating it |
| D-39 | **Response time is measured in elapsed wall-clock hours.** « ~24 heures ouvrées » stays a conversational reference in Art. 5 and the interview, never a computed value | ♻️ Narrows the Aug 15 business-hours decision, whose stated reason — *more realistic to defend to a vendor* — disappeared when the obligation did. Ranking needs relative order, and every vendor on the same clock orders identically; nights and Sundays are common-mode. A business-hours clock needs a Ramadan rule and a moving-holiday source, neither of which exists, and Ramadan 2027 falls inside the first paid season. Revisit post-launch only if vendors dispute the number |
| D-40 | **Slow responders lose search ranking, never the verified badge** — restated as the owner statement after the Verification Playbook was found to say the opposite | The badge attests to verification at a point in time (CGU Art. 5). Withdrawing it for slowness makes it mean something it does not mean |

**Propagated to:** [Trust & Verification](../wiki/trust/verification-policy.md) §3 rewritten as the owner and §5 · [Verification Playbook](../wiki/trust/verification-playbook.md) §1.B, §3, §6 · [Bible](../red-lines.md) §10 · [Engineering Standards](../wiki/engineering/standards.md) §7 · [Red-Line Guidelines](../wiki/ops/red-line-guidelines.md) #2, #5, #16 and the `PROMPT.md` block · [Brand Strategy](../wiki/brand/brand-strategy.md) §3 · Frontend Guidelines (Notion archive) §1.1, §1.3, §2.1, §2.5 · [Doc Standard](../CLAUDE.md) §2, §6 · the Trust & Engineering section page · AGENT CONTEXT (Notion archive) row 8.

**Still owed on this domain:** `PROMPT.md` at both repo roots carries the retired trust line — it is a mirror and must be changed by hand. `index.html` meta, `og:` and `twitter:` descriptions still promise *« réponse sous 24 h »* (`T-FE-08`, W5). `T-TRU-03` must be written against wall-clock, not business hours.

**Not changed:** no red line was added, removed or weakened. The Aug 15 amendment stands — D-37 grounds the escalation on articles that already existed rather than reinstating a breach mechanism.
