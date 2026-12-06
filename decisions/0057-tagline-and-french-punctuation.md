---
id: "0057"
title: "Tagline form and French punctuation spacing"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: [brand.tagline]
---

# Tagline form and French punctuation spacing

## Context

The tagline appeared both as « Mabrouk! Votre mariage commence ici. » (Brand Strategy) and « Mabrouk ! Votre mariage commence ici. » (voice lexicon, Notion Key Index). Yassine asked for one standard, chosen by the agent.

## Decision

- Official tagline: « Mabrouk ! Votre mariage commence ici. »
- Standing rule for all French copy: a space before `!`, `?`, `:` and `;`, rendered in the app as a narrow non-breaking space (U+202F) so the mark never wraps alone.

## Consequences

- Existing French strings in `3orsy-ui` that lack the space are a code task, fixed as they are touched or in one sweep.
