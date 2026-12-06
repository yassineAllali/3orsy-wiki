---
id: "0060"
title: "Vendor page approval is login-based"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Vendor page approval is login-based

## Context

Recorded on an unmerged agent branch (`3orsy-ui` `claude/notion-memory-sync-actkjz`, T-FE-01 session, 2026-08-16) and never carried into Notion or `main`; confirmed by Yassine on 2026-12-06 before that branch was deleted. Red line 21 requires the vendor's own approval of their page before it goes live.

## Decision

- Vendors approve their page through an authenticated preview (`workspace/preview/:id` in `3orsy-ui`). Every vendor registers an account before their listing can go live.
- The vendor auth flow is therefore on the critical path to any listing.

## Consequences

- Every vendor has an account, which is why token storage and XSS protection matter ([engineering standards](../wiki/engineering/standards.md#security)).
- Concierge onboarding includes helping the vendor create their account.
