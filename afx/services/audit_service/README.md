# N/A Audit Service — N/A

**Owns**: Append-only audit, audit durability, traceability, audit refs.

## Stage Ownership

N/A — Infrastructure.

## Input Contracts

None (intake origin for S01)

## Output Contracts

- `AuditRefContract`

## Forbidden Responsibilities

- Must not allow silent audit write failure
- Must not mark audit-ready without replay/integrity evidence

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
