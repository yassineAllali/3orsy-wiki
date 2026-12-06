---
id: "0068"
title: OpenAPI spec is served live, never committed
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# OpenAPI spec is served live, never committed

## Context

The wiki's CI/CD page, migrated from the Notion CI/CD spec, said the backend generates its OpenAPI spec and commits it. `3orsy-api/CLAUDE.md` said the spec is served live and must never be committed. The code commits no spec.

## Decision

The OpenAPI spec is generated from the live controllers and served at `/api-docs` (Swagger UI on UAT and local only); it is never committed. When the frontend contract check (T-ENG-24) is built, CI generates the spec at build time.

## Options considered

- Commit the generated spec — a second copy that drifts unless CI regenerates it on every change; the code does not do it today.

## Consequences

- The [CI/CD](../wiki/engineering/ci-cd.md#cross-repo-contract) cross-repo contract line is corrected.
- Prod has Swagger off; check the contract against UAT or a local run.
