# Gotchas — wiki maintenance

- [2026-12-05] A short generic fact value ("60 days") made the unkeyed-value lint flag an unrelated `last 60 days` → key values as distinctive phrases (e.g. `at least 60 days before it applies`), never bare numbers ([lint](../scripts/lint))
- [2026-12-05] The Notion Key Index (2026-08-21) was older than its owner pages (Bible and roadmap edited to 2026-09-07) → when sources disagree, the owner page wins over the index, and the disagreement is surfaced ([decision 0001](../decisions/0001-wiki-as-single-source-of-truth.md))
- [2026-12-05] Paraphrasing source text during migration silently resolved conflicts (e.g. "quote form" → "contact path") → keep the source wording and add a ⚠️ note pointing at the conflicting decision ([ci-cd](../wiki/engineering/ci-cd.md))
- [2026-12-06] A global find-and-replace of the old negafa spellings also rewrote the search-synonym row that must keep them → exclude synonym tables from spelling sweeps, then grep the codepoints to confirm ([decision 0056](../decisions/0056-negafa-arabic-spelling-plain-kaf.md))
- [2026-12-06] Two agent transcriptions of a legal text can be cross-checked by a normalising script diff, but a Notion export is the only byte-exact copy → say "verified by second transcription", never "byte-exact", for Notion-sourced legal text ([raw/legal](../raw/README.md))
