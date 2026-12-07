---
id: "0071"
title: Jira board lost; task status moves to a Trello board rebuilt and verified against code
status: accepted
date: 2026-12-07
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Jira board lost; task status moves to a Trello board rebuilt and verified against code

## Context

The Jira KAN board was lost on 2026-12-07, with every card's status. The wiki had named Jira as the owner of task status (decision 0001; decision 0053 said Jira held what was in flight). The archived launch-cards page records card content but, by design, not status.

## Decision

- Task status lives on the Trello board `3orsy` (https://trello.com/b/9DlKRoIP/3orsy), lists Needs check · Open · Deferred · Superseded · Done.
- The board was rebuilt from every card in the archived launch-cards page and the frontend delivery page, plus the wiki's open code tasks and infrastructure gaps. Each card's status was verified against `3orsy-api` and `3orsy-ui` `main`, the live AWS check of 2026-12-06 and the decision log; each card carries that evidence and its archived text.
- Where the decision log records a card as Done but the code falls short, the card stays Done and the shortfall is a new gap card citing it (closed cards are never reopened).

## Options considered

- Start the board with open work only — Yassine chose to rebuild the old cards.
- Put every card in one triage list — status would have been unknown on every card.

## Consequences

- `CLAUDE.md`, the brief, the index, the agent operating spec, the open questions and the decision template now name Trello. Accepted decisions that mention Jira keep their text (history).
- Found while rebuilding: decision 0047 (D-44) recorded branch rulesets as applied, but `3orsy-ui` and `3orsy-api` are now private and GitHub reports rulesets unavailable on them without a paid plan, so T-ENG-15 sits in Deferred. T-ENG-20/21 are Done per decision 0046 even though the API side has no migrate task, smoke or rollback (gap card). T-FE-17 is in Needs check: decision 0046 (D-41) says unknown URLs still return 200.
- The claude.ai Project instructions still name Jira KAN until Yassine pastes the updated text.
