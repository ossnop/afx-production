# N/A Governance Service — N/A

**Owns**: Vendor semantics, KPI promotion governance, drift governance, public-safe rules, RBAC, release gate, enterprise readiness.

## Stage Ownership

N/A — Infrastructure.

## Input Contracts

- `HITLReviewOutput`
- `VendorSemanticsRecord`

## Output Contracts

- `RBACAccessPolicy`
- `PublicSafePolicy`
- `DriftGovernanceDecision`
- `MasterLayerCIValidationGate`

## Forbidden Responsibilities

- Must not allow fully automatic canonical KPI promotion
- Must not let vendor semantics replace MarSci diagnostic interpretation
- Must not let MarSci reasoning replace vendor metric definitions
- Must not allow public-safe output to expose proprietary internals

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
