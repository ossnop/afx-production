# AFX Context Index

Master index for all governance, architecture, security, product, and operational documentation in the AFX platform.

---

## 00 — Repo Governance

- [[.context/00_repo_governance/01_ACTIVE_PHASE|Active Phase]] — Current repository phase and priorities
- [[.context/00_repo_governance/02_LEGAL_POLICY_AUTHORITY_SUMMARY|Legal Policy Authority]] — Legal compliance requirements

### Legal Policies

- [[.context/00_repo_governance/legal/PRIVACY_POLICY|Privacy Policy]] — Customer data handling
- [[.context/00_repo_governance/legal/v2-Privacy Policy|Cookie Policy v2]] — Cookie and tracking tech
- [[.context/00_repo_governance/legal/v2-Cookie and Tracking Technologies Policy|Cookie Policy]] — Cookie and tracking tech
- [[.context/00_repo_governance/legal/DATA_RETENTION_POLICY|Data Retention]] — Retention schedules
- [[.context/00_repo_governance/legal/v2-Data Retention Policy|Data Retention v2]] — Retention schedules v2
- [[.context/00_repo_governance/legal/v2-Data Deletion Request|Data Deletion Request]] — Deletion procedures
- [[.context/00_repo_governance/legal/SUBPROCESSOR_REGISTRY|Subprocessors]] — Third-party processors
- [[.context/00_repo_governance/legal/v2-Sub-Processor List|Sub-Processor List v2]] — Third-party processors v2
- [[.context/00_repo_governance/legal/TERMS_OF_SERVICE|Terms of Service]] — Terms disclosure
- [[.context/00_repo_governance/legal/v2-Terms of Service|Terms of Service v2]] — Terms disclosure v2
- [[.context/00_repo_governance/legal/v2-Data Protection|Data Protection]] — Data protection policy
- [[.context/00_repo_governance/legal/v2-Data Processing Agreement|DPA]] — Data processing agreement
- [[.context/00_repo_governance/legal/v2-Pricing|Pricing]] — Pricing policy
- [[.context/00_repo_governance/legal/v2-No-Refund and Cancellation Policy|No-Refund Policy]] — Cancellation policy

### Dev-Agent

- [[.context/00_repo_governance/dev-agent/DEV_AGENT_CONSTITUTION|Dev-Agent Constitution]] — Agent operating rules

---

## 01 — Product

- [[.context/01_product/PLAN_LIMITS|Plan Limits]] — Plan quotas and limits
- [[.context/01_product/FEATURE_EXPOSURE_MATRIX|Feature Exposure]] — Feature gates by plan
- [[.context/01_product/BILLING_GATES|Billing Gates]] — Entitlement enforcement points

---

## 02 — Architecture

- [[.context/02_architecture/architecture/SYSTEM_OVERVIEW|System Overview]] — Repo state and AI usage policy
- [[.context/02_architecture/architecture/SAAS_ENTERPRISE_STRUCTURE|Enterprise Structure]] — Target platform structure
- [[.context/02_architecture/architecture/BOOTSTRAP_EXECUTION_ORDER|Bootstrap Order]] — Bootstrap execution sequence
- [[.context/02_architecture/architecture/IMPORT_BOUNDARY_RULES|Import Boundary]] — What may be imported
- [[.context/02_architecture/architecture/SERVICE_COMMUNICATION_RULES|Service Comm]] — Service-to-service rules
- [[.context/02_architecture/architecture/PLATFORM_BOUNDARY_AND_OWNERSHIP_MATRIX|Platform Boundary]] — Ownership matrix

---

## 03 — Secrecy & Security

- [[.context/03_secrecy/classification/DATA_CLASSIFICATION_MATRIX|Data Classification]] — L0–L5 data classes
- [[.context/03_secrecy/classification/SURFACE_EXPOSURE_MATRIX|Surface Exposure]] — PUBLIC/MEMBER/ADMIN/SECRET rules
- [[.context/03_secrecy/classification/SECRET_BOUNDARY_MATRIX|Secret Boundary]] — Secret storage boundaries
- [[.context/03_secrecy/classification/IP_PROTECTION_MATRIX|IP Protection]] — IP exposure rules
- [[.context/03_secrecy/classification/PROJECTION_RULES|Projection Rules]] — Output projection requirements
- [[.context/03_secrecy/access/ADMIN_ACCESS_POLICY|Admin Access]] — Workspace admin access rules
- [[.context/03_secrecy/access/TENANT_ISOLATION_ENFORCEMENT|Tenant Isolation]] — Multi-tenant enforcement
- [[.context/03_secrecy/access/BREAK_GLASS_POLICY|Break Glass]] — Emergency access procedures
- [[.context/03_secrecy/access/SUPPORT_ACCESS_POLICY|Support Access]] — Support staff access rules

---

## 04 — Contracts

- [[.context/04_contracts/00_CONTRACT_STRATEGY|Contract Strategy]] — Contract design principles
- [[.context/04_contracts/04_L1_TO_L2_HANDOFF_CONTRACT|L1→L2 Handoff]] — Layer 1 to Layer 2 contract
- [[.context/04_contracts/billing-webhook-contract/BILLING_WEBHOOK_AND_ENTITLEMENT_SYNC_CONTRACT|Billing Webhook]] — Billing sync

---

## 05 — Services

- [[.context/05_services/00_EDGE_API_SPEC|Edge API]] — Edge API specification
- [[.context/05_services/01_INTAKE_SERVICE_SPEC|Intake Service]] — Data intake service
- [[.context/05_services/02_RESULT_SERVICE_SPEC|Result Service]] — Result retrieval service
- [[.context/05_services/03_DECISION_SERVICE_SPEC|Decision Service]] — Decision intelligence service
- [[.context/05_services/04_DECISION_WORKER_SPEC|Decision Worker]] — Decision background worker
- [[.context/05_services/05_AUDIT_SERVICE_SPEC|Audit Service]] — Audit logging service
- [[.context/05_services/09_EXPORT_SERVICE_SPEC|Export Service]] — Export delivery service
- [[.context/05_services/10_AUTH_SERVICE_SPEC|Auth Service]] — Authentication service
- [[.context/05_services/11_BILLING_SERVICE_SPEC|Billing Service]] — Billing and entitlement service

---

## 06 — Apps

- [[.context/06_apps/02_ADMIN_APP_SPEC|Admin App]] — Admin surface specification
- [[.context/06_apps/04_ROUTE_TO_CONTRACT_MAP|Route Contract Map]] — Routes and their contracts

---

## 07 — Data Models

- [[.context/07_data/01_PAID_MEDIA_CAPABILITY_MODEL|Paid Media Model]] — Paid media capability definitions
- [[.context/07_data/02_SOURCE_PROFILE_REGISTRY|Source Registry]] — Source system registry
- [[.context/07_data/03_OUTCOME_TRUTH_MODEL|Outcome Truth]] — Outcome definition model
- [[.context/07_data/04_DATA_READINESS_GATES|Data Readiness]] — Data readiness gates
- [[.context/07_data/05_KPI_STATUS_MODEL|KPI Status]] — KPI status classification
- [[.context/07_data/06_FORMULA_AND_DERIVATION_RULES|Formulas]] — Formula derivation rules
- [[.context/07_data/07_LANE_STATE_AND_SIGNATURE_INPUT_MODEL|Lane State]] — Lane state model
- [[.context/07_data/08_TEMPORAL_HORIZON_AND_BASELINE_MODEL|Temporal Horizon]] — Temporal baselines

---

## 08 — Validation

- [[.context/08_validation/00_VALIDATION_STRATEGY|Validation Strategy]] — Validation approach
- [[.context/08_validation/01_GOVERNANCE_CONTEXT_VALIDATION|Governance Validation]] — Context validation
- [[.context/08_validation/02_CONTRACT_VALIDATION|Contract Validation]] — Contract compliance
- [[.context/08_validation/03_SECRECY_PLACEMENT_VALIDATION|Secrecy Validation]] — Secrecy enforcement
- [[.context/08_validation/04_ROUTE_TO_CONTRACT_VALIDATION|Route Validation]] — Route-contract alignment
- [[.context/08_validation/05_SERVICE_OWNERSHIP_VALIDATION|Ownership Validation]] — Service ownership checks
- [[.context/08_validation/06_ENTITLEMENT_READINESS_VALIDATION|Entitlement Validation]] — Entitlement readiness
- [[.context/08_validation/07_TENANT_ISOLATION_VALIDATION|Tenant Isolation]] — Tenant isolation verification
- [[.context/08_validation/08_AUDIT_DURABILITY_VALIDATION|Audit Durability]] — Audit write durability
- [[.context/08_validation/09_DEPLOY_BUNDLE_VALIDATION|Deploy Bundle]] — Deploy bundle validation

---

## 09 — Roadmap

(placeholder — use 12_roadmap for active roadmap files)

---

## 10 — Playbooks

(placeholder — ops/playbooks content)

---

## 11 — Decisions

- [[.context/11_decisions/00_ADR_INDEX|ADR Index]] — Architecture decision records
- [[.context/11_decisions/ADR-003_D1_TOPOLOGY|D1 Topology]] — D1 database topology
- [[.context/11_decisions/ADR-004_BINDING_NAMES|Binding Names]] — Binding naming conventions
- [[.context/11_decisions/ADR-005_PAGES_FIRST_ARCHITECTURE|Pages First]] — Pages-first architecture
- [[.context/11_decisions/ADR-006_AUTH_SESSION|Auth Session]] — Auth session/password verification
- [[.context/11_decisions/ADR-007_DUPLICATE_SURFACES|Duplicate Surfaces]] — Duplicate surfaces decision
- [[.context/11_decisions/ADR-008_CI_PROOF|CI Proof]] — CI proof requirements
- [[.context/11_decisions/ADR-009_E2E_PROOF|E2E Proof]] — E2E proof requirements

---

## Cloudflare

- [[.context/cloudflare/CLOUDFLARE_SERVICE_BINDING_MATRIX|Service Bindings]] — D1/R2/KV/Queue bindings
- [[.context/cloudflare/EDGE_BOUNDARY_MODEL|Edge Boundary]] — Edge runtime boundaries
- [[.context/cloudflare/KV_USAGE_POLICY|KV Policy]] — KV storage usage rules
- [[.context/cloudflare/R2_USAGE_POLICY|R2 Policy]] — R2 storage usage rules
- [[.context/cloudflare/RATE_LIMIT_POLICY|Rate Limits]] — Rate limiting rules
- [[.context/cloudflare/WAF_POLICY|WAF Policy]] — Web application firewall rules
- [[.context/cloudflare/TURNSTILE_POLICY|Turnstile]] — Turnstile bot protection
- [[.context/cloudflare/ZERO_TRUST_SURFACE_MATRIX|Zero Trust]] — Zero Trust surface rules

---

## Audit

- [[.context/audit/ENTERPRISE_TIER3_AUDIT_ANALYSIS_FRAMEWORK|Tier3 Audit]] — Enterprise audit framework
- [[.context/audit/EVIDENCE_REQUIREMENTS|Evidence Requirements]] — Evidence standards
- [[.context/audit/PASS_GRAMMAR|Pass Grammar]] — Pass/fail criteria language
- [[.context/audit/REPLAY_VALIDATION_RULES|Replay Rules]] — Replay validation rules
- [[.context/audit/TRACEABILITY_MATRIX|Traceability]] — Audit traceability matrix

---

## Sitemap

- [[.context/sitemap/SITEMAP|Platform Sitemap]] — Full platform route map

---

## Brain — Cognitive Architecture

- [[.context/brain/INDEX|Brain Index]] — Brain folder master index
- [[.context/brain/Brain_SSOT_Freeze_v1|SSOT Freeze]] — Single source of truth specification
- [[.context/brain/Brain_SSOT_Spec_v1|SSOT Spec]] — Brain SSOT operational spec
- [[.context/brain/Layer_Contracts_v1|Layer Contracts]] — Layer contract definitions
- [[.context/brain/Reasoning_Protocol_v1|Reasoning Protocol]] — Reasoning protocol rules
- [[.context/brain/Uncertainty_Rules_v1|Uncertainty Rules]] — Uncertainty handling
- [[.context/brain/Validation_Positioning_v1|Validation Positioning]] — Validation placement rules
- [[.context/brain/GAP_AUDIT_v1|GAP Audit]] — Gap audit documentation

---

## Vault — Knowledge Base

- [[.context/vault/INDEX|Vault Index]] — Vault folder master index
- [[.context/vault/AFX_Spec_v1|AFX Spec]] — AFX specification
- [[.context/vault/MarSci_Domain_Spec_v1|MarSci Domain]] — Marketing science domain spec
- [[.context/vault/Brain_to_MarSci_Translation_v1|Brain→MarSci Translation]] — Brain to MarSci translation
- [[.context/vault/Component_Signature_Drift_KPI_Map_v1|Component Drift KPI Map]] — Component signature drift mapping
- [[.context/vault/Components_to_Operational_Ontology_Translation_v1|Components→Ontology]] — Component to ontology translation
- [[.context/vault/Vault_Schema_v1|Vault Schema]] — Vault schema definition
- [[.context/vault/GAP_AUDIT_v1|GAP Audit]] — Knowledge vault gap audit

---

## Docs — Internal Documentation

- [[.context/docs/internal/developer-agent-usage|Developer Agent Usage]] — Human usage guide
- [[.context/docs/obsidian/*|Obsidian Docs]] — Obsidian-specific documentation

---

## Archives — Legacy & Archived Material

- [[.context/archives/working-drafts/*|Working Drafts]] — Work in progress drafts
- [[.context/archives/legacy-reference/*|Legacy Reference]] — Legacy reference material

---

*Last updated: 2026-04-29*