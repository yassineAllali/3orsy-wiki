# Copy quality checklist

How-to: the mechanical checks that keep the trust promise from quietly breaking. Deliberately narrow — style lives in [brand strategy](brand-strategy.md) and the [voice lexicon](voice-lexicon.md). Every rule traces to a real mistake. Source: Notion Copy Quality Checklist, last edited 2026-08-20 (migrated 2026-12-05).

## Trust copy rules
| Rule | Why |
|---|---|
| Never invent a number the product can't back today (red line 2) | Counts, ratios and response stats are falsifiable — and a couple using the product is the most likely person to falsify them. Wire live numbers to the API count, or describe the process |
| Never fabricate a testimonial, review or rating (red line 3) | Highest-liability content on a trust platform. Once shipped here: dated, star-rated reviews identical across every vendor in a category, under a heading containing "vérifiés". Use the empty state: *"Pas encore d'avis — soyez le premier recommandé"* |
| Don't let identical fallback copy render across real listings | Word-for-word identical descriptions read as a scraped directory. Fallbacks are commented as fallbacks and never contain prices a vendor could be held to |

Both red lines have already caused a real production issue here.

## Pre-ship checklist
Run before shipping any batch of copy — a new screen, a content refresh, a translation pass.
1. Read every number out loud — can you prove each one **today**?
2. Read every quote or review — is it from a **real person**?
3. Does every category, date field or vendor model assume one event, or the real arc?
4. Click every link — distinct and correct?
5. One numeral and date convention, everywhere?
6. Read the copy in the moment it appears — warmth matched in both directions?
7. Built in every shipped language at key parity?
8. RTL checked on a real device for every new Arabic string, especially mixed-script ones.

Item 7 is the only machine-enforced check (permanent CI gate, T-ENG-19). Everything else is checked at the `review` gate ([red-line guidelines](../ops/red-line-guidelines.md)).

## Known failure patterns
| Pattern | What it looked like | Guarded by |
|---|---|---|
| Hardcoded vendor/city count | "240+ prestataires vérifiés · 12 villes" in a trust band | Red line 2, review |
| Category matcher collapsing distinct spend | Makeup and dress folded into negafa | One categorisation source · schema tests |
| Darija-heavy Arabic build | Full AR build in Darija, tested as unprofessional with diaspora readers | Red lines 4 and 8 |
| *Inshallah* near a timing commitment | "Le prestataire répondra, inshallah" | Red line 5, review |
| Celebration on a dead end | "Mabrouk! No results — but keep looking!" | Red line 18 |
| Duplicated categorisation logic | Copies of the same matcher drifting apart | One source of truth per concept |
