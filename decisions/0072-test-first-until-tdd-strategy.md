---
id: "0072"
title: Test-first on every code change until the TDD strategy is written
status: accepted
date: 2026-12-12
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Test-first on every code change until the TDD strategy is written

## Context

[Decision 0067](0067-testing-direction-all-code-tdd.md) set the testing direction and left an interim rule, added by an agent: "write tests for every change". Reviewed with Yassine on 2026-12-12 as one of the agents' own calls.

## Decision

Until the TDD strategy is written, every code change in `3orsy-api` and `3orsy-ui` is test-first: write the failing test, see it fail, then write the code that makes it pass. This replaces the interim rule in 0067's consequences; the rest of 0067 stands.

## Options considered

- Keep "tests for every change" — tests could be written after the code.
- No interim rule — per-repo conventions only.

## Consequences

- The standards Testing banner states the rule; agents report the failing-test step in their completion comment.
- The TDD strategy, when written, replaces this decision.
