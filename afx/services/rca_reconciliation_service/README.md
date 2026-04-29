# S06 Rca Reconciliation Service — S06

**Owns**: RCA hypothesis set, cause-mechanism-effect, reconciliation, contradiction register, ambiguity register, evidence panel.

## Stage Ownership

S06 — L2.

## Input Contracts

- `LaneResolution`
- `ClassifiedSignature`
- `KPIStatusSurface`

## Output Contracts

- `RCAHypothesisSet`
- `ContradictionRegister`
- `AmbiguityRegister`
- `EvidencePanel`

## Forbidden Responsibilities

- Must not hide contradictions
- Must not upgrade claim posture
- Must not bypass S08

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
