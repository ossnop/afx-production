---

uid: drift-register
title: Drift Register — Entitlement and Governance Changes
type: governance
status: canonical
layer: L0
tags: [drift, entitlement, governance, tier, recovery, change-log]
created: 2026-05-18
updated: 2026-05-18
secrecy: INTERNAL
---

# Drift Register — Entitlement and Governance Changes

> Records all material governance and entitlement changes that require audit tracking or re-validation.
> Every entry records what changed, why, and what downstream artifacts are affected.

---

## Active Entries

### DRIFT-2026-05-18-R01: Recovery Tier Entitlement Supplement

| Property | Value |
|---|---|
| **Drift ID** | DRIFT-2026-05-18-R01 |
| **Date** | 2026-05-18 |
| **Category** | Entitlement — tier-gated recovery access |
| **Severity** | governance |
| **Status** | active |

**What Changed:**

Installed canonical recovery tier entitlement supplement defining:
1. Recovery window taxonomy: W1 (24h Stabilize), W2 (7–14d Repair/Optimize), W3 (30d Structural Fix)
2. Member tier access rules: Free (no access), Lite (W3 only, low-intensity), Pro (W1/W2/W3), Govern (W1/W2/W3 full governed)
3. Runtime decision router with fail-closed states
4. Public-safe projection rules with phrase replacement table
5. S08 Recovery Action Direction stage

**Rationale:**

Existing vault had no formal recovery entitlement model. Recovery outputs were not gated by member tier. Lite members could potentially receive high-intensity recovery recommendations without structural-fix-only constraint. This supplement adds formal entitlement gates and explicit non-negotiable rules.

**Files Affected:**
- 04_KNOWLEDGE/recovery/RECOVERY_WINDOW_MODEL.md (created)
- 07_GOVERNANCE/entitlement/RECOVERY_TIER_ENTITLEMENT.md (created)
- 07_GOVERNANCE/contracts/recovery_tier_entitlement.yaml (created)
- 07_GOVERNANCE/projection/RECOVERY_PUBLIC_SAFE_PROJECTION.md (created)
- 03_STAGES/S08_STAGE_SPECIFICATION.md (created)
- _meta/FULL_LIST_INTEGRATION_MATRIX.md (updated)

**Constraints Established:**
1. Lite can access only W3_30d_structural_fix
2. Lite W3 output is low-intensity only
3. Lite cannot access W1_24h_stabilize
4. Lite cannot access W2_7_14d_repair_optimize
5. Pro can access W1/W2/W3 when evidence and readiness pass
6. Govern can access W1/W2/W3 with governed packaging when evidence and readiness pass
7. Every recovery output has claim boundary and validation path
8. No recovery output claims guaranteed lift, exact ROI, or proven root cause
9. No family dependency in active runtime
10. No HITL/human-review dependency in active runtime
11. S10 does not create diagnosis or recovery logic
12. SOURCE_MAPPING_MATRIX records every new imported source and target file

**Re-Validation Required:**
- Verify FULL_LIST_INTEGRATION_MATRIX entry is accurate
- Verify no forbidden active-runtime terms remain in new files
- Verify S08 stage spec correctly gates Lite to W3 only
- Verify S08 stage spec correctly enforces S10 packaging-only constraint

---

## DRIFT-2026-05-18-P0: AFX .context → marsci_vault P0 Migration

| Property | Value |
|---|---|
| **Drift ID** | DRIFT-2026-05-18-P0 |
| **Date** | 2026-05-18 |
| **Category** | Migration — P0 import from AFX `.context` |
| **Severity** | major |
| **Status** | active |

**What Changed:**

Migrated 23 P0 files from AFX `.context` into `marsci_vault`:

- 5 Brain method files: `Brain_SSOT_Spec_v1.md`, `Layer_Contracts_v1.md`, `Reasoning_Protocol_v1.md`, `Uncertainty_Rules_v1.md`, `Validation_Positioning_v1.md` → `00_BRAIN/`
- 6 Vault/schema/domain/translation files → `04_KNOWLEDGE/vault/`, `04_KNOWLEDGE/afx/`, `04_KNOWLEDGE/domain/`, `04_KNOWLEDGE/maps/`, `04_KNOWLEDGE/translations/`
- 6 Data chain files → `04_KNOWLEDGE/data/`, `04_KNOWLEDGE/formulas/`, `04_KNOWLEDGE/baseline/`
- 6 Contract files → `07_GOVERNANCE/contracts/`

**Sanitization Applied:**

- HITL / human-review terms: removed from `Brain_SSOT_Spec_v1.md`, `Layer_Contracts_v1.md`, `Uncertainty_Rules_v1.md`, `Validation_Positioning_v1.md`
- Family terms: replaced with `group` in `PAID_MEDIA_CAPABILITY_MODEL.md`, `DERIVATION_RULES.md`, `CONTRACT_STRATEGY.md`, `LAYER_2_OUTPUT_CONTRACTS.md`, `L1_TO_L2_HANDOFF_CONTRACT.md`
- Compound domain terms (`contract family`, `route family`, `artifact family`) preserved as domain vocabulary

**Files Created/Modified:**

- `_meta/SOURCE_MAPPING_MATRIX.md` (new)
- `_meta/FULL_LIST_INTEGRATION_MATRIX.md` (updated)
- `00_BRAIN/` (5 new files)
- `04_KNOWLEDGE/vault/Vault_Schema_v1.md` (new)
- `04_KNOWLEDGE/afx/AFX_Spec_v1.md` (new)
- `04_KNOWLEDGE/domain/MarSci_Domain_Spec_v1.md` (new)
- `04_KNOWLEDGE/maps/Component_Signature_Drift_KPI_Map_v1.md` (new)
- `04_KNOWLEDGE/translations/Brain_to_MarSci_Translation_v1.md` (new)
- `04_KNOWLEDGE/translations/Components_to_Operational_Ontology_Translation_v1.md` (new)
- `04_KNOWLEDGE/data/PAID_MEDIA_CAPABILITY_MODEL.md` (new)
- `04_KNOWLEDGE/data/OUTCOME_TRUTH_MODEL.md` (new)
- `04_KNOWLEDGE/data/DATA_READINESS_GATES.md` (new)
- `04_KNOWLEDGE/data/KPI_STATUS_MODEL.md` (new)
- `04_KNOWLEDGE/formulas/DERIVATION_RULES.md` (new)
- `04_KNOWLEDGE/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` (new)
- `07_GOVERNANCE/contracts/CONTRACT_STRATEGY.md` (new)
- `07_GOVERNANCE/contracts/LAYER_2_OUTPUT_CONTRACTS.md` (new)
- `07_GOVERNANCE/contracts/L1_TO_L2_HANDOFF_CONTRACT.md` (new)
- `07_GOVERNANCE/contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` (new)
- `07_GOVERNANCE/contracts/09_EXPORT_PROJECTION_CONTRACTS.md` (new)
- `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` (new)

**Re-Validation Required:**

- Verify all 23 files have valid frontmatter (`uid`, `title`, `type`, `status: active_canonical`)
- Verify no forbidden terms remain in active runtime in migrated files
- Verify P1/P2 migration plan documented

**Constraints Established:**

- No human_review / HITL / human-in-the-loop in active runtime of migrated files
- No family dependency in active runtime of migrated files
- All family terms replaced with `group` or preserved as compound domain vocabulary
- All new files marked `active_canonical` after sanitization validation
- `recovery_tier_entitlement.yaml` (pre-existing) contains `family` in explicit `forbidden_terms` block — acceptable as denylist reference

**Source:**

- `C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\afx\.context\` (AFX source root)
- `_meta/SOURCE_MAPPING_MATRIX.md` (migration log)
- `_meta/FULL_LIST_INTEGRATION_MATRIX.md` (integration tracker)

---

## Closed Entries

(None yet.)

---

## Category Key

| Code | Category |
|------|----------|
| R | Entitlement |
| G | Governance |
| A | Authority |
| S | Stage |
| P | Projection |
| O | Output |
| F | Formula |
| C | Confidence |
| D | Data |

---

## Severity Key

| Level | Meaning |
|-------|---------|
| critical | Affects public-safe output or violates core governance rule |
| major | Material change to stage contract, entitlement, or claim ceiling |
| minor | Documentation, formatting, or minor clarification |
| governance | Entitlement or policy change requiring audit trail |

---

## Source

- `recovery-tier-entitlement-supplement.md` (user-supplied canonical, 2026-05-18)
- `FULL_LIST_INTEGRATION_MATRIX.md` (updated)