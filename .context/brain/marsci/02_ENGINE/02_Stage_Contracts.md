---

id: stage-contracts
title: "02 Stage Contracts"
type: engine
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - AFX-S00
  - AFX-S01
  - AFX-S02
  - AFX-S03
  - AFX-S04
  - AFX-S05
  - AFX-S06
  - AFX-S07
  - AFX-S08A
  - AFX-S08B
  - AFX-S09
  - AFX-S10
related:
  - 02_ENGINE/01_Runtime_Stages
  - 02_ENGINE/03_Diagnostic_Router
---

# 02 Stage Contracts — YAML Input/Output Per Stage

> Status: **active_canonical**
> Secrecy: INTERNAL
> Format: YAML
> Max lines: ~250

---

## S00 — Intake Capture

```yaml
s00_input_contract:
  required:
    - surface
    - metric
    - value
    - timestamp
  optional:
    - campaign_id
    - audience_segment
s00_output_contract:
  required:
    - stage: "S00"
    - status: complete|incomplete|failed
    - normalized_record
    - surface
    - metric
    - value
    - timestamp
    - data_freshness_ms
  optional:
    - validation_warnings[]
    - schema_version
```

---

## S01 — Normalize Validate

```yaml
s01_input_contract:
  required:
    - normalized_record  # from S00
s01_output_contract:
  required:
    - stage: "S01"
    - status: pass|fail|warning
    - validation_codes[]
    - measurement_valid: boolean
    - data_freshness_check: pass|fail
  optional:
    - missing_fields[]
    - freshness_ms
    - schema_version
```

---

## S02 — KPI Construction

```yaml
s02_input_contract:
  required:
    - validated_record  # from S01
s02_output_contract:
  required:
    - stage: "S02"
    - kpi_signals[]
    - movement_direction: up|down|flat
    - movement_magnitude: float
    - variance_vs_baseline: float
    - baseline_window
  optional:
    - decomposed_signals[]
    - attribution_path
    - schema_version
```

---

## S03 — Lane Resolution

```yaml
s03_input_contract:
  required:
    - kpi_signals[]  # from S02
s03_output_contract:
  required:
    - stage: "S03"
    - primary_lane: creative|signal|audience|placement|auction|funnel|measurement
    - lane_confidence: float  # 0.0–1.0
    - lane_candidates[]  # ranked alternatives
    - cause_lane: string
    - surface: string
  forbidden:
    - routing_key: "surface/group as routing key is forbidden; use explicit lane name"
  optional:
    - lane_evidence_strength: strong|acceptable|bounded|weak
    - alternative_lanes[]
    - schema_version
```

---

## S04 — Signature Pattern Resolution

```yaml
s04_input_contract:
  required:
    - primary_lane  # from S03
    - kpi_signals[]
s04_output_contract:
  required:
    - stage: "S04"
    - signature_candidate: string
    - winning_pattern_id: string|null
    - public_safe_pattern_name: string
    - selected_anchor: string
    - selected_behavior: string
    - pattern_confidence: float  # 0.0–1.0
  optional:
    - signature_band: high|medium|low|unknown
    - signature_boundary_note: string|null
    - schema_version
```

---

## S05 — RCA Core

```yaml
s05_input_contract:
  required:
    - winning_pattern_id  # from S04
    - selected_anchor
    - selected_behavior
    - primary_lane
s05_output_contract:
  required:
    - stage: "S05"
    - mechanism_result: resolved|UNRESOLVED
    - mechanism_id: string|null
    - cause_lane_result: resolved|Unknown
    - rca_state: claimable|bounded|review_required|no_claim|blocked
    - primary_hypothesis: object|null
    - hypotheses[]
  optional:
    - fix_playbook_result: resolved|UNRESOLVED
    - normalization_target_result: resolved|UNRESOLVED
    - follow_up_rule: string
    - schema_version
```

---

## S06 — Regime Scenario Boundary

```yaml
s06_input_contract:
  required:
    - winning_pattern_id  # from S04
    - selected_anchor  # from S04
    - selected_behavior  # from S04
    - mechanism_result  # from S05
    - rca_state  # from S05
s06_output_contract:
  required:
    - stage: "S06"
    - regime_indicator: stable|transitioning|volatile|unknown
    - scenario_boundary_flag: boundary_detected|no_boundary|ambiguous
    - stability_state: high|medium|low|cannot_assess
    - regime_context: object
  optional:
    - boundary_transition_type: string|null
    - regime_confidence: float  # 0.0–1.0
    - schema_version
```

---

## S07 — Policy Claim Readiness

```yaml
s07_input_contract:
  required:
    - rca_state  # from S05
    - mechanism_result
    - measurement_maturity
s07_output_contract:
  required:
    - stage: "S07"
    - readiness_state: ready|ready_with_boundary|review_required|internal_only|blocked
    - claim_posture: full_claim|bounded|no_claim|internal_only|blocked
    - public_safe_allowed: boolean
    - measurement_maturity: traffic_only|engagement_partial|engagement_valid|purchase_partial|purchase_valid|customer_valid|measurement_bounded|not_applicable
  optional:
    - claim_ceiling: string
    - boundary_notes[]
    - schema_version
```

---

## S08A — Cross Surface Reconciliation

```yaml
s08a_input_contract:
  required:
    - diagnostic_results[]  # from multiple surfaces
    - surface_ids[]
s08a_output_contract:
  required:
    - stage: "S08A"
    - reconciliation_status: consistent|inconsistent|partial|no_signal
    - cross_surface_claims[]
    - surface_level_diagnostics[]
  forbidden:
    - cross_surface_routing: true
    - unified_diagnostic_claim_without_reconciliation: true
  optional:
    - contradiction_detected: boolean
    - reconciliation_notes[]
    - schema_version
```

---

## S08B — Signature Output

```yaml
s08b_input_contract:
  required:
    - cross_surface_claims[]  # from S08A
    - surface_level_diagnostics[]  # from S08A
    - claim_posture  # from S07
    - public_safe_allowed  # from S07
s08b_output_contract:
  required:
    - stage: "S08B"
    - signature_bundle: object
    - public_safe_pattern_name: string
    - exposure_ready: boolean
    - bundle_integrity_check: pass|fail
  forbidden:
    - cross_domain_unified_claim: true  # must pass through S08A reconciliation first
  optional:
    - signature_band: high|medium|low|unknown
    - public_safe_vocabulary_compliance: boolean
    - schema_version
```

---

## S09 — Governed Packaging Exposure Gate

```yaml
s09_input_contract:
  required:
    - signature_bundle  # from S08B
    - exposure_ready  # from S08B
    - claim_posture  # from S07
    - public_safe_allowed  # from S07
    - output_layer_target: O1_member_safe|O2_review_safe|O3_internal
s09_output_contract:
  required:
    - stage: "S09"
    - exposure_decision: approved|redacted|suppressed|internal_only
    - secrecy_classification: public|member|admin|internal
    - output_layer: O1_member_safe|O2_review_safe|O3_internal
    - entitlement_verified: boolean
    - audit_ref: string
  forbidden:
    - exposure_without_entitlement: true
    - fabricate_source_gap_fields: true
  optional:
    - exposure_notes[]
    - suppressed_fields[]
    - schema_version
```

---

## S10 — Output Orchestration

```yaml
s10_input_contract:
  required:
    - governed_output  # from S09 (not recovery_output)
    - claim_posture  # from S07
    - public_safe_allowed
    - output_layer_target: O1_member_safe|O2_review_safe|O3_internal
s10_output_contract:
  required:
    - stage: "S10"
    - projected_output: object
    - output_layer: O1_member_safe|O2_review_safe|O3_internal
    - exposure_policy: public|member|admin|internal
    - bundle_exposure_policy: string
  forbidden:
    - new_diagnostic_claims: true
    - new_recovery_logic: true
    - fabricate_source_gap_fields: true
  optional:
    - sanitized_content: object
    - vocabulary_check: pass|fail
    - schema_version
```

---

## Related

- [[02_ENGINE/01_Runtime_Stages]] — Stage descriptions and forbids
- [[02_ENGINE/03_Diagnostic_Router]] — Routing logic