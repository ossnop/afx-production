Title: Service Communication Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: architecture-authority
Purpose: Defines how services communicate, what protocols are used, and what is forbidden
Applies to: All services under services/
Out of scope: Browser-to-edge communication
Authoritative inputs: []
Enforced by: []
Change requires: architecture-authority approval

# Service Communication Rules

## Communication Principles

1. **All inter-service communication goes through edge-api** unless explicitly listed in the direct-service communication whitelist
2. **Contracts over implementations** — services communicate via `packages/contracts/` schemas, not raw objects
3. **No shared databases** — services do not directly read or write another service's storage
4. **Queue-first for async** — async operations use Cloudflare Queues, not polling
5. **Service tokens for auth** — service-to-service calls use short-lived service tokens, not user sessions

## Direct Service Communication Whitelist

The following pairs may communicate directly without going through edge-api:

| Caller | Callee | Protocol | Use Case |
|--------|--------|----------|----------|
| `scheduler-service` | `intake-service` | Queue | Scheduled job dispatch |
| `scheduler-service` | `decision-service` | Queue | Scheduled job dispatch |
| `decision-worker` | `decision-service` | Queue | Async execution |
| `intake-service` | `audit-service` | Queue | Audit event emission |
| `decision-service` | `result-service` | Queue | Result emission |
| `result-service` | `notification-service` | Queue | Notification dispatch |
| `audit-service` | `notification-service` | Queue | Alert dispatch |
| `edge-api` | `auth-service` | Internal HTTP | Session validation |
| `edge-api` | `billing-service` | Internal HTTP | Entitlement checks |
| `edge-api` | `intake-service` | HTTP/Queue | Upload processing |
| `edge-api` | `decision-service` | HTTP/Queue | Decision triggers |

## Queue Naming Convention

All queues follow the pattern: `::{service}::{event}`

Examples:
- `::decision-service::job-dispatched`
- `::intake-service::upload-received`
- `::audit-service::event-emitted`
- `::result-service::result-ready`
- `::notification-service::email-required`

## Forbidden Communication Patterns

### Services may NOT:
- Poll another service's storage directly (use queues or direct HTTP)
- Share a Cloudflare KV or R2 namespace with another service
- Call `notification-service` directly from `apps/` (must go through `result-service` or `audit-service`)
- Use WebSockets between services (use Queue + SSE)
- Bypass `packages/contracts/` for request/response schemas

### edge-api may NOT:
- Forward user requests directly to billing-service (must validate session via auth-service first)
- Store user data in its own KV namespace
- Act as a generic proxy to arbitrary services

## TypeScript Import Boundary Rules

These rules define which modules may import from which other modules at the source level. They complement the communication rules above by controlling direct package imports.

### Apps Import Rules
```
apps/* may import:
  ✓ packages/ui-shell/**
  ✓ packages/contracts/public/**
  ✓ packages/contracts/member/**
  ✓ packages/contracts/admin/**
  ✓ packages/shared/**
  ✓ packages/tenant-core/**
  ✓ services/edge-api (via fetch only, not direct import)

apps/* may NOT import:
  ✗ services/* (direct import — must use HTTP)
  ✗ packages/engine-core/**
  ✗ packages/audit-core/**
  ✗ packages/billing-core/**
  ✗ packages/auth-core/**
  ✗ infra/**
  ✗ observability/**
  ✗ governance/**
```

### Services Import Rules
```
services/* may import:
  ✓ packages/* (respective package)
  ✓ packages/shared/**
  ✓ packages/contracts/internal/**
  ✓ packages/contracts/protected/**
  ✓ services/* (own service only — for shared utilities, use packages)

services/* may NOT import:
  ✗ apps/**
  ✗ other services/* (must use HTTP via edge-api)
  ✗ packages/ui-shell/**
  ✗ infra/**
  ✗ observability/**
```

### Packages Import Rules
```
packages/contracts/* may import:
  ✓ packages/shared/types (no logic)

packages/shared/* may import:
  ✓ packages/shared/** (internal)

packages/ui-shell/* may NOT import:
  ✗ services/**
  ✗ infra/**

packages/engine-core/* may NOT import:
  ✗ apps/**
  ✗ services/**
  ✗ infra/**

packages/audit-core/* may NOT import:
  ✗ apps/**
  ✗ services/notification-service/**
  ✗ infra/**
```

## Circular Dependency Prevention

The following dependency cycles are strictly forbidden:

- `packages/engine-core` ↔ `packages/ontology`
- `packages/billing-core` ↔ `packages/auth-core`
- `packages/audit-core` ↔ `packages/tenant-core`
- `services/edge-api` ↔ `services/decision-service`

## Import Rule Enforcement

Import rules are enforced by:
1. ESLint rules configured in each workspace
2. TypeScript project references
3. Turborepo build order
4. Dev-agent boundary checks during code generation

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
