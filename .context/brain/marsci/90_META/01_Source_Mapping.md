---
id: 90_META_01_Source_Mapping
title: "01 Source Mapping"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Source Mapping

Records every file migrated from an external AFX `.context` source into this brain vault, including sanitization applied and import type.

## Schema

| Field | Description |
|---|---|
| `original_source` | External repo or source system (e.g., `AFX .context`) |
| `source_path` | Original path in source system |
| `source_section` | Section within source (brain, services, contracts, etc.) |
| `target_path` | New local path inside `marsci_brain/` |
| `target_layer` | Brain layer or domain section |
| `import_status` | `active_canonical` \| `active_supporting` \| `reference_only` \| `archive_only` \| `rejected` \| `missing` |
| `import_type` | `migrated` \| `native` \| `synthesized` \| `archived` |
| `sanitization_required` | `yes` \| `no` |
| `family_terms_present` | `yes` \| `no` |
| `human_review_terms_present` | `yes` \| `no` |
| `ai_ml_runtime_terms_present` | `yes` \| `no` |
| `action_required` | Description of required action |
| `pass_condition` | Pass/fail criteria for this file |
| `validated` | `yes` \| `no` |

## Migrated Files — Brain Method (P0)

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/brain/Brain_SSOT_Spec_v1.md` | `01_BRAIN/01_Brain_SSOT/01_Brain_SSOT.md` | active_canonical | migrated | removed external refs | yes |
| AFX .context | `.context/brain/Layer_Contracts_v1.md` | `01_BRAIN/02_Layer_Contracts/01_Layer_Contracts.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/brain/Reasoning_Protocol_v1.md` | `01_BRAIN/03_Reasoning_Protocol/01_Reasoning_Protocol.md` | active_canonical | migrated | removed human_review refs | yes |
| AFX .context | `.context/brain/Uncertainty_Rules_v1.md` | `01_BRAIN/04_Uncertainty_Rules/01_Uncertainty_Rules.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/brain/Validation_Positioning_v1.md` | `01_BRAIN/05_Validation_Positioning/01_Validation_Positioning.md` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — Vault Schema & Domain (P0)

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/vault/Vault_Schema_v1.md` | `04_KNOWLEDGE/AFX/00_Vault_Schema/01_Vault_Schema.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/vault/AFX_Spec_v1.md` | `04_KNOWLEDGE/AFX/01_AFX_Spec/01_AFX_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/vault/MarSci_Domain_Spec_v1.md` | `04_KNOWLEDGE/Domain/01_MarSci_Domain_Spec/01_MarSci_Domain_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/maps/Component_Signature_Drift_KPI_Map_v1.md` | `04_KNOWLEDGE/Domain/04_Component_Signature_Drift_KPI_Map/01_Component_Signature_Drift_KPI_Map.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/translations/Brain_to_MarSci_Translation_v1.md` | `04_KNOWLEDGE/Domain/02_Brain_To_MarSci_Translation/01_Brain_To_MarSci_Translation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/translations/Components_to_Operational_Ontology_Translation_v1.md` | `04_KNOWLEDGE/Domain/03_Component_To_Operational_Ontology/01_Component_To_Operational_Ontology.md` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — Data Chain (P0)

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/07_data/PAID_MEDIA_CAPABILITY_MODEL.md` | `04_KNOWLEDGE/Data/01_Paid_Media_Capability_Model/01_Paid_Media_Capability_Model.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/07_data/OUTCOME_TRUTH_MODEL.md` | `04_KNOWLEDGE/Data/03_Outcome_Truth_Model/01_Outcome_Truth_Model.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/07_data/DATA_READINESS_GATES.md` | `04_KNOWLEDGE/Data/04_Data_Readiness_Gates/01_Data_Readiness_Gates.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/07_data/KPI_STATUS_MODEL.md` | `04_KNOWLEDGE/KPI/01_KPI_Status_Model/01_KPI_Status_Model.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/formulas/DERIVATION_RULES.md` | `04_KNOWLEDGE/KPI/03_Formula_Derivation_Rules/01_Formula_Derivation_Rules.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | `04_KNOWLEDGE/Data/05_Temporal_Horizon_Baseline_Model/01_Temporal_Horizon_Baseline_Model.md` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — Contract System (P0)

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/04_contracts/CONTRACT_STRATEGY.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/02_Contract_Strategy.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/04_contracts/LAYER_2_OUTPUT_CONTRACTS.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/04_Layer_2_Output_Contracts.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/04_contracts/L1_TO_L2_HANDOFF_CONTRACT.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/03_L1_To_L2_Handoff_Contract.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/04_contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `07_GOVERNANCE/Contracts/04_Structured_Error_State_Contract/01_Structured_Error_State_Contract.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/04_contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `07_GOVERNANCE/Contracts/05_Export_Projection_Contract/01_Export_Projection_Contract.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/04_contracts/readiness_gate_contract.yaml` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/01_Readiness_Gate_Contract.yaml` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — P1 Service Specs

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/05_services/EDGE_API_SPEC.md` | `02_ARCHITECTURE/services/01_Edge_API_Spec.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/INTAKE_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/02_Intake_Service_Spec.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/RESULT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/03_Result_Service_Spec.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/DECISION_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/04_Decision_Service_Spec.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/DECISION_WORKER_SPEC.md` | `02_ARCHITECTURE/services/05_Decision_Worker_Spec.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/AUDIT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/06_Audit_Service_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/05_services/EXPORT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/07_Export_Service_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/05_services/AUTH_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/08_Auth_Service_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/05_services/BILLING_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/09_Billing_Service_Spec.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/05_services/SERVICE_COMMUNICATION_RULES.md` | `02_ARCHITECTURE/services/10_Service_Communication_Rules.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/05_services/SERVICE_OWNERSHIP_MATRIX.md` | `02_ARCHITECTURE/services/11_Service_Ownership_Matrix.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/05_services/MCP_API_SERVICE_OWNERSHIP_OVERLAY.md` | `02_ARCHITECTURE/services/12_MCP_API_Service_Ownership.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/06_runtime/HISTORY_AND_RUN_INDEX_MODEL.md` | `02_ARCHITECTURE/services/13_History_Run_Index_Model.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/02_architecture/SYSTEM_OVERVIEW.md` | `02_ARCHITECTURE/01_System_Architecture.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/06_routes/ROUTE_TO_CONTRACT_MAP.md` | `02_ARCHITECTURE/06_Route_To_Contract_Map.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/06_routes/MCP_API_ROUTE_OVERLAY.md` | `02_ARCHITECTURE/06_MCP_API_Route_Overlay.md` | active_canonical | migrated | removed family terms | yes |
| AFX .context | `.context/06_apps/ADMIN_APP_SPEC.md` | `02_ARCHITECTURE/07_App_Surface_Model.md` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — P1 Secrecy / Entitlement

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/03_secrecy/SECRECY_MODEL.md` | `07_GOVERNANCE/Secrecy/01_Secrecy_Model/01_Secrecy_Model.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/ENTITLEMENT_MATRIX.md` | `07_GOVERNANCE/Entitlement/01_Entitlement_Matrix/01_Entitlement_Matrix.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/PRICE_PLAN.md` | `07_GOVERNANCE/Entitlement/02_Plan_Limits/01_Price_Plan.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/PLAN_LIMITS.yaml` | `07_GOVERNANCE/Entitlement/02_Plan_Limits/02_Plan_Limits.yaml` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/FEATURE_EXPOSURE_MATRIX.yaml` | `07_GOVERNANCE/Entitlement/03_Feature_Exposure_Matrix/01_Feature_Exposure_Matrix.yaml` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/BILLING_GATES.md` | `07_GOVERNANCE/Entitlement/04_Billing_Gates/01_Billing_Gates.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/RECOVERY_TIER_ENTITLEMENT.md` | `04_KNOWLEDGE/Recovery/02_Recovery_Tier_Entitlement/01_Recovery_Tier_Entitlement.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/entitlement/recovery_tier_entitlement.yaml` | `07_GOVERNANCE/Contracts/06_Recovery_Tier_Entitlement_Contract/01_Recovery_Tier_Entitlement_Contract.yaml` | active_canonical | migrated | no forbidden terms | yes |

## Migrated Files — P1 Validation (22 files)

| Original Source | Source Path | Target Path | Status | Import Type | Sanitization | Validated |
|---|---|---|---|---|---|---|
| AFX .context | `.context/08_validation/00_VALIDATION_STRATEGY.md` | `08_VALIDATION/01_Governance_Context_Validation/01_Governance_Context_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/01_GOVERNANCE_CONTEXT_VALIDATION.md` | `08_VALIDATION/01_Governance_Context_Validation/02_Governance_Context_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/02_CONTRACT_VALIDATION.md` | `08_VALIDATION/02_Contract_Validation/01_Contract_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/03_SECRECY_PLACEMENT_VALIDATION.md` | `08_VALIDATION/03_Secrecy_Placement_Validation/01_Secrecy_Placement_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/04_ROUTE_TO_CONTRACT_VALIDATION.md` | `08_VALIDATION/04_Route_To_Contract_Validation/01_Route_To_Contract_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/05_SERVICE_OWNERSHIP_VALIDATION.md` | `08_VALIDATION/05_Service_Ownership_Validation/01_Service_Ownership_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/06_ENTITLEMENT_READINESS_VALIDATION.md` | `08_VALIDATION/06_Entitlement_Readiness_Validation/01_Entitlement_Readiness_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/07_DETERMINISM_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/01_Determinism_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/07_TENANCY_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/02_Tenancy_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/07_TENANT_ISOLATION_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/03_Tenant_Isolation_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/08_AUDIT_DURABILITY_VALIDATION.md` | `08_VALIDATION/08_Audit_Durability_Validation/01_Audit_Durability_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/08_DETERMINISM_REPLAY_VALIDATION.md` | `08_VALIDATION/08_Determinism_Replay_Validation/01_Determinism_Replay_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/09_AUDITABILITY_VALIDATION.md` | `08_VALIDATION/09_Auditability_Validation/01_Auditability_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/09_DEPLOY_BUNDLE_VALIDATION.md` | `08_VALIDATION/09_Deploy_Bundle_Validation/01_Deploy_Bundle_Validation_A.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/10_DEPLOY_BUNDLE_VALIDATION.md` | `08_VALIDATION/09_Deploy_Bundle_Validation/02_Deploy_Bundle_Validation_B.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/11_CUTOVER_ROLLBACK_GATE_VALIDATION.md` | `08_VALIDATION/10_Cutover_Rollback_Validation/01_Cutover_Rollback_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/12_CONTEXT_OBSIDIAN_INVENTORY_VALIDATION.md` | `08_VALIDATION/11_Context_Obsidian_Inventory_Validation/01_Context_Obsidian_Inventory_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/13_PHYSICAL_VS_DOCUMENTED_IMPLEMENTATION_VALIDATION.md` | `08_VALIDATION/12_Physical_Vs_Documented_Implementation_Validation/01_Physical_Vs_Documented_Implementation_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/14_CI_GOVERNANCE_COVERAGE_VALIDATION.md` | `08_VALIDATION/13_CI_Governance_Coverage_Validation/01_CI_Governance_Coverage_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/15_COMMERCIAL_READINESS_VALIDATION.md` | `08_VALIDATION/14_Commercial_Readiness_Validation/01_Commercial_Readiness_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/16_AGENT_PROGRAMMING_TASK_VALIDATION.md` | `08_VALIDATION/15_Agent_Programming_Task_Validation/01_Agent_Programming_Task_Validation.md` | active_canonical | migrated | no forbidden terms | yes |
| AFX .context | `.context/08_validation/17_ENGINE_CAPABILITY_COVERAGE_VALIDATION.md` | `08_VALIDATION/16_Engine_Capability_Coverage_Validation/01_Engine_Capability_Coverage_Validation.md` | active_canonical | migrated | no forbidden terms | yes |

## Archive — Reference Only (Pre-Migration)

| Original Source | Source Path | Target Path | Status | Import Type | Validated |
|---|---|---|---|---|---|
| Pre-migration | `01_IDENTITY/*` | `99_ARCHIVE/Reference_Only/` | archive_only | archived | yes |
| Pre-migration | `02_ARCHITECTURE/CONSOLIDATED_SYSTEM_ARCHITECTURE.md` | `99_ARCHIVE/Reference_Only/CONSOLIDATED_SYSTEM_ARCHITECTURE.md` | archive_only | archived | yes |
| Pre-migration | `02_ARCHITECTURE/ENGINE_CONTRACTS.md` | `99_ARCHIVE/Reference_Only/ENGINE_CONTRACTS.md` | archive_only | archived | yes |
| Pre-migration | `authority/*` | `99_ARCHIVE/Reference_Only/` | archive_only | archived | yes |
| Pre-migration | Various `_index.md` files | `99_ARCHIVE/Reference_Only/` | archive_only | archived | yes |

## Related

- [[00_INDEX]]
- [[90_META/02_Rename_Manifest]]
- [[90_META/03_Link_Audit]]
- [[90_META/04_Drift_Register]]
