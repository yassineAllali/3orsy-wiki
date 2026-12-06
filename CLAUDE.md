# 3orsy wiki — rules for every session

This repo is the **single source of truth** for 3orsy: product, business, brand, culture, trust, engineering, ops, legal, roadmap and every decision. Notion is a frozen archive; never read it as current. Jira (KAN) owns task status; this wiki owns the plan and links card IDs without copying their state.

Always loaded with this file:

@brief.md
@red-lines.md
@index.md

Everything else loads **on demand**: find the page in `index.md`, read only the page (or section) the task touches.

## 1. Find and refresh the wiki

1. Use the first that exists: `./.wiki/` (submodule in a code repo) → `../3orsy-wiki` → `git clone --depth 1 https://github.com/yassineAllali/3orsy-wiki`.
2. `git pull` before reading and again before writing. A stale copy is a stale source.

## 2. Where things live

| Kind | Place | Rule |
|---|---|---|
| Keyed values (dates, prices, cities, categories, claims) | `facts.yaml` | The only owner of a value |
| Explanation, reference, how-to | `wiki/<domain>/<page>.md` | One page = one kind (Diátaxis); one topic |
| Decisions | `decisions/NNNN-slug.md` | One file per decision, `decisions/_template.md` |
| Gotchas | `gotchas/<domain>.md` | One line each: `- [YYYY-MM-DD] what bit us → what to do instead ([evidence](link))` |
| Immutable sources (signed legal, research, transcripts) | `raw/` | Never edited; changed only by PR |
| Session history | `log.md` | Append-only, one heading per event |
| Procedures for agents | `skills/<name>/SKILL.md` | Agent Skills format |

Domains: `product` · `business` · `brand` · `culture` · `trust` · `engineering` · `ops` · `legal` · `roadmap`.

## 3. Facts

- A value appears in prose **only** as `{key: value}`, e.g. `{pricing.free-end: YYYY-MM-DD}`. CI fails if the value differs from `facts.yaml` or if a keyed value appears without its key.
- Keys are `domain.fact`, kebab-case, permanent, never renamed. Retire a key with `status: retired`; never reuse it.
- **Never invent a value.** If a fact has no key and no stated source, write `UNKNOWN — needs owner` and say so in your reply.
- Changing a fact: edit `facts.yaml` → update the `{key: value}` occurrences (`grep -rn "{key"`) → run `scripts/lint` → write a decision file → open a PR.

## 4. Decisions

- Every decision gets a file. Number = next free `NNNN`.
- An accepted decision's body is never rewritten. A change of mind is a **new** decision with `supersedes: NNNN`; set the old one's `status: superseded` and `superseded_by`.
- Before relitigating anything, search `decisions/` (by keyword and by key).

## 5. Conflicts

- Two sources disagree → **surface it, never resolve silently.** Quote both, name which one the rules make authoritative, state what you did not change.
- Precedence: `red-lines.md` > everything. `raw/legal/` > any planning page — if they disagree, **stop and escalate**; Arabic controls in the legal texts.
- Code is the truth for what is built. Verify claims against `main` before repeating them.

## 6. Writing

- English. French/Arabic only for quoted copy, lexicon and legal originals.
- Edit in place. No "correction" or "amendment" blocks; history lives in git and `decisions/`.
- Relative markdown links (`[Pricing](../business/pricing.md)`), never `[[wikilinks]]`. Cite sections by heading name, not number.
- New page → one line in `index.md`; new decision → one line in `decisions/index.md`; same commit.
- Write tiers: **direct commit** for `log.md`, `gotchas/`, new `decisions/`, wiki prose. **PR** for `facts.yaml`, `red-lines.md`, `raw/`, `wiki/legal/`.
- Always-loaded set (this file + brief + red lines + index) must stay ≤ 4,000 tokens. Move detail out, never squeeze it in.

## 7. Harvest — before your final reply, every session

1. New decision made? → decision file.
2. Something bit you or would bite the next session? → one line in `gotchas/<domain>.md`.
3. A fact changed? → section 3 flow.
4. A page is now wrong? → fix it in place.
5. Append to `log.md`: `## [YYYY-MM-DD] harvest | <one-line summary>`.
6. `scripts/lint`, commit, push. Report what you changed and what you left.

Sessions without a shell cannot write: put the harvest in your reply under **Harvest for next session** so a session with a shell commits it.

## 8. Human-only

Agents prepare, never do, anything on the human-only list in `red-lines.md`. On regional, cultural or legal points write `confirm with vendors` / `confirm with counsel` instead of guessing.
