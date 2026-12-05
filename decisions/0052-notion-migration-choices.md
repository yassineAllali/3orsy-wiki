---
id: "0052"
title: Notion migration — what moved where, and the calls made on the way
status: proposed
date: 2026-12-05
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Notion migration — what moved where, and the calls made on the way

## Context

Decision [0001](0001-wiki-as-single-source-of-truth.md) moves the knowledge base from Notion to this repo in one pass. The migration read every content page once (Key Index, README, Bible, First Launch Roadmap, Decision Log, Agent Operating Spec, Red-Line Guidelines, Engineering Standards, CI/CD Specification, Frontend Delivery Plan, Trust & Verification, Verification Playbook, Business Model, Contrat Prestataire, Brand Strategy, Voice Lexicon, Wedding Culture Reference, Competitive Landscape, Copy Quality Checklist, Northstar Roadmap). Status `proposed` until Yassine merges the migration PR.

## Decision

- **Keys** renamed from `PAGE.domain.fact` to `domain.fact`; the Notion key is kept as `notion_key` in `facts.yaml` so archive references stay traceable. Only atomic values code or copy depends on were keyed; policy statements live as prose on their owner page.
- **The Key Index (2026-08-21) was used as a map, not as truth.** Owner pages edited later (Bible, roadmap, to 2026-09-07) won where they differed, and every difference is listed in the PR.
- **Status stripped.** ✅/COMPLETE markers and checked boxes removed from the roadmap (Jira owns status); ⏸️ deferrals kept (scope decisions).
- **Roadmap split** into [launch plan](../wiki/roadmap/launch-plan.md) (thesis, tracks, sequence, checkpoint, criteria, risks, exclusions) and [launch cards](../wiki/roadmap/launch-cards.md) (card bodies).
- **Decision Log split** into 0002–0051: 33 one-line table rows and 17 dated sessions, sub-decisions D-1…D-54 kept inside their session file. One full supersede (0013 → 0039); 0049 partially reverses D-3 in 0034, noted without changing 0034's status.
- **Legal:** published CGU and privacy policy copied byte-for-byte into `raw/legal/` from `3orsy-ui` `strings.ts` (44c87fc). The Contrat has no published copy and was **transcribed** from the Notion fetch — to verify in review. Summaries in `wiki/legal/` cite articles.
- **Not migrated:** Doc Standard (replaced by `CLAUDE.md`), Frontend Guidelines (historical repo scan), the Gantt (generated; regenerate from the launch plan if wanted), the Notion "Doc Index" and section landing pages, and every `PROMPT.md` mirror block (Phase 4 replaces `PROMPT.md` with a pointer).
- **Agent Operating Spec §9 "patterns learned"** became [gotchas/engineering.md](../gotchas/engineering.md); Notion-MCP mechanics dropped.
- **Decisions index** lives in [decisions/index.md](index.md), not the always-loaded root index, to protect the 4,000-token budget.
- **Conflicts were surfaced, never resolved**: source wording kept with ⚠️ notes where a later decision contradicts it.

## Consequences

- Notion becomes a read-only archive once this merges (Phase 5).
- The conflicts listed in the PR need founder decisions; each resolved one becomes its own decision file.
- Facts not yet keyed are restated in prose in a few places; new edits must key them as they touch them.
