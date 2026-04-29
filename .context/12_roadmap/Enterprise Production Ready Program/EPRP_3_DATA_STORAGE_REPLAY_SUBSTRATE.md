---
title: EPRP-3 Data Storage and Replay Substrate
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: data-platform-team
purpose: Build production-clean L1 data, storage, tenant, lineage, and replay substrate
---

# EPRP-3 Data Storage and Replay Substrate

## Objective

Implement the L1 substrate required before trustworthy diagnosis, claims, audit, or replay.

## Inputs

- EPRP-2 engine contracts.
- Master source Layer 1 contracts.
- `governance/cloudflare/R2_USAGE_POLICY.md`
- `governance/cloudflare/QUEUE_TO_SERVICE_MATRIX.yaml`
- `governance/security/access/TENANT_ISOLATION_ENFORCEMENT.md`

## Deliverables

- `packages/intake-core`
- `packages/workspace-core`
- `packages/tenant-core`
- `packages/audit-core`
- Connector registry.
- CSV and JSON adapters first.
- Source snapshot contract.
- Normalized snapshot contract.
- Storage routing record.
- Lineage refs.
- Replay anchors.
- Tenant isolation record.
- Audit event producer contract.
- Retention and deletion policy implementation contract.
- Idempotency key strategy.
- Data quality report contract.
- Permission-limited source state contract.

## Storage Topology

| Storage | Responsibility |
|---|---|
| R2 | raw payloads, source snapshots, evidence blobs, output artifacts |
| D1 | normalized rows, KPI records, registries, result records |
| KV | fast state and pointers only |
| Queues | async handoff, retries, DLQs |
| Durable Objects | run coordination, locks, idempotent state |
| Audit log | append-only governance and replay record |

## Required Fail-Closed Rules

- Permission-limited source is not zero data.
- Stale source cannot support current claim.
- Missing schema blocks production-ready KPI intelligence claim.
- Cross-tenant query risk blocks member-safe output.
- Broken lineage blocks audit-ready claim.
- Missing replay anchor blocks audit-ready claim.
- Missing workspace context blocks all persistent writes.
- Storage routing ambiguity blocks ingestion.
- Deletion request with unresolved legal hold blocks destructive deletion and records the hold.

## Validation

```text
connector contract tests
schema validation tests
source snapshot tests
normalized snapshot tests
tenant/workspace isolation tests
lineage and replay tests
audit write tests
retention and deletion tests
idempotency tests
storage routing tests
permission-limited source tests
```

## No-Gap Checklist

- Connector registry exists.
- CSV and JSON adapters exist.
- Source snapshot and normalized snapshot contracts exist.
- Tenant and workspace context are mandatory on persistent records.
- R2, D1, KV, Queue, DO, and audit responsibilities are separated.
- Retention policy exists.
- Deletion workflow exists.
- Legal hold behavior exists.
- Replay anchors exist for every engine run.
- Audit event producer exists for every stage handoff.
- Permission-limited, stale, missing, and partial sources are distinct states.
- Idempotency and retry behavior are defined.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- connector contract test output.
- schema validation output.
- tenant isolation test output.
- replay proof.
- audit write proof.
- retention/deletion test output.
- storage routing manifest.
- unresolved data risks.

## Exit Gate

EPRP-3 passes only when:

- Source snapshots and normalized snapshots exist.
- R2/D1/KV responsibilities are separated.
- Replay anchors are persisted.
- Tenant and workspace scope are enforced on every persistent record.
- Audit refs are produced for every stage handoff.
- Retention and deletion behavior are tested.
- Permission-limited sources cannot be misread as zero values.
- Idempotency prevents duplicate run or duplicate audit corruption.

## Blocking Fail Codes

- `FAIL_TENANT_SCOPE`
- `FAIL_REPLAY_GAP`
- `FAIL_CONTRACT_GAP`
- `FAIL_SECRET_EXPOSURE`

## Stop Condition

Stop if KV is used as source truth or audit truth.
