# S09 Action Governance Service — S09

**Owns**: Action readiness, human review requirement, override control, recommendation permission, action safety.

## Stage Ownership

S09 — L4.

## Input Contracts

- `PolicyResolution`
- `ClaimPosture`
- `ActionReadinessRecord`

## Output Contracts

- `ActionReadinessRecord`
- `HumanReviewRequirement`
- `OverrideRecord`

## Forbidden Responsibilities

- Must not allow action without S08 claim boundary
- Must not allow no-claim override without governance trace

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
