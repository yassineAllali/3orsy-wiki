---
id: "0044"
title: "T-ENG-01 AWS infrastructure complete (CI/CD Specification implemented)"
status: accepted
date: 2026-08-29
deciders: [Yassine]
supersedes: null
superseded_by: null
keys: []
source: Notion Decision Log (migrated 2026-12-05)
---

# T-ENG-01 AWS infrastructure complete (CI/CD Specification implemented)

## Decision record

**All AWS infrastructure deployed and operational.** GitHub Actions OIDC federation working, CalVer versioning active, hibernation scripts in place.

### What was delivered

- **ECS Fargate cluster** (`3orsy-cluster`) with Prod and UAT services
- **RDS PostgreSQL 16** — two db.t3.micro instances (`orsyproddb`, `orsyuatdb`)
- **ALB** (`3orsy-alb`) with host-based routing (`api.3orsy.ma` → prod, `api-uat.3orsy.ma` → UAT)
- **S3 bucket** (`3orsy-assets-eu-west-3`) with CloudFront CDN (`cdn.3orsy.ma`)
- **ECR repository** (`3orsy-api`) with immutable tags
- **Parameter Store secrets** — namespaced `/3orsy/prod/*`, `/3orsy/uat/*`
- **CloudWatch logging** — 30-day prod, 7-day UAT retention
- **GitHub Actions CI/CD** — `deploy-uat.yml` (auto on `integration`), `deploy-prod.yml` (manual)
- **OIDC federation** — `github-actions-deploy` role, no stored AWS credentials
- **CalVer versioning** — `YY.MM.PATCH` (e.g., `26.8.3`), auto-incremented
- **Idempotent builds** — workflow checks both git tags AND ECR tags, skips if exists

### Health check tuning

- **Start period:** 180s (increased from 120s — app needs ~130s to start)
- **Health check grace period:** 180s (ECS waits before health check failures count)
- **ALB unhealthy threshold:** 5 (150 seconds total)

### Cost optimization — hibernation

- **EventBridge rule** `auto-stop-3orsy-rds` + Lambda `rds-auto-stop` — catches AWS 7-day auto-restart
- **Scripts:** `infra/scripts/hibernate.sh`, `infra/scripts/restore.sh`
- **Savings:** ~$55-60/month (from ~$77 to ~$20)
- **Restore time:** 5-10 minutes (RDS startup is the bottleneck)

### What changed from CI/CD Specification

| Item | Spec | Implemented |
| --- | --- | --- |
| OIDC roles | Three scoped roles (`3orsy-ci`, `3orsy-deploy-uat`, `3orsy-deploy-prod`) | Single role `github-actions-deploy` (simpler, works for both) |
| Migration | Separate deploy step before service update | On startup (Flyway) — simpler for single-task |
| Smoke suite | Two-repo byte-identical script | Deferred to post-launch — health checks sufficient |

### Infrastructure state

**Currently hibernated** (ECS 0/0, RDS stopped) — cost optimization while not actively developing.

### Documentation

- `infra/INFRASTRUCTURE.md` — comprehensive infrastructure bible with all AWS resource IDs, ARNs, commands
- `CLAUDE.md` — updated with CI/CD patterns, hibernation section

**Jira:** T-ENG-01 → Done
