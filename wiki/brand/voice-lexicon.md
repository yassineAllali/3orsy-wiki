# Voice lexicon

Reference: tone words, UI-slot copy, vendor-side copy, marketing voice, the do-not-use list and search spelling variants. Ceremony nouns and cultural notes → [ceremony arc](../culture/ceremony-arc.md). **First pass, drafted from published Darija phrase sources, not yet validated by native reviewers** — final Arabic/Darija register is human-only. Source: Notion Voice Lexicon (Darija), last edited 2026-08-21 (migrated 2026-12-05). Arabic spellings are kept exactly as in the source.

⚠️ Two known defects kept verbatim, not fixed: the AR examples for search results and the vendor reminder use Arabic-Indic digits (٢٣, ١٨), which red line 7 forbids; and this page spells negafa نݢافة while the red-line guidelines use نݣافة (open divergence D-06 — one spelling must be chosen and used identically in copy, category labels, font subset check and search index).

## Read this first
1. **Darija is seasoning, not a third language.** No Darija locale. AR build: Darija in Arabic script where natural, budget one phrase. FR build: one or two Darija words per screen, Latin script, italicised.
2. **Default to the couple:** *Mabrouk 3likom* (مبروك عليكم), not *Mabrouk 3lik*. Singular only vendor-side. Check every adjective's m/f pair.
3. **Warmth must never cost clarity** — every phrase is checked against the brand promise; the do-not-use list is the most important section.

**Transliteration house style** (Arabizi numerals, how Moroccans type) — never mix: **3** = ع (*mabrouk 3likom*) · **7** = ح (*bsa7a*) · **9** = ق (*l9aftan*) · **2** = ء (*2ana*, rare). Display copy uses *mabrouk*; search indexes all variants (*mabrouk / mbrouk / mabruk / mbrok*).

Register key: ✅ safe as system copy · ⚠️ context-dependent · ⛔ never in product copy.

## Tone words
**Congratulation & blessing**
| Latin | Arabic | Français | Reg. | Notes |
|---|---|---|---|---|
| Mabrouk | مبروك | Félicitations | ✅ | Anchor word of the brand; secular in feel |
| Mabrouk 3likom | مبروك عليكم | Félicitations à vous deux | ✅ | Default couple form |
| Mabrouk l3ors | مبروك العرس | Félicitations pour le mariage | ✅ | Good for the confirmation screen |
| Allah ybarek fik / Barak Allah fik | الله يبارك فيك | Que Dieu te bénisse | ⚠️ | The *reply* to mabrouk, not an opener |
| Allah ykammel b'lkhir | الله يكمّل بالخير | Que tout s'achève bien | ⚠️ | Said between engagement and wedding; too religious for system copy — Instagram voice |
| Allah yes3edkom | الله يسعدكم | Que Dieu vous rende heureux | ⚠️ | Warm, but odd from a machine |
| Bsa7a o ra7a | بالصحة والراحة | Santé et sérénité | ✅ | Lower religious register, high warmth |
| Bsa7a + [noun] | بالصحة + | Profites-en bien | ✅ | Productive pattern: *Bsa7a l9aftan* for category confirmations |

**Admiration & delight**
| Latin | Arabic | Français | Reg. | Notes |
|---|---|---|---|---|
| Zwin / Zwina | زوين / زوينة | Beau / Belle | ✅ | Check gender every time |
| Zwin bezzaf | زوين بزاف | Très beau | ✅ | Instagram more than product chrome |
| Tbarak Allah 3lik | تبارك الله عليك | Magnifique | ⚠️ | Wards off the evil eye; strange from a system — test before use |
| Bezzaf | بزاف | Beaucoup | ✅ | Marketing copy, not UI labels |

**Welcome & hospitality**
| Latin | Arabic | Français | Reg. | Notes |
|---|---|---|---|---|
| Marhba bikom | مرحبا بيكم | Bienvenue | ✅ | Landing, onboarding, account creation |
| Tfadlo | تفضلو | Je vous en prie | ✅ | Warm CTA — invitation, not command |
| Salam | سلام | Bonjour | ✅ | Universal |
| B'slama | بسلامة | Au revoir | ✅ | Sign-offs |
| Chokran | شكرا | Merci | ✅ | French *merci* is more natural for most urban Moroccans; don't force it |

## Copy by UI slot (drafts to react to)
- **Landing:** FR *Mabrouk !* Votre mariage commence ici. · AR مبروك! عرسكم كيبدا من هنا — keep *Mabrouk* the first word a user reads.
- **Onboarding:** FR *Marhba bikom.* Dites-nous où et quand — on s'occupe du reste. · AR مرحبا بيكم. قولو لينا فين وإمتى، وحنا نتكلفو بالباقي
- **Search results:** plain, no Darija. FR 23 traiteurs vérifiés à Casablanca · AR ٢٣ طرايفي مؤكد فالدار البيضاء (⚠️ digits violate red line 7; count must be live, red line 2)
- **Empty state:** FR Pas encore de prestataire ici — mais on grandit vite. Essayez une ville voisine ? · AR مازال ما عندناش هنا — ولكن كنكبرو بزربة. جرب مدينة قريبة؟ — never *mabrouk* here.
- **Verified badge:** FR Vérifié par 3orsy · AR مؤكد من طرف عرسي — flat on purpose.
- **Quote sent:** FR → `brand.quote-sent` in [brand strategy](brand-strategy.md) · AR صافي! المزودين ديالنا مختارين حتى على السرعة ديال الجواب — no hour count, no *inshallah*, no *mabrouk*.
- **Vendor responds:** FR Bonne nouvelle — [Vendor] vous a répondu. · AR خبار زوين — [Vendor] جاوبكم
- **Booking confirmed:** FR *Mabrouk 3likom !* Une pièce de plus pour le grand jour. · AR مبروك عليكم! قطعة أخرى فالنهار الكبير — this is where the big words go.
- **Errors:** plain French and Arabic; no warmth, culture or personality.
- **Waitlist:** FR *Mabrouk !* Quelque chose de beau arrive. · AR مبروك! شي حاجة زوينة جاية

## Vendor-side copy
Professional, singular, business tone, Darija almost absent.

| Slot | FR | AR |
|---|---|---|
| Vendor welcome | Bienvenue sur 3orsy | مرحبا بيك ف عرسي |
| New request | Nouvelle demande de devis | طلب جديد |
| Response-time reminder | Une demande attend votre réponse depuis 18h | كاين طلب كيتسنا جوابك من ١٨ ساعة |
| Verified | Votre profil est vérifié | البروفيل ديالك مؤكد |

The reminder is neutral and factual, never a favour asked (⚠️ AR digits; response-time reminders depend on the deferred measurement — [decision 0049](../../decisions/0049-contact-engagement-epic-deferred-responsiveness-philosophy.md)).

## Instagram / marketing voice
Register loosens: *Allah ykammel b'lkhir* (vendor spotlight) · *Zwin bezzaf* (portfolio reaction) · *Nhar lkbir* (campaign framing) · *Tbarak Allah* (under a stunning photo). Full Darija sentences are fine here; in-product they are not.

## ⛔ Do not use
| Phrase | Why |
|---|---|
| Inshallah إن شاء الله | Reads as "maybe, maybe not" — contradicts "zéro doute" and the responsiveness vendors are selected for (red line 5) |
| Mabrouk on trivial actions | Burns the word; twice per journey max (red line 6) |
| Heavy Allah-forms in system copy | Performative or presumptuous about the user's religiosity; keep for marketing |
| Wa3r / Nadi وعر / ناضي | Street slang; wrong class register |
| Sdaq / dowry الصداق | Loaded, contested; not 3orsy's business |
| Chikhat الشيخات | Often pejorative; use *orchestre* / *dakka* / *groupe musical* |
| Mixed transliteration | *mabrouk* on one screen, *mbrok* on another reads as amateur |
| Darija in error messages | Warmth on failure reads as sarcasm |

## Native-reviewer validation (still owed)
Three reviewers for spread — one Casablanca local, one diaspora (France or Belgium), one 45+. For every entry: cheesy? · too religious? · too familiar? · gender/number wrong? · regional? · generational? · **missing — what would you say here?** (the highest-value question). Then RTL and script QA: every AR string in RTL on a real device · Latin inside AR strings renders in bidi · Western numerals throughout · Cairo renders every character, including the negafa glyph.

## Search synonym index
A search requirement: every spelling indexed or phonetic diaspora searches return zero results (zero-result rate is a launch criterion).

| Concept | Index all of |
|---|---|
| Negafa | negafa, nagafa, neggafa, négafa, نݢافة, نقافة |
| Caftan | caftan, kaftan, 9aftan, qaftan, قفطان, لقفطان |
| Traiteur | traiteur, tarayfi, طرايفي, طاهي, تريتور |
| Henné | henna, henné, l7enna, hanna, الحنة, حنة |
| Dakka | dakka, da9a, dekka, الدقة, دقة مراكشية |
| Mariage | mariage, 3ors, ors, عرس, العرس, زواج |
| Salle des fêtes | salle, 9a3a, qa3a, قاعة, قاعة الحفلات |

Sources: dailydarija.com, en.tajinequiparle.com, darijaschool.com, moroccanarabiclanguage.com. Register judgements are drafts requiring native validation.
