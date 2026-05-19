---

uid: signal-qualification-system
title: Signal Qualification System — Metric Batch Qualification
type: knowledge
status: canonical
tags: [signal, qualification, baseline, volatility, anomaly, persistence, semantic-gate]
secrecy: INTERNAL
---

# Signal Qualification System

## What It Is

The Signal Qualification System is the quality gate that determines which KPI metrics carry sufficient identity to participate in diagnostic reasoning. Metrics that do not meet minimum identity thresholds are marked unresolved and excluded from the qualified metric set used downstream.

## How It Works

### signal_qualification_flow

The `signal_qualification_flow` is the complete end-to-end pipeline that takes raw KPI metrics and produces a `qualified_metric_set`.

**Complete flow:**
1. Receive batch of internal metrics with directional signals
2. Run `internal_batch_validator` to enforce structural requirements
3. Apply `metric_ordering` to establish diagnostic priority
4. Qualify each metric through four parallel resolvers:
   - `baseline_resolver` / `baseline_engine`
   - `volatility_resolver` / `volatility_engine`
   - `anomaly_resolver` / `anomaly_engine`
   - `persistence_resolver` / `persistence_engine`
5. Apply `semantic_gate` to produce PASS/WARN/BLOCKED verdict per metric
6. Assemble results into `qualified_metric_set`
7. Emit `trace_metadata` with `unresolved_flags` propagated

### qualify_internal_metric_batch

`qualify_internal_metric_batch` processes a batch of metrics through the qualification pipeline.

**Input:** Array of metric records with direction and current/previous values

**Output:** Structured qualification results containing:
- `semantic_results`: PASS/WARN/BLOCKED for each metric
- `baseline_results`: explicit unresolved when history insufficient
- `volatility_results`: explicit unresolved when stability_band=unknown
- `anomaly_results`: explicit unresolved when insufficient_evidence
- `persistence_results`: explicit unresolved when insufficient_history

### semantic_gate

The `semantic_gate` applies PASS/WARN/BLOCKED semantics to each metric based on all resolver outputs:

| Gate Output | Meaning |
|-------------|---------|
| PASS | All required identity signals present and stable |
| WARN | One or more identity signals are marginal; proceed with boundary note |
| BLOCKED | Insufficient identity for diagnostic use; metric excluded from qualified set |

**Decision rules:**
- PASS: all four resolvers report stable
- WARN: any resolver reports marginal
- BLOCKED: any resolver reports insufficient_evidence OR explicit unresolved

### Resolver Engines

#### baseline_resolver / baseline_engine

`baseline_engine` establishes whether a stable baseline exists for each metric.

**Resolution states:**
- `stable`: baseline confirmed with sufficient history (>30 days comparable)
- `marginal`: baseline exists but with limited history
- `explicit_unresolved`: history insufficient — returns explicit unresolved rather than fabricating baseline

The engine does not fabricate a baseline when history is insufficient.

#### volatility_resolver / volatility_engine

`volatility_engine` measures the stability band of the metric.

**Resolution states:**
- `stable`: volatility within expected range
- `marginal`: volatility near boundary
- `explicit_unresolved`: stability_band=unknown — returns explicit unresolved

The engine does not compute a stability band from insufficient data.

#### anomaly_resolver / anomaly_engine

`anomaly_engine` detects whether the current signal represents an anomaly.

**Resolution states:**
- `confirmed`: anomaly detected with sufficient evidence
- `potential`: anomaly signal present but insufficient_evidence for confirmation
- `explicit_unresolved`: insufficient_evidence — returns explicit unresolved

#### persistence_resolver / persistence_engine

`persistence_engine` measures whether the observed change is persistent or transient.

**Resolution states:**
- `persistent`: change sustained over comparable periods
- `tentative`: change present but insufficient_history for confirmation
- `explicit_unresolved`: insufficient_history — returns explicit unresolved

### qualified_metric_set

The `qualified_metric_set` is the output artifact containing only metrics that have passed minimum identity requirements.

**Inclusion rule:** A metric is included only when:
- semantic_gate returns PASS or WARN (not BLOCKED)
- At least three of four resolvers report stable or marginal
- trace_metadata shows no unresolved_flags

**Output structure:**
```yaml
qualified_metric_set:
  - metric_id: string
    qualification_state: pass | warn
    baseline_state: stable | marginal | unresolved
    volatility_state: stable | marginal | unresolved
    anomaly_state: confirmed | potential | unresolved
    persistence_state: persistent | tentative | unresolved
    trace_metadata:
      unresolved_flags: []
      qualifier_version: string
      run_id: string
```

### Trace Metadata Propagation

The `trace_metadata` carries qualification state through the pipeline:

```yaml
trace_metadata:
  unresolved_flags:          # List of metrics with explicit unresolved
    - metric_id: string
      reason: insufficient_history | stability_band_unknown | insufficient_evidence | history_insufficient
  qualifier_version: string  # Version of qualification engine
  run_id: string            # Links to run context
  history_dependency:       # Per-metric history availability
    metric_id:
      history_window_days: number
      history_adequate: boolean
```

### history_by_kpi Dependency

The signal qualification system depends on `history_by_kpi` for baseline resolution.

**Dependency requirements:**
- Each KPI requires sufficient historical data for baseline comparison
- Minimum history requirements vary by metric class:
  - Raw KPIs: 30 days comparable window
  - Derived KPIs: 14 days with stable formula
  - Rate/ratio KPIs: 21 days with stable denominator
- When history_by_kpi is insufficient, resolvers return explicit unresolved

## Related

- [[../formulas/FORMULA_KERNEL|Formula Kernel]]
- [[./signal-qualification/SIGNAL_QUALIFICATION|Signal Qualification Flow]]