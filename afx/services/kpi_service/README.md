# S03 Kpi Service — S03

**Owns**: KPI descriptor, KPI construction, KPI formula registry, KPI dependency graph, KPI lifecycle state, lane scoring input, measurement maturity assignment.

## Stage Ownership

S03 — L1.

## Input Contracts

- `NormalizedSnapshotContract`
- `KPIDescriptor`

## Output Contracts

- `KPIDescriptor`
- `KPIStatusSurface`
- `KPILifecycleState`
- `PromotionScorecard`
- `KPIDirectionRecord`
- `KPIChainDisplay`

## Forbidden Responsibilities

- Must not approve canonical promotion without governance
- Must not bypass S08 claim posture
- Must not package output

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
