# Voice lexicon

> ⚠️ **Draft pending revision** ([decision 0063](../../decisions/0063-voice-and-culture-revision-direction.md)): generated with guesswork; to be revised with native review. Flag uncertainty rather than extrapolate.

Reference: tone words, UI-slot copy, vendor-side copy, marketing voice, the do-not-use list and search spelling variants. Ceremony nouns and cultural notes → [ceremony arc](../culture/ceremony-arc.md). **First pass, drafted from published Darija phrase sources, not yet validated by native reviewers** — final Arabic/Darija register is human-only. Source: Notion Voice Lexicon (Darija), last edited 2026-08-21 (migrated 2026-12-05). Arabic spellings are kept exactly as in the source.

Negafa is written **نكافة** in Arabic everywhere; other spellings are search synonyms only ([decision 0056](../../decisions/0056-negafa-arabic-spelling-plain-kaf.md)). French copy puts a space before `! ? : ;` (narrow non-breaking in the app, [decision 0057](../../decisions/0057-tagline-and-french-punctuation.md)).

## Read this first
1. **MSA is the base language of the AR build; Darija is one phrase at one warm moment** (`مبروك عليكم`). No Darija locale. An AR build drafted substantially in Darija tested as unprofessional. FR build: one or two Darija words per screen, Latin script, italicised ([decision 0062](../../decisions/0062-arabic-ui-copy-msa-no-shadda.md)).
2. **No shaddas (ّ) in Arabic UI copy**: write مزود, not مزوّد — grammatically correct but visual noise in an interface ([decision 0062](../../decisions/0062-arabic-ui-copy-msa-no-shadda.md)).
3. **Default to the couple:** *Mabrouk 3likom* (مبروك عليكم), not *Mabrouk 3lik*. Singular only vendor-side. Check every adjective's m/f pair.
4. **Warmth must never cost clarity** — every phrase is checked against the brand promise; the do-not-use list is the most important section.

**Transliteration house style** (Arabizi numerals, how Moroccans type) — never mix: **3** = ع (*mabrouk 3likom*) · **7** = ح (*bsa7a*) · **9** = ق (*l9aftan*) · **2** = ء (*2ana*, rare). Display copy uses *mabrouk*; search indexes all variants (*mabrouk / mbrouk / mabruk / mbrok*).

**Where Darija is allowed, by slot**

| Slot | AR build | FR build |
|---|---|---|
| Hero, marketing bands | MSA, warm word choice | 1 Darija word, italicised |
| Newly-engaged / celebration peak | the one Darija phrase (`مبروك عليكم`) | *Mabrouk 3likom* |
| Category & ceremony nouns | نكافة، العمارية، التكشيطة — always | negafa, amariya, takchita — always |
| Search, filters, sort, labels · forms, buttons, stats | MSA only | plain French |
| Trust, verification, response time | MSA only — flat and factual | plain French |
| Errors, empty states | MSA only | plain French |
| Vendor-side, all slots | MSA only, singular | plain French |
| Instagram / marketing | Darija freely — a human voice is implied | Darija freely |

The tone-word tables below record what each Darija expression means and where it fits; in the AR build only the one phrase above ships.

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
- **Landing:** FR *Mabrouk !* Votre mariage commence ici. · AR مبروك! عرسكم يبدأ من هنا — keep *Mabrouk* the first word a user reads.
- **Onboarding:** FR *Marhba bikom.* Dites-nous où et quand — on s'occupe du reste. · AR مرحبا بكم. أخبرونا أين ومتى، ونحن نتكفل بالباقي
- **Search results:** plain, no Darija. FR 23 traiteurs vérifiés à Casablanca · AR 23 مموناً موثقا في الدار البيضاء (count must be live, red line 2)
- **Empty state:** FR Pas encore de prestataire ici — mais on grandit vite. Essayez une ville voisine ? · AR لا يوجد مزودون هنا بعد — ونحن في توسع مستمر. جربوا مدينة قريبة؟ — never *mabrouk* here.
- **Verified badge:** FR Vérifié par 3orsy · AR مؤكد من طرف عرسي — flat on purpose.
- **Quote sent:** FR → `brand.quote-sent` in [brand strategy](brand-strategy.md) · AR تم الإرسال. مزودونا مختارون أيضا لسرعة استجابتهم — سنجيبكم في أقرب وقت ممكن — no hour count, no *inshallah*, no *mabrouk*.
- **Vendor responds:** FR Bonne nouvelle — [Vendor] vous a répondu. · AR خبر سار — [Vendor] رد عليكم
- **Booking confirmed:** FR *Mabrouk 3likom !* Une pièce de plus pour le grand jour. · AR مبروك عليكم! قطعة أخرى من النهار الكبير — this is where the big words go.
- **Errors:** plain French and Arabic; no warmth, culture or personality.
- **Waitlist:** FR *Mabrouk !* Quelque chose de beau arrive. · AR مبروك! شيء جميل في الطريق

## Vendor-side copy
Professional, singular, business tone; MSA only.

| Slot | FR | AR |
|---|---|---|
| Vendor welcome | Bienvenue sur 3orsy | مرحباً بك في عرسي |
| New request | Nouvelle demande de devis | طلب جديد |
| Response-time reminder | Une demande attend votre réponse depuis 18h | طلب ينتظر ردك منذ 18 ساعة |
| Verified | Votre profil est vérifié | ملفك موثق |

The reminder is neutral and factual, never a favour asked. Not used at launch: it needs response-time measurement, which is deferred ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)).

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
Three reviewers for spread — one Casablanca local, one diaspora (France or Belgium), one 45+. For every entry: cheesy? · too religious? · too familiar? · gender/number wrong? · regional? · generational? · **missing — what would you say here?** (the highest-value question). Then RTL and script QA: no shadda (ّ) in any Arabic string · every AR string in RTL on a real device · Latin inside AR strings renders in bidi · Western numerals throughout · Cairo renders every character.

## Search synonym index
A search requirement: every spelling indexed or phonetic diaspora searches return zero results (zero-result rate is a launch criterion).

| Concept | Index all of |
|---|---|
| Negafa | negafa, nagafa, neggafa, négafa, نكافة (primary), نݣافة, نݢافة, نقافة |
| Caftan | caftan, kaftan, 9aftan, qaftan, قفطان, لقفطان |
| Traiteur | traiteur, tarayfi, طرايفي, طاهي, تريتور |
| Henné | henna, henné, l7enna, hanna, الحنة, حنة |
| Dakka | dakka, da9a, dekka, الدقة, دقة مراكشية |
| Mariage | mariage, 3ors, ors, عرس, العرس, زواج |
| Salle des fêtes | salle, 9a3a, qa3a, قاعة, قاعة الحفلات |

Sources: dailydarija.com, en.tajinequiparle.com, darijaschool.com, moroccanarabiclanguage.com. Register judgements are drafts requiring native validation.
