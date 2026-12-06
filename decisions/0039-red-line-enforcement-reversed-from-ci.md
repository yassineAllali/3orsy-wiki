---
id: "0039"
title: "Red-line enforcement reversed from CI to guideline-only (T-ENG-05 closed)"
status: accepted
date: 2026-08-16
deciders: [Yassine]
supersedes: "0028"
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Red-line enforcement reversed from CI to guideline-only (T-ENG-05 closed)

## Decision record

**Guideline-only enforcement for the entire red-line suite** — `npm run redlines` (T-ENG-05 / KAN-10) was never built. No CI checks, no automated warnings, no violation log.

- Sole backstop: [Red-Line Guidelines for Agents](../wiki/ops/red-line-guidelines.md), read by every agent before its first content edit, restated as `PROMPT.md` at the repo root, plus Yassine's judgement at the `review` gate
- **Why:** avoid over-engineering fragile regex/wordlist matchers against free-form bilingual creative copy while the team is one founder plus agents. A rule earns a mechanical check only after it's actually violated in practice, not pre-emptively. **Reverses** the Aug 14 2026 decision above ("red lines become CI checks")
- **Unchanged:** all 28 red lines in §14 stand exactly as written. Two open Bible §16.1 questions resolved in the same session — amariya is a negafa add-on, not its own category; a vendor cannot dual-list as negafa and caftans
- **Five rules stay hard-enforced regardless**, owned by other engineering cards, not this suite: #19 FR/AR key parity (T-ENG-02) · #21 sourced ≠ listed (T-ENG-06, DB constraint) · #22 ranking never for sale (backend/API schema) · #25 UAT never contacts humans (T-ENG-01) · #26 quote never silently dropped (T-API-03 / T-ENG-10)
- **Bible §14 rule #28 amended** from "every red line that can be a CI check is a CI check" to "a red line stays guideline-only until it's actually violated in practice"

**Propagated to:** [3orsy Bible](../red-lines.md) §14 rule #28, §15.4, §16.1, §6.1 · [Agent Operating Spec](../wiki/ops/agent-operating-spec.md) §4, §5, footer · [README — Index & Timeline](../index.md) §5, document map, role table · [Copy Quality Checklist](../wiki/brand/copy-quality-checklist.md) §2, §3 · [First Launch Roadmap](../wiki/roadmap/archive/launch-plan.md) T-ENG-05 card, T-ENG-02 CI step, §13 launch criteria, the agent-output risk row · [Engineering Standards](../wiki/engineering/standards.md) §4 pipeline · Frontend Guidelines (Notion archive), one amendment callout rather than a full rewrite, to avoid corrupting its own C1–C11/D1–D6 tracking.

**Known and accepted risk:** if a rule is violated and missed in review, it ships — there's no machine backstop. This is a deliberate tradeoff, not an oversight, and it's written down as one so a future reader doesn't mistake it for a gap nobody noticed.

**Deliverable:** [Red-Line Guidelines for Agents](../wiki/ops/red-line-guidelines.md) · **Jira:** KAN-10 (003 · T-ENG-05) → Done.
