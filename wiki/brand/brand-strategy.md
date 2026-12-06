# Brand strategy

> ⚠️ **Draft pending revision** ([decision 0063](../../decisions/0063-voice-and-culture-revision-direction.md)): generated with guesswork; to be revised with native review. Flag uncertainty rather than extrapolate.

Reference + explanation: personality, values, messaging, register by moment, visual identity. Phrase-level vocabulary → [voice lexicon](voice-lexicon.md). This page owns the exact wording of the response-time copy strings. Source: Notion Brand Strategy, last edited 2026-08-21 (migrated 2026-12-05). The `3orsy-identity` skill carries the working version of this for copy tasks.

## Personality
**The elegant wedding planner with Moroccan warmth** — a sophisticated professional who also happens to be your warm, caring Moroccan family member.
- Sophisticated but never cold — elegance with *bienveillance*
- Professional but warm — expertise with hospitality
- Modern but unmistakably Moroccan — contemporary with soul
- Confident but not arrogant — trustworthy without being pretentious

If 3orsy were a person: the one at the celebration who knows everyone, connects you with the best, has impeccable taste, never makes you feel judged, and celebrates your joy as their own.

## Values
| Value | The line | Operationally |
|---|---|---|
| Trust & quality | "Only the best make the cut." | Verify before listing. Bad reputation = removal |
| Simplicity | "No chaos, just clarity." | Structured search, minimal interface, fast path to the right vendor |
| Warmth & celebration | "Moroccan hospitality in every interaction." | Bienveillance at every touchpoint — especially for diaspora users who miss it |

## Messaging
| Slot | Text |
|---|---|
| Tagline | {brand.tagline: Mabrouk ! Votre mariage commence ici.} |
| Value proposition | "Les meilleurs prestataires de mariage du Maroc, sélectionnés pour votre grand jour." |
| French punctuation | Space before `! ? : ;` in all French copy, narrow non-breaking in the app ([decision 0057](../../decisions/0057-tagline-and-french-punctuation.md)) |
| Brand promise | {brand.promise: Choisissez en confiance — meilleure qualité, prix justes, zéro doute.} |
| Trust line (approved) | {brand.trust-line: Chaque prestataire visité et vérifié · Réactivité vérifiée, réponse rapide · Contact direct, sans commission.} |
| Quote sent (approved) | {brand.quote-sent: C'est parti ! Nos prestataires sont sélectionnés aussi pour leur réactivité — réponse dans les meilleurs délais.} |

- No page, repo file or meta tag restates the two response-time strings without their key. A stated hour count is a promise the vendor agreement does not back ([verification policy](../trust/verification-policy.md)). A "garanti(e)" variant was considered and rejected ([decision 0038](../../decisions/0038-marketing-trust-line-copy-finalized-to.md)).
- As of 2026-08-21 the retired "Réponse sous 24 h" was still live in `index.html` meta, `og:` and `twitter:` descriptions (fix: T-FE-08). Check `main`.

**Elevator pitch:** 3orsy is where Moroccan couples find wedding vendors with complete confidence. Every vendor is verified, only the best are shown, and prices are fair. No more social media chaos, no more bad surprises — just the right team for the biggest day.

## Register by moment
Warmth is a placement decision, not a global dial.

| Moment | Register |
|---|---|
| Discovery, search, filters, forms | Plain and fast. The user is working, not celebrating |
| Lkhutba-stage content | Orienting and reassuring — be the calm one |
| Lhenna | Warm, feminine, intimate |
| L3ars / amariya | Maximal. *Nhar lkbir* belongs here and nowhere else |
| Verification, trust, response time | Flat and factual. Warmth here undercuts the promise |
| Errors, empty states | Plain. Celebration on a dead end reads as mockery |
| Vendor-side | Professional, singular, respectful. Vendors are craftspeople, not consumers being charmed |

## Visual identity
| Token | Hex | Use |
|---|---|---|
| Henna | `#9e4a35` | Primary accent — warmth, tradition |
| Gold | `#c9a24a` | Secondary — celebration, elegance |
| Cream | `#f6f1e8` | Background — warm, premium |
| Surface | `#fffdf9` | Cards, surfaces |
| Deep Green | `#2f4a3f` | Accent — trust |
| Ink | `#221f1a` | Text — warm black |

Typography: headings Cormorant Garamond · body Manrope · Arabic Cairo (negafa uses plain kaf, نكافة — no special glyph; [decision 0056](../../decisions/0056-negafa-arabic-spelling-plain-kaf.md)).

Elements: diamond (◆) motif · warm editorial photography of real Moroccan weddings · subtle zellige-inspired patterns, never overwhelming · generous whitespace. Principles: warmth over sterility · elegance through restraint · Moroccan without cliché · celebration in the details. Never: generic stock wedding photos · cold corporate blues · gradients and "tech" styling · Arabic as an afterthought.

**The named tension:** the visual identity is minimalist; the weddings are maximal. Not a contradiction to fix — the interface is the calm frame around the abundance, never a muted version of it. Restraint in the chrome, richness in the photography.

## Copy examples — weak vs strong
| Slot | Weak | Strong |
|---|---|---|
| Category (tenues) | "Find beautiful traditional Moroccan dresses for your special day." | "Caftans, takchitas, melhfas — the whole wardrobe, from the henna night's green and gold to the last look of the evening." |
| Trust band | "240+ prestataires vérifiés · 12 villes." | the approved trust line (`brand.trust-line`) |
| Empty state | "Mabrouk! No results — but keep looking!" | "Pas encore de prestataire ici — mais on grandit vite. Essayez une ville voisine ?" |
| Quote sent | "Mabrouk ! Votre demande est envoyée, inshallah le prestataire répondra." | the approved quote-sent line (`brand.quote-sent`) |
| Booking confirmed | "Demande traitée." | "*Mabrouk 3likom !* Une pièce de plus pour le grand jour." |
