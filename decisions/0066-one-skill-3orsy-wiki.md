---
id: "0066"
title: One wiki skill, 3orsy-wiki; content skills retired
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

## Context

Decision 0001 planned thin skills in the wiki, with `3orsy-docs` replaced by `3orsy-wiki`. The repos also carry `3orsy-identity` and `moroccan-wedding-vibe`, whose content has since moved to the brand and culture pages. As thin pointers they would trigger on the same requests and lead to the same pages.

## Decision

The wiki holds one skill, `skills/3orsy-wiki`: get a current copy of the wiki, load the always-loaded set, follow `CLAUDE.md`. Its description carries the triggers of the retired content skills. `3orsy-docs`, `3orsy-identity` and `moroccan-wedding-vibe` are retired.

## Options considered

- One content skill plus `3orsy-wiki` — a second trigger for pages `index.md` already routes to.
- Three skills with split triggers — overlap between the two content skills.

## Consequences

- Phase 4 removes the three retired skills from both code repos and links `.claude/skills/3orsy-wiki` to the submodule copy.
- The account-level copies on claude.ai are removed by Yassine; `3orsy-wiki` can be installed there instead.
- The skill restates no rule: when `CLAUDE.md` changes, the skill needs no edit unless the lookup order changes.
