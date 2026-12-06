# Red-line guidelines for agents

How-to: each [red line](../../red-lines.md) restated as an instruction an agent can act on, and where it is hard-enforced. Read before the first content edit. Red lines win on the rule; this page wins on how it is enforced. Source: Notion Red-Line Guidelines for Agents (T-ENG-05, KAN-10), last edited 2026-09-04 (migrated 2026-12-05).

## Enforcement
- Guideline-only, zero automated enforcement: no `npm run redlines`, nothing in `ci.yml`. Pattern-matchers against free-form bilingual copy are over-engineering for one founder plus agents.
- Everything a couple or vendor can see ships at the `review` gate; this page is what Yassine reads the diff against.
- No machine backstop: a rule violated and missed in review ships. Known, accepted risk.
- A rule graduates to a mechanical check once actually violated twice. No violation log is kept (declined as over-engineering).

## Trust (1–3)
- **1** No "pending" rendered as live. Only verified + signed + vendor-approved listings render (DB constraint).
- **2** Anything shaped like "240+ prestataires" or "98% répondent en 24h" is the violation. Bind it to a live queryable count, or describe the process with the approved trust line ([brand strategy](../brand/brand-strategy.md)). Never restate a response-time figure to couples. Unsure a number is real → stop and ask Yassine. No placeholder-to-fix-later.
- **3** Not as a placeholder, not as example text in a component. Use the empty state: *"Pas encore d'avis — soyez le premier recommandé."* Real ones carry a consent reference and a real past wedding date.

## Language (4–8)
- **4** "Arabic is never secondary" does **not** mean "write Darija". Darija budget in AR: exactly one phrase, مبروك عليكم; a second means removing that one. Darija markers to self-check: كنـ · بزاف · دابا · مزيان · شي حاجة. In FR: one or two Darija words per screen, Latin script, italicised.
- Exempt in both languages: ceremony and category nouns — negafa, amariya, takchita, l3ars, lhenna, dakka, melhfa. نكافة is correct inside an MSA sentence ([decision 0056](../../decisions/0056-negafa-arabic-spelling-plain-kaf.md)).
- **5** Banned strings everywhere: `inshallah`, `insha'allah`, `إن شاء الله`. Reads as "maybe" and contradicts the responsiveness vendors are selected for.
- **6** Journey = one continuous use (search → vendor page → contact → confirmation). Never on a trivial action or a failure. Default plural *Mabrouk 3likom*; singular only vendor-side.
- **7** Never Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩) in shipped strings; never mix ٢٤ and 24.
- **8** French and MSA only. No casual-Arabic toggle, no Darija-first segment. Settled, not open for A/B testing.

## Culture (9–15)
- **9** Never *wedding planner*, *planificateur*, *organisatrice de mariage* near "negafa" — in copy, a synonym index or a category matcher. Amariya is a negafa add-on, not a category ID. A vendor cannot list in both negafa and caftans/tenues — wardrobe sits inside the negafa listing.
- **10** Caftan = القفطان (one piece); takchita = التكشيطة (two pieces). Already collapsed once by a category matcher.
- **11** A couple record, booking model, date field or category tree assuming one date and one vendor set is the violation, however correct the prose. The most consequential structural mistake available.
- **12** Write for someone who knows what a zgharit is. Tourism-blog register must not leak in.
- **13** Fes, Rabat, Marrakech, the Souss, the Sahara, the Rif each differ. Marrakech content feels Marrakchi.
- **14** No sdaq/dowry language. No *chikhat* — use *orchestre* / *dakka* / *groupe musical*. *wa3r* / *nadi*: caution, wrong class register.
- **15** Adouls and Koranic chant are real, but don't foreground religious framing in product or marketing copy.

## Brand (16–20)
- **16** Warmth is placement, not a global dial → register table in [brand strategy](../brand/brand-strategy.md).
- **17** Don't lower a completeness threshold to fill a thin category; hide categories with fewer than three real options in a city.
- **18** "Mabrouk! No results" reads as mockery. Plain, full stop — zero exceptions.
- **19** Every screen tested in RTL on a real device; key parity is a CI gate owned elsewhere.
- **20** A task growing a second deliverable or "while I'm in here" scope stops and splits into its own card.

## Marketplace integrity (21–24)
- **21** Handed a prospect file and asked to "build out vendor pages", building them live is the violation. DB constraint.
- **22** No `boost`, `paid_rank` or `featured_weight` field anywhere in the listing schema.
- **23** Search, filters, every vendor page, contact, planning tools: no paywall, no request cap, no subscriber tier. Paid consulting is a different product; gating a free feature behind it breaks the rule.
- **24** Trivially true today (Yassine does both in two disciplined modes); becomes an org rule with the first vendor-success hire.

## Engineering (25–26)
- **25** Outbound WhatsApp/email/SMS blackholed at the environment boundary, not by an `if` in code. UAT holds seeded fictional vendors only.
- **26** The couple always sees a working way to reach the vendor. Testable in the smoke suite (T-ENG-22).

## Agent delegation (27–28)
- **27** Agents prepare; humans decide and send.
- **28** Replaces the original "every red line that can be a CI check is a CI check".

## Hard-enforced elsewhere
| Rule | Mechanism | Owning card |
|---|---|---|
| 19 FR/AR key parity | CI build gate on a missing key | T-ENG-19 (`ci.yml`) |
| 21 sourced ≠ listed (DB half of 1) | `listing.status = 'live'` requires `verified_by`, `agreement_signed_at`, `vendor_approved_at` non-null | T-ENG-06 |
| 22 ranking never for sale | Schema: no boost / paid_rank field | backend schema cards |
| 25 UAT never contacts humans | Environment-boundary blackhole | T-ENG-01 |
| 26 WhatsApp link always rendered | Smoke suite assertion | T-ENG-22 |
