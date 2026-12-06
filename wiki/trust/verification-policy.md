# Trust and verification policy

Explanation + reference: why verification is the product, the response-time signal, and the supply machine. Procedure → [verification playbook](verification-playbook.md). **This page owns every response-time fact.** Source: Notion Trust & Verification, last edited 2026-08-21 (migrated 2026-12-05).

## Why this is the product
"Verified vendors only" is the entire pitch. Anyone can build a search page; nobody else will do the slow work of checking each vendor. The playbook is the most valuable document after the red lines.

## What verification covers
At launch, verification is **qualitative and social-media-first**: a human judges a vendor's Instagram/TikTok/Facebook presence, how people genuinely interact with it, how other vendors tag and talk about them, and the quality of the media. **No follower-count or engagement thresholds** — a verifier's consistent judgement is harder to fool than a number that can be bought.

The playbook covers criteria, evidence (social links, contact, price indication, two references; no business registration at launch), interview script, reference checks, rejection policy (fixed reason codes, reapplication windows) and ban policy.

Approved public description: *"On vérifie la présence et la réputation en ligne, on appelle les mariés de l'an dernier, on confirme en direct."* Every clause is true on day one and stays true at scale. Criteria and thresholds are never exposed to vendors or the public.

A convincing social presence makes a vendor a **candidate**, never a listing: the interview, reference check, signed agreement and vendor approval are still required, enforced by the database (T-ENG-06, red line 21).

## Response-time signal
**Not an obligation.** Response time is an internal quality signal, not a contractual obligation: no breach mechanism, no suspension ladder. Described as indicative in Contrat Prestataire Art. 5. A slow vendor faces reduced visibility, nothing else; the threat of suspension was removed deliberately ([decision 0037](../../decisions/0037-vendor-agreement-cgu-privacy-policy-amended.md)).

**What is measured.** Nothing at launch: response-time measurement (T-TRU-03) and stored quote requests (T-API-03) are deferred to the post-launch contact-engagement epic ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)). When the epic ships, measurement is elapsed wall-clock hours on real stored requests — never assumed. Until then, responsiveness-based ranking is intent, not mechanism. ⚠️ Contrat Art. 5 and privacy policy §3 still say 3orsy measures response time — an open legal item for Yassine before the first vendor signs.

**The clock** is wall-clock elapsed time. Ranking needs relative order, and nights and Sundays are common-mode; a business-hours clock would need a Ramadan rule and a moving-holiday source, and Ramadan 2027 falls inside the first paid season. Revisit post-launch only if vendors dispute the number.

**« ~24 heures ouvrées »** is a conversational reference, never a computed value. It works in Contrat Art. 5 and in the verification interview. Never state an hour count to couples — the public trust line is owned by [brand strategy](../brand/brand-strategy.md).

**Consequence.** Slow responders lose search ranking — **never the verified badge.** The badge attests verification at a point in time (CGU Art. 5).

**Escalation.** Persistent non-response is actionable under **Contrat Art. 8** (reply *« dans un délai raisonnable »*) and **Art. 9** (suspension for *« manquement grave ou répété »*) — **never Art. 5**, which carves out persistent quality failure and points at Art. 9. The internal trigger is in the playbook's ban policy, never told to the vendor. ⚠️ This reading is the drafter's, not counsel's (`confirm with counsel`; T-TRU-06 deferred).

**How it is written.** Flat and factual, both languages: never a favour asked, never a rule enforced. Never *inshallah* near a timing reference.

## Legal set
[Contrat Prestataire](../legal/contrat-prestataire.md) · [CGU](../legal/cgu.md) · [Politique de confidentialité](../legal/politique-confidentialite.md) — production text (T-TRU-02), bilingual FR/AR, **Arabic controlling**. Drafted by agent from founder decisions; **no Moroccan counsel review yet** (deferred with named triggers, listed in the archived [northstar](../roadmap/archive/northstar.md)). T-TRU-04 (CNDP position) still open; the privacy policy is drafted conservatively. Filing the CNDP declaration is a real-world action, not a drafting gap.

## The supply machine
Closing 80–100 vendors takes roughly 200 conversations — a system, not a to-do item.

**The hard line.** A sourced record is a lead, never a listing. Instagram, TikTok and Google Maps are where vendors are *found*; the list is filtered by a human and worked one by one. Sourcing at volume and converting slowly is the intended design — the rejection is the product. It is a database constraint because the risk is convenience under speed: an agent handed a 300-row prospect file and asked to "build out the vendor pages" will render all 300. Publishing unclaimed profiles is what existing directories do; the moment 3orsy does it, the badge is a lie.

Automated scraping violates Instagram and TikTok terms and can cost the accounts being built: prefer semi-manual collection at human-paced volumes.

**The funnel**
```
SOURCED → qualified (3 signals, 30 seconds each: recent activity · portfolio quality · do they reply to their own DMs?)
CONTACTED (DM) → WHATSAPP CONVERSATION        ← the real conversion point
CALL / VERIFICATION INTERVIEW                  ← the playbook runs here
VERIFIED (or rejected — log the reason)
CONCIERGE ONBOARDING → AGREEMENT SIGNED → LIVE → referral ask: two peers
```
- A vendor who ignores their own Instagram DMs will ignore a couple. Qualify on responsiveness, not only portfolio.
- Rejection rate is a health metric: a process that rejects nobody is not verifying.

**Outreach kit (built once, used 200 times):** vendor pitch (FR + Darija) · WhatsApp follow-up · call script · objection handling ("combien ça coûte", "j'ai déjà Instagram", "c'est qui derrière", "et si personne ne me contacte") · public vendor FAQ (FR + AR) · three tutorial videos, ≤90 s, vertical, phone-shot, in Darija (phone-shot beats polished). All vendor-facing: professional, singular, respectful; no wedding warmth, no *mabrouk*. Build and tracking cards: SUP track in the archived [launch cards](../roadmap/archive/launch-cards.md); the re-plan decides what survives.

**Conversion function.** Today the founder. Past ~100 vendors, a part-time person on Moroccan hours. The person doing conversion never does verification (red line 24).
