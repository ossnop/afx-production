---
title: EPRP-4 Cloudflare Service Runtime
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: platform-infrastructure
purpose: Build separated Cloudflare Workers services, bindings, queues, storage, and deploy definitions
---

# EPRP-4 Cloudflare Service Runtime

## Objective

Deploy backend runtime as separated Cloudflare Workers services with explicit bindings and no browser access to protected logic.

## Inputs

- EPRP-1 folder lock.
- EPRP-3 storage substrate.
- Cloudflare governance matrices.
- Cloudflare docs for Wrangler config, bindings, Durable Objects, Queues, and Pages Functions.

## Worker Services

| Service | Cloudflare runtime | Primary responsibility |
|---|---|---|
| `edge-api` | Worker | routing, session validation, rate limits, projection entry |
| `auth-service` | Worker + KV/DO | sessions, RBAC, MFA |
| `billing-service` | Worker + Queues | entitlements, subscriptions, webhooks |
| `intake-service` | Worker + R2/D1/Queues | uploads, connectors, source snapshots |
| `decision-service` | Worker + DO/Queues | run lifecycle and orchestration |
| `decision-worker` | Worker queue consumer | async stage execution |
| `result-service` | Worker + R2/D1 | output store and projections |
| `audit-service` | Worker + D1/R2/Queues | append-only audit and replay |
| `notification-service` | Worker + Queues | email and webhooks |
| `scheduler-service` | Worker Cron + Queues | scheduled jobs |

## Cloudflare Config Standard

Use `wrangler.jsonc` per Worker as source of truth.

Each Worker config must declare:

- compatibility date.
- compatibility flags when required.
- environment-specific bindings.
- secrets required by name only.
- queue producers and consumers.
- Durable Object bindings and migrations where needed.
- D1, R2, KV bindings where needed.
- service bindings where needed.
- observability settings.
- routes or custom domains where applicable.
- staging and production environment separation.
- rollback version reference.

## Required Bindings

| Service | Required bindings |
|---|---|
| `edge-api` | `SESSIONS`, `RATE_LIMITS`, service bindings, Turnstile secret |
| `auth-service` | `SESSIONS`, `SessionState`, auth secrets |
| `billing-service` | `STRIPE_WEBHOOKS`, `BILLING_EVENTS`, billing secrets |
| `intake-service` | `INTAKE_FILES`, D1 normalized store, `JOB_DISPATCHED`, `AUDIT_EVENTS` |
| `decision-service` | `DecisionState`, `JOB_DISPATCHED`, `RESULT_EVENTS`, `AUDIT_EVENTS` |
| `decision-worker` | `DecisionState`, `JOB_DISPATCHED`, `RESULT_EVENTS` |
| `result-service` | `RESULT_FILES`, result D1, `RESULT_EVENTS`, `NOTIFICATION_EVENTS` |
| `audit-service` | audit D1/R2, `AUDIT_EVENTS`, signing secret |
| `notification-service` | `NOTIFICATION_EVENTS`, provider secrets |
| `scheduler-service` | Cron trigger, `JOB_DISPATCHED` |

## Required Runtime Controls

- All Workers require structured request validation.
- Protected Workers require auth and RBAC before business logic.
- Service-to-service calls use explicit service bindings or signed requests.
- Queue consumers are idempotent.
- Durable Object state changes are replay-safe.
- D1 migrations are versioned and reversible where feasible.
- R2 object keys include tenant/workspace/run partitioning without leaking secrets.
- KV is cache/pointer only and never source truth.
- Secrets exist only as Cloudflare secrets or managed provider secrets.
- Pages/browser code cannot access protected bindings directly.

## Validation

```text
wrangler config validation
binding manifest validation
queue producer/consumer validation
durable object migration validation
D1 migration validation
local wrangler/miniflare service tests
staging smoke test
service-to-service auth test
secret scan
rollback drill
kill switch drill
```

## No-Gap Checklist

- One deploy unit per backend service exists.
- Wrangler config exists per Worker.
- Staging and production environments are separated.
- Binding manifest matches governance Cloudflare matrices.
- Queue producer/consumer/DLQ map exists.
- Durable Object class and migration map exists.
- D1 migration plan exists.
- R2/KV namespace map exists.
- Secret names are declared without values.
- API route ownership exists.
- Rollback command/path exists.
- Kill switch exists for engine runs and public feature exposure.
- Browser cannot call engine core or protected storage directly.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- binding manifest.
- wrangler validation output.
- queue map validation output.
- migration validation output.
- staging smoke result.
- secret scan result.
- rollback drill result.
- unresolved deployment risks.

## Exit Gate

EPRP-4 passes only when:

- All backend service boundaries are separated.
- All bindings are explicit.
- No secret is committed.
- Staging deployment can be executed with rollback.
- Browser code cannot call engine core directly.
- Queue, DO, D1, R2, KV, and service bindings match the approved manifest.
- Kill switch can stop unsafe runtime behavior.

## Blocking Fail Codes

- `FAIL_CLOUDFLARE_BINDING`
- `FAIL_SECRET_EXPOSURE`
- `FAIL_ROLLBACK_GAP`
- `FAIL_SCOPE_DRIFT`

## Stop Condition

Stop if protected engine, billing, tenant isolation, replay, or audit logic is moved into Pages or browser code.
