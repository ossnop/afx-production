---
id: 90_META_02_Rename_Manifest
title: "02 Rename Manifest"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Rename Manifest

Records every file that was renamed during this migration from the old vault structure to the new `marsci_brain/` portable Obsidian structure.

## Schema

| Field | Description |
|---|---|
| `old_path` | Original path in the vault root |
| `new_path` | New path inside `marsci_brain/` |
| `reason` | Reason for rename (normalize naming, restructure, archive) |
| `link_rewrite_completed` | `yes` \| `no` |
| `frontmatter_added` | `yes` \| `no` |
| `status` | `done` \| `pending` \| `blocked` |

## Brain Files (5)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `00_BRAIN/Brain_SSOT_Spec_v1.md` | `01_BRAIN/01_Brain_SSOT/01_Brain_SSOT.md` | normalize naming | yes | done |
| `00_BRAIN/Layer_Contracts_v1.md` | `01_BRAIN/02_Layer_Contracts/01_Layer_Contracts.md` | normalize naming | yes | done |
| `00_BRAIN/Reasoning_Protocol_v1.md` | `01_BRAIN/03_Reasoning_Protocol/01_Reasoning_Protocol.md` | normalize naming | yes | done |
| `00_BRAIN/Uncertainty_Rules_v1.md` | `01_BRAIN/04_Uncertainty_Rules/01_Uncertainty_Rules.md` | normalize naming | yes | done |
| `00_BRAIN/Validation_Positioning_v1.md` | `01_BRAIN/05_Validation_Positioning/01_Validation_Positioning.md` | normalize naming | yes | done |

## Architecture Files (17)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `02_ARCHITECTURE/runtime/SYSTEM_OVERVIEW.md` | `02_ARCHITECTURE/01_System_Architecture.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/pipeline-chain.md` | `02_ARCHITECTURE/02_Pipeline_Chain.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/stage-index.md` | `02_ARCHITECTURE/03_Stage_Index.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/routes/ROUTE_TO_CONTRACT_MAP.md` | `02_ARCHITECTURE/06_Route_To_Contract_Map.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/routes/MCP_API_ROUTE_OVERLAY.md` | `02_ARCHITECTURE/06_MCP_API_Route_Overlay.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/apps/ADMIN_APP_SPEC.md` | `02_ARCHITECTURE/07_App_Surface_Model.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/EDGE_API_SPEC.md` | `02_ARCHITECTURE/services/01_Edge_API_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/INTAKE_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/02_Intake_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/RESULT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/03_Result_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/DECISION_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/04_Decision_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/DECISION_WORKER_SPEC.md` | `02_ARCHITECTURE/services/05_Decision_Worker_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/AUDIT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/06_Audit_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/EXPORT_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/07_Export_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/AUTH_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/08_Auth_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/BILLING_SERVICE_SPEC.md` | `02_ARCHITECTURE/services/09_Billing_Service_Spec.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/SERVICE_COMMUNICATION_RULES.md` | `02_ARCHITECTURE/services/10_Service_Communication_Rules.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/SERVICE_OWNERSHIP_MATRIX.md` | `02_ARCHITECTURE/services/11_Service_Ownership_Matrix.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/services/MCP_API_SERVICE_OWNERSHIP_OVERLAY.md` | `02_ARCHITECTURE/services/12_MCP_API_Service_Ownership.md` | normalize naming | yes | done |
| `02_ARCHITECTURE/runtime/HISTORY_AND_RUN_INDEX_MODEL.md` | `02_ARCHITECTURE/services/13_History_Run_Index_Model.md` | normalize naming | yes | done |

## Stage Files (11)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `03_STAGES/S00_STAGE_SPECIFICATION.md` | `03_STAGES/S00_Intake_Capture/S00_Intake_Capture.md` | normalize naming | yes | done |
| `03_STAGES/S01_STAGE_SPECIFICATION.md` | `03_STAGES/S01_Normalize_Validate/S01_Normalize_Validate.md` | normalize naming | yes | done |
| `03_STAGES/S02_STAGE_SPECIFICATION.md` | `03_STAGES/S02_KPI_Construction/S02_KPI_Construction.md` | normalize naming | yes | done |
| `03_STAGES/S03_STAGE_SPECIFICATION.md` | `03_STAGES/S03_Lane_Resolution/S03_Lane_Resolution.md` | normalize naming | yes | done |
| `03_STAGES/S04_STAGE_SPECIFICATION.md` | `03_STAGES/S04_Signature_Pattern_Resolution/S04_Signature_Pattern_Resolution.md` | normalize naming | yes | done |
| `03_STAGES/S05_STAGE_SPECIFICATION.md` | `03_STAGES/S05_RCA_Core/S05_RCA_Core.md` | normalize naming | yes | done |
| `03_STAGES/S06_STAGE_SPECIFICATION.md` | `03_STAGES/S06_Regime_Scenario_Boundary/S06_Regime_Scenario_Boundary.md` | normalize naming | yes | done |
| `03_STAGES/S07_STAGE_SPECIFICATION.md` | `03_STAGES/S07_Policy_Claim_Readiness/S07_Policy_Claim_Readiness.md` | normalize naming | yes | done |
| `03_STAGES/S08_STAGE_SPECIFICATION.md` | `03_STAGES/S08A_Cross_Surface_Reconciliation/S08A_Cross_Surface_Reconciliation.md` | S08→S08A canonical rename | yes | done |
| `03_STAGES/S08A_STAGE_SPECIFICATION.md` | Merged into S08A above | duplicate source | n/a | done |
| `03_STAGES/S08B_STAGE_SPECIFICATION.md` | `03_STAGES/S08B_Signature_Output/S08B_Signature_Output.md` | normalize naming | yes | done |
| `03_STAGES/S09_STAGE_SPECIFICATION.md` | `03_STAGES/S09_Governed_Packaging_Exposure_Gate/S09_Governed_Packaging_Exposure_Gate.md` | normalize naming | yes | done |
| `03_STAGES/S10_STAGE_SPECIFICATION.md` | `03_STAGES/S10_Output_Orchestration/S10_Output_Orchestration.md` | normalize naming | yes | done |

## Knowledge Files (22)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `04_KNOWLEDGE/vault/Vault_Schema_v1.md` | `04_KNOWLEDGE/AFX/00_Vault_Schema/01_Vault_Schema.md` | restructure | yes | done |
| `04_KNOWLEDGE/afx/AFX_Spec_v1.md` | `04_KNOWLEDGE/AFX/01_AFX_Spec/01_AFX_Spec.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/afx/Anchor_Dictionary.md` | `04_KNOWLEDGE/AFX/02_Anchor_Dictionary/01_Anchor_Dictionary.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/afx/Flow_Dictionary.md` | `04_KNOWLEDGE/AFX/03_Flow_Dictionary/01_Flow_Dictionary.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/afx/Exception_Dictionary.md` | `04_KNOWLEDGE/AFX/04_Exception_Dictionary/01_Exception_Dictionary.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/afx/AFX_Reading_Rules.md` | `04_KNOWLEDGE/AFX/05_AFX_Reading_Rules/01_AFX_Reading_Rules.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/domain/MarSci_Domain_Spec_v1.md` | `04_KNOWLEDGE/Domain/01_MarSci_Domain_Spec/01_MarSci_Domain_Spec.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/translations/Brain_to_MarSci_Translation_v1.md` | `04_KNOWLEDGE/Domain/02_Brain_To_MarSci_Translation/01_Brain_To_MarSci_Translation.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/translations/Components_to_Operational_Ontology_Translation_v1.md` | `04_KNOWLEDGE/Domain/03_Component_To_Operational_Ontology/01_Component_To_Operational_Ontology.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/maps/Component_Signature_Drift_KPI_Map_v1.md` | `04_KNOWLEDGE/Domain/04_Component_Signature_Drift_KPI_Map/01_Component_Signature_Drift_KPI_Map.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/data/PAID_MEDIA_CAPABILITY_MODEL.md` | `04_KNOWLEDGE/Data/01_Paid_Media_Capability_Model/01_Paid_Media_Capability_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/data/SOURCE_PROFILE_MODEL.md` | `04_KNOWLEDGE/Data/02_Source_Profile_Registry/01_Source_Profile_Registry.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/data/OUTCOME_TRUTH_MODEL.md` | `04_KNOWLEDGE/Data/03_Outcome_Truth_Model/01_Outcome_Truth_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/data/DATA_READINESS_GATES.md` | `04_KNOWLEDGE/Data/04_Data_Readiness_Gates/01_Data_Readiness_Gates.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | `04_KNOWLEDGE/Data/05_Temporal_Horizon_Baseline_Model/01_Temporal_Horizon_Baseline_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/data/KPI_STATUS_MODEL.md` | `04_KNOWLEDGE/KPI/01_KPI_Status_Model/01_KPI_Status_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/formulas/DERIVATION_RULES.md` | `04_KNOWLEDGE/KPI/03_Formula_Derivation_Rules/01_Formula_Derivation_Rules.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/lanes/RCA_SYSTEM.md` | `04_KNOWLEDGE/Lanes/01_Lane_Model/01_Lane_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/lanes/lane-model.md` | `04_KNOWLEDGE/Lanes/02_Lane_State_Model/01_Lane_State_Model.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md` | `04_KNOWLEDGE/Signatures/01_Signature_System/01_Signature_System.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/evidence-confidence/evidence-confidence.md` | `04_KNOWLEDGE/Evidence/01_Evidence_Confidence/01_Evidence_Confidence.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/contradictions/contradiction-logic.md` | `04_KNOWLEDGE/Evidence/02_Contradiction_Logic/01_Contradiction_Logic.md` | normalize naming | yes | done |
| `04_KNOWLEDGE/recovery/RECOVERY_WINDOW_MODEL.md` | `04_KNOWLEDGE/Recovery/01_Recovery_Window_Model/01_Recovery_Window_Model.md` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/RECOVERY_TIER_ENTITLEMENT.md` | `04_KNOWLEDGE/Recovery/02_Recovery_Tier_Entitlement/01_Recovery_Tier_Entitlement.md` | restructure | yes | done |

## Governance Files (13)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/01_Readiness_Gate_Contract.yaml` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/CONTRACT_STRATEGY.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/02_Contract_Strategy.md` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/L1_TO_L2_HANDOFF_CONTRACT.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/03_L1_To_L2_Handoff_Contract.md` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/LAYER_2_OUTPUT_CONTRACTS.md` | `07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/04_Layer_2_Output_Contracts.md` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `07_GOVERNANCE/Contracts/04_Structured_Error_State_Contract/01_Structured_Error_State_Contract.md` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `07_GOVERNANCE/Contracts/05_Export_Projection_Contract/01_Export_Projection_Contract.md` | normalize naming | yes | done |
| `07_GOVERNANCE/contracts/recovery_tier_entitlement.yaml` | `07_GOVERNANCE/Contracts/06_Recovery_Tier_Entitlement_Contract/01_Recovery_Tier_Entitlement_Contract.yaml` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/ENTITLEMENT_MATRIX.md` | `07_GOVERNANCE/Entitlement/01_Entitlement_Matrix/01_Entitlement_Matrix.md` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/PRICE_PLAN.md` | `07_GOVERNANCE/Entitlement/02_Plan_Limits/01_Price_Plan.md` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/PLAN_LIMITS.yaml` | `07_GOVERNANCE/Entitlement/02_Plan_Limits/02_Plan_Limits.yaml` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/FEATURE_EXPOSURE_MATRIX.yaml` | `07_GOVERNANCE/Entitlement/03_Feature_Exposure_Matrix/01_Feature_Exposure_Matrix.yaml` | normalize naming | yes | done |
| `07_GOVERNANCE/entitlement/BILLING_GATES.md` | `07_GOVERNANCE/Entitlement/04_Billing_Gates/01_Billing_Gates.md` | normalize naming | yes | done |
| `07_GOVERNANCE/secrecy/SECRECY_MODEL.md` | `07_GOVERNANCE/Secrecy/01_Secrecy_Model/01_Secrecy_Model.md` | normalize naming | yes | done |

## Validation Files (22)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `08_VALIDATION/00_VALIDATION_STRATEGY.md` | `08_VALIDATION/01_Governance_Context_Validation/01_Governance_Context_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/01_GOVERNANCE_CONTEXT_VALIDATION.md` | `08_VALIDATION/01_Governance_Context_Validation/02_Governance_Context_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/02_CONTRACT_VALIDATION.md` | `08_VALIDATION/02_Contract_Validation/01_Contract_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/03_SECRECY_PLACEMENT_VALIDATION.md` | `08_VALIDATION/03_Secrecy_Placement_Validation/01_Secrecy_Placement_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/04_ROUTE_TO_CONTRACT_VALIDATION.md` | `08_VALIDATION/04_Route_To_Contract_Validation/01_Route_To_Contract_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/05_SERVICE_OWNERSHIP_VALIDATION.md` | `08_VALIDATION/05_Service_Ownership_Validation/01_Service_Ownership_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/06_ENTITLEMENT_READINESS_VALIDATION.md` | `08_VALIDATION/06_Entitlement_Readiness_Validation/01_Entitlement_Readiness_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/07_DETERMINISM_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/01_Determinism_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/07_TENANCY_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/02_Tenancy_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/07_TENANT_ISOLATION_VALIDATION.md` | `08_VALIDATION/07_Determinism_Validation/03_Tenant_Isolation_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/08_AUDIT_DURABILITY_VALIDATION.md` | `08_VALIDATION/08_Audit_Durability_Validation/01_Audit_Durability_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/08_DETERMINISM_REPLAY_VALIDATION.md` | `08_VALIDATION/08_Determinism_Replay_Validation/01_Determinism_Replay_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/09_AUDITABILITY_VALIDATION.md` | `08_VALIDATION/09_Auditability_Validation/01_Auditability_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/09_DEPLOY_BUNDLE_VALIDATION.md` | `08_VALIDATION/09_Deploy_Bundle_Validation/01_Deploy_Bundle_Validation_A.md` | normalize naming | yes | done |
| `08_VALIDATION/10_DEPLOY_BUNDLE_VALIDATION.md` | `08_VALIDATION/09_Deploy_Bundle_Validation/02_Deploy_Bundle_Validation_B.md` | normalize naming | yes | done |
| `08_VALIDATION/11_CUTOVER_ROLLBACK_GATE_VALIDATION.md` | `08_VALIDATION/10_Cutover_Rollback_Validation/01_Cutover_Rollback_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/12_CONTEXT_OBSIDIAN_INVENTORY_VALIDATION.md` | `08_VALIDATION/11_Context_Obsidian_Inventory_Validation/01_Context_Obsidian_Inventory_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/13_PHYSICAL_VS_DOCUMENTED_IMPLEMENTATION_VALIDATION.md` | `08_VALIDATION/12_Physical_Vs_Documented_Implementation_Validation/01_Physical_Vs_Documented_Implementation_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/14_CI_GOVERNANCE_COVERAGE_VALIDATION.md` | `08_VALIDATION/13_CI_Governance_Coverage_Validation/01_CI_Governance_Coverage_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/15_COMMERCIAL_READINESS_VALIDATION.md` | `08_VALIDATION/14_Commercial_Readiness_Validation/01_Commercial_Readiness_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/16_AGENT_PROGRAMMING_TASK_VALIDATION.md` | `08_VALIDATION/15_Agent_Programming_Task_Validation/01_Agent_Programming_Task_Validation.md` | normalize naming | yes | done |
| `08_VALIDATION/17_ENGINE_CAPABILITY_COVERAGE_VALIDATION.md` | `08_VALIDATION/16_Engine_Capability_Coverage_Validation/01_Engine_Capability_Coverage_Validation.md` | normalize naming | yes | done |

## Output and Workflows (8)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md` | `06_OUTPUT/02_Public_Safe_Vocabulary/01_Public_Safe_Vocabulary.md` | normalize naming | yes | done |
| `06_OUTPUT/governed-description.md` | `06_OUTPUT/03_Governed_Description/01_Governed_Description.md` | normalize naming | yes | done |
| `07_GOVERNANCE/projection/RECOVERY_PUBLIC_SAFE_PROJECTION.md` | `06_OUTPUT/05_Recovery_Public_Safe_Projection/01_Recovery_Public_Safe_Projection.md` | restructure | yes | done |
| `05_WORKFLOWS/01_noise_filtering_triage.md` | `05_WORKFLOWS/01_Noise_Filtering_Triage/01_Noise_Filtering_Triage.md` | normalize naming | yes | done |
| `05_WORKFLOWS/02_layer_localization.md` | `05_WORKFLOWS/02_Layer_Localization/01_Layer_Localization.md` | normalize naming | yes | done |
| `05_WORKFLOWS/03_afx_code_translation.md` | `05_WORKFLOWS/03_AFX_Code_Translation/01_AFX_Code_Translation.md` | normalize naming | yes | done |
| `05_WORKFLOWS/04_recovery_playbooks.md` | `05_WORKFLOWS/04_Recovery_Playbooks/01_Recovery_Playbooks.md` | normalize naming | yes | done |
| `05_WORKFLOWS/05_cookieless_measurement.md` | `05_WORKFLOWS/05_Cookieless_Measurement/01_Cookieless_Measurement.md` | normalize naming | yes | done |
| `05_WORKFLOWS/usps_differentiation.md` | `05_WORKFLOWS/06_USPs_Differentiation/01_USPs_Differentiation.md` | normalize naming | yes | done |

## Home (1)

| Old Path | New Path | Reason | Link Rewrite | Status |
|---|---|---|---|---|
| `00_HOME/HOME.md` | `00_HOME.md` | restructure | yes | done |

## PATCH-009: Root Taxonomy Cleanup (2026-05-19)

Archived root folders removed from active brain:

| Old Path | New Path | Reason | Status |
|---|---|---|---|
| `_meta/` | `90_META/` | consolidated into canonical meta | done |
| `00_BRAIN/` | (removed) | was empty, no content | done |
| `01_IDENTITY/` | `99_ARCHIVE/Reference_Only/IDENTITY/` | legacy, non-core | archived |
| `02_ARCHITECTURE/` | `99_ARCHIVE/Reference_Only/ARCHITECTURE/` | structural reference | archived |
| `03_STAGES/` | (removed) | was empty, no content | done |
| `04_KNOWLEDGE/` | `99_ARCHIVE/Reference_Only/KNOWLEDGE/` | legacy domain reference | archived |
| `05_WORKFLOWS/` | (removed) | was empty, no content | done |
| `07_GOVERNANCE/` | (removed) | was empty, no content | done |
| `08_VALIDATION/` | (removed) | was empty, no content | done |
| `08_APPENDIX/` | `99_ARCHIVE/Reference_Only/APPENDIX/` | reference only | archived |
| `authority/` | `99_ARCHIVE/Reference_Only/AUTHORITY/` | reference governance | archived |
| `.git_commit_msg.txt` | `99_ARCHIVE/Deprecated/` | working draft | archived |
| `INDEX.base` | `99_ARCHIVE/Deprecated/` | obsolete | archived |
| `00_HOME/` | (removed) | was empty directory | done |
| `brain-vault.canvas` | (removed) | non-authority tooling | removed |

## Related

- [[00_INDEX]]
- [[90_META/01_Source_Mapping]]
- [[90_META/03_Link_Audit]]
