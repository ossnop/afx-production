# S05 Signature Pattern Service — S05

**Owns**: Classified signature candidate, pattern naming, pattern audit, dynamic descriptive candidate, public-safe pattern projection candidate.

## Stage Ownership

S05 — L1.

## Input Contracts

- `LaneResolution`
- `KPIDescriptor`

## Output Contracts

- `ClassifiedSignature`
- `PatternNameOutput`
- `PatternAuditArtifact`
- `PatternOutputPolicy`
- `DynamicDescriptiveOutput`
- `ExplanationQualityScore`
- `DynamicDescriptiveAuditArtifact`

## Forbidden Responsibilities

- Must not skip audit
- Must not expose internal formula/thresholds publicly
- Must not package outward output directly

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
