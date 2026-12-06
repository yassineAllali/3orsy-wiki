---
id: "0067"
title: "Testing direction: all code, solid tests, TDD strategy to be defined"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Testing direction: all code, solid tests, TDD strategy to be defined

## Context

`3orsy-api/CLAUDE.md` required 100% domain test coverage. The wiki's [standards](../wiki/engineering/standards.md#testing) said no coverage gate exists yet (`T-ENG-27`, deferred) and that it should be a ratchet, domain only, with integration tests post-launch.

## Decision

- **Direction (Yassine's words, 2026-12-06):** testing aims at all code, API and frontend; tests should be solid and cover all test cases, to secure everything that is done.
- The TDD testing strategy is to be defined in the coding conventions during the full wiki review.

## Consequences

- Neither "100% domain coverage" nor the domain-only ratchet stands as the rule; the standards Testing section is a draft until the strategy is written.
- Agents write tests for every change they make, in both repos, until then.
- The strategy, once written, settles coverage gate, integration-test timing and `T-ENG-27`.
