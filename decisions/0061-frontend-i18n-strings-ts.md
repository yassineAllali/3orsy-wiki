---
id: "0061"
title: "Frontend i18n stays on the hand-rolled strings.ts"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Frontend i18n stays on the hand-rolled strings.ts

## Context

Recorded on an unmerged agent branch (`3orsy-ui` `claude/notion-memory-sync-actkjz`, T-FE-01 session, 2026-08-16) and never carried into Notion or `main`; confirmed by Yassine on 2026-12-06 before that branch was deleted. `3orsy-ui` keeps all FR/AR strings in one hand-rolled `STR` object (`src/app/core/i18n/strings.ts`) with working FR/AR key parity.

## Decision

Keep `strings.ts`; do not migrate to Angular i18n. Replacing it would buy a migration, not a capability.

## Consequences

- Key parity is enforced on `strings.ts` (CI gate, red line 19).
