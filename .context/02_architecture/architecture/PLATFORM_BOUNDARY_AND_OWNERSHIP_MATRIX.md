Title: Platform Boundary and Ownership Matrix
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: architecture-authority
Purpose: Defines owner, read/write permissions, deployability, and secrecy tier per top-level domain
Applies to: All top-level directories
Out of scope: Internal file-level permissions
Authoritative inputs: []
Enforced by: []
Change requires: architecture-authority approval

# Platform Boundary and Ownership Matrix

## Top-Level Domain Ownership

| Domain | Owner | May Read | May Write | Forbidden Reads | Forbidden Writes | Deployable | Secrecy Tier |
|--------|-------|----------|-----------|-----------------|------------------|------------|---------------|
| `apps/` | platform-team | packages, services contracts | own domain | secrets, infra config | infra/, secrets | YES | L1/L2 |
| `services/` | respective service team | packages | own service, packages | secrets | apps/, infra/secrets | YES | L2/L3 |
| `packages/` | respective package team | all packages | own package | secrets | services/apps directly | NO (library) | L1/L2 |
| `infra/` | infra-team | all services | infra definitions | secrets | apps/services code | NO (config only) | L3 |
| `observability/` | platform-ops | all services | dashboards, alerts | secrets | source code | YES (dashboards) | L3 |
| `governance/` | respective authority | all | own authority domain | — | — | NO | L4 |
| `scripts/` | respective script owner | all source | own scripts | secrets | production config | NO | L2 |
| `tests/` | test owner | all source | own tests | secrets | production config | NO | L1 |
| `docs/` | doc owner | all source | own docs | secrets | production config | NO | L1 |

## Forbidden Access Rules

### Apps
- May NOT read `infra/secrets/`
- May NOT write to `services/` or `packages/`
- May NOT access billing-core internals directly

### Services
- May NOT write to `apps/`
- May NOT read raw secrets from `infra/secrets/`
- May NOT bypass `packages/contracts/` for service-to-service communication

### Packages
- May NOT make network calls
- May NOT access environment variables directly (must receive config via injection)
- May NOT import `infra/` or `observability/`

### Governance
- May NOT be modified by product runtime
- May NOT reference product runtime paths as authoritative inputs

### Scripts / Tests
- May NOT write secrets
- May NOT modify production configuration
- May NOT directly deploy to production

## Deployability Rules

| Domain | Deployable | Notes |
|--------|------------|-------|
| `apps/` | YES | Cloudflare Pages |
| `services/` | YES | Cloudflare Workers |
| `packages/` | NO | Published as npm/pnpm packages |
| `infra/` | NO | Configuration definitions only |
| `observability/` | YES | Dashboards, alerts, SLO configs |
| `governance/` | NO | Policy documents only |
| `scripts/` | NO | Local/CI execution only |
| `tests/` | NO | CI/local execution only |
| `docs/` | YES (Docs Pages) | Developer documentation |

## Secrecy Tiers

See `governance/security/classification/DATA_CLASSIFICATION_MATRIX.yaml` for full tier definitions.

| Tier | Name | Applies To |
|------|------|-----------|
| L0 | Public | Public docs, marketing |
| L1 | Authenticated Product | Member app, member API |
| L2 | Customer Confidential | Member data, results, exports |
| L3 | Platform Internal | Service configs, observability |
| L4 | Protected IP | Engine core, ontology, audit core |
| L5 | Secrets | Credentials, keys, tokens |

## Cross-Service Interaction Map

This section defines all permitted service-to-service and app-to-service interactions, their protocols, auth methods, and secrecy tiers. It is the authoritative source for which surface may call which target.

### Domain Interactions

| Source | Target | Protocol | Contract | Auth | Secrecy Tier |
|--------|--------|---------|----------|------|---------------|
| `apps/public-web` | `services/edge-api` | HTTP/REST | `packages/contracts/public` | none | L0 |
| `apps/member-app` | `services/edge-api` | HTTP/REST | `packages/contracts/member` | session-cookie | L1 |
| `apps/admin-web` | `services/edge-api` | HTTP/REST | `packages/contracts/admin` | session-cookie + elevated-role | L2 |
| `services/edge-api` | `services/auth-service` | internal-HTTP | `packages/contracts/internal` | service-token | L2 |
| `services/edge-api` | `services/billing-service` | internal-HTTP | `packages/contracts/internal` | service-token | L3 |
| `services/edge-api` | `services/intake-service` | HTTP/Queue | `packages/contracts/internal` | service-token | L2 |
| `services/edge-api` | `services/decision-service` | HTTP/Queue | `packages/contracts/internal` | service-token | L3 |
| `services/decision-worker` | `services/decision-service` | Queue | `packages/contracts/internal` | queue-auth | L3 |
| `services/intake-service` | `services/audit-service` | Queue | `packages/contracts/internal` | queue-auth | L3 |
| `services/decision-service` | `services/result-service` | HTTP/Queue | `packages/contracts/internal` | service-token | L2 |
| `services/result-service` | `services/notification-service` | Queue | `packages/contracts/internal` | queue-auth | L2 |
| `services/audit-service` | `services/notification-service` | Queue | `packages/contracts/internal` | queue-auth | L3 |
| `services/scheduler-service` | `services/intake-service` | Queue | `packages/contracts/internal` | schedule-trigger-token | L2 |
| `services/scheduler-service` | `services/decision-service` | Queue | `packages/contracts/internal` | schedule-trigger-token | L3 |

### Forbidden Interactions

| Description | Source | Target | Reason |
|------------|--------|--------|--------|
| Browser/client direct to service | `apps/browser` | `services/*` (except edge-api) | All service traffic must go through edge-api for validation |
| Service to service without contract | `services/*` | `services/*` | All inter-service communication must use `packages/contracts` |
| Service reading another service's storage | `services/a` | R2/KV of `services/b` | Services only access their own storage namespaces |
| Apps importing services or infra packages | `apps/*` | `services/*`, `infra/*` | Apps may only import `packages/*` |
| Packages making network calls | `packages/*` | `external-network` | Packages must be pure libraries with no network side effects |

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
