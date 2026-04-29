# S04 Lane Resolution Service — S04

**Owns**: Lane-only diagnostic ownership, dominant lane, competing lanes, excluded confounds, lane sufficiency, bounded lane trigger.

## Stage Ownership

S04 — L1.

## Input Contracts

- `KPIDescriptor`
- `KPIStatusSurface`

## Output Contracts

- `LaneResolution`

## Forbidden Responsibilities

- Must not use family as active runtime dimension
- Must not route by family
- Must not package by family
- Must not resolve diagnostic ownership by family

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
