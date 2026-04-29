# S02 Normalization Service — S02

**Owns**: Normalization, schema validation, data quality, normalized snapshot, freshness/completeness/time boundary, schema migration.

## Stage Ownership

S02 — L1.

## Input Contracts

- `SourceSnapshotContract`

## Output Contracts

- `NormalizedSnapshotContract`
- `FreshnessCompletenessTimeBoundary`
- `DataQualitySchemaState`
- `Layer1SchemaKPIRegistryBinding`
- `SchemaMigrationContract`

## Forbidden Responsibilities

- Must not classify root cause
- Must not promote KPI to canonical
- Must not generate output claims

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
