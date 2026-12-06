# Infrastructure

Reference: what is deployed on AWS today. Verified against the live account on 2026-12-06; re-verify before relying on a line older than a month. The target design is [engineering standards](standards.md) and [CI/CD](ci-cd.md); where this page differs, this page is what exists and the gap is listed under [Not deployed](#not-deployed). How to operate it → [infrastructure runbook](../ops/infrastructure-runbook.md).

Names only: no account ID, ARNs, resource IDs or endpoints. Look them up with the AWS CLI (`aws <service> describe-*`). Secrets live in Parameter Store and are never written down.

Region: {engineering.aws-region: eu-west-3 (Paris)}. The CDN certificate is in `us-east-1` (CloudFront requires it).

## Topology
```
3orsy.ma, www  → Vercel (static frontend, not AWS)
api.3orsy.ma     ┐
api-uat.3orsy.ma ┴→ 3orsy-alb → 3orsy-tg-prod / 3orsy-tg-uat → ECS Fargate → RDS PostgreSQL
cdn.3orsy.ma     → CloudFront → S3 3orsy-assets-eu-west-3/prod
```
DNS: Route 53 hosted zone `3orsy.ma`; registrar capconnect.com.

## Inventory
| Area | Prod | UAT |
|---|---|---|
| Host | `api.3orsy.ma` | `api-uat.3orsy.ma` |
| ALB rule (shared `3orsy-alb`, HTTPS 443; HTTP 80 redirects; unmatched → fixed 404) | priority 10 | priority 20 |
| Target group (port 8099, health `/actuator/health/readiness`) | `3orsy-tg-prod` | `3orsy-tg-uat` |
| ECS service (cluster `3orsy-cluster`, Fargate) | `3orsy-api-prod` | `3orsy-api-uat` |
| Task definition family | `3orsy-api-prod` · 256 CPU · 1024 MB | `3orsy-api-uat` · 256 CPU · 512 MB |
| RDS instance (PostgreSQL 16.13, db.t3.micro, 20 GB gp3, encrypted, single-AZ, private) | `orsyproddb` · backups 7 days | `orsyuatdb` · backups 1 day |
| Security groups (ALB → ECS :8099 → RDS :5432) | `3orsy-ecs-prod-sg`, `3orsy-rds-prod-sg` | `3orsy-ecs-uat-sg`, `3orsy-rds-uat-sg` |
| Log group | `/3orsy/prod/api` · 30 days | `/3orsy/uat/api` · 7 days |
| Parameter Store | `/3orsy/prod/*` | `/3orsy/uat/*` |
| S3 prefix · IAM user | `prod/` · `3orsy-s3-prod` | `uat/` · `3orsy-s3-uat` |
| Swagger | off | on |

Shared: ALB security group `3orsy-alb-sg` · DB subnet group `orsydbsubnets` (default VPC, three AZs) · S3 bucket `3orsy-assets-eu-west-3`, public access blocked · CloudFront for `cdn.3orsy.ma`, origin path `/prod`, PriceClass_100, prod only (UAT uses presigned URLs) · ECR repository `3orsy-api`, tags immutable, scan on push · IAM roles `3orsy-ecs-execution-role` (pull image, read parameters) and `3orsy-ecs-task-role` (runtime) · GitHub OIDC role `github-actions-deploy` (permissions → [CI/CD](ci-cd.md#aws-auth)).

## Container
- Port 8099. Health check `curl -f http://localhost:8099/actuator/health/readiness`, start period 180 s; service grace period 180 s.
- The deploy workflow copies the live task definition and swaps only the image, so the live definition is the source of truth. `3orsy-api/infra/params/task-def-*.json` is a stale first-provisioning snapshot (it still says a 120 s start period); the Dockerfile `HEALTHCHECK` is not used by ECS.
- Graceful shutdown: 30 s (`application.yml`).

## Parameters and environment
Database name and app user sit inside the SecureString parameters and were not read; the provisioning docs disagree on the user (`3orsy_user` vs `postgres`) and agree on the database `orsy`.

Parameters per environment: `db/url`, `db/username`, `db/password`, `jwt/secret-key`, `s3/access-key`, `s3/secret-key` (SecureString) · `s3/bucket`, `s3/region`, `cors/allowed-origins` (String).

Plain environment variables in the task definition: `SPRING_PROFILES_ACTIVE` (`prod` / `uat`) · `SWAGGER_ENABLED` (`false` / `true`) · `COOKIE_SECURE` (`true` both) · `COOKIE_SAME_SITE` (`Strict` / `Lax`). Telegram variables (`TELEGRAM_*`) exist in the app for security alerts and default to off.

## Cost
{engineering.monthly-cost: ~$73/month} when running, estimated, not a measured bill: Fargate prod ~$14 · Fargate UAT ~$10 · RDS 2× ~$28 · ALB ~$16 · CloudWatch Logs ~$2 · CloudFront, Route 53, S3 ~$1 each · Parameter Store free. Hibernated: about $20/month (ALB, S3, CloudFront, Route 53, ECR keep running). Vercel is billed separately.

## State on 2026-12-06
- Hibernated: both ECS services at desired count 0; both RDS instances stopped on 2026-12-06. They had been running idle since at least late November: the guard below never fired.
- RDS auto-restart guard: EventBridge rule `auto-stop-3orsy-rds` → Lambda `rds-auto-stop` (python3.12), meant to re-stop an instance AWS starts after 7 days stopped. Until 2026-12-06 the rule matched `RDS-EVENT-0006` (a reboot), so it never saw an auto-start; it now matches `RDS-EVENT-0154`. Whether the Lambda's stop succeeds at that moment is unverified ([open questions](../product/open-questions.md#infrastructure)).

## Not deployed
Described as in place by earlier docs or required by the target design; absent from the account on 2026-12-06. Tracked in [open questions](../product/open-questions.md#infrastructure).
- **Alerting:** no CloudWatch alarms, no SNS topic or subscription, no Telegram Lambda. The Lambda code is in `3orsy-api/infra/lambda/telegram-alert/`; the alarm set is in [standards](standards.md#observability-and-backups).
- **Database access:** ECS Exec is disabled on both services and there is no bastion, so no documented way to reach either database exists.
- **ECR lifecycle policy:** none; [CI/CD](ci-cd.md#versioning) expects keep-10 excluding `prod-current` and `uat-current`.
- **AWS Budget alert:** none; [standards](standards.md#observability-and-backups) expects one at $100/month from day one.
