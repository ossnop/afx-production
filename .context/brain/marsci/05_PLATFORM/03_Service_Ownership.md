---

id: service-ownership
title: "03 Service Ownership"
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
  - AFX-RESULT-SERVICE
  - AFX-DECISION-SERVICE
  - AFX-DECISION-WORKER
  - AFX-AUDIT-SERVICE
  - AFX-EXPORT-SERVICE
  - AFX-AUTH-SERVICE
  - AFX-BILLING-SERVICE
related:
  - 05_PLATFORM/02_Cloudflare_Runtime_Model
  - 02_ENGINE/01_Runtime_Stages
---

# 03 Service Ownership

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Service Owner Map

| Service | Owner | Stage Ownership | Boundary |
| ---|---|---|---|
| edge_gateway | platform_team | S00, S01 | Intake only; no diagnostic authority |
| intake_worker | platform_team | S00 | Raw intake; no validation |
| decision_service | diagnostic_team | S02, S03 | KPI and lane; no RCA |
| decision_worker | diagnostic_team | S04, S05, S07, S08, S08A | Core diagnostic reasoning |
| result_service | platform_team | S10 | Output only; no new diagnosis |
| audit_service | governance_team | L5 validation | Audit and validation only |
| export_service | platform_team | S10 output | Export projection only |
| auth_service | platform_team | System | Authentication only; no diagnostic authority |
| billing_service | platform_team | System | Billing and tier management |

---

## Admin Operation Services

| Service | Secrecy | Owns | Does Not Own |
| ---|---|---|---|
| analytics_service | PROTECTED | web_performance_truth, traffic_source_truth, journey_event_truth, partial_form_event_truth, revenue_event_join_context | billing_truth, identity_truth, diagnostic_truth |
| crm_service | PROTECTED | customer_profile_truth, contact_record_truth, customer_status_truth, consent_status_truth | password_truth, payment_truth, diagnostic_truth |
| promotion_service | PROTECTED | discount_truth, coupon_truth, coupon_generation_policy, redemption_rule_truth | billing_charge_truth, payment_processor_truth |
| notification_service | PROTECTED | email_template_truth, announcement_truth, notification_delivery_state, feedback_contact_queue | diagnostic_truth, billing_truth |
| audit_service | PROTECTED | admin_action_log, fix_action_log, durable_audit_truth, before_after_state_trace | business_object_truth |

---

## Ownership Rules

| Rule | Description |
| ---|---|
| **Single owner per service** | Each service has one canonical owner |
| **Boundary respect** | Services may not claim another service's stage territory |
| **No diagnostic authority in platform services** | edge_gateway, auth_service, billing_service own gates only |
| **diagnostic_team owns S04/S05/S07/S08/S08A** | Core diagnostic reasoning is diagnostic_team only |

---

## Diagnostic Authority Boundary

| Service | Diagnostic Authority? |
| ---|---|
| edge_gateway | No — admission only |
| intake_worker | No — intake only |
| decision_service | No — routing only |
| **decision_worker** | **Yes — core diagnostic logic** |
| result_service | No — projection only |
| audit_service | No — validation only |
| export_service | No — export only |
| auth_service | No — auth only |
| billing_service | No — billing only |

---

## Related

- [[05_PLATFORM/02_Cloudflare_Runtime_Model]] — Runtime model
- [[02_ENGINE/01_Runtime_Stages]] — Stage ownership
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin UI operations