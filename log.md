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
