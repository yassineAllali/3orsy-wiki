# Gotchas — engineering

- [2026-08-22] Angular SSR without the `BootstrapContext` parameter in the `main.server.ts` export breaks SSR → always export it ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-22] Browser APIs touched during SSR crash the render → inject `PLATFORM_ID` and guard DOM/localStorage access with `isPlatformBrowser` ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-22] A missing `<base href="/">` makes chunks load relative to the route and breaks navigation → keep it in `index.html` ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-22] Deleting fabricated fields loses the model for real data → set neutral values (`rating: '—'`, `reviews: 0`) and render empty states ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-22] `git commit --amend` after a pre-commit hook failure rewrites the previous commit → fix, re-stage, new commit ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-22] Jest globals in `.spec.ts` break the Angular dev server → exclude `.spec.ts` from `tsconfig.app.json` ([T-FE-10](../wiki/roadmap/archive/launch-cards.md))
- [2026-08-22] Slow Jest compilation → `jest-preset-angular` with `isolatedModules: true`; fixtures in `src/testing/fixtures/`; thresholds 90% statements/functions/lines, 65% branches ([T-FE-10](../wiki/roadmap/archive/launch-cards.md))
- [2026-08-19] Smoke assertions passed against a `vercel.json` catch-all that returned 200 for every URL → break every new assertion once on purpose before trusting it ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-08-19] Agents closed cards reporting SSG and slug resolution that were not in `main` → verify claims against source, never against the completion report ([agent spec](../wiki/ops/agent-operating-spec.md))
- [2026-12-06] Infra docs described alerting, ECS Exec, an ECR lifecycle policy and an AWS Budget that were never deployed → verify infrastructure claims against the live account with read-only `describe` commands, not against docs ([decision 0065](../decisions/0065-infrastructure-docs-move-to-wiki.md))
- [2026-12-06] The RDS auto-stop rule matched `RDS-EVENT-0006` ("restarted", a reboot) instead of the 7-day auto-start event, so idle databases billed for months → check event IDs against the AWS RDS event catalogue, and watch the first real firing ([infrastructure](../wiki/engineering/infrastructure.md#state-on-2026-12-06))
