---
id: "0069"
title: Superpowers skills removed from 3orsy-ui; the posture is the one rule set
status: accepted
date: 2026-12-07
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Superpowers skills removed from 3orsy-ui; the posture is the one rule set

## Context

`3orsy-ui/CLAUDE.md` made the third-party Superpowers skills mandatory on every task (brainstorming before building, systematic-debugging before fixing). The agent posture ([decision 0064](0064-agent-posture.md)) now governs every agent in every repo.

## Decision

Superpowers is removed from `3orsy-ui` (skill and lock entry). The posture in the wiki's `CLAUDE.md` is the only working method.

## Options considered

- Drop the mandate, keep the skill installed — a second method within reach.
- Keep the mandate — two rule sets, and only in one repo.

## Consequences

The generic `brand-identity` and `branding` skills stay in `3orsy-ui`.
