# ---
# id: archive_RUNTIME_LIFECYCLE
# title: Runtime Lifecycle — run_id, attempt, resume, freshness, retention, supersession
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
uid: runtime-lifecycle
title: Runtime Lifecycle — run_id, attempt, resume, freshness, retention, supersession
type: architecture
status: canonical
tags: [run-id, attempt-id, resume, freshness, retention, supersession, lifecycle, contract]
---

# Runtime Lifecycle

## What It Is

The Runtime Lifecycle defines how a diagnostic run is born, tracked, resumed, retained, and superseded across the engine. It establishes the immutable contracts that govern run identity, stage handoff ordering, and audit event emission.

## How It Works

### run_id Generation and Lifecycle

**run_id format:** `run_<timestamp>_<nanoid>`

**Lifecycle states:**
- `created`: Run initiated, S01 not yet started
- `active`: Run in progress through stages
- `suspended`: Run paused awaiting external input or resume trigger
- `completed`: All stages finished successfully
- `failed`: Run blocked or failed with errors
- `superseded`: Run replaced by a newer run for the same scope

### Freshness Contract

| Data Type | Fresh | Stale | Blocked |
|-----------|-------|-------|---------|
| Raw spend/impressions | 72 hours | 7 days | 30 days |
| Conversions/revenue | 24 hours | 7 days | 14 days |
| Attribution data | 48 hours | 7 days | 14 days |
| External signals | 168 hours | 30 days | 90 days |

## Related

- [[./ENGINE_CONTRACTS|Engine Contracts]]
- [[../authority/08_RUNTIME_TRUTH_MAP|Runtime Truth Map]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]