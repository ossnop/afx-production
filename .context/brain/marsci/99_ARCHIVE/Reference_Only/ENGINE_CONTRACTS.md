# ---
# id: archive_ENGINE_CONTRACTS
# title: Engine Contracts — Input, Output, StageContext, Storage
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
uid: engine-contracts
title: Engine Contracts — Input, Output, StageContext, Storage
type: architecture
status: canonical
tags: [engine-contracts, EngineInput, EngineOutput, StageContext, ErrorRecord, WarningRecord, FeatureFlags, StorageAdapter]
---

# Engine Contracts

## What It Is

Engine Contracts are the canonical schemas that define the public runtime API of the diagnostic engine. All external calls into the engine must use these contracts. The engine exposes exactly one stable public entrypoint: `run_diagnostic(input: EngineInput) -> EngineOutput`.

## How It Works

### EngineInput Contract

The `EngineInput` is the sole public entrypoint schema.

### EngineOutput Contract

The `EngineOutput` is the sole public output schema.

### StageContext Contract

Each stage receives a `StageContext` that carries the run state.

### StorageAdapter Interface

Storage boundaries:
| Store | Use | Must Not Be Used For |
|-------|-----|---------------------|
| File/local JSON | local engine runs, test artifacts | production audit truth |
| Database/D1/Postgres | normalized rows, result index, registry state | raw blob storage |
| Object storage/R2/S3 | raw payloads, snapshots, evidence, reports | fast mutable runtime state |
| KV/cache | runtime cache, pointers, feature flags | source or audit truth |
| Audit log | append-only events, policy decisions | user-facing display |

## Related

- [[./RUNTIME_LIFECYCLE|Runtime Lifecycle]]
- [[../authority/08_RUNTIME_TRUTH_MAP|Runtime Truth Map]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]