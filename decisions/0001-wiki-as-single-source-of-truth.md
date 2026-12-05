---
id: "0001"
title: Move 3orsy knowledge from Notion to a git markdown wiki
status: accepted
date: 2026-12-05
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

## Context

The Notion knowledge base was expensive to load through MCP (heavy markup, byte-exact edits, child pages silently deleted on full rewrites), poorly structured for both humans and agents, and drifted: the one-owner-per-fact rule was enforced only by discipline, and mirrors (PROMPT.md, RUNBOOK.md, smoke.sh, Project instructions) restated values by hand.

Research basis: Karpathy's LLM Wiki pattern (raw sources → LLM-maintained wiki → schema file, with index.md and log.md); ETH Zurich 2026 study showing always-loaded context files rarely help and cost ~20% more unless short and non-obvious; Agent Skills progressive disclosure; MADR decision records; Diátaxis page types.

## Decision

A private git repo `3orsy-wiki` is the single source of truth, shaped as follows:

- **Notion** is migrated in one pass (one review PR), then frozen read-only.
- **Jira** owns task status; the wiki owns the plan and links card IDs.
- **Claude only** reads it (Claude Code, claude.ai), so `CLAUDE.md` is the schema file.
- **`facts.yaml`** owns every keyed value. Prose writes `{key: value}`; CI fails on mismatch or unkeyed copies. Code and tests read `facts.yaml` directly.
- **Code repos** include the wiki as a git submodule at `.wiki/`. Other sessions look for `.wiki/`, then `../3orsy-wiki`, else clone; always pull first.
- **Always loaded:** CLAUDE.md, brief, red lines (with the human-only list), index — hard cap 4,000 tokens, enforced by CI.
- **Decisions:** one file each, MADR-lite. Every Notion Decision Log entry becomes its own file; reversals become `superseded`.
- **Legal:** exact AR/FR texts immutable in `raw/legal/`, PR-only; wiki summaries cite clauses and say `confirm with counsel`.
- **Gotchas:** per-domain files; recurring ones are promoted to rules.
- **Harvest:** automatic before every session's final reply.
- **Write tiers:** direct commit for log, gotchas, new decisions, prose; PR for facts, red lines, raw/, legal.
- **Project instructions** shrink to a ≤10-line pointer with the lookup rule.
- **Skills** live in `skills/`; `3orsy-docs` is replaced by a `3orsy-wiki` skill.
- **Language:** English; FR/AR only for quoted copy.
- **Health check** ("lint the wiki") runs on demand; findings go to a PR.
- **Obsidian:** the repo is a vault; standard relative markdown links; Obsidian synced by manual git.
- **Scope:** 3orsy repos only.

## Options considered

- Keep Notion as source with a cache — keeps the token cost and fragility.
- Notion as a generated human view — an extra sync job to maintain; Obsidian covers human reading.
- Sibling clone instead of submodule — CI would need a separate checkout and versions could diverge.
- Key-only references (`->KEY`) — forces a lookup for every value; value + key with a CI check is as safe and cheaper to read.

## Consequences

- Build order: skeleton → lint/CI → migration PR → wiring (submodules, PROMPT.md, smoke.sh, skills, Project instructions) → Notion freeze.
- All three repos (`3orsy-wiki`, `3orsy-ui`, `3orsy-api`) are to become private at the end of the rollout; kept public during setup to avoid permission issues.
- CI in code repos needs a deploy key to read the wiki once it is private.
- Shell-less chats (e.g. mobile) get no 3orsy context from the Project pointer alone.
