# N/A Storage Service — N/A

**Owns**: Storage routing, retention/access policy, immutable snapshot, replay anchor, lineage reference.

## Stage Ownership

N/A — Infrastructure.

## Input Contracts

- `StorageRoutingRecord`
- `StorageRetentionAccessPolicy`

## Output Contracts

- `StorageRoutingRecord`
- `TenantIsolationRecord`
- `Layer1AuditReplayTraceability`

## Forbidden Responsibilities

- Must not store raw source truth only in cache/KV
- Must not skip tenant/workspace scope
- Must not skip replay-required refs

## Fail-Closed Rules

When data quality, boundary conditions, or policy gates are not met, this service must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

## Validation Requirements

- All contracts must import from `afx.contracts`
- `tenant_id` and `workspace_id` must be present in all output contracts
- `run_id` must be carried forward from orchestrator context
- `stage_id` must match the service's stage
