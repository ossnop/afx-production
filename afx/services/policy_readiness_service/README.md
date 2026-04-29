# S08 Policy Readiness Service — S08

**Owns**: Policy resolution, claim posture, readiness state, public-safe permission, review-safe/internal-only boundary, fail-closed decision, measurement maturity claim ceiling, source visibility boundary.

## Stage Ownership

S08 — L4.

## Input Contracts

- `RCAHypothesisSet`
- `ScenarioProjectionArtifact`
- `ClassifiedSignature`

## Output Contracts

- `PolicyResolution`
- `ClaimPosture`
- `ReadinessStateRecord`
- `FailClosedDecision`
- `PublicSafePolicy`
- `VendorDriftWatchEvent`
- `DriftGovernanceDecision`
- `ExplanationEvaluationRecord`

## Forbidden Responsibilities

- Must not create new diagnostic evidence
- Must not invent root cause
- Must not suppress required boundary notes

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
