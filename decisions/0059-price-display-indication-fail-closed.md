---
id: "0059"
title: "Price display: an indication, never a quote; fail closed"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Price display: an indication, never a quote; fail closed

## Context

Recorded on an unmerged agent branch (`3orsy-ui` `claude/notion-memory-sync-actkjz`, T-FE-01 session, 2026-08-16) and never carried into Notion or `main`; confirmed by Yassine on 2026-12-06 before that branch was deleted.

## Decision

- Vendor pages show the vendor's real min–max price range, persistently labelled as an **indication, not a quote**.
- **Fail closed:** never render a price the vendor did not supply, and never a fallback or placeholder price.

## Consequences

- Frontend price components and API responses must handle "no price" as an explicit state, not a default value.
