---
id: "0054"
title: "Response-time measurement stays deferred; legal texts to be corrected before first signature"
status: accepted
date: 2026-12-06
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
---

# Response-time measurement stays deferred; legal texts to be corrected before first signature

## Context

On 2026-09-04 quote-request storage (T-API-03) and response-time measurement (T-TRU-03) were deferred to a post-launch contact-engagement epic ([0049](0049-contact-engagement-epic-deferred-responsiveness-philosophy.md)). Several texts still claimed 3orsy measures response time: the verification policy, the UAT smoke test, the ops dashboard and load test, vendor reminder copy, the vendor interview script, Contrat Prestataire Art. 5 and the published privacy policy §3. No vendor has signed the Contrat.

## Decision

- The deferral **stands**: no response-time measurement and no stored quote requests at launch.
- Planning and procedure pages are corrected to say so; the interview script's expectation-setting line is redrafted (agent draft, founder approves before use — the script is spoken to real vendors).
- **Contrat Art. 5 and privacy policy §3 are not edited by agents.** They are an open legal item for Yassine (and counsel): correct them before the first vendor signs. Until then the published/archived texts in `raw/legal/` stay as they are.

## Consequences

- Ranking by responsiveness has no data source at launch; "fast responders ranked first" is an intent until the epic ships.
- A Jira card should track the legal correction; it gates the first vendor signature.
