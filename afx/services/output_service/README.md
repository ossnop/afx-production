# S10 Output Service — S10

**Owns**: Member-safe bundle, review-safe bundle, internal bundle, field suppression, projection audit, output delivery manifest, KPI status surface, dashboard package.

## Stage Ownership

S10 — L5.

## Input Contracts

- `MemberSafeBundle`
- `ReviewSafeBundle`
- `InternalBundle`
- `KPIStatusSurface`
- `DashboardPackage`

## Output Contracts

- `OutputDeliveryManifest`
- `FieldSuppressionRecord`
- `BoundaryNoteSurface`
- `ProjectionAudit`

## Forbidden Responsibilities

- Must not diagnose
- Must not infer root cause
- Must not create pattern identity
- Must not upgrade confidence
- Must not approve action
- Must not hide contradiction
- Must not hide boundary notes
- Must not expose internal-only fields

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
