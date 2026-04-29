Title: SaaS Enterprise Structure
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: architecture-authority
Purpose: Defines final target top-level domains and canonical ownership rules
Applies to: Top-level repository structure
Out of scope: Internal implementation details
Authoritative inputs: []
Enforced by: []
Change requires: architecture-authority approval

# SaaS Enterprise Structure

## Top-Level Domains

```
repo-root/
├── apps/           # User-facing and admin-facing applications (Cloudflare Pages)
├── services/       # Backend microservice workers (Cloudflare Workers)
├── packages/       # Shared libraries, contracts, UI components
├── infra/          # Cloudflare infrastructure configuration (non-deployable definitions)
├── observability/  # Dashboards, alerts, SLOs, playbooks
├── governance/     # Authoritative policy and rules (this directory and below)
├── scripts/        # Build, deploy, verification, ops scripts
├── tests/          # Test suites by category
└── docs/           # Developer, operator, API, customer, internal documentation
```

## Canonical Ownership Rule

| Directory | Owner | May Write | May Read |
|-----------|-------|-----------|---------|
| `apps/` | Platform team | Services, own domain | packages, services |
| `services/` | Respective service team | Own service, packages | packages |
| `packages/` | Respective package team | Own package | All packages |
| `infra/` | Infrastructure team | Infra definitions | All services |
| `observability/` | Platform ops | Dashboards, alerts | All services |
| `governance/` | Respective authority | Authority domain | All |
| `scripts/` | Respective script owner | Own scripts | All |
| `tests/` | Respective test owner | Own tests | All source |
| `docs/` | Respective doc owner | Own docs | All source |

## Apps / Services / Packages Split

### Apps
Browser-rendered or statically generated applications deployed to Cloudflare Pages.

- `apps/public-web/` — Public marketing site, no auth required
- `apps/member-app/` — Authenticated member dashboard
- `apps/admin-app/` — Internal admin panel

### Services
Cloudflare Workers providing backend API and business logic.

- `services/edge-api/` — Edge gateway, request routing, validation
- `services/auth-service/` — Session, OAuth, RBAC, MFA
- `services/billing-service/` — Checkout, webhooks, entitlements, invoices
- `services/intake-service/` — File upload, connectors, normalization, manifests
- `services/decision-service/` — Core analytics/decision engine orchestration
- `services/decision-worker/` — Async execution, retries, idempotency
- `services/result-service/` — History, exports, projections per audience
- `services/audit-service/` — Append-only audit log, hash chain, verification
- `services/notification-service/` — Email, webhooks, templates
- `services/scheduler-service/` — Cron schedules, triggers, drift detection

### Packages
Shared libraries consumed by apps and services. Categorized by stability tier.

- `packages/contracts/` — API schema contracts (public, member, admin, internal, protected)
- `packages/shared/` — Config, errors, logging, utils, types, observability
- `packages/ui-shell/` — Design system, primitives, layouts, tokens
- `packages/tenant-core/` — Multi-tenant isolation, models, policies
- `packages/workspace-core/` — Workspace models, membership, roles, quotas
- `packages/auth-core/` — Session model, token policy, RBAC
- `packages/billing-core/` — Plans, entitlements, metering, reconciliation
- `packages/intake-core/` — Canonical data model, adapters, validation, manifests
- `packages/ontology/` — KPI definitions, families, lanes, formulas, rules
- `packages/engine-core/` — Lane model, stages, contracts, schemas, validators, replay
- `packages/results-core/` — Results models, history, exports, projections
- `packages/audit-core/` — Audit schemas, hash-chain, replay, integrity
- `packages/security-core/` — Classification, exposure control, redaction, secret policy

## Browser / Backend Separation

- **Browser code** (`apps/`) runs in Cloudflare Pages — public web, member app, admin app
- **Backend code** (`services/`) runs in Cloudflare Workers — all service logic
- Browser code communicates with backend only via `packages/contracts/` public API schemas
- No service-to-service calls directly from browser

## Protected Logic Isolation

The following logic must remain in `services/` (backend) and must never be exposed directly to browser clients:

- Billing and payment logic
- Audit hash-chain verification
- RBAC permission evaluation
- Multi-tenant isolation enforcement
- Decision engine core execution
- Intake normalization and validation
- Replay and idempotency logic

## One Canonical Truth Per Major Domain

| Domain | Canonical Location |
|--------|-------------------|
| API contracts | `packages/contracts/` |
| Auth policy | `packages/auth-core/` |
| Billing policy | `packages/billing-core/` |
| Audit schema | `packages/audit-core/` |
| Tenant isolation | `packages/tenant-core/` |
| Engine ontology | `packages/ontology/` |
| Engine core | `packages/engine-core/` |
| Security classification | `governance/security/classification/` |

---

Binding Status
This file is binding only when enforced by:
- governance/dev-agent/schemas/*
- scripts/dev-agent/runtime/*
- scripts/dev-agent/audit/*
- scripts/verification/dev-agent/*
- tests/dev-agent/security/*
- tests/dev-agent/replay/*
- tests/dev-agent/integration/*
- .github/workflows/dev-agent-policy-check.yml

This file does not authorize product runtime AI behavior or deployable customer-facing execution.
