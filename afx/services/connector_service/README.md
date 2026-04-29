# Connector Service — S01

**Owns**: Connector registry, adapter capability, credential boundary, source snapshot, source visibility state, connector execution reliability, intake pipeline record.

## Stage Ownership

S01 — Intake Capture.

## Input Contracts

None (intake origin).

## Output Contracts

- `ConnectorRegistryEntry`
- `ConnectorAdapterCapability`
- `ConnectorCredentialBoundary`
- `SourceSnapshotContract`
- `Layer1SourceVisibilityState`
- `ConnectorExecutionReliabilityContract`
- `IntakePipelineRecord`

## Forbidden Responsibilities

- Must not diagnose
- Must not infer root cause
- Must not construct canonical KPI claims

## Fail-Closed Rules

- If connector credentials are invalid, emit `blocked` snapshot state
- If connector execution fails, emit `failed` snapshot state
- Do not silently default to `captured` on error

## Validation Requirements

- `snapshot_state` must be one of: `captured`, `captured_with_warning`, `partial`, `failed`, `blocked`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
