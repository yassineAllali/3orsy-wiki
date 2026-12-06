---
id: "0064"
title: "Agent posture block, always loaded"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Agent posture block, always loaded

## Context

Yassine set a standing rule — "never guess, ask me" — after reviewing choices agents had made on their own. He asked for a light, general version of Karpathy's guidelines (think before acting, simplicity, surgical changes, verifiable goals; source: swarmclawai/andrej-karpathy-skills, `karpathy-guidelines`) as the posture of every agent in the project.

## Decision

- A "Posture" section (§0) in `CLAUDE.md`, always loaded, applies to all work: code, docs, copy, research, plans and decisions.
- It adds four 3orsy rules to the Karpathy principles: never guess — ask Yassine; one question at a time; push back when warranted; report your own calls at the end of every task.
- Wording approved by Yassine on 2026-12-06.

## Options considered

- A skill file loaded on demand — rejected: relies on agents remembering to load it.
- Skill plus summary — rejected: two copies of the same rules.

## Consequences

- Always-loaded budget rises by about 330 tokens.
- Code repos inherit it through `.wiki/CLAUDE.md` once Phase 4 lands.
