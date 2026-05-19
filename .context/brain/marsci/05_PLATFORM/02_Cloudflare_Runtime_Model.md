---

id: cloudflare-runtime-model
title: "02 Cloudflare Runtime Model"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-EDGE-SERVICE
  - AFX-INTAKE-SERVICE
  - AFX-RESULT-SERVICE
  - AFX-DECISION-SERVICE
  - AFX-DECISION-WORKER
  - AFX-AUDIT-SERVICE
  - AFX-EXPORT-SERVICE
  - AFX-AUTH-SERVICE
  - AFX-BILLING-SERVICE
related:
  - 05_PLATFORM/01_Website_App_Structure
  - 05_PLATFORM/05_MCP_API_Access_Layer
---

# 02 Cloudflare Runtime Model

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

**IMPORTANT:** This file is architecture reference — NOT implementation proof. It owns admission/gate logic, NOT diagnostic truth.

---

## Service Architecture

| Service | Layer | Responsibility | Key Constraint |
|---|---|---|---|
| **edge_gateway_worker** | L1 | S00/S01 — Intake and validation | Admission gate only |
| **intake_worker** | L1 | S00 — Raw intake processing | No diagnostic authority |
| **result_service** | L5 | S10 — Output orchestration and projection | Repackages only; no new diagnosis |
| **decision_service** | L2 | S02/S03 — KPI construction and lane resolution | Routing only |
| **decision_worker** | L3/L4 | S04/S05/S07/S08/S08A — Diagnostic reasoning | Core diagnostic logic |
| **audit_service** | L5 | Audit trail and governance verification | Validation and audit only |
| **export_service** | L5 | Export projection and formatting | Output projection only |
| **auth_service** | System | Authentication and entitlement checks | Entitlement only |
| **billing_service** | System | Billing triggers and tier management | Tier management only |

---

## Cloudflare Resources

| Resource | Use | Secrets? |
|---|---|---|
| **D1** | Structured data storage | No |
| **R2** | Binary/object storage | No |
| **KV** | Key-value caching | No |
| **Queues** | Async job processing | No |
| **Workers** | Service compute | No |
| **Secrets Manager** | Credentials and keys | **YES — secret_manager_only** |

---

## Admission vs Diagnostic Truth

| Aspect | Admission (This File) | Diagnostic Truth (Domain) |
|---|---|---|
| Owned by | Platform (05_PLATFORM) | Brain (01_CORE, 03_DOMAIN) |
| Controls | Who can enter, what gates pass | What claims are made |
| Authority | Entitlement, readiness, recovery gates | Evidence, measurement maturity, claim posture |

**Rule:** Platform admission gates do NOT grant diagnostic authority. A passed admission gate means the system is allowed to run — not that claims are valid.

---

## Forbidden Behaviors (Platform)

| Forbidden | Why |
|---|---|
| New recovery logic in S10 | S10 may only repackage authorized output |
| Cross-surface routing without S08A reconciliation | S08A owns cross-surface logic |
| Diagnostic claims in admission layer | Admission is gate logic only |
| Storing secrets in KV/R2/D1 | All secrets in secret_manager_only |

---

## Runtime Constraints

1. **No new diagnosis in S10** — S10 repackages, does not create
2. **No cross-surface claims without reconciliation** — S08A must resolve cross-surface signals
3. **Secrets in secret_manager_only** — no credentials in code or storage
4. **Audit trail on all diagnostic decisions** — audit_service owns this

---

## Related

- [[05_PLATFORM/01_Website_App_Structure]] — Surface model
- [[05_PLATFORM/05_MCP_API_Access_Layer]] — MCP/API access layer definition