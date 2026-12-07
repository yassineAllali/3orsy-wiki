---
id: "0070"
title: Quote modal removed; WhatsApp handoff is the only contact path
status: accepted
date: 2026-12-07
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Quote modal removed; WhatsApp handoff is the only contact path

## Context

The `3orsy-ui` quote modal shows the couple a success message but sends nothing (verified in code 2026-12-07). Quote persistence is deferred with the contact-engagement epic ([decision 0049](0049-contact-engagement-epic-deferred-responsiveness-philosophy.md)).

## Decision

Remove the quote modal and its entry points. The vendor page's WhatsApp handoff is the only contact path until the contact-engagement epic is un-deferred.

## Options considered

- Wire the modal to the API — blocked on deferred quote persistence (T-API-03).
- Leave it and decide later — keeps a fake success in front of couples.

## Consequences

- One Jira card in `3orsy-ui`; red line 26 (WhatsApp link always rendered) is unaffected.
- The smoke suite's quote-endpoint assertion is unaffected (it checks the API route, not the modal).
