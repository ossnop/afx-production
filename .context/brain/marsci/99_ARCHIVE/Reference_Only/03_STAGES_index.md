# ---
# id: archive_03_STAGES_index
# title: Stages — Knowledge Surface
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
uid: stages-index
title: Stages — Knowledge Surface
type: moc
status: canonical
tags: [moc, stages, diagnostic, workflow, knowledge]
---

# 03 · Stages

> 11-stage diagnostic pipeline from intake to dashboard output. Each stage has bounded responsibility, explicit input/output contracts, and fail-closed boundaries.

## Purpose

Each stage defines:
- What question it answers
- What evidence it is allowed to use
- What output it may produce
- What uncertainty must remain explicit
- What conditions block the next step

## 11-Stage Diagnostic Sequence (S00–S10)

| Stage | Name | Layer | Input | Output |
|-------|------|-------|-------|--------|
| **S00** | Intake Capture | L1 | Raw input, connector payload | intake_artifact, source_snapshot |
| **S01** | Normalize & Validate | L1 | S00 output | normalized_rows, data_quality_state |
| **S02** | KPI Construction | L1/L2 | S01 output | kpi_universe, metric_movements, formula_outputs |
| **S03** | Lane Resolution | L2 | S02 output | dominant_lane, lane_candidates, lane_sufficiency_state |
| **S04** | Signature & Pattern Resolution | L2 | S03 output | signature_candidate, pattern_candidate, pattern_audit |
| **S05** | RCA Core Construction | L2 | S03+S04 outputs | hypotheses (max 3), primary_hypothesis, contradiction_register |
| **S06** | Regime / Advanced Modeling | L3 | S05 output + config | regime_state, scenario_outputs, scenario_enabled |
| **S07** | Policy / Claim / Readiness | L4 | S01-S06 outputs | claim_posture, readiness_state, public_safe_allowed |
| **S08A** | Cross-Surface Reconciliation | L4 | S06+S07 outputs | cross_surface_contradiction_register, reconciled_conditions |
| **S08B** | Signature Output | L4 | S08A output | signature_output_object for S09 |
| **S09** | Readiness & Claims Gate | L4 | S07-S08B outputs | readiness_state, claim_posture, exposure_eligibility |
| **S10** | Dashboard Output Orchestration | L5 | All prior outputs | final_output_bundle, O1/O2/O3 layers |

## Stage Discipline Rules

- Each stage has one bounded job
- Each stage makes uncertainty explicit
- Each stage preserves causal direction
- Each stage respects lane purity
- Blocked reasoning must remain blocked
- Weak evidence must downgrade the claim, not disappear

## Critical Stage Constraints

### S03 — Lane-Only (FC-412)
S03 is lane-only. No family_key, family_resolution, or family-based logic permitted. FC-412 blocks any violation.

### S05 — Max 3 Hypotheses (FC-601/602/603)
S05 generates max 3 hypotheses. Every hypothesis needs:
- Evidence (FC-602 — hypothesis without evidence blocked)
- Uncertainty declaration (FC-603 — hypothesis without uncertainty blocked)

### S06 — L3 Phase-Frozen
L3 is phase-frozen unless allow_layer3_scenarios=true. When disabled:
- regime_state=frozen
- scenario_outputs=[]
- No scenario in O1 as live capability

### S08 — Cross-Surface Reconciliation (NOT Diagnose)
S08A is cross-surface reconciliation only. S08A must NOT diagnose. Cross-family and same-family are legacy-only in active architecture.

### S09 — Readiness Gate (NOT Packaging)
S09 is the readiness and claims gate. S09 must NOT diagnose. Packaging is S10 territory.

### S10 — Packaging Only (NOT Diagnose)
S10 packages only — must NOT diagnose. Any diagnosis attempted at S10 triggers FC-346 (package_blocked).

## Failure Code Series

All stage failures use FC-3xx series:

| Code | Stage | Description |
|------|-------|-------------|
| FC-301 | All | Required upstream output absent |
| FC-401 | S03/S04 | Intake/Lane artifact absent |
| FC-412 | S03 | family_key detected in lane-only stage |
| FC-601 | S05 | Hypothesis count exceeds 3 |
| FC-602 | S05 | Hypothesis without evidence |
| FC-603 | S05 | Hypothesis without uncertainty |
| FC-701–FC-707 | S07 | Regime/scenario failures |
| FC-901–FC-908 | S09 | Readiness/claim failures |
| FC-346 | S10 | Diagnosis attempted at packaging stage |

## Lane Model

The lane is the primary causal organizing unit throughout the engine:

| Lane | Description |
|------|-------------|
| creative | Ad creative quality, fatigue, refresh needs |
| signal | Intent signal, audience quality |
| audience | Audience targeting, size, overlap |
| placement | Where ads appear, format, position |
| auction | Bidding strategy, budget allocation |
| funnel | Conversion path, landing page |
| measurement | Tracking, attribution, data quality |

Family is NOT a diagnostic or routing dimension. S04 is lane-only.

## Stage Knowledge — Section Index

The stage knowledge domain is organized by functional section:

| Section | Topic | Key Files |
|---------|-------|-----------|
| **A** | Scope / Intake / Routing | [[./SCOPE_SYSTEM|Scope System]] |
| **B** | Signal Qualification | [[../04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION|Signal Qualification]] |
| **C** | Structural Diagnosis / Signature Matching | [[../04_KNOWLEDGE/signatures/_index|Signatures]] |
| **D** | Causal Interpretation / RCA / Action | [[../04_KNOWLEDGE/lanes/_index|Lanes]] |
| **E** | Governed Auto Description | [[../07_GOVERNANCE/Governed_Description|Governed Description]] |
| **F** | Public Projection / Internal Report | [[../06_OUTPUT/02_Public_Safe_Vocabulary/01_Public_Safe_Vocabulary|Public Safe Vocabulary]] |
| **G** | Optional Measurement Runtime | [[../04_KNOWLEDGE/measurement-runtime/MEASUREMENT_RUNTIME|Measurement Runtime]] |
| **L** | Cross-Bundle Traceability | [[../04_KNOWLEDGE/cross-bundle-traceability/CROSS_BUNDLE_TRACEABILITY|Cross-Bundle Traceability]] |

## Related

- [[../authority/04_STAGE_LOGIC_MASTER|Stage Logic Master]] — Authority for stage reasoning
- [[05_Formula_Registry/_index|Formula Registry]] — KPI formula definitions
- [[06_Diagnostic_Reasoning/_index|Diagnostic Reasoning]] — Lane resolution, hypothesis generation
- [[07_Policy_Governance/_index|Policy & Governance]] — Claim posture, output layers
- [[../02_ARCHITECTURE/RUNTIME_LIFECYCLE|Runtime Lifecycle]] — run_id, attempt, resume, supersession
- [[../02_ARCHITECTURE/ENGINE_CONTRACTS|Engine Contracts]] — EngineInput, EngineOutput, StageContext

## Related

- [[99_ARCHIVE/00_Archive_Index]]