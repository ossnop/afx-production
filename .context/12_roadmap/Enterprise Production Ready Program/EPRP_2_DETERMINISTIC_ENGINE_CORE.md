---
title: EPRP-2 Deterministic Engine Core
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: engine-core-team
purpose: Build the deterministic local MarSci Engine core before SaaS integration
---

# EPRP-2 Deterministic Engine Core

## Objective

Implement the local deterministic engine runtime behind one public entrypoint:

```python
run_diagnostic(input: EngineInput) -> EngineOutput
```

## Inputs

- EPRP-1 contract inventory.
- `engine_runtime_spec_v_1.md`.
- Master source non-negotiable runtime rules.

## Runtime Scope

Build:

- `packages/engine-core`
- `packages/ontology`
- `packages/contracts` engine-facing types.
- local storage adapter for tests.
- S01-S10 runtime modules.
- Formula/stat kernel.
- Diagnostic reasoning modules.
- Dashboard package builder.
- O1/O2/O3 projection suppressor.
- deterministic config loader.
- feature flag evaluator.
- error/warning normalizer.
- engine version and artifact digest producer.

Do not build:

- Cloudflare services.
- Product UI.
- Product runtime AI.
- Layer 3 public/runtime exposure.

## Stage Requirements

| Stage | Required behavior |
|---|---|
| S01 | Capture source state and source snapshot |
| S02 | Normalize, validate, freshness/completeness check |
| S03 | Construct KPIs, formulas, movement, contribution |
| S04 | Resolve lane only |
| S05 | Resolve signature and pattern candidates |
| S06 | Generate max 3 causal hypotheses, contradictions, uncertainty |
| S07 | Stay disabled unless explicitly enabled |
| S08 | Resolve claim posture and readiness |
| S09 | Map governed action direction |
| S10 | Package outputs only, no diagnosis |

## Golden Tests

Minimum test pack:

- G01-G20 from the runtime spec.
- Stage unit tests for S01-S10.
- Determinism snapshot tests.
- Bad input fail-closed tests.
- Feature flag suppression tests.
- O1 leakage tests.
- schema contract tests.
- stage artifact validation tests.
- engine version compatibility tests.
- replay equivalence tests using local fixtures.
- regression corpus for stale, partial, permission-limited, and contradictory data.

## Required Invariants

- KPI symptom is never treated as cause.
- Cause hypothesis count is never above 3.
- Family is not an active reasoning dimension.
- S04 resolves lane only.
- S07 remains disabled unless explicitly enabled by approved feature flag.
- S10 only packages outputs and never creates new diagnostic truth.
- O1 never exposes proprietary formulas, thresholds, tenant IDs, workspace IDs, raw audit refs, or private paths.
- Same input, config, feature flags, and engine version produce the same output.
- Missing or insufficient evidence downgrades or blocks claims instead of filling gaps.

## Validation

```text
engine unit tests
stage tests
20 golden cases
determinism tests
O1/O2/O3 leakage tests
feature flag tests
schema contract tests
artifact validation tests
replay equivalence tests
static import boundary tests
```

## No-Gap Checklist

- Public engine entrypoint exists.
- S01-S10 modules exist.
- Stage input/output schemas exist.
- Stage handoff artifacts exist.
- Error, warning, and uncertainty records exist.
- Formula/stat kernel has unit tests.
- Hypothesis engine has contradiction tests.
- O1/O2/O3 projection suppressor has leakage tests.
- Feature flags cover disabled L3 and scenario behavior.
- Local replay fixtures prove deterministic output.
- Engine output includes version and artifact digest.
- No Cloudflare, UI, billing, or product deployment dependency is introduced.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- test report for S01-S10.
- G01-G20 result table.
- determinism run output.
- leakage test output.
- feature flag test output.
- engine artifact digest.
- unresolved engine risks.

## Exit Gate

EPRP-2 passes only when:

- `run_diagnostic` is stable.
- All 10 stages execute or fail closed.
- 20 golden cases pass.
- O1/O2/O3 separation is enforced.
- Same input, config, and engine version produce same output.
- Engine package can run locally without Cloudflare services.
- No product-facing output bypasses projection rules.

## Blocking Fail Codes

- `FAIL_CONTRACT_GAP`
- `FAIL_EXPOSURE_LEAK`
- `FAIL_REPLAY_GAP`
- `FAIL_SCOPE_DRIFT`

## Stop Condition

Stop if S10 creates new diagnostic truth or if family becomes an active reasoning dimension.
