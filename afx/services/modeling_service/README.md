# S07 Modeling Service — S07

**Owns**: Frozen target-state projection contracts, scenario boundary. L3 is frozen target-state only — product_runtime_enabled = False by default.

## Stage Ownership

S07 — L3.

## Input Contracts

- `RCAHypothesisSet`
- `LaneResolution`

## Output Contracts

- `ScenarioProjectionArtifact`
- `ProjectionAssumptionRecord`
- `ProjectionConfidenceRecord`
- `AdvancedModelBoundaryNote`
- `FrozenModelingBoundary`

## Forbidden Responsibilities

- Must not expose forecasting as live product capability
- Must not produce budget optimization claims

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
