---
title: EPRP-1 Folder and Contract Lock
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: architecture-authority
purpose: Lock target folder structure and extract implementation contracts before code generation
---

# EPRP-1 Folder and Contract Lock

## Objective

Freeze the production folder topology and extract buildable contracts before creating runtime code.

## Inputs

- EPRP-0 outputs.
- `governance/architecture/SAAS_ENTERPRISE_STRUCTURE.md`
- `governance/security/classification/DATA_CLASSIFICATION_MATRIX.yaml`
- `governance/security/classification/SURFACE_EXPOSURE_MATRIX.yaml`
- `governance/security/classification/PROJECTION_RULES.md`
- `engine_runtime_spec_v_1.md`

## Locked Target Folders

```text
apps/public-web
apps/member-app
apps/admin-app
services/edge-api
services/auth-service
services/billing-service
services/intake-service
services/decision-service
services/decision-worker
services/result-service
services/audit-service
services/notification-service
services/scheduler-service
packages/contracts
packages/shared
packages/ui-shell
packages/tenant-core
packages/workspace-core
packages/auth-core
packages/billing-core
packages/intake-core
packages/ontology
packages/engine-core
packages/results-core
packages/audit-core
packages/security-core
infra/cloudflare
observability
```

## Contract Inventory

Minimum contracts to extract:

- `EngineInput`
- `EngineOutput`
- `StageContext`
- `EngineConfig`
- `EngineVersion`
- `FeatureFlagState`
- `ErrorRecord`
- `WarningRecord`
- `ArtifactRef`
- `ConnectorInput`
- `NormalizedRow`
- `SourceSnapshot`
- `NormalizedSnapshot`
- `StorageAdapter`
- `TenantContext`
- `WorkspaceContext`
- `EntitlementContext`
- `AuditEvent`
- `ReplayAnchor`
- `ProjectionRequest`
- `ProjectionResponse`
- S01-S10 stage input/output models.
- `DashboardPackage`
- O1/O2/O3 projection contracts.
- Queue message schemas.
- Storage artifact schemas.
- Cloudflare binding schemas.
- API request/response envelopes.
- Error and retry policy contracts.
- Versioning and backward compatibility policy.

## Folder Ownership

| Folder | Owner | Deployability |
|---|---|---|
| `apps/**` | Platform frontend | Cloudflare Pages only after approval |
| `services/**` | Service owners | Cloudflare Workers only after approval |
| `packages/**` | Package owners | Non-deployable libraries |
| `infra/**` | Infrastructure | Non-runtime deploy definitions |
| `observability/**` | Platform ops | Monitoring definitions |
| `governance/**` | Authority owners | Not product runtime |

## Validation

- Every folder has owner, classification, and deployability.
- Every runtime contract has source reference.
- Every public/member-facing contract has O1/O2/O3 exposure classification.
- No O1 contract exposes internal formulas, thresholds, tenant IDs, workspace IDs, raw audit refs, or private source paths.
- Every persistent record contract has tenant and workspace fields or documented reason why not applicable.
- Every queue message has producer, consumer, retry, dead-letter, idempotency, and audit behavior.
- Every Cloudflare binding has environment-specific name and owner.
- Every API contract has versioning and deprecation policy.
- Every package boundary says whether it can import runtime, storage, Cloudflare, or UI code.

## No-Gap Checklist

- Folder topology locked.
- Folder owners locked.
- Deployment target per folder locked.
- L0-L5 classification per folder locked.
- O1/O2/O3 classification per public contract locked.
- Contract inventory includes engine, data, service, product, billing, audit, replay, and deployment contracts.
- Package dependency rules exist.
- API versioning rules exist.
- Migration policy exists for D1, Durable Objects, queues, and storage schemas.
- EPRP-2 through EPRP-7 know which contracts they consume.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- folder map.
- contract inventory.
- package dependency rule file.
- exposure classification table.
- binding manifest draft.
- migration policy draft.
- validation command output.
- pass/fail decision.

## Exit Gate

EPRP-1 passes only when:

- Folder map is approved.
- Contract inventory is complete enough for code generation.
- Cloudflare deploy units are mapped without creating deployable resources.
- Runtime creation can proceed in a controlled order.
- Every downstream phase has no unknown contract dependency.
- Folder creation authorization is explicit and scoped.

## Blocking Fail Codes

- `FAIL_CONTRACT_GAP`
- `FAIL_EXPOSURE_LEAK`
- `FAIL_CLOUDFLARE_BINDING`
- `FAIL_SCOPE_DRIFT`

## Stop Condition

Stop if a folder lacks an owner or exposure classification.
