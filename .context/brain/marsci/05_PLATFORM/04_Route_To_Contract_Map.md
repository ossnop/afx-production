---

id: route-to-contract-map
title: "04 Route To Contract Map"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-ROUTE-TO-CONTRACT
related:
  - 05_PLATFORM/05_MCP_API_Access_Layer
  - 02_ENGINE/02_Stage_Contracts
---

# 04 Route To Contract Map

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Route Registry

Every route must have a documented contract.

| Route | Method | Stage | Contract | Output Layer |
| ---|---|---|---|---|
| `/intake` | POST | S00 | intake_contract | internal |
| `/validate` | POST | S01 | validate_contract | internal |
| `/kpi/construct` | POST | S02 | kpi_contract | internal |
| `/lane/resolve` | POST | S03 | lane_contract | internal |
| `/signature/resolve` | POST | S04 | signature_contract | internal |
| `/rca/core` | POST | S05 | rca_contract | internal |
| `/claim/readiness` | POST | S07 | claim_readiness_contract | internal/O1 |
| `/recovery/direction` | POST | S08 | recovery_contract | internal/O1 |
| `/reconcile` | POST | S08A | cross_surface_contract | internal |
| `/output/project` | POST | S10 | output_contract | O1/O2/O3 |

---

## Contract Requirement

**Every route must have:**
1. Input contract documented
2. Output contract documented
3. Authorization chain defined
4. Error states enumerated
5. Audit event contract specified

---

## Authorization Chain

```
Request → Auth Service (verify token) → Entitlement Check (tier + window) → Stage Processing → Audit Event
```

---

## Error States

| Error Code | Severity | Meaning |
| ---|---|---|
| 400 | Major | Invalid input contract |
| 401 | Critical | Authentication failure |
| 403 | Major | Entitlement check fails |
| 422 | Major | Validation failure |
| 500 | Critical | Internal processing error |

---

## Admin Routes

All admin routes require: projection_required: true, audit_required: true

| Route | Surface | Secrecy | Owner Service | Required Role | Output Layer |
| ---|---|---|---|---|---|
| /admin/performance | admin-web | ADMIN | analytics_service | admin, analyst_admin | O3_internal |
| /admin/performance/journeys | admin-web | ADMIN | analytics_service | admin, analyst_admin | O3_internal |
| /admin/crm | admin-web | ADMIN | crm_service | admin, support_admin | O3_internal |
| /admin/crm/customers | admin-web | ADMIN | crm_service | admin, support_admin | O3_internal |
| /admin/discounts | admin-web | ADMIN | promotion_service | admin, billing_admin | O3_internal |
| /admin/coupons | admin-web | ADMIN | promotion_service | admin, billing_admin | O3_internal |
| /admin/communications | admin-web | ADMIN | notification_service | admin, support_admin, product_admin | O3_internal |
| /admin/announcements | admin-web | ADMIN | notification_service | admin, product_admin | O3_internal |
| /admin/feedback | admin-web | ADMIN | notification_service | admin, support_admin | O3_internal |
| /admin/audit | admin-web | ADMIN | audit_service | admin, auditor | O3_internal |
| /admin/fix | admin-web | ADMIN | audit_service | admin | O3_internal |

---

## Related

- [[05_PLATFORM/05_MCP_API_Access_Layer]] — MCP/API access layer
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin UI operations
- [[02_ENGINE/02_Stage_Contracts]] — Stage contracts