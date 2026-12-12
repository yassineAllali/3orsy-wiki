# Log

Append-only. One heading per event, newest at the bottom:
`## [YYYY-MM-DD] <type> | <one-line summary>` — type is `setup`, `harvest`, `migrate`, `lint` or `decision`.
Find recent activity with `grep "^## \[" log.md | tail -20`.

## [2026-12-05] decision | 0001 wiki as single source of truth
Design agreed with Yassine after research and a grilling session. See [0001](decisions/0001-wiki-as-single-source-of-truth.md).

## [2026-12-05] setup | Phase 1 skeleton
CLAUDE.md, brief and red-lines stubs, index, facts.yaml schema, decision template, Obsidian config, folder layout.

## [2026-12-05] setup | Phase 2 lint and CI
scripts/lint (facts, refs, unkeyed, links, budget, decisions, index, gotchas, log), scripts/test_lint.py proving each check fails, GitHub Action incl. PR-only protected paths.

## [2026-12-05] migrate | Notion → wiki, one pass
20 content pages migrated into wiki/, 50 Notion decisions into decisions/0002–0051, legal texts into raw/legal/, 18 keyed facts. Choices in [0052](decisions/0052-notion-migration-choices.md); 23 conflicts listed in the migration PR, none resolved.

## [2026-12-06] decision | Review after pause: launch on hold, plan archived, 0053–0058
Grilled with Yassine before merge. Old plan, cards and northstar archived; date facts retired; response-time deferral kept and pages corrected; negafa = نكافة; tagline and French punctuation rule; published legal texts are truth (Notion drafts compared, differences listed); Contrat verified by second transcription.

## [2026-12-06] decision | 0059–0063 from the stale 3orsy-ui branch and AR copy review
Price display, login-based approval, strings.ts kept; AR UI copy MSA without shaddas; voice and culture material flagged for revision (Darija direction recorded, red line 4 unchanged).

## [2026-12-06] decision | 0064 agent posture block added to CLAUDE.md
Karpathy-inspired posture for all agents, all work: never guess, one question at a time, push back, simplest thing, surgical changes, verifiable goals, report own calls.

## [2026-12-06] decision | Infrastructure docs consolidated into the wiki, verified against live AWS (decision 0065)

## [2026-12-06] harvest | RDS found running while hibernated; auto-stop rule fixed to RDS-EVENT-0154 (run by Yassine), guard unproven

## [2026-12-06] decision | One skill, 3orsy-wiki; content skills retired (decision 0066)

## [2026-12-06] decision | Testing direction: all code, TDD strategy to be defined (decision 0067)

## [2026-12-06] decision | OpenAPI spec served live, never committed (decision 0068)

## [2026-12-06] harvest | Rulesets how-to moved from 3orsy-api docs into the wiki

## [2026-12-07] harvest | 3orsy-ui known issues verified in code and moved to open questions; rulesets page lists i18n-parity

## [2026-12-07] decision | Superpowers removed from 3orsy-ui (decision 0069)

## [2026-12-07] harvest | Phase 4: both code repos adopt the wiki (PRs open/merged); Project instructions drafted for Yassine to paste

## [2026-12-07] harvest | Project now reads the wiki (instructions + synced source); old skills removed; Notion left unlocked by choice, frozen by rule only; repos go private ~13 Dec (reminder set)

## [2026-12-07] decision | Quote modal removed (decision 0070)

## [2026-12-07] decision | Jira lost; Trello board 3orsy rebuilt (105 cards, verified against code and the decision log) (decision 0071)

## [2026-12-12] decision | Agent-calls review: test-first until the TDD strategy (decision 0072)

## [2026-12-12] decision | Agent-calls review: facts system removed (decision 0073)

## [2026-12-12] harvest | Agent-calls review: Notion leftovers stay archived; repo skill matches the saved account copy

## [2026-12-12] harvest | Agent-calls review closed: calls 6-8 kept as made (API CLAUDE.md wording, runbook rebuild scope, Trello corrections); CategoryKey card pointer moved from facts.yaml to marketplace.md

## [2026-12-12] harvest | facts.yaml deletion kept as committed; write-tier slip recorded as a wiki gotcha

## [2026-12-12] harvest | Added todos.md for Yassine's to-dos (decision 0074), seeded with the open manual items
