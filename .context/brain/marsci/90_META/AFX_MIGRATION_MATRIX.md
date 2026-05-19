---
id: _meta_AFX_MIGRATION_MATRIX
title: "Afx Migration Matrix"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# AFX → marsci_vault Source Mapping Matrix

> Migration tracking document per AFX .context domain comparison with marsci_vault.
> Status: INTEGRATION PARTIAL / FAIL — structured migration required before promotion.

## Purpose

This matrix maps every AFX `.context` source group to its marsci_vault target path with:
- Current status vs brain-vault
- Target path in marsci_vault
- Sanitization required before import
- Import action and priority

## Pass Conditions

1. Every AFX .context group has a mapped target in marsci_vault
2. Every imported file has status: `active_canonical` / `active_supporting` / `reference_only` / `archive_only` / `rejected`
3. **No active file contains human review / HITL dependency**
4. **No active file contains family dependency**
5. A source-mapping matrix exists: AFX source path → marsci_vault target path → status → sanitization action
6. Readiness/threshold logic has one authority contract
7. Sitemap/routes are marked reference snapshot unless verified by repo files/tests
8. No docs-ready claim is converted into implementation-ready claim

## Migration Principles

1. **Import as structured migration pack first, then promote to canonical**
2. **Never copy .context directly to active brain** — will pollute with human review, family, reference snapshots, roadmap claims, and implementation-unverified docs
3. **Brain = method, Vault = reusable knowledge, Runtime = active case state**
4. **Brain must NOT store**: MarSci ontology, AFX dictionaries, signature libraries, drift libraries, case notes, live hypotheses

---

## P0 Migration Items — Method Authority Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/brain/Brain_SSOT_Spec_v1.md` | **Missing** | `00_BRAIN/Brain_SSOT_Spec_v1.md` | Purge HITL references | Copy as `active_canonical` |
| `.context/brain/Layer_Contracts_v1.md` | **Missing** | `00_BRAIN/Layer_Contracts_v1.md` | Purge human review from L5 inputs | Copy as `active_canonical` |
| `.context/brain/Reasoning_Protocol_v1.md` | **Missing** | `00_BRAIN/Reasoning_Protocol_v1.md` | None | Copy as `active_canonical` |
| `.context/brain/Uncertainty_Rules_v1.md` | **Missing** | `00_BRAIN/Uncertainty_Rules_v1.md` | None | Copy as `active_canonical` |
| `.context/brain/Validation_Positioning_v1.md` | **Missing** | `00_BRAIN/Validation_Positioning_v1.md` | None | Copy as `active_canonical` |
| `.context/brain/GAP_AUDIT_v1.md` | **Missing** | `_meta/audits/Brain_GAP_AUDIT_v1.md` | None | Copy as `archive_only` |
| `.context/brain/Brain_SSOT_Freeze_v1.md` | **Missing** | `_meta/freezes/Brain_SSOT_Freeze_v1.md` | None | Copy as `archive_only` |
| `.context/brain/NOTEBOOKLM_VERIFIED_BRAIN_v1.md` | **Missing** | `_meta/verifications/NOTEBOOKLM_VERIFIED_BRAIN_v1.md` | None | Copy as `reference_only` |

---

## P0 Migration Items — Vault Knowledge Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/vault/Vault_Schema_v1.md` | **Missing** | `04_KNOWLEDGE/vault/Vault_Schema_v1.md` | None | Copy as `active_canonical` |
| `.context/vault/AFX_Spec_v1.md` | **Missing** | `04_KNOWLEDGE/afx/AFX_Spec_v1.md` | Mark as coding/explanation subsystem | Copy as `active_supporting` |
| `.context/vault/MarSci_Domain_Spec_v1.md` | **Missing** | `04_KNOWLEDGE/domain/MarSci_Domain_Spec_v1.md` | None | Copy as `active_canonical` |
| `.context/vault/Component_Signature_Drift_KPI_Map_v1.md` | **Missing** | `04_KNOWLEDGE/maps/Component_Signature_Drift_KPI_Map_v1.md` | Remove family language | Copy as `active_canonical` |
| `.context/vault/Brain_to_MarSci_Translation_v1.md` | **Missing** | `04_KNOWLEDGE/translations/Brain_to_MarSci_Translation_v1.md` | None | Copy as `active_supporting` |
| `.context/vault/Components_to_Operational_Ontology_Translation_v1.md` | **Missing** | `04_KNOWLEDGE/translations/Components_to_Operational_Ontology_Translation_v1.md` | None | Copy as `active_supporting` |
| `.context/vault/GAP_AUDIT_v1.md` | **Missing** | `_meta/audits/Vault_GAP_AUDIT_v1.md` | None | Copy as `archive_only` |

---

## P0 Migration Items — Data Chain Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/07_data/01_PAID_MEDIA_CAPABILITY_MODEL.md` | **Missing** | `04_KNOWLEDGE/data/PAID_MEDIA_CAPABILITY_MODEL.md` | None | Copy as `active_canonical` |
| `.context/07_data/02_SOURCE_PROFILE_REGISTRY.md` | **Missing** | `04_KNOWLEDGE/data/SOURCE_PROFILE_REGISTRY.md` | None | Copy as `active_canonical` |
| `.context/07_data/03_OUTCOME_TRUTH_MODEL.md` | **Missing** | `04_KNOWLEDGE/data/OUTCOME_TRUTH_MODEL.md` | None | Copy as `active_canonical` |
| `.context/07_data/04_DATA_READINESS_GATES.md` | **Missing** | `04_KNOWLEDGE/data/DATA_READINESS_GATES.md` + `07_GOVERNANCE/` | None | Copy as `active_canonical` |
| `.context/07_data/05_KPI_STATUS_MODEL.md` | Partial | `04_KNOWLEDGE/data/KPI_STATUS_MODEL.md` | Merge with existing | Copy as `active_canonical` |
| `.context/07_data/06_FORMULA_AND_DERIVATION_RULES.md` | Partial | `04_KNOWLEDGE/formulas/` | Merge with existing | Copy as `active_canonical` |
| `.context/07_data/07_LANE_STATE_AND_SIGNATURE_INPUT_MODEL.md` | Partial | `04_KNOWLEDGE/lanes/` + `04_KNOWLEDGE/signatures/` | Merge with existing | Copy as `active_canonical` |
| `.context/07_data/08_TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | **Missing** | `04_KNOWLEDGE/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | None | Copy as `active_canonical` |

---

## P0 Migration Items — Contract System Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/04_contracts/00_CONTRACT_STRATEGY.md` | **Missing** | `07_GOVERNANCE/contracts/CONTRACT_STRATEGY.md` | Rename family → group | Copy as `active_canonical` |
| `.context/04_contracts/02_LAYER_2_OUTPUT_CONTRACTS.md` | **Missing** | `07_GOVERNANCE/contracts/LAYER_2_OUTPUT_CONTRACTS.md` | Purge human review | Copy as `active_canonical` |
| `.context/04_contracts/03_L1_TO_L2_HANDOFF_CONTRACT.md` | **Missing** | `07_GOVERNANCE/contracts/L1_TO_L2_HANDOFF_CONTRACT.md` | None | Copy as `active_canonical` |
| `.context/04_contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | **Missing** | `07_GOVERNANCE/contracts/STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | None | Copy as `active_canonical` |
| `.context/04_contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | **Missing** | `07_GOVERNANCE/contracts/EXPORT_PROJECTION_CONTRACTS.md` | None | Copy as `active_canonical` |
| `.context/04_contracts/readiness_gate_contract.yaml` | Partial | `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` | Use as single authority | Copy as `active_canonical` |
| `.context/04_contracts/*capability*claim*` | **Missing** | `07_GOVERNANCE/contracts/` | None | Copy as `active_canonical` |

---

## P1 Migration Items — Service Architecture Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/05_services/00_EDGE_API_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/EDGE_API_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/01_INTAKE_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/INTAKE_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/02_RESULT_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/RESULT_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/03_DECISION_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/DECISION_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/04_DECISION_WORKER_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/DECISION_WORKER_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/05_AUDIT_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/AUDIT_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/06_HISTORY_AND_RUN_INDEX_MODEL.md` | **Missing** | `02_ARCHITECTURE/runtime/HISTORY_AND_RUN_INDEX_MODEL.md` | None | Copy as `active_supporting` |
| `.context/05_services/09_EXPORT_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/EXPORT_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/10_AUTH_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/AUTH_SERVICE_SPEC.md` | None | Copy as `active_supporting` |
| `.context/05_services/11_BILLING_SERVICE_SPEC.md` | **Missing** | `02_ARCHITECTURE/services/BILLING_SERVICE_SPEC.md` | None | Copy as `active_supporting` |

---

## P1 Migration Items — App/Routes/Platform Architecture

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/06_apps/02_ADMIN_APP_SPEC.md` | **Missing** | `02_ARCHITECTURE/apps/ADMIN_APP_SPEC.md` | Mark as reference only | Copy as `reference_only` |
| `.context/06_apps/04_ROUTE_TO_CONTRACT_MAP.md` | **Missing** | `02_ARCHITECTURE/routes/ROUTE_TO_CONTRACT_MAP.md` | None | Copy as `active_supporting` |
| `.context/06_apps/05_MCP_API_ROUTE_OVERLAY.md` | **Missing** | `02_ARCHITECTURE/routes/MCP_API_ROUTE_OVERLAY.md` | None | Copy as `active_supporting` |
| `.context/sitemap/SITEMAP.md` | **Missing/unsafe as truth** | `02_ARCHITECTURE/routes/SITEMAP_REFERENCE.md` | Mark as reference snapshot | Copy as `reference_only` |
| `.context/02_architecture/architecture/SYSTEM_OVERVIEW.md` | **Missing** | `02_ARCHITECTURE/runtime/SYSTEM_OVERVIEW.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/SAAS_ENTERPRISE_STRUCTURE.md` | **Missing** | `02_ARCHITECTURE/platform/SAAS_ENTERPRISE_STRUCTURE.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/PLATFORM_BOUNDARY_AND_OWNERSHIP_MATRIX.md` | **Missing** | `02_ARCHITECTURE/platform/PLATFORM_BOUNDARY_AND_OWNERSHIP_MATRIX.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/SERVICE_COMMUNICATION_RULES.md` | **Missing** | `02_ARCHITECTURE/services/SERVICE_COMMUNICATION_RULES.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/BOOTSTRAP_EXECUTION_ORDER.md` | **Missing** | `_meta/bootstrap/BOOTSTRAP_EXECUTION_ORDER.md` | Mark as supporting | Copy as `reference_only` |
| `.context/02_architecture/01_LAYER_BOUNDARY_RULES.md` | **Missing/partial** | `02_ARCHITECTURE/layers/LAYER_BOUNDARY_RULES.md` | None | Copy as `active_canonical` |
| `.context/02_architecture/02_SERVICE_OWNERSHIP_MATRIX.md` | **Missing** | `02_ARCHITECTURE/services/SERVICE_OWNERSHIP_MATRIX.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/04_MCP_API_SERVICE_OWNERSHIP_OVERLAY.md` | **Missing** | `02_ARCHITECTURE/services/MCP_API_SERVICE_OWNERSHIP_OVERLAY.md` | None | Copy as `active_supporting` |
| `.context/02_architecture/DEPLOY_BUNDLE_AND_RELEASE_GATES.md` | **Missing** | `_meta/releases/DEPLOY_BUNDLE_AND_RELEASE_GATES.md` | Mark as reference | Copy as `reference_only` |
| `.context/02_architecture/AFX_REPOSITORY_STRUCTURE_INDEX.md` | **Missing** | `_meta/source/AFX_REPOSITORY_STRUCTURE_INDEX.md` | None | Copy as `reference_only` |

---

## P1 Migration Items — Secrecy/Projection/Entitlement

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/03_secrecy/00_SECRECY_MODEL.md` | Partial | `07_GOVERNANCE/secrecy/SECRECY_MODEL.md` | Add 6-class model | Copy as `active_canonical` |
| `.context/03_secrecy/security/classification/DATA_CLASSIFICATION_MATRIX.yaml` | **Missing** | `07_GOVERNANCE/secrecy/DATA_CLASSIFICATION_MATRIX.yaml` | None | Copy as `active_canonical` |
| `.context/03_secrecy/security/classification/SURFACE_EXPOSURE_MATRIX.yaml` | **Missing** | `07_GOVERNANCE/secrecy/SURFACE_EXPOSURE_MATRIX.yaml` | None | Copy as `active_canonical` |
| `.context/03_secrecy/security/classification/SECRET_BOUNDARY_MATRIX.yaml` | **Missing** | `07_GOVERNANCE/secrecy/SECRET_BOUNDARY_MATRIX.yaml` | None | Copy as `active_canonical` |
| `.context/03_secrecy/security/classification/IP_PROTECTION_MATRIX.yaml` | Partial | `07_GOVERNANCE/secrecy/IP_PROTECTION_MATRIX.yaml` | None | Copy as `active_canonical` |
| `.context/03_secrecy/PROJECTION_RULES.md` | **Missing** | `06_OUTPUT/PROJECTION_RULES.md` + `07_GOVERNANCE/` | None | Copy as `active_canonical` |
| `.context/03_secrecy/audit/TRACEABILITY_MATRIX.yaml` | **Missing** | `_meta/traceability/TRACEABILITY_MATRIX.yaml` | Mark as reference | Copy as `reference_only` |
| `.context/01_product/04_ENTITLEMENT_MATRIX.md` | **Missing** | `07_GOVERNANCE/entitlement/ENTITLEMENT_MATRIX.md` | None | Copy as `active_canonical` |
| `.context/01_product/product/PRICE_PLAN.md` | **Missing** | `07_GOVERNANCE/entitlement/PRICE_PLAN.md` | None | Copy as `reference_only` |
| `.context/01_product/product/BILLING_GATES.md` | **Missing** | `07_GOVERNANCE/entitlement/BILLING_GATES.md` | None | Copy as `active_supporting` |
| `.context/01_product/product/PLAN_LIMITS.yaml` | **Missing** | `07_GOVERNANCE/entitlement/PLAN_LIMITS.yaml` | None | Copy as `active_supporting` |
| `.context/01_product/product/FEATURE_EXPOSURE_MATRIX.yaml` | **Missing** | `07_GOVERNANCE/entitlement/FEATURE_EXPOSURE_MATRIX.yaml` | None | Copy as `active_supporting` |

---

## P1 Migration Items — Validation System Files

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/08_validation/00_VALIDATION_STRATEGY.md` | **Missing** | `08_VALIDATION/00_VALIDATION_STRATEGY.md` | None | Copy as `active_canonical` |
| `.context/08_validation/01_GOVERNANCE_CONTEXT_VALIDATION.md` | **Missing** | `08_VALIDATION/01_GOVERNANCE_CONTEXT_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/02_CONTRACT_VALIDATION.md` | **Missing** | `08_VALIDATION/02_CONTRACT_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/03_SECRECY_PLACEMENT_VALIDATION.md` | **Missing** | `08_VALIDATION/03_SECRECY_PLACEMENT_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/04_ROUTE_TO_CONTRACT_VALIDATION.md` | **Missing** | `08_VALIDATION/04_ROUTE_TO_CONTRACT_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/05_SERVICE_OWNERSHIP_VALIDATION.md` | **Missing** | `08_VALIDATION/05_SERVICE_OWNERSHIP_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/06_ENTITLEMENT_READINESS_VALIDATION.md` | **Missing** | `08_VALIDATION/06_ENTITLEMENT_READINESS_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/07_DETERMINISM_VALIDATION.md` | **Missing** | `08_VALIDATION/07_DETERMINISM_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/07_TENANCY_VALIDATION.md` | **Missing** | `08_VALIDATION/07_TENANCY_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/07_TENANT_ISOLATION_VALIDATION.md` | **Missing** | `08_VALIDATION/07_TENANT_ISOLATION_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/08_DETERMINISM_REPLAY_VALIDATION.md` | **Missing** | `08_VALIDATION/08_DETERMINISM_REPLAY_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/08_AUDIT_DURABILITY_VALIDATION.md` | **Missing** | `08_VALIDATION/08_AUDIT_DURABILITY_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/09_AUDITABILITY_VALIDATION.md` | **Missing** | `08_VALIDATION/09_AUDITABILITY_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/09_DEPLOY_BUNDLE_VALIDATION.md` | **Missing** | `08_VALIDATION/09_DEPLOY_BUNDLE_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/10_DEPLOY_BUNDLE_VALIDATION.md` | **Missing** | `08_VALIDATION/10_DEPLOY_BUNDLE_VALIDATION_v2.md` | None | Copy as `active_canonical` |
| `.context/08_validation/11_CUTOVER_ROLLBACK_GATE_VALIDATION.md` | **Missing** | `08_VALIDATION/11_CUTOVER_ROLLBACK_GATE_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/12_CONTEXT_OBSIDIAN_INVENTORY_VALIDATION.md` | **Missing** | `08_VALIDATION/12_CONTEXT_OBSIDIAN_INVENTORY_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/13_PHYSICAL_VS_DOCUMENTED_IMPLEMENTATION_VALIDATION.md` | **Missing** | `08_VALIDATION/13_PHYSICAL_VS_DOCUMENTED_IMPLEMENTATION_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/14_CI_GOVERNANCE_COVERAGE_VALIDATION.md` | **Missing** | `08_VALIDATION/14_CI_GOVERNANCE_COVERAGE_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/15_COMMERCIAL_READINESS_VALIDATION.md` | **Missing** | `08_VALIDATION/15_COMMERCIAL_READINESS_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/16_AGENT_PROGRAMMING_TASK_VALIDATION.md` | **Missing** | `08_VALIDATION/16_AGENT_PROGRAMMING_TASK_VALIDATION.md` | None | Copy as `active_canonical` |
| `.context/08_validation/17_ENGINE_CAPABILITY_COVERAGE_VALIDATION.md` | **Missing** | `08_VALIDATION/17_ENGINE_CAPABILITY_COVERAGE_VALIDATION.md` | None | Copy as `active_canonical` |

---

## P2 Migration Items — ADR/Roadmap/Navigation

| AFX Source | Status vs brain | Target in marsci_vault | Sanitization | Import Action |
|---|---|---|---|---|
| `.context/11_decisions/00_ADR_INDEX.md` | **Missing** | `11_DECISIONS/ADR_INDEX.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-003_D1_TOPOLOGY.md` | **Missing** | `11_DECISIONS/ADR-003_D1_TOPOLOGY.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-004_BINDING_NAMES.md` | **Missing** | `11_DECISIONS/ADR-004_BINDING_NAMES.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-005_PAGES_FIRST_ARCHITECTURE.md` | **Missing** | `11_DECISIONS/ADR-005_PAGES_FIRST_ARCHITECTURE.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-006_AUTH_SESSION_PASSWORD_VERIFICATION.md` | **Missing** | `11_DECISIONS/ADR-006_AUTH_SESSION_PASSWORD_VERIFICATION.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-007_DUPLICATE_SURFACES.md` | **Missing** | `11_DECISIONS/ADR-007_DUPLICATE_SURFACES.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-008_CI_PROOF_REQUIREMENTS.md` | **Missing** | `11_DECISIONS/ADR-008_CI_PROOF_REQUIREMENTS.md` | None | Copy as `reference_only` |
| `.context/11_decisions/ADR-009_E2E_PROOF_REQUIREMENTS.md` | **Missing** | `11_DECISIONS/ADR-009_E2E_PROOF_REQUIREMENTS.md` | None | Copy as `reference_only` |
| `.context/12_roadmap/**` | **Missing** | `12_ROADMAP/` | Mark as reference only | Copy as `reference_only` |
| `.context/brain/obsidian/LOOKUP_MAP.md` | **Missing** | `_meta/navigation/LOOKUP_MAP.md` | None | Copy as `reference_only` |
| `.context/brain/obsidian/SSOT_INDEX.md` | **Missing** | `_meta/navigation/SSOT_INDEX.md` | None | Copy as `reference_only` |
| `.context/brain/obsidian/CONTEXT_OBSIDIAN_LINK_GRAPH.md` | **Missing** | `_meta/navigation/CONTEXT_OBSIDIAN_LINK_GRAPH.md` | None | Copy as `reference_only` |
| `.context/brain/obsidian/UNRESOLVED_LINKS_AND_GAPS.md` | **Missing** | `_meta/audits/UNRESOLVED_LINKS_AND_GAPS.md` | None | Copy as `archive_only` |
| `.context/brain/obsidian/CONTEXT_INVENTORY_COVERAGE_2026-05-04.md` | **Missing** | `_meta/audits/CONTEXT_INVENTORY_COVERAGE_2026-05-04.md` | None | Copy as `archive_only` |

---

## P2 — Archive/Quarantine

| AFX Source | Status vs brain | Target | Action |
|---|---|---|---|
| `.context/09_examples/internal/*` | **Missing** | `_archive/examples/` | Reference only |
| `.context/09_examples/working-drafts/*` | **Missing** | `_archive/working-drafts/` | Quarantine |
| `.context/00_repo_governance/dev-agent/**` | **Missing** | `_meta/dev-agent/` | If used, index only |
| `.context/00_repo_governance/authority-pack/**` | Partial/review-needed | `_meta/authority-pack/` | Index only, no promotion until reconcile |
| `.context/docs/obsidian/*INDEX.md` | **Missing** | `_meta/navigation/` | Navigation only, not authority |

---

## Required Sanitization Before Import

### MUST REMOVE from Active Brain / Active Runtime

| Term to Remove | Replace With |
|---|---|
| `human_review_required` | `automated_abstention_required` + `evidence_insufficient` |
| `requires_human_review` | `requires_additional_evidence` |
| `human_review_reasons` | `blocking_reasons` |
| `HITL` | `automated_abstention_boundary` |
| `human-in-the-loop` | `fail_closed_governance` |
| `reviewer judgment` | [remove entirely] |
| `approval required` | [remove entirely] |

### MUST REMOVE Family Dependency from Active Architecture

| Term to Remove | Replace With |
|---|---|
| `family` | `group` or `platform_domain` |
| `family_key` | `group_key` or `platform_domain_key` |
| `family_resolution` | `group_resolution` |
| `family-based` | `group-based` or `platform-based` |
| `cross-family` | `cross-surface` |
| `same-family` | `same-platform` |
| `donor_family` | `donor_group` |
| `contract family` | `contract group` |
| `bundle family` | `output_bundle_set` |
| `stage10_bundle_family` | `stage10_output_bundle_set` |
| `cross_family_contradiction_register` | `cross_surface_contradiction_register` |

---

## Target Structure to Create

```
00_BRAIN/
  Brain_SSOT_Spec_v1.md
  Layer_Contracts_v1.md
  Reasoning_Protocol_v1.md
  Uncertainty_Rules_v1.md
  Validation_Positioning_v1.md

02_ARCHITECTURE/
  runtime/
    SYSTEM_OVERVIEW.md
    HISTORY_AND_RUN_INDEX_MODEL.md
  services/
    EDGE_API_SPEC.md
    INTAKE_SERVICE_SPEC.md
    RESULT_SERVICE_SPEC.md
    DECISION_SERVICE_SPEC.md
    DECISION_WORKER_SPEC.md
    AUDIT_SERVICE_SPEC.md
    EXPORT_SERVICE_SPEC.md
    AUTH_SERVICE_SPEC.md
    BILLING_SERVICE_SPEC.md
    SERVICE_COMMUNICATION_RULES.md
    SERVICE_OWNERSHIP_MATRIX.md
    MCP_API_SERVICE_OWNERSHIP_OVERLAY.md
  routes/
    ROUTE_TO_CONTRACT_MAP.md
    MCP_API_ROUTE_OVERLAY.md
    SITEMAP_REFERENCE.md
  apps/
    ADMIN_APP_SPEC.md
  platform/
    SAAS_ENTERPRISE_STRUCTURE.md
    PLATFORM_BOUNDARY_AND_OWNERSHIP_MATRIX.md
  layers/
    LAYER_BOUNDARY_RULES.md

04_KNOWLEDGE/
  afx/
    AFX_Spec_v1.md
  domain/
    MarSci_Domain_Spec_v1.md
  data/
    PAID_MEDIA_CAPABILITY_MODEL.md
    SOURCE_PROFILE_REGISTRY.md
    OUTCOME_TRUTH_MODEL.md
    DATA_READINESS_GATES.md
    KPI_STATUS_MODEL.md
    LANE_STATE_AND_SIGNATURE_INPUT_MODEL.md
  maps/
    Component_Signature_Drift_KPI_Map_v1.md
  translations/
    Brain_to_MarSci_Translation_v1.md
    Components_to_Operational_Ontology_Translation_v1.md
  baseline/
    TEMPORAL_HORIZON_AND_BASELINE_MODEL.md
  vault/
    Vault_Schema_v1.md

06_OUTPUT/
  PROJECTION_RULES.md

07_GOVERNANCE/
  contracts/
    CONTRACT_STRATEGY.md
    LAYER_2_OUTPUT_CONTRACTS.md
    L1_TO_L2_HANDOFF_CONTRACT.md
    STRUCTURED_ERROR_AND_STATE_CONTRACTS.md
    EXPORT_PROJECTION_CONTRACTS.md
    readiness_gate_contract.yaml
    *_capability_claim*.md
  secrecy/
    SECRECY_MODEL.md
    DATA_CLASSIFICATION_MATRIX.yaml
    SURFACE_EXPOSURE_MATRIX.yaml
    SECRET_BOUNDARY_MATRIX.yaml
    IP_PROTECTION_MATRIX.yaml
  entitlement/
    ENTITLEMENT_MATRIX.md
    PRICE_PLAN.md
    BILLING_GATES.md
    PLAN_LIMITS.yaml
    FEATURE_EXPOSURE_MATRIX.yaml

08_VALIDATION/
  00_VALIDATION_STRATEGY.md
  01_GOVERNANCE_CONTEXT_VALIDATION.md
  02_CONTRACT_VALIDATION.md
  03_SECRECY_PLACEMENT_VALIDATION.md
  04_ROUTE_TO_CONTRACT_VALIDATION.md
  05_SERVICE_OWNERSHIP_VALIDATION.md
  06_ENTITLEMENT_READINESS_VALIDATION.md
  07_DETERMINISM_VALIDATION.md
  07_TENANCY_VALIDATION.md
  07_TENANT_ISOLATION_VALIDATION.md
  08_DETERMINISM_REPLAY_VALIDATION.md
  08_AUDIT_DURABILITY_VALIDATION.md
  09_AUDITABILITY_VALIDATION.md
  09_DEPLOY_BUNDLE_VALIDATION.md
  10_DEPLOY_BUNDLE_VALIDATION_v2.md
  11_CUTOVER_ROLLBACK_GATE_VALIDATION.md
  12_CONTEXT_OBSIDIAN_INVENTORY_VALIDATION.md
  13_PHYSICAL_VS_DOCUMENTED_IMPLEMENTATION_VALIDATION.md
  14_CI_GOVERNANCE_COVERAGE_VALIDATION.md
  15_COMMERCIAL_READINESS_VALIDATION.md
  16_AGENT_PROGRAMMING_TASK_VALIDATION.md
  17_ENGINE_CAPABILITY_COVERAGE_VALIDATION.md

11_DECISIONS/
  ADR_INDEX.md
  ADR-003_D1_TOPOLOGY.md
  ADR-004_BINDING_NAMES.md
  ADR-005_PAGES_FIRST_ARCHITECTURE.md
  ADR-006_AUTH_SESSION_PASSWORD_VERIFICATION.md
  ADR-007_DUPLICATE_SURFACES.md
  ADR-008_CI_PROOF_REQUIREMENTS.md
  ADR-009_E2E_PROOF_REQUIREMENTS.md

12_ROADMAP/
  reference_only/

_meta/
  audits/
    Brain_GAP_AUDIT_v1.md
    Vault_GAP_AUDIT_v1.md
    UNRESOLVED_LINKS_AND_GAPS.md
    CONTEXT_INVENTORY_COVERAGE_2026-05-04.md
  freezes/
    Brain_SSOT_Freeze_v1.md
  verifications/
    NOTEBOOKLM_VERIFIED_BRAIN_v1.md
  traceability/
    TRACEABILITY_MATRIX.yaml
  dev-agent/
    schemas/
  authority-pack/
  navigation/
    LOOKUP_MAP.md
    SSOT_INDEX.md
    CONTEXT_OBSIDIAN_LINK_GRAPH.md
  source/
    AFX_REPOSITORY_STRUCTURE_INDEX.md
  bootstrap/
    BOOTSTRAP_EXECUTION_ORDER.md
  releases/
    DEPLOY_BUNDLE_AND_RELEASE_GATES.md

_archive/
  examples/
  working-drafts/
  legacy/
```

---

## Status Summary

| Priority | Total Items | Mapped | Missing |
|---|---|---|---|
| P0 | 41 | 0 | 41 |
| P1 | 54 | 0 | 54 |
| P2 | 21 | 0 | 21 |
| **Total** | **116** | **0** | **116** |

**Current Status: INTEGRATION PARTIAL / FAIL**
**Next Action: Begin P0 structured migration**