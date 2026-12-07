# Open questions

Reference. Undecided items, each with its default. When one is decided: write a decision file and delete the line here. Source: Notion Bible §16 (migrated 2026-12-05).

## Product
- Which second launch city opens next — Rabat or Marrakech?

## Business
- Are wedding planners ever a category — and if consulting ships, are they competitors?
- Vendor-funded coupons: disclosed and open to all couples, or not at all? *Default no.*
- Featured placements outside search order — acceptable, or does red line 22 extend to them? *Default no.*
- Is the free-period end date committed in writing at signup? *Recommended yes.*
- Availability signal — will vendors accept even a coarse one? *Test with Fondateurs.*
- Invitations and couple sites: free acquisition play or paid? *Default free.*
- Diaspora-based vendors in France/Belgium — adjacent market or distraction? (GDPR)
- Does the CNDP declaration apply to the prospect database and couple data? **Blocking for outreach at volume.** `confirm with counsel`

## Legal (human-only — Yassine, with counsel)
- **Contrat Art. 5 and privacy policy §3 say 3orsy measures vendor response time; it doesn't at launch** ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)). Correct both before the first vendor signs. `confirm with counsel`

- **Published CGU and privacy policy carry no version stamp, and the privacy policy does not name the data controller** (the Notion drafts did: « Responsable du traitement : 3orsy »). Decide whether to restore them on the site. `confirm with counsel`

## Infrastructure
Not deployed or unproven as of 2026-12-06 ([infrastructure](../engineering/infrastructure.md#not-deployed)); scheduled by the re-plan ([decision 0053](../../decisions/0053-launch-on-hold-plan-archived.md)). Launch-blocking: the first two.
- **Alerting** — no alarms, SNS or Telegram Lambda. Default: build the [standards](../engineering/standards.md#observability-and-backups) alarm set before go-live.
- **Database access** — ECS Exec off, no bastion. Default: none until a method is decided.
- **ECR lifecycle policy** — none. Default: keep-10 excluding `prod-current`/`uat-current` ([CI/CD](../engineering/ci-cd.md#versioning)).
- **AWS Budget alert** — none. Default: $100/month ([standards](../engineering/standards.md#observability-and-backups)).
- **RDS auto-stop guard unproven** — the rule now matches `RDS-EVENT-0154`, which fires while the instance is still starting; a stop call may fail then. Default: check the `rds-auto-stop` logs after the first auto-start (around 2026-12-13); if the stop failed, make the Lambda wait for `available`.

## Testing ([decision 0067](../../decisions/0067-testing-direction-all-code-tdd.md))
- TDD testing strategy for API and frontend: coverage gate, integration-test timing, `T-ENG-27`. Default: tests for every change; define during the full wiki review.

## Code tasks from wiki decisions (need Jira cards)
- `3orsy-ui` quote modal (`request-quote-modal`) shows success without sending anything; quote persistence is deferred ([decision 0049](../../decisions/0049-contact-engagement-epic-deferred-responsiveness-philosophy.md)), so decide: remove the modal in favour of the WhatsApp handoff, or wire it. Verified in code 2026-12-07.
- `3orsy-ui` defines `CategoryKey` twice: 4 keys in `core/models/vendor.model.ts`, 7 in `core/data/vendors.seed.ts` → one definition matching {product.category-count: 7}. Verified in code 2026-12-07.
- `3orsy-ui` CI `contract-check` fetches `/v3/api-docs`; the API serves `/api-docs`, so the check silently does nothing.
- Is `ng serve` with SSR still broken (reported 2026-08-17, production build unaffected)? Verify, then a gotcha or nothing.
- `3orsy-ui` still ships نݣافة and نقافة alongside نكافة → use نكافة only ([decision 0056](../../decisions/0056-negafa-arabic-spelling-plain-kaf.md)).
- French strings without a space before `! ? : ;` → apply the rule ([decision 0057](../../decisions/0057-tagline-and-french-punctuation.md)).

## Voice and culture revision ([decision 0063](../../decisions/0063-voice-and-culture-revision-direction.md))
- Revise the voice lexicon, culture reference, brand voice and 3orsy skills: Darija for marketing and for warmth on the site, never so much that it loses professionalism and elegance. Native review required.
- Red line 4 (one Darija phrase, newly-engaged moment) vs current drafts placing it on booking-confirmed — settle in that revision.

## Culture and voice
- Open cultural questions → [wedding culture](../culture/ceremony-arc.md).
- Native-reviewer validation of the voice lexicon is still owed.
