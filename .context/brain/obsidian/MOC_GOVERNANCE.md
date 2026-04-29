---
uid: moc-governance
type: MOC
version: 1.0.0
created: 2026-04-30
---

# MOC — Governance

**Policy, audit, readiness, and public-safe rules.**

## Secrecy Model

Six-tier secrecy classification governs data exposure:

| Class | Label | Storage | Exposure |
|---|---|---|---|
| L0 | PUBLIC | Anywhere | Full |
| L1 | MEMBER | Tenant-isolated | Tier members |
| L2 | ADMIN | Admin-only | Admin only |
| L3 | INTERNAL | Internal only | Internal only |
| L4 | PROTECTED | Encrypted | Encrypted |
| L5 | SECRET | Strict | Strict |

See `.context/03_secrecy/00_SECRECY_MODEL.md`

## Data Classification

Data classification matrix governs every piece of data in the system. See `.context/03_secrecy/security/classification/DATA_CLASSIFICATION_MATRIX.yaml`

## Surface Exposure

Feature exposure by plan tier (Free, Pro, Enterprise). See `.context/01_product/product/FEATURE_EXPOSURE_MATRIX.yaml`

## Public-Safe Rules

- S10 output-service must not produce product-safe forecasts unless governance explicitly enables it
- No family dimension in active runtime
- No L3 modeling output released without policy readiness gate

See [[CONCEPTS#Public Safe Output]], [[CONCEPTS#No Family Runtime]]

## Audit Readiness

- Every stage carries `audit_refs`
- Evidence package produced at S10
- Validation strategy at `.context/08_validation/00_VALIDATION_STRATEGY.md`
- Validators in `afx/validators/`

## No Family Runtime Rule

Family must not be used as a routing, reconciliation, packaging, or decision dimension in active runtime. Family exists only in frozen L3 modeling output and archived historical context.

See [[CONCEPTS#No Family Runtime]]

## Production Readiness Gates

See Enterprise Production Ready Program at `.context/12_roadmap/Enterprise Production Ready Program/`

## Dev Agent Governance

Agents must follow:
- `.context/00_repo_governance/dev-agent/DEV_AGENT_CONSTITUTION.md`
- `.context/00_repo_governance/dev-agent/DEV_AGENT_BOUNDARY_RULES.md`
- `.context/00_repo_governance/dev-agent/DEV_AGENT_EXECUTION_PROTOCOL.md`

## Boundary Rules

See `.context/02_architecture/01_LAYER_BOUNDARY_RULES.md`
