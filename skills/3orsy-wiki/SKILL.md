---
name: 3orsy-wiki
description: "Load the 3orsy wiki, the single source of truth for the 3orsy Moroccan wedding marketplace, before answering or doing anything about 3orsy. Use for every 3orsy task: product, business, pricing, legal, roadmap, infrastructure, code in 3orsy-ui or 3orsy-api, and all copy, UI text, Arabic or French wording, marketing, vendor categories and Moroccan wedding culture. Trigger even for purely technical work (a category enum, a schema, a seed file, a filter list), because the costly failures are code or structure that encodes a superseded fact or models a Moroccan wedding as one Western-shaped event. Never answer a 3orsy question from memory, Notion or an old repo document."
---

# 3orsy wiki

The wiki repo `yassineAllali/3orsy-wiki` holds every 3orsy fact, decision and rule. This skill only gets you there; the rules themselves live in the wiki's `CLAUDE.md` and are not repeated here.

1. **Get a current copy.** With a shell, use the first that exists: `./.wiki/` (submodule: `git submodule update --remote .wiki`) → `../3orsy-wiki` (`git pull`) → `git clone --depth 1 https://github.com/yassineAllali/3orsy-wiki`. Without a shell, read the wiki from the GitHub source attached to the session. If neither is available, say so and stop: do not answer from memory.
2. **Load the always-loaded set:** `CLAUDE.md`, `brief.md`, `red-lines.md`, `index.md`. Follow `CLAUDE.md`; it wins over this skill.
3. **Open only the pages the task touches**, found through `index.md`. Copy, voice, Arabic or culture work: read the brand and culture pages it lists before writing a word.
