---
id: "0046"
title: "Frontend infrastructure live (T-FE-22, T-FE-25, T-ENG-18, T-ENG-20, T-ENG-21, T-ENG-26)"
status: accepted
date: 2026-09-03
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# Frontend infrastructure live (T-FE-22, T-FE-25, T-ENG-18, T-ENG-20, T-ENG-21, T-ENG-26)

## Decision record

**Production deployment complete at **[**https://3orsy.ma**](https://3orsy.ma)**.** CI/CD pipeline operational. All six infrastructure cards closed.

### What was delivered

- **Vercel deployment** — SSG with Edge Functions, `integration` → UAT auto, `main` → prod manual
- **DNS via Route 53** — A record `3orsy.ma` → Vercel, CNAME `www.3orsy.ma` → Vercel
- **GitHub Actions CI/CD** — `deploy-uat.yml` (auto on `integration` push), `deploy-prod.yml` (manual workflow_dispatch)
- **Smoke tests** — 6-point suite (homepage, Arabic locale, RTL verification, 404 page, legal page, SSR content)
- **Vercel Deployment Protection bypass** — `x-vercel-protection-bypass` header for CI smoke tests
- **Security headers** — CSP, HSTS, X-Frame-Options, X-Content-Type-Options verified

### Cards closed

| Card | Title |
| --- | --- |
| T-FE-22 | Build reproducibility |
| T-FE-25 | Frontend deploy pipeline |
| T-ENG-18 | Pre-launch QA checklist |
| T-ENG-20 | Secrets setup |
| T-ENG-21 | DNS configuration |
| T-ENG-26 | Initial FE smoke suite |

### Decisions made during implementation

| # | Decision | Rationale |
| --- | --- | --- |
| D-41 | **404 smoke test checks content, not HTTP status** | Angular SSG catch-all returns 200 with 404 content. Proper 404 status requires SSR or Vercel edge function. Acceptable for launch — the page renders correctly |
| D-42 | **Smoke tests use here-strings (`<<<`) not pipes** | `set -o pipefail`  • `echo | grep` causes SIGPIPE when grep exits early. Here-strings avoid the broken pipe |
| D-43 | **Production deploy requires manual confirmation** — type "deploy" in workflow_dispatch | One person, no on-call rotation. Matches D-14 (manual approval gate on production deploys, permanently) |

### Infrastructure state

**Production live** at [https://3orsy.ma](https://3orsy.ma) — SSG prerendered, RTL Arabic working, security headers active.

**Jira:** KAN-98 (T-FE-25), KAN-85 (T-ENG-20), KAN-86 (T-ENG-21), KAN-91 (T-ENG-26), KAN-83 (T-ENG-18), KAN-74 (T-FE-22) → Done
