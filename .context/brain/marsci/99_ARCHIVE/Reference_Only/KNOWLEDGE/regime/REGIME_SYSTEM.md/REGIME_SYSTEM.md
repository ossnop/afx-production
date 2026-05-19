---

uid: regime-system
title: Regime System — Detection, State, and Scenario Boundaries
type: knowledge
status: canonical
tags: [regime, regime-detection, platform-shift, external-shock, measurement-shift, scenario]
secrecy: INTERNAL
---

# Regime System

## What It Is

The Regime System detects and classifies the operating environment in which the current diagnostic run is occurring. It distinguishes between stable baseline conditions and abnormal conditions that require different diagnostic logic, modified claim boundaries, or scenario output suppression.

## How It Works

### regime_types

Five regime types are defined:

| Regime Type | Description | Diagnostic Implication |
|-------------|-------------|----------------------|
| `baseline` | Normal stable operating conditions | Standard diagnostic logic applies |
| `platform_shift` | Platform changed an algorithm, auction, or product | Downgrade confidence; require adaptation |
| `external_shock` | External event (holiday, crisis, competitor) affects metrics | Preserve anomaly detection; limit causal claims |
| `measurement_shift` | Attribution model, tracking, or pixel changed | Cap revenue/conversion claims; require measurement boundary |
| `unknown` | Cannot determine regime from available signals | Treat as baseline with reduced confidence |
| `frozen` | L3 not activated; regime system not operational | No scenario outputs; regime state = frozen |

### regime_detection_logic

The regime detection engine evaluates multiple signals:

**Platform shift detection:**
- Platform announces a policy change (manual feed)
- Auction behavior metrics diverge from historical pattern
- Bid suggestions change without budget change
- Impression share drops without CPC rise

**External shock detection:**
- Traffic/conversions spike outside normal pattern
- External event date matches observed anomaly
- Competitive activity changes dramatically
- Economic or news event correlates with metric change

**Measurement shift detection:**
- Attribution window changes
- Conversion pixel or SDK changes
- View-through attribution window modifies
- CRM integration point changes

**Detection output:**
```yaml
regime_detection:
  regime_type: baseline | platform_shift | external_shock | measurement_shift | unknown
  confidence: float                    # 0..1
  evidence: [string]                   # Observable signals
  detection_method: automated | manual | hybrid
  regime_transition_date: date | null
  notes: string | null
```

### regime_state_effects

Regime state affects downstream stages:

**When regime_type = platform_shift:**
- S04 lane resolution: Downgrade confidence for affected platforms
- S05 signature matching: Exclude pre-shift signature candidates
- S06 RCA: Limit causal claims to within-platform only
- S08 claim posture: Cap at bounded
- S10 output: Add platform_shift boundary note

**When regime_type = external_shock:**
- S06 RCA: Preserve anomaly hypotheses; limit causal attribution
- S07 scenario: Suppress projection outputs
- S08 claim posture: Cap at bounded or review_required
- S10 output: Add external_event boundary note

**When regime_type = measurement_shift:**
- S03 KPI construction: Flag affected metrics
- S06 RCA: Cap conversion/revenue claims
- S08 claim posture: Cap at bounded
- S10 output: Add attribution_boundary note

**When regime_type = unknown:**
- S06 RCA: Preserve uncertainty; require explicit declaration
- S08 claim posture: Require boundary notes
- S10 output: Add regime_uncertain boundary note

**When regime_type = frozen:**
- S07 outputs only regime_state = frozen
- No scenario_outputs emitted
- scenario_boundary_note: "L3 phase-frozen"
- Standard diagnostic flow continues without L3

### scenario_outputs

When L3 is enabled (`allow_layer3_scenarios=true`), scenario_outputs are computed:

**Scenario types:**
| Scenario | Description |
|----------|-------------|
| no_fix_projection | Projected outcome without intervention |
| if_follow_projection | Projected outcome if recommended action is taken |
| budget_shift_projection | Impact of budget reallocation |
| what_if_scenario | Hypothetical intervention scenarios |

**Scenario output schema:**
```yaml
scenario_outputs:
  - scenario_id: string
    scenario_type: no_fix | if_follow | budget_shift | what_if
    description: string
    assumption_notes: [string]
    projected_metrics:
      - metric_id: string
        current_value: number
        projected_value: number
        confidence_interval: [number, number]
    confidence: float
    boundary_notes: [string]
    validity_window:
      start: date
      end: date
```

**When L3 disabled:**
- scenario_outputs: []
- scenario_enabled: false
- scenario_boundary_note: "L3 scenarios are not enabled for this run"

### scenario_boundary_note

The `scenario_boundary_note` is required when L3 is disabled or scenarios cannot be produced:

**Standard boundary note templates:**

When frozen:
```
L3 phase-frozen. Scenario outputs are not available in the current product tier.
```

When insufficient_history:
```
Scenario projection requires at least 90 days of comparable historical data. Insufficient history available.
```

When assumptions_missing:
```
Scenario projection requires assumption inputs (budget, timeline, expected lift). Not provided.
```

When regime=external_shock:
```
Scenario projections suppressed due to external shock detected. External events create high projection uncertainty.
```

### phase-frozen_enforcement_rules

L3 is phase-frozen by default. Phase-frozen enforcement:

**Rule 1:** `allow_layer3_scenarios=false` by default
- No scenario outputs in O1 as live capability
- scenario_outputs must be empty array

**Rule 2:** Even when enabled, scenarios require:
- 90+ days of comparable historical data
- Stable attribution model
- No active measurement_shift regime
- Explicit user consent for scenario exposure

**Rule 3:** Scenario outputs are always O3 (internal) unless:
- User has Enterprise plan
- allow_layer3_scenarios explicitly enabled
- User has explicitly accepted scenario disclaimer

**Rule 4:** Scenario projections must carry assumption_notes
- No projection without stated assumptions
- No projection with unknown regime type

## Related

- [[03_STAGES/S07_STAGE_SPECIFICATION|Stage S07 Specification]]
- [[./regime/REGIME_SYSTEM|Regime System]]