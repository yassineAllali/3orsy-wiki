---
id: "0058"
title: "Published legal texts are the source of truth"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Published legal texts are the source of truth

## Context

The CGU and privacy policy exist as published text (in `3orsy-ui`, copied byte-exact into `raw/legal/`) and as Notion drafts that were never reconciled; Notion's Key Index flagged divergences on retention and data transfer.

## Decision

- What is published on the site is the source of truth; the Notion drafts stay in the archive.
- The drafts are compared once against the published text and every difference is reported to Yassine; nothing is changed on either side by an agent.
- The Contrat Prestataire has no published copy; its text in `raw/legal/` is checked against Notion by a second, independent transcription compared by script.
