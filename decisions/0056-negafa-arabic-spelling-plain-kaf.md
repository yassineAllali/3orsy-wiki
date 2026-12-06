---
id: "0056"
title: "Negafa in Arabic is نكافة (plain kaf)"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Negafa in Arabic is نكافة (plain kaf)

## Context

Three Arabic spellings of negafa coexisted: نݣافة (U+0763, keheh with three dots above) in the red-line guidelines and Bible, نݢافة (U+0762, keheh with one dot above) in the voice lexicon and culture reference, and in `3orsy-ui` mostly نكافة (U+0643, plain kaf) plus one نݣافة and one نقافة. Notion's Key Index had flagged this (D-06).

## Decision

- The one spelling used in copy, category labels and the search index's primary term is **نكافة** (plain kaf, U+0643).
- نݣافة, نݢافة and نقافة are search synonyms only.

## Consequences

- No special-glyph font check is needed for negafa (plain kaf renders in every Arabic font); the glyph check stays relevant only for other Moroccan letters if they appear.
- The app's remaining نݣافة and نقافة strings are a code task (Jira card), not changed by this decision.
