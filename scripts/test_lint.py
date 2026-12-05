#!/usr/bin/env python3
"""Proves every lint check can fail. Each case copies the repo, breaks one thing,
and asserts lint exits 1 with that check's tag. Run: python3 scripts/test_lint.py"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LINT = REPO / "scripts" / "lint"

FACT = 'pricing.free-end:\n  value: "2099-01-31"\n  page: wiki/business/pricing.md\n  status: active\n'
PAGE = "# Pricing\n\nFree period ends {pricing.free-end: 2099-01-31}.\n"


def w(root, path, text, append=False):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a" if append else "w", encoding="utf-8") as f:
        f.write(text)


def with_fact(root):
    w(root, "facts.yaml", FACT)
    w(root, "wiki/business/pricing.md", PAGE)
    w(root, "index.md", "\n- [Pricing](wiki/business/pricing.md) — pricing\n", append=True)


def superseding_pair(root, back_ref):
    d = "---\nid: \"{id}\"\ntitle: T\nstatus: {st}\ndate: 2026-12-05\ndeciders: [Y]\nsupersedes: {sup}\nsuperseded_by: {by}\nkeys: []\n---\n"
    w(root, "decisions/0002-a.md", d.format(id="0002", st="superseded", sup="null", by='"0003"'))
    w(root, "decisions/0003-b.md", d.format(id="0003", st="accepted", sup=back_ref, by="null"))
    w(root, "index.md", "\n- [2](decisions/0002-a.md)\n- [3](decisions/0003-b.md)\n", append=True)


PASS = {
    "baseline": lambda r: None,
    "keyed fact": with_fact,
    "value inside code span is ignored": lambda r: (with_fact(r), w(r, "wiki/business/pricing.md", "\nExample: `2099-01-31`\n", True)),
    "reciprocal supersede": lambda r: superseding_pair(r, '"0002"'),
}

FAIL = {
    "facts": lambda r: w(r, "facts.yaml", 'Bad_Key:\n  value: "x"\n'),
    "refs": lambda r: (with_fact(r), w(r, "wiki/business/pricing.md", "{pricing.free-end: 2000-01-01}\n", True)),
    "unkeyed": lambda r: (with_fact(r), w(r, "wiki/business/pricing.md", "Ends on 2099-01-31.\n", True)),
    "links": lambda r: w(r, "brief.md", "\n[x](nowhere.md)\n", True),
    "links ": lambda r: w(r, "brief.md", "\n[[pricing]]\n", True),
    "budget": lambda r: w(r, "brief.md", "\n" + "word " * 4000, True),
    "decisions": lambda r: w(r, "decisions/0002-x.md", "---\nid: \"0002\"\ntitle: T\nstatus: maybe\n---\n"),
    "decisions ": lambda r: superseding_pair(r, "null"),
    "index": lambda r: w(r, "wiki/product/orphan.md", "# Orphan\n"),
    "gotchas": lambda r: (w(r, "gotchas/engineering.md", "- no date, no evidence\n"),
                          w(r, "index.md", "\n- [Eng](gotchas/engineering.md)\n", True)),
    "log": lambda r: w(r, "log.md", "\n## bad heading\n", True),
}


def run(mutate):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "w"
        shutil.copytree(REPO, root, ignore=shutil.ignore_patterns(".git"))
        mutate(root)
        return subprocess.run([sys.executable, str(LINT), str(root)], capture_output=True, text=True)


failures = 0
for name, mutate in PASS.items():
    r = run(mutate)
    ok = r.returncode == 0
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} passes: {name}" + ("" if ok else f"\n{r.stdout}"))
for tag, mutate in FAIL.items():
    r = run(mutate)
    ok = r.returncode == 1 and f"[{tag.strip()}]" in r.stdout
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} catches: {tag.strip()}" + ("" if ok else f"\n{r.stdout}"))
sys.exit(1 if failures else 0)
