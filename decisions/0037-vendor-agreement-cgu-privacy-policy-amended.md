---
id: "0037"
title: "Vendor Agreement, CGU & Privacy Policy amended (entity name + SLA reframed)"
status: accepted
date: 2026-08-15
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Vendor Agreement, CGU & Privacy Policy amended (entity name + SLA reframed)

## Decision record

**What changed, and why — in the founder's words:** *"my name Yassine EL ALLALI is in the legal documents, for now even if I don't have a company yet, just use 3orsy as legal entity, and also the hard commitment of 24h reply is too much, we can use this as our intern quality check verification to feature trusted vendor in our recommendation system later, but at launch, we need vendors to be familiar with the platform, not overcomplicated with those kind of strict commitments, and by nature, if vendor sees that vendors that respond quickly get ranked, it should be a motivation for him to respond quickly rather than a legal commitment."*

**1. Signing party renamed.** "Yassine El Allali, personne physique" is removed from all three documents (Contrat Prestataire, CGU, Politique de confidentialité). **"3orsy" now signs, is the CGU's Éditeur, and is the Politique de confidentialité's Responsable du traitement**, in both French and Arabic. This does not reflect a change in actual legal status — no company or auto-entrepreneur registration exists yet — it's a naming choice at the founder's explicit instruction, made ahead of registration.

**2. The 24h SLA is no longer a contractual obligation.** Article 5 of the Contrat Prestataire, previously "Engagement de réponse (SLA)" with a graduated breach/suspension ladder (reminder → reduced visibility → suspension), is rewritten as **"Réactivité et classement"**: 3orsy measures vendor response time internally as an indicative, non-contractual signal. ~24 business hours stays as the internal reference point, but a vendor who responds slowly faces no breach mechanism — only reduced visibility in search and, later, in recommendation-system features. A vendor who responds well is rewarded with better visibility. The incentive is the mechanism, not a threat of suspension. Article 4 (Fondateur exclusions) and Article 8 (vendor obligations) were updated to match — Fondateurs get "different treatment in the responsiveness measure" (not "exemption from the SLA"), and vendors commit to replying "within a reasonable time" rather than to the 24h clock specifically.

**3. Propagated everywhere the old framing appeared:**

- Local documents and the three Notion legal-doc pages (Contrat Prestataire, CGU, Politique de confidentialité) — party name and Article 5 rewritten.
- [Trust & Verification](../wiki/trust/verification-policy.md) §3 — renamed "The 24h SLA" → "Response-time ranking signal"; bullets rewritten from contractual/enforced language to non-contractual/incentive language.
- [Business Model](../wiki/business/business-model.md) — Fondateur "never give them" row changed from "Exemption from the 24h SLA" to "Exemption from the response-time ranking signal"; §7 tier constraint changed "SLA performance" → "responsiveness."
- [3orsy Bible](../red-lines.md) — every "24h response commitment" / "contractual...enforced" reference reworded across §1, §3.1, §3.3, §7.1, §8, §11, §13, and the two document-map table rows referencing "SLA."

**Not yet decided — flagged, not guessed:** the public-facing marketing trust line (if/where 3orsy states a response-time promise to couples, e.g. in Copy Quality Checklist or Brand Strategy) has not been located and amended in this pass. Since the underlying claim ("vendors respond within 24h") is no longer a guarantee 3orsy can contractually back, that copy needs a founder decision before being touched — see follow-up.

**Jira:** KAN-30 (002 · T-TRU-02) — amendment comment added, ticket remains Done.
