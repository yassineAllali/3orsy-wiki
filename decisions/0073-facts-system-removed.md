---
id: "0073"
title: The facts system is removed; a value lives once on its owner page
status: accepted
date: 2026-12-12
deciders: [Yassine]
supersedes: null
superseded_by: null
---

# The facts system is removed; a value lives once on its owner page

## Context

[Decision 0001](0001-wiki-as-single-source-of-truth.md) put every keyed value in `facts.yaml`, written in prose as `{key: value}` and enforced by CI (checks `facts`, `refs`, `unkeyed`). Reviewed with Yassine on 2026-12-12 as one of the agents' own calls. The agent pushed back: the check exists to stop the restatement drift that broke Notion, and it caught real drift during the migration.

## Decision

Yassine: it is over-engineering. `facts.yaml`, the `{key: value}` syntax and the three CI checks are removed. A value is stated once, on its owner page; other pages link to that page instead of repeating it (legal summaries may quote their own text). This partially reverses 0001; the rest of 0001 stands.

## Options considered

- Keep `facts.yaml` as a convention without CI.
- Keep the system as it was.

## Consequences

- Nothing mechanical catches a value that drifts between pages; the owner-page rule and review are the only guard. Changing a value means editing the owner page and searching the wiki for the old value.
- The 18 former keys are now plain text on their owner pages; three repeated values became links (AWS region, running cost, core categories).
- `facts.yaml` is no longer a PR-tier path. Accepted decisions that mention `facts.yaml` or keys keep their text; the links check no longer checks `decisions/`.
