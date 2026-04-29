# Orchestrator

**Owns**: S01–S10 stage order, pipeline context carry-forward, stage handoff, fail-closed propagation.

## Stage Order

```
S01 → S02 → S03 → S04 → S05 → S06 → S07 → S08 → S09 → S10
```

## Context Carry-Forward

The orchestrator preserves these across all stages:

- `run_id`
- `tenant_id`
- `workspace_id`
- `audit_refs`
- `evidence_refs`
- `quality_stamp`
- `policy_effect`
- `boundary_notes`
- `fail_closed_state`

## Forbidden Responsibilities

- Must not perform diagnostic logic
- Must not bypass S08 policy readiness gate
- Must not bypass S09 for action-bearing output
- Must not bypass S10 governed packaging

## Fail-Closed Propagation

If any stage sets `fail_closed_state = True`, the orchestrator propagates fail-closed to all subsequent stages.

## Validation Requirements

- Stage order must be enforced
- All context fields must be carried forward
- `stage_outputs` dict must be populated for each completed stage
