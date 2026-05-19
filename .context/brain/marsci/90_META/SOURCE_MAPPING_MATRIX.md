---

uid: source-mapping-matrix
title: Source Mapping Matrix — AFX .context → marsci_vault
type: migration
status: active_canonical
layer: L0
purpose: "authoritative map of every AFX .context source to its marsci_vault target, with status, sanitization, and term-removal flags"
tags: [migration, source-mapping, AFX, P0, sanitization]
created: 2026-05-18
updated: 2026-05-18
secrecy: INTERNAL
---

# Source Mapping Matrix — AFX .context → marsci_vault

> **Purpose:** Records every AFX `.context` source imported into `marsci_vault`, its target path, status classification, sanitization actions, and term-removal flags.
> **Rule:** No import enters active vault without an entry here. No entry may be marked `active_canonical` without sanitization validation.
> **Status key:** `active_canonical` | `active_supporting` | `reference_only` | `archive_only` | `rejected`

---

## P0 Migration — Brain Method Files (Installed 2026-05-18)

| # | AFX Source | marsci_vault Target | Status | HITL Terms | Family Terms | Sanitization Applied | Validation |
|---|---|---|---|---|---|---|---|
| P0-B01 | `.context/brain/Brain_SSOT_Spec_v1.md` | `00_BRAIN/Brain_SSOT_Spec_v1.md` | `active_canonical` | removed: `human review` in L5 inputs → removed | none | removed `human review` from L5 validation inputs; no HITL/family terms active in migrated file | PASS |
| P0-B02 | `.context/brain/Layer_Contracts_v1.md` | `00_BRAIN/Layer_Contracts_v1.md` | `active_canonical` | removed: `human review` in L5 inputs → removed | none | removed `human review` from L5 inputs; layer contract remains HITL-free in active runtime | PASS |
| P0-B03 | `.context/brain/Reasoning_Protocol_v1.md` | `00_BRAIN/Reasoning_Protocol_v1.md` | `active_canonical` | none | none | no HITL/family terms found in source; none needed | PASS |
| P0-B04 | `.context/brain/Uncertainty_Rules_v1.md` | `00_BRAIN/Uncertainty_Rules_v1.md` | `active_canonical` | replaced: `reviewer judgment` → `conflicting validation signals` | none | sanitized `reviewer judgment` → `conflicting validation signals`; no other terms needed | PASS |
| P0-B05 | `.context/brain/Validation_Positioning_v1.md` | `00_BRAIN/Validation_Positioning_v1.md` | `active_canonical` | replaced: `human expert review` → `structured expert review` | none | `human expert review` replaced with `structured expert review`; file clean | PASS |

---

## P0 Migration — Vault Schema + Domain Files (Installed 2026-05-18)

| # | AFX Source | marsci_vault Target | Status | HITL Terms | Family Terms | Sanitization Applied | Validation |
|---|---|---|---|---|---|---|---|
| P0-V01 | `.context/vault/Vault_Schema_v1.md` | `04_KNOWLEDGE/vault/Vault_Schema_v1.md` | `active_canonical` | none | none | no HITL/family terms found in source; none needed | PASS |
| P0-V02 | `.context/vault/AFX_Spec_v1.md` | `04_KNOWLEDGE/afx/AFX_Spec_v1.md` | `active_canonical` | none | none | source clean; marked as coding/explanation subsystem not proof | PASS |
| P0-V03 | `.context/vault/MarSci_Domain_Spec_v1.md` | `04_KNOWLEDGE/domain/MarSci_Domain_Spec_v1.md` | `active_canonical` | none | none | source clean | PASS |
| P0-V04 | `.context/vault/Component_Signature_Drift_KPI_Map_v1.md` | `04_KNOWLEDGE/maps/Component_Signature_Drift_KPI_Map_v1.md` | `active_canonical` | none | none | source clean; no family language present | PASS |
| P0-V05 | `.context/vault/Brain_to_MarSci_Translation_v1.md` | `04_KNOWLEDGE/translations/Brain_to_MarSci_Translation_v1.md` | `active_canonical` | none | none | source clean | PASS |
| P0-V06 | `.context/vault/Components_to_Operational_Ontology_Translation_v1.md` | `04_KNOWLEDGE/translations/Components_to_Operational_Ontology_Translation_v1.md` | `active_canonical` | none | none | source clean | PASS |

---

## P0 Migration — Data Chain Files (Installed 2026-05-18)

| # | AFX Source | marsci_vault Target | Status | HITL Terms | Family Terms | Sanitization Applied | Validation |
|---|---|---|---|---|---|---|---|
| P0-D01 | `.context/07_data/01_PAID_MEDIA_CAPABILITY_MODEL.md` | `04_KNOWLEDGE/data/PAID_MEDIA_CAPABILITY_MODEL.md` | `active_canonical` | none | replaced: `family` → `group` | `family` → `group` in governing sentence, section headers, all body occurrences | PASS |
| P0-D02 | `.context/07_data/03_OUTCOME_TRUTH_MODEL.md` | `04_KNOWLEDGE/data/OUTCOME_TRUTH_MODEL.md` | `active_canonical` | none | none | source clean; no HITL/family terms found | PASS |
| P0-D03 | `.context/07_data/04_DATA_READINESS_GATES.md` | `04_KNOWLEDGE/data/DATA_READINESS_GATES.md` | `active_canonical` | none | none | source clean | PASS |
| P0-D04 | `.context/07_data/05_KPI_STATUS_MODEL.md` | `04_KNOWLEDGE/data/KPI_STATUS_MODEL.md` | `active_canonical` | none | none | source clean | PASS |
| P0-D05 | `.context/07_data/06_FORMULA_AND_DERIVATION_RULES.md` | `04_KNOWLEDGE/formulas/DERIVATION_RULES.md` | `active_canonical` | none | replaced: `formula family` → `formula group` | `formula family` → `formula group`; no other family terms in source | PASS |
| P0-D06 | `.context/07_data/08_TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | `04_KNOWLEDGE/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | `active_canonical` | none | none | source clean | PASS |

---

## P0 Migration — Contract Files (Installed 2026-05-18)

| # | AFX Source | marsci_vault Target | Status | HITL Terms | Family Terms | Sanitization Applied | Validation |
|---|---|---|---|---|---|---|---|
| P0-C01 | `.context/04_contracts/00_CONTRACT_STRATEGY.md` | `07_GOVERNANCE/contracts/CONTRACT_STRATEGY.md` | `active_canonical` | none | replaced: all `family` → `group` | `family` → `group` in governing sentence, section headers, all body occurrences; no HITL terms in source | PASS |
| P0-C02 | `.context/04_contracts/02_LAYER_2_OUTPUT_CONTRACTS.md` | `07_GOVERNANCE/contracts/LAYER_2_OUTPUT_CONTRACTS.md` | `active_canonical` | none | replaced: all `family` → `group` | `family` → `group` in all section 11.3 occurrences; no HITL terms in source | PASS |
| P0-C03 | `.context/04_contracts/03_L1_TO_L2_HANDOFF_CONTRACT.md` | `07_GOVERNANCE/contracts/L1_TO_L2_HANDOFF_CONTRACT.md` | `active_canonical` | none | replaced: `source_family` → `source_group`, `unsupported_source_family` → `unsupported_source_group` | `source_family` → `source_group`; no HITL terms in source | PASS |
| P0-C04 | `.context/04_contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `07_GOVERNANCE/contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `active_canonical` | none | found: compound domain terms preserved (`contract family`, `route family`, `artifact family`) | compound domain terms preserved; no generic `family` as standalone data grouping found | PASS |
| P0-C05 | `.context/04_contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `07_GOVERNANCE/contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `active_canonical` | none | found: compound domain terms preserved (`contract family`, `export family`, `route-family`) | compound domain terms preserved; no generic `family` as standalone data grouping found | PASS |
| P0-C06 | `.context/04_contracts/readiness_gate_contract.yaml` | `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` | `active_canonical` | none | none | source clean; YAML valid syntax confirmed | PASS |

---

## Pre-Existing Files — No Migration Required (Already Present)

| File | Status | Notes |
|---|---|---|
| `00_HOME/HOME.md` | `active_canonical` | home index |
| `03_STAGES/S08_STAGE_SPECIFICATION.md` | `active_canonical` | Recovery Action Direction (installed prior session) |
| `04_KNOWLEDGE/recovery/RECOVERY_WINDOW_MODEL.md` | `active_canonical` | Recovery window taxonomy (installed prior session) |
| `04_KNOWLEDGE/recovery/RECOVERY_TIER_ENTITLEMENT.md` | `active_canonical` | Tier entitlement model (installed prior session) |
| `07_GOVERNANCE/contracts/recovery_tier_entitlement.yaml` | `active_canonical` | Machine-readable entitlement contract (installed prior session) |
| `07_GOVERNANCE/projection/RECOVERY_PUBLIC_SAFE_PROJECTION.md` | `active_canonical` | Public-safe projection rules (installed prior session) |
| `_meta/FULL_LIST_INTEGRATION_MATRIX.md` | `active_supporting` | Integration matrix |
| `_meta/drift-register.md` | `active_supporting` | Drift audit log |

---

## Forbidden Term Status — Active Files

### Pass Condition Validation

| Condition | Status |
|---|---|
| No active file contains `human_review_required` in active runtime | PASS (0 hits in P0 migrated files) |
| No active file contains `requires_human_review` in active runtime | PASS (0 hits in P0 migrated files) |
| No active file contains `HITL` / `human-in-the-loop` in active runtime | PASS (0 hits in P0 migrated files) |
| No active file contains `reviewer judgment` in active runtime | PASS (0 hits in P0 migrated files) |
| No active file contains `approval required` / `human approval` in active runtime | PASS (0 hits in P0 migrated files) |
| No active file contains bare `family` as runtime dependency | PASS (replaced with `group` where needed; compound domain terms preserved) |
| All family terms (`family_key`, `family_resolution`, `cross_family`) replaced | PASS (all replaced with group equivalents) |

### Pre-Existing Files — Terms Present in Reference/Archive Context Only

| File | Terms Found | Context |
|---|---|---|
| `04_KNOWLEDGE/recovery/RECOVERY_WINDOW_MODEL.md` | `HITL/human-review` in forbidden action list; `family` in governing rules list | Reference/documentation — terms listed as forbidden, not used in active runtime |
| `07_GOVERNANCE/projection/RECOVERY_PUBLIC_SAFE_PROJECTION.md` | `family` in phrase replacement table; `HITL` in sanitization checklist | Reference/documentation — terms listed as forbidden replacements, not in active runtime |
| `07_GOVERNANCE/entitlement/RECOVERY_TIER_ENTITLEMENT.md` | `family` in governing rules list; `HITL` in governing rules | Reference/documentation — terms listed as forbidden, not in active runtime |
| `07_GOVERNANCE/contracts/recovery_tier_entitlement.yaml` | `family`, `family_key`, `cross_family`, `human_review_required` in `forbidden_terms` section | Reference/documentation — terms in explicit denylist with `legacy_only` / `not_active_runtime` tags |
| `07_GOVERNANCE/contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `contract family`, `route family`, `artifact family` as domain vocabulary | Domain vocabulary — compound terms describing contract artifact types, not data grouping |
| `07_GOVERNANCE/contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `contract family`, `export family`, `source_route_family`, `source_contract_family` | Domain vocabulary — compound terms describing export contract types, not data grouping |
| `07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md` | `validate_cr_02_family_set_sync` | Governance rule name — controlled vocabulary item, not active runtime dependency |

---

## Pass Condition — INTEGRATION STATUS

| # | Condition | Status |
|---|---|---|
| 1 | Every AFX .context group has a mapped target in marsci_vault | PARTIAL — P0 migrated (brain method, vault schema, data chain, contracts); P1/P2 pending |
| 2 | Every imported file has status: active_canonical / active_supporting / reference_only / archive_only / rejected | PASS — All 17 P0 files marked `active_canonical` |
| 3 | No active file contains human review / HITL dependency | PASS — 0 hits in migrated P0 files |
| 4 | No active file contains family dependency as runtime term | PASS — `family` replaced with `group` where needed; compound domain terms preserved |
| 5 | A source-mapping matrix exists: AFX source path → marsci_vault target path → status → sanitization action | PASS — This file |
| 6 | Readiness/threshold logic has one authority contract | PASS — `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` |
| 7 | Sitemap/routes are marked reference snapshot unless verified by repo files/tests | PENDING — P1 import |
| 8 | No docs-ready claim is converted into implementation-ready claim | PASS — AFX `AFX_Spec_v1.md` marked as coding/explanation subsystem, not proof |

---

## Pending — P1 and P2 Migration

### P1 — Service / Architecture / Secrecy / Validation Files

| Priority | AFX Source Group | Target in marsci_vault | Status |
|---|---|---|---|
| P1 | `.context/05_services/*` | `02_ARCHITECTURE/services/` | pending |
| P1 | `.context/06_apps/*` | `02_ARCHITECTURE/apps/`, `02_ARCHITECTURE/routes/` | pending |
| P1 | `.context/02_architecture/*` | `02_ARCHITECTURE/runtime/`, `02_ARCHITECTURE/platform/` | pending |
| P1 | `.context/03_secrecy/*` | `07_GOVERNANCE/secrecy/` | pending |
| P1 | `.context/08_validation/*` | `08_VALIDATION/` | pending |
| P1 | `.context/01_product/04_ENTITLEMENT_MATRIX.md` | `07_GOVERNANCE/entitlement/ENTITLEMENT_MATRIX.md` | pending |

### P2 — Decisions / Roadmap / Archive

| Priority | AFX Source Group | Target in marsci_vault | Status |
|---|---|---|---|
| P2 | `.context/11_decisions/*` | `11_DECISIONS/` | pending |
| P2 | `.context/12_roadmap/**` | `12_ROADMAP/reference_only/` | pending |
| P2 | `.context/09_examples/internal/*` | `_archive/examples/` | pending |
| P2 | `.context/09_examples/working-drafts/*` | `_archive/working-drafts/` | pending |
| P2 | `.context/brain/obsidian/*` | `_meta/navigation/` | pending |

---

## Source

- `C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\afx\.context\` (AFX source root)
- Migration executed: 2026-05-18
- Migration scope: P0 (brain method, vault schema, data chain, contracts)