# Agent operating spec

How-to + reference: how work is defined, delegated, guarded and accepted when the team is one founder plus AI agents. Session mechanics (load order, harvest) → [CLAUDE.md](../../CLAUDE.md). Source: Notion Agent Operating Spec, last edited 2026-08-22 (migrated 2026-12-05).

> 3orsy is a trust product built by a team that generates plausible text at speed. Asked to complete a vendor page, an agent invents a testimonial; asked for a trust band, it invents "240+ prestataires vérifiés"; asked to build a vendor list, it renders the list as listings. None look wrong in a diff. The answer is not to slow agents down — it is to make the pipeline tell them they are wrong while correcting is still cheap.

## Sources of truth
This wiki is strategy and knowledge · the Trello board is execution and status · the repos are implementation.

## Trello lifecycle (board `3orsy`)
Board: https://trello.com/b/9DlKRoIP/3orsy ([decision 0071](../../decisions/0071-jira-lost-trello-board.md)). Lists: Needs check · Open · Deferred · Superseded · Done. Card naming: `T-<TRACK>-<NN> · <Title>` for cards from the archived plan, a plain imperative title for new ones. Find a card: search the board by ID or keyword. Old `KAN-` numbers survive only as history inside card text.
1. **Before:** read description, criteria and linked cards; comment that work has started.
2. **During:** comment key decisions, deviations, discoveries. Scope expansion becomes a new card and needs approval.
3. **On completion:** move to Done, with a comment: what was implemented · files changed (line refs where critical) · how it was verified · known limitations · what the next card needs.

A completion report is a claim, not evidence. So is an acceptance criterion until the founder confirms it.

## The task card
Every card is executable without a follow-up question; if it can't be written that way it isn't ready to delegate.

```
### T-<TRACK>-<NN> · <one-line imperative title>
- Owner:        agent | human | agent+human
- Gate:         auto | review | human-approve | human-only
- Depends on:   T-XXX-NN, …  (or: none)
- Context:      which wiki pages to read first
- Input:        files, data, credentials, prior deliverables
- Deliverable:  exact paths of what it produces
- Done when:    verifiable conditions — commands that pass, not adjectives
- Red lines:    which numbered red lines apply
- Not in scope: the adjacent thing it must not silently also do
```

- "Done when" is checkable by someone who didn't do the work ("Lighthouse mobile ≥85 on the three hot paths, throttled 4G", not "improves performance").
- Always name the red lines and always write "not in scope" — the common failure is the task plus three neighbouring things in one unreviewable diff.
- One card, one deliverable, one review.

## Gates
- **auto** — agent merges on green CI. Anything invisible to a vendor or couple: tooling, tests, refactors, CI config, UAT seed data.
- **review** — agent opens a PR, Yassine merges. Anything a couple or vendor can see: UI, copy, i18n, category structure, SEO, emails, vendor material.
- **human-approve** — agent prepares, a human presses the button: production deploys, anything sent to a real person, publishing to live social accounts.
- **human-only** — an agent must not perform it, draft it for direct use, or simulate having done it. The list → [red lines](../../red-lines.md#human-only--agents-may-prepare-never-do).

## Completion: the pipeline as feedback
A card is not complete until its done-when clause is a check:
- checkable from source or build artifact → `ci.yml`, pre-merge
- needs a running system → the smoke suite, post-deploy
- needs human judgement → explicitly `manual-verify` (glyph rendering, whether a page looks right, Arabic register)

Why: three closed cards did not meet their own done-when clauses. `T-FE-03` reported SSG while `prerender: false` shipped; `T-FE-02` reported slug resolution while `slug` was absent from `src/`; `vercel.json` rewrote every URL to `/` with a 200, so two of six smoke assertions could not fail. **An assertion that cannot fail is not a test.**

Founder's framing: *"Make mistakes doesn't mean skip failing CI — improve our automated pipeline so it gives feedback and doesn't let the agent continue in a bad route."*
- Agents may attempt anything, including pipeline changes. A red build blocks the merge, not the agent.
- Failure messages are a product requirement: every check names the rule, the cause and the fix.
- Green is required at the merge point (PR into `integration`); feature branches are free.
- Guardrails cannot vanish unseen: `CODEOWNERS` covers `.github/**`, `infra/**`, `vercel.json`, `Dockerfile`, `smoke.sh`, `db/migration/**`.
- **Closed cards are never reopened.** A gap becomes a new card citing the original and explaining the divergence.

## Red lines: how they are enforced
Guideline-only for the whole suite, plus review at the `review` gate; five are hard-enforced structurally → [red-line guidelines](red-line-guidelines.md). A rule graduates to a mechanical check only once violated in practice (red line 28).

## What agents do not change
Agents multiply engineering, QA, content drafting, SEO, i18n, analytics, prospect research, outreach drafting, competitive monitoring, documentation. They do not touch the ~200 vendor conversations, verification calls, reference checks, or the relationships that make a negafa say yes. The binding constraint did not get cheaper; a roadmap that feels unblocked invites scope, so the freeze rule matters more.

**Review capacity is the bottleneck:** two fixed review blocks a day · push genuinely invisible work to `auto` · reject big diffs on sight (a 900-line PR is approved, not reviewed) · spend human attention on register, cultural accuracy and truth; key parity is CI's job.

The marketing hire is scoped to distribution and relationships, not content production.

## Working agreement
- Verify the build, not the diff: type-check, production build in both locales, key parity, RTL, uncommon glyphs against the real font stack.
- Read the red lines before any copy task and the [ceremony arc](../culture/ceremony-arc.md) before any structural task; invoke the `3orsy-identity` skill.
- One source of truth per concept: categorisation logic, synonym index and wordlists live in exactly one file each.
- Uncertainty is reported, not resolved: `confirm with vendors` / `confirm with counsel`. Fabricated specificity is this project's most likely failure.
- Every session ends with a harvest ([CLAUDE.md](../../CLAUDE.md) §7). Log rejections and reversals in the card — they map where cards are underspecified.

## Working method
The posture in [CLAUDE.md](../../CLAUDE.md) is the only working method; no third-party method framework ([decision 0069](../../decisions/0069-superpowers-removed-posture-is-the-rule.md)).
