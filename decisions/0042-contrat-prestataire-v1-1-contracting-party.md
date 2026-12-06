---
id: "0042"
title: "Contrat Prestataire v1.1: contracting party is « 3orsy » alone"
status: accepted
date: 2026-08-21
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Contrat Prestataire v1.1: contracting party is « 3orsy » alone

## Decision record

**The Aug 15 entity-name amendment was recorded in this log but never applied to the Contrat Prestataire body.** The CGU and Politique de confidentialité were updated that day; the vendor agreement was not. Its preamble and both signature blocks still named "Yassine El Allali, personne physique exerçant sous le nom commercial « 3orsy »", contradicting the page's own header note. Found during the Aug 21 SLA-propagation pass.

**1. « 3orsy » signs alone, confirmed.** The natural person is removed from the preamble and from both signature blocks, FR and AR. Founder was shown the exposure directly — a nom commercial has no legal personality in Morocco until a real entity exists, so the contract names a party that does not legally exist and a vendor in a dispute has nobody named to point at — and chose the brand name anyway, consistent with the Aug 15 instruction. Not relitigated.

**2. Version discipline starts here.** The document is stamped **v1.1 · Aug 21, 2026** with a changelog block. The Aug 15 Article 5 rewrite is recorded retrospectively as an unbumped amendment to v1.0. **Why now:** no vendor has signed yet (`T-SUP-04` starts W2), so there is nothing to re-sign — but two silent amendments to a document stamped v1.0 means the stamp carries no information, and the first time that matters is the first time you cannot prove what a vendor signed.

**3. The version is recorded on the acceptance record.** `agreement_version` folded into `T-ENG-06` — one column in the same migration, card not started, so not a D-31 reopen. Article 12 says acceptance proves agreement *aux présentes conditions*; a timestamp alone cannot establish which text was on screen once v1.2 exists.

- **Considered and not chosen:** moving the contract text into the repo as a versioned artifact and hashing it. A version string proves which label was current, not which words. Real proof needs an immutable artifact, and the canonical text is a mutable Notion page. Deferred deliberately, not overlooked

**4. Arabic Article 5 glyph corrected.** يُشڑّع → يُشجَّع. The ڑ is a Saraiki letter, not Arabic — a corruption in the controlling text of a bilingual contract where Arabic prevails on conflict.

**5. Counsel stays deferred. Founder: *"no lawyer for now."*`T-TRU-06`** (KAN-95) and D-32's five un-defer triggers are unchanged — no sixth trigger added. 📌 Noted instead, and it needs to be acted on when 3orsy scales:** none of the five triggers fires on a bilateral contract signed by real vendors while no legal entity exists. That window runs from now until registration and is currently unwatched. `T-TRU-04` is likely to force the same question from the CNDP side, since a declaration needs a declarant with a legal identity — in which case the answer arrives as a blocker on `T-SUP-01` at volume rather than as a decision made calmly.

**Changed:** [Contrat Prestataire](../wiki/legal/contrat-prestataire.md) preamble, signature blocks, version stamp, changelog, AR Art. 5 glyph · [First Launch Roadmap](../wiki/roadmap/archive/launch-plan.md) `T-ENG-06` done-when. **Unchanged:** CGU and Politique de confidentialité, already correct. Article 5 verified as genuinely non-contractual in both languages before any edit.
