# Infrastructure runbook

How-to: operate the AWS stack. What exists and why → [infrastructure](../engineering/infrastructure.md); pipeline deploys → [CI/CD](../engineering/ci-cd.md#deployment). Scripts live in `3orsy-api/infra/scripts/`. All commands assume:

```bash
aws sso login                # add --profile <name> if you use one
export AWS_REGION=eu-west-3
```

## Hibernate and restore
Hibernate when not developing: about $20/month instead of the [running cost](../engineering/infrastructure.md#cost). Restore takes 5–10 minutes; RDS start is the bottleneck.

```bash
./infra/scripts/hibernate.sh   # ECS services → 0, stop both RDS instances
./infra/scripts/restore.sh     # start RDS, wait until available, ECS → 1, wait until stable
```

AWS restarts a stopped RDS instance after 7 days; the `auto-stop-3orsy-rds` rule and `rds-auto-stop` Lambda stop it again. Always run the status check below after hibernating: the stop is asynchronous and can fail silently.

## Check status
```bash
aws ecs describe-services --cluster 3orsy-cluster --services 3orsy-api-prod 3orsy-api-uat \
  --query 'services[].{name:serviceName,desired:desiredCount,running:runningCount}' --output table
aws rds describe-db-instances \
  --query 'DBInstances[?starts_with(DBInstanceIdentifier,`orsy`)].{id:DBInstanceIdentifier,status:DBInstanceStatus}' --output table
curl -I https://api.3orsy.ma/actuator/health
curl -I https://api-uat.3orsy.ma/actuator/health
```

## Logs
```bash
aws logs tail /3orsy/prod/api --follow
aws logs tail /3orsy/uat/api --follow
```

## Redeploy and roll back
Normal deploys go through the pipeline. By hand:

```bash
# Restart on the current task definition
aws ecs update-service --cluster 3orsy-cluster --service 3orsy-api-prod --force-new-deployment

# Roll back to an earlier revision
aws ecs list-task-definitions --family-prefix 3orsy-api-prod --sort DESC --max-items 5
aws ecs update-service --cluster 3orsy-cluster --service 3orsy-api-prod --task-definition 3orsy-api-prod:<revision>
```

A rollback never rolls back a migration ([CI/CD](../engineering/ci-cd.md#migrations)).

## Database access
None deployed: ECS Exec is disabled and there is no bastion ([open questions](../product/open-questions.md#infrastructure)). Do not enable either ad hoc on prod; the access method is undecided.

## Rebuild from scratch
The original provisioning sequence (August 2026), corrected to the names actually deployed. Run it only to rebuild; every step creates billable resources. Capture IDs into shell variables as you go; never write them into the wiki.

1. **DNS and certificates.** Route 53 hosted zone `3orsy.ma`; point the registrar (capconnect.com) at its name servers (`dig NS 3orsy.ma +short`). Request ACM certificates with DNS validation: `api.3orsy.ma` + `api-uat.3orsy.ma` in `eu-west-3`, `cdn.3orsy.ma` in `us-east-1`.
2. **S3 and CloudFront.** Bucket `3orsy-assets-eu-west-3` with all public access blocked. IAM users `3orsy-s3-prod` and `3orsy-s3-uat`, each with put/get/delete on its own prefix only (`3orsy-api/infra/policies/s3-prod-policy.json`; the UAT policy file does not exist — copy the prod one with `uat/*`). Origin access control `3orsy-s3-oac`; distribution with origin path `/prod`, alias `cdn.3orsy.ma`, the `us-east-1` certificate, `CachingOptimized`.
3. **Security groups** in the default VPC: `3orsy-alb-sg` (80 and 443 from anywhere) · `3orsy-ecs-{prod,uat}-sg` (8099 from the ALB group) · `3orsy-rds-{prod,uat}-sg` (5432 from the matching ECS group).
4. **RDS.** Subnet group `orsydbsubnets` over the default subnets. Instances `orsyproddb` and `orsyuatdb`: PostgreSQL 16, db.t3.micro, 20 GB gp3, database `orsy`, encrypted, not public, backups 7 days (prod) and 1 day (UAT). Generate passwords with `openssl rand`; they go straight into Parameter Store.
5. **Parameter Store.** For each environment, the parameters listed in [infrastructure](../engineering/infrastructure.md#parameters-and-environment). `db/url` = `jdbc:postgresql://<endpoint>:5432/orsy`; JWT key from `openssl rand -base64 32`; CORS origins are the frontend origins of that environment.
6. **ECR.** Repository `3orsy-api`, tags immutable, scan on push. Add the lifecycle policy from [CI/CD](../engineering/ci-cd.md#versioning) (it was never created).
7. **ECS.** Cluster `3orsy-cluster` (Fargate). Roles `3orsy-ecs-execution-role` (AWS managed `AmazonECSTaskExecutionRolePolicy` + `ssm:GetParameter(s)` on `parameter/3orsy/*`) and `3orsy-ecs-task-role`. Log groups `/3orsy/prod/api` (30 days) and `/3orsy/uat/api` (7 days). Register task definitions from `infra/params/task-def-*.json` after setting the start period to 180 s.
8. **ALB.** `3orsy-alb`, internet-facing. Target groups `3orsy-tg-prod` and `3orsy-tg-uat` (HTTP 8099, target type ip, health `/actuator/health/readiness`). HTTPS 443 listener with the API certificate, default fixed 404, host rules `api.3orsy.ma` (priority 10) and `api-uat.3orsy.ma` (priority 20); HTTP 80 redirects to 443.
9. **Services.** `3orsy-api-prod` and `3orsy-api-uat`, desired 1, Fargate, public IP, attached to their target groups, `--health-check-grace-period-seconds 180`.
10. **DNS records.** Alias A records for both API hosts → the ALB; `cdn.3orsy.ma` → CloudFront.
11. **Hibernation guard.** EventBridge rule `auto-stop-3orsy-rds` on `RDS-EVENT-0006` → Lambda `rds-auto-stop` (`infra/lambda/rds_auto_stop.py`).
12. **Validate:** the status checks above, `https://api-uat.3orsy.ma/swagger-ui.html`, and an object fetched through `cdn.3orsy.ma`.

Alerting is not part of the deployed stack; when built, follow [standards](../engineering/standards.md#observability-and-backups) and the Lambda in `infra/lambda/telegram-alert/`.
