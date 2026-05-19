---

id: source-inventory
title: "90 Source Inventory"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 90_META/01_Source_Mapping
  - 90_META/08_Unresolved_Items
  - 90_META/09_Decision_Coverage_Map
---

# 90 Source Inventory

Complete registry of all sources used to build the MarSci brain. Every active file's `source_ids` frontmatter field must reference at least one Source ID from this table.

## Schema

| Source ID | Source Family | Original Path / Name | Available? | Used? | Disposition |

## MarSci Brain Build Sources

| Source ID | Source Family | Original Path / Name | Available? | Used? | Disposition |
|---|---|---|---|---|---|
| USER-DIR-001 | User Directive | Build Lean Portable MarSci Agent Brain SSOT | yes | yes | active_core |
| AFX-BRAIN-SSOT | Brain SSOT | 01_BRAIN/01_Brain_SSOT/01_Brain_SSOT.md | yes | yes | active_core |
| AFX-LAYER-CONTRACTS | Layer Contracts | 01_BRAIN/02_Layer_Contracts/01_Layer_Contracts.md | yes | yes | active_core |
| AFX-REASONING-PROTOCOL | Reasoning Protocol | 01_BRAIN/03_Reasoning_Protocol/01_Reasoning_Protocol.md | yes | yes | active_core |
| AFX-UNCERTAINTY-RULES | Uncertainty Rules | 01_BRAIN/04_Uncertainty_Rules/01_Uncertainty_Rules.md | yes | yes | active_core |
| AFX-VALIDATION-POSITIONING | Validation Positioning | 01_BRAIN/05_Validation_Positioning/01_Validation_Positioning.md | yes | yes | active_supporting |
| AFX-AFX-SPEC | AFX Spec | 04_KNOWLEDGE/AFX/01_AFX_Spec/01_AFX_Spec.md | yes | yes | active_core |
| AFX-VAULT-SCHEMA | Vault Schema | 04_KNOWLEDGE/AFX/00_Vault_Schema/01_Vault_Schema.md | yes | yes | active_core |
| AFX-MARSCI-DOMAIN | MarSci Domain Spec | 04_KNOWLEDGE/Domain/01_MarSci_Domain_Spec/01_MarSci_Domain_Spec.md | yes | yes | active_core |
| AFX-LANE-MODEL | Lane Model | 04_KNOWLEDGE/Lanes/01_Lane_Model/01_Lane_Model.md | yes | yes | active_core |
| AFX-RECOVERY-WINDOW | Recovery Window Model | 04_KNOWLEDGE/Recovery/01_Recovery_Window_Model/01_Recovery_Window_Model.md | yes | yes | active_core |
| AFX-RECOVERY-ENTITLEMENT | Recovery Tier Entitlement | 04_KNOWLEDGE/Recovery/02_Recovery_Tier_Entitlement/01_Recovery_Tier_Entitlement.md | yes | yes | active_core |
| AFX-SIGNATURE-SYSTEM | Signature System | 04_KNOWLEDGE/Signatures/01_Signature_System/01_Signature_System.md | yes | yes | active_core |
| AFX-EVIDENCE-CONFIDENCE | Evidence Confidence | 04_KNOWLEDGE/Evidence/01_Evidence_Confidence/01_Evidence_Confidence.md | yes | yes | active_core |
| AFX-CONTRADICTION-LOGIC | Contradiction Logic | 04_KNOWLEDGE/Evidence/02_Contradiction_Logic/01_Contradiction_Logic.md | yes | yes | active_core |
| AFX-S00 | Stage S00 | 03_STAGES/S00_Intake_Capture/S00_Intake_Capture.md | yes | yes | active_core |
| AFX-S01 | Stage S01 | 03_STAGES/S01_Normalize_Validate/S01_Normalize_Validate.md | yes | yes | active_core |
| AFX-S02 | Stage S02 | 03_STAGES/S02_KPI_Construction/S02_KPI_Construction.md | yes | yes | active_core |
| AFX-S03 | Stage S03 | 03_STAGES/S03_Lane_Resolution/S03_Lane_Resolution.md | yes | yes | active_core |
| AFX-S04 | Stage S04 | 03_STAGES/S04_Signature_Pattern_Resolution/S04_Signature_Pattern_Resolution.md | yes | yes | active_core |
| AFX-S05 | Stage S05 | 03_STAGES/S05_RCA_Core/S05_RCA_Core.md | yes | yes | active_core |
| AFX-S06 | Stage S06 | 03_STAGES/S06_Regime_Scenario_Boundary/S06_Regime_Scenario_Boundary.md | yes | yes | active_core |
| AFX-S07 | Stage S07 | 03_STAGES/S07_Policy_Claim_Readiness/S07_Policy_Claim_Readiness.md | yes | yes | active_core |
| AFX-S08 | Stage S08 | 03_STAGES/S08_Recovery_Action_Direction/S08_Recovery_Action_Direction.md | yes | yes | deprecated |
| AFX-S08A | Stage S08A | 03_STAGES/S08A_Cross_Surface_Reconciliation/S08A_Cross_Surface_Reconciliation.md | yes | yes | active_core |
| AFX-S08B | Stage S08B | 03_STAGES/S08B_Signature_Output/S08B_Signature_Output.md | yes | yes | active_core |
| AFX-S09 | Stage S09 | 03_STAGES/S09_Governed_Packaging_Exposure/S09_Governed_Packaging_Exposure.md | yes | yes | active_core |
| AFX-S10 | Stage S10 | 03_STAGES/S10_Output_Orchestration/S10_Output_Orchestration.md | yes | yes | active_core |
| AFX-EDGE-SERVICE | Edge Service | 02_ARCHITECTURE/services/01_Edge_API_Spec.md | yes | yes | active_supporting |
| AFX-INTAKE-SERVICE | Intake Service | 02_ARCHITECTURE/services/02_Intake_Processing_Spec.md | yes | yes | active_supporting |
| AFX-RESULT-SERVICE | Result Service | 02_ARCHITECTURE/services/03_Result_Service_Spec.md | yes | yes | active_supporting |
| AFX-DECISION-SERVICE | Decision Service | 02_ARCHITECTURE/services/04_Decision_Service_Spec.md | yes | yes | active_supporting |
| AFX-DECISION-WORKER | Decision Worker | 02_ARCHITECTURE/services/05_Decision_Worker_Spec.md | yes | yes | active_supporting |
| AFX-AUDIT-SERVICE | Audit Service | 02_ARCHITECTURE/services/06_Audit_Service_Spec.md | yes | yes | active_supporting |
| AFX-EXPORT-SERVICE | Export Service | 02_ARCHITECTURE/services/07_Export_Service_Spec.md | yes | yes | active_supporting |
| AFX-AUTH-SERVICE | Auth Service | 02_ARCHITECTURE/services/08_Auth_Service_Spec.md | yes | yes | active_supporting |
| AFX-BILLING-SERVICE | Billing Service | 02_ARCHITECTURE/services/09_Billing_Service_Spec.md | yes | yes | active_supporting |
| AFX-ROUTE-TO-CONTRACT | Route To Contract Map | 02_ARCHITECTURE/06_Route_To_Contract_Map.md | yes | yes | active_supporting |
| AFX-MCP-API-OVERLAY | MCP API Route Overlay | 02_ARCHITECTURE/06_MCP_API_Route_Overlay.md | yes | yes | active_supporting |
| AFX-APP-SURFACE | App Surface Model | 02_ARCHITECTURE/07_App_Surface_Model.md | yes | yes | active_supporting |
| AFX-READINESS-GATE | Readiness Gate Contract | 07_GOVERNANCE/Contracts/01_Readiness_Gate_Contract/01_Readiness_Gate_Contract.yaml | yes | yes | active_supporting |
| AFX-RECOVERY-ENTITLEMENT-CONTRACT | Recovery Tier Entitlement YAML | 07_GOVERNANCE/Contracts/03_Recovery_Tier_Entitlement/01_Recovery_Tier_Entitlement.yaml | yes | yes | active_supporting |
| AFX-EXPORT-PROJECTION | Export Projection Contract | 07_GOVERNANCE/Contracts/05_Export_Projection_Contract/01_Export_Projection_Contract.md | yes | yes | active_supporting |

## Disposition Key

| Disposition | Meaning |
|---|---|
| active_core | Primary source for core brain content — files derived directly from this |
| active_supporting | Supporting source — provides context, contracts, service specs |
| archived | Superseded or migrated — content preserved in 99_ARCHIVE/ only |

## Related

- [[90_META/01_Source_Mapping]] — Source-to-target lineage map
- [[90_META/08_Unresolved_Items]] — Missing/unresolved sources tracker
- [[90_META/09_Decision_Coverage_Map]] — Decision map for this inventory