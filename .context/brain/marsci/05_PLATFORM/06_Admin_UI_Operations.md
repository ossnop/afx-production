---

id: admin-ui-operations
title: "06 Admin UI Operations"
type: platform
status: active_supporting
secrecy: ADMIN
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 05_PLATFORM/01_Website_App_Structure
  - 05_PLATFORM/03_Service_Ownership
  - 05_PLATFORM/04_Route_To_Contract_Map
  - 04_GOVERNANCE/03_Secrecy_Classification
---

# 06 Admin UI Operations

> Status: **active_supporting** | Secrecy: ADMIN | Not for public exposure

---

## Admin UI Position

**Admin UI is an internal operational control surface.**

Admin UI must call service owners. It must not own truth directly.

| Property | Value |
|---|---|
| **Secrecy** | ADMIN |
| **Role** | observe_system_state, inspect_customer_and_workspace_state, manage_entitlements_and_promotions, send_governed_notifications, inspect_audit_events, initiate_fix_workflows |
| **Not** | diagnostic_truth_owner, billing_truth_owner, identity_truth_owner, secret_store, public_surface, customer_claim_generator |

---

## Admin UI Modules

### web_performance_analytics

| Property | Value |
|---|---|
| **Purpose** | View public web and member web performance by source, journey, event, and revenue linkage. |
| **Secrecy** | ADMIN |
| **Owner Service** | analytics_service |
| **Supporting Services** | audit_service, billing_service, export_service |

**Allowed Views:**

- traffic_by_source
- campaign_source_medium
- landing_page_performance
- session_journey
- funnel_path
- form_start
- form_field_progress
- form_abandonment
- form_submit
- conversion_event
- revenue_event
- package_purchase
- subscription_revenue
- coupon_attribution

**Required Filters:**

- date_range
- source
- medium
- campaign
- landing_page
- route
- package
- conversion_status

**Required Outputs:**

- source_summary
- journey_path
- dropoff_step
- revenue_link
- attribution_context
- audit_ref

**Forbidden Outputs:**

- credential_values
- raw_tokens
- cross_tenant_data
- unprojected_member_private_data

**Partial Form Capture Policy:**

| Rule | Value |
|---|---|
| Allowed | true |
| Conditions | first_party_form_only, explicit_privacy_notice_required, no_password_capture, no_payment_card_capture, no_secret_field_capture, no_sensitive_field_capture_without_explicit_basis, retention_policy_required, audit_event_required |
| Default Storage | event_level_minimized |
| Forbidden | raw_password, raw_payment_card, secret_tokens, hidden_sensitive_fields |

---

### crm_customer_system

| Property | Value |
|---|---|
| **Purpose** | Inspect customers, subscriptions, packages, emails, and account state. |
| **Secrecy** | ADMIN |
| **Owner Service** | crm_service |
| **Supporting Services** | auth_service, billing_service, audit_service |

**Allowed Views:**

- customer_count
- active_members
- inactive_members
- trial_members
- package_distribution
- subscription_status
- email_lookup
- workspace_lookup
- customer_profile_summary
- billing_state_summary
- consent_status
- contact_history

**Required Filters:**

- package
- subscription_status
- date_range
- email
- workspace
- customer_status

**Forbidden Outputs:**

- raw_password
- secret_tokens
- payment_card_full
- cross_tenant_data

**Admin Actions:**

- view_customer
- update_customer_note
- tag_customer
- export_governed_customer_list

**Action Requirements:**

- admin_role_required
- audit_event_required
- export_projection_required

---

### discount_and_coupon_system

| Property | Value |
|---|---|
| **Purpose** | Create, manage, and audit global discounts, package-specific discounts, and generated coupon codes. |
| **Secrecy** | ADMIN |
| **Owner Service** | promotion_service |
| **Supporting Services** | billing_service, audit_service |

**Discount Types:**

| Type | Unit | Example |
|---|---|---|
| percent_discount | percent | 10% |
| net_amount_discount | fixed_amount | 500 THB |

**Discount Scope:**

| Scope | Meaning |
|---|---|
| global_all_packages | Discount applies to all eligible packages. |
| package_specific | Discount applies only to selected package(s). |

**Allowed Targets:**

- all_packages
- Lite
- Pro
- Govern
- selected_package_ids

**Period Controls:**

- start_date
- end_date
- active_days
- usage_window
- expiry_date

**Coupon Generation:**

| Property | Value |
|---|---|
| Allowed | true |
| Modes | single_code, batch_codes |
| Code Value Types | percent, fixed_amount |
| Target Controls | unrestricted_package, restricted_to_package, restricted_to_package_group |
| Usage Controls | max_redemptions_total, max_redemptions_per_customer, first_purchase_only, subscription_only, one_time_purchase_only |

**Required Fields for Coupon Generation:**

- code_prefix_or_pattern
- quantity
- discount_type
- discount_value
- start_date
- expiry_date
- package_scope
- redemption_limit

**Forbidden:**

- negative_price
- discount_exceeds_price_without_explicit_zero_floor
- coupon_without_expiry
- coupon_without_audit_event
- secret_coupon_generation_seed_exposure

**Audit Required For:**

- discount_create
- discount_update
- discount_disable
- coupon_batch_generate
- coupon_export
- coupon_delete

---

### email_notification_announcement_system

| Property | Value |
|---|---|
| **Purpose** | Manage governed email, notification, announcement, patch notes, and customer feedback/contact workflows. |
| **Secrecy** | ADMIN |
| **Owner Service** | notification_service |
| **Supporting Services** | crm_service, audit_service |

**Communication Types:**

- transactional_email
- system_notification
- admin_announcement
- patch_release_announcement
- maintenance_notice
- product_update
- customer_feedback_response
- contact_form_response

**Source Inputs:**

- about_us_contact_form
- consumer_feedback_form
- support_request
- release_patch_note
- admin_manual_broadcast

**Required Controls:**

- audience_segment
- channel
- send_window
- approval_state
- unsubscribe_or_preference_check
- audit_event

**Allowed Audiences:**

- all_customers
- Free
- Lite
- Pro
- Govern
- selected_workspace
- selected_customer
- internal_admins

**Forbidden:**

- secret_values_in_message
- internal_thresholds_in_public_message
- unsupported_performance_claim
- bypassing_contact_preferences
- cross_tenant_message_leak

**Required Outputs:**

- message_template
- audience_count
- delivery_status
- failure_reason
- audit_ref

---

### audit_and_fix_system

| Property | Value |
|---|---|
| **Purpose** | Inspect audit trail, detect configuration/data issues, and initiate governed fixes. |
| **Secrecy** | ADMIN |
| **Owner Service** | audit_service |
| **Supporting Services** | result_service, decision_service, billing_service, promotion_service, notification_service |

**Audit Views:**

- admin_action_log
- customer_change_log
- entitlement_change_log
- discount_coupon_log
- notification_log
- api_access_log
- diagnostic_output_log
- failed_gate_log
- validation_error_log

**Fix Actions:**

- retry_failed_job
- disable_bad_coupon
- correct_package_assignment
- resend_notification
- re-run_projection
- quarantine_bad_data
- create_fix_ticket
- mark_requires_additional_evidence

**Fix Guardrails:**

- no_secret_exposure
- audit_event_required
- reason_required
- before_after_state_required
- reversible_action_preferred
- irreversible_action_requires_explicit_admin_permission
- no_claim_expansion
- no_direct_database_edit_without_service_contract

**Output:**

- fix_status
- affected_object
- before_state_hash_or_ref
- after_state_hash_or_ref
- audit_ref
- rollback_available

---

## Admin UI Routes

| Route | Surface | Secrecy | Owner Service | Required Role | Output Layer |
|---|---|---|---|---|---|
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

All admin routes require: projection_required: true, audit_required: true

---

## Service Ownership Additions

### analytics_service

| Property | Value |
|---|---|
| **Secrecy** | PROTECTED |
| **Owns** | web_performance_truth, traffic_source_truth, journey_event_truth, partial_form_event_truth, revenue_event_join_context |
| **Does Not Own** | billing_truth, identity_truth, diagnostic_truth |

### crm_service

| Property | Value |
|---|---|
| **Secrecy** | PROTECTED |
| **Owns** | customer_profile_truth, contact_record_truth, customer_status_truth, consent_status_truth |
| **Does Not Own** | password_truth, payment_truth, diagnostic_truth |

### promotion_service

| Property | Value |
|---|---|
| **Secrecy** | PROTECTED |
| **Owns** | discount_truth, coupon_truth, coupon_generation_policy, redemption_rule_truth |
| **Does Not Own** | billing_charge_truth, payment_processor_truth |

### notification_service

| Property | Value |
|---|---|
| **Secrecy** | PROTECTED |
| **Owns** | email_template_truth, announcement_truth, notification_delivery_state, feedback_contact_queue |
| **Does Not Own** | diagnostic_truth, billing_truth |

### audit_service

| Property | Value |
|---|---|
| **Secrecy** | PROTECTED |
| **Owns** | admin_action_log, fix_action_log, durable_audit_truth, before_after_state_trace |
| **Does Not Own** | business_object_truth |

---

## Data Contracts

### journey_event

| Field Type | Fields |
|---|---|
| **Required** | event_id, timestamp, anonymous_or_user_ref, session_id, source, medium, campaign, route, event_type, event_properties_projected |
| **Forbidden** | password, raw_payment_card, secret_token, private_key |

### partial_form_event

| Field Type | Fields |
|---|---|
| **Required** | event_id, timestamp, session_id, form_id, field_key, interaction_type, value_presence_flag, value_hash_or_projected_value_if_allowed |
| **Forbidden** | raw_password, raw_card, secret, hidden_sensitive_value |

### customer_record

| Field Type | Fields |
|---|---|
| **Required** | customer_id, workspace_id, email_ref_or_projected_email, package, subscription_status, created_at, consent_status |
| **Forbidden** | raw_password, full_payment_card, secret_token |

### discount_rule

| Field Type | Fields |
|---|---|
| **Required** | discount_id, discount_type, discount_value, package_scope, start_date, end_date, active_status, created_by, audit_ref |

### coupon_code

| Field Type | Fields |
|---|---|
| **Required** | coupon_id, code, discount_type, discount_value, package_scope, max_redemptions, expiry_date, status, audit_ref |
| **Forbidden** | generation_seed, secret_salt |

### communication_message

| Field Type | Fields |
|---|---|
| **Required** | message_id, message_type, audience_segment, channel, template_ref, status, send_window, audit_ref |
| **Forbidden** | credential_value, internal_threshold, unsupported_claim |

### fix_action

| Field Type | Fields |
|---|---|
| **Required** | fix_id, object_type, object_ref, action_type, reason, before_state_ref, after_state_ref, rollback_available, actor_ref, audit_ref |

---

## Admin UI Access Rules

### Required

- authenticated_admin_identity
- admin_role_pass
- route_registered
- service_owner_registered
- secrecy_projection_pass
- audit_event_required

### Roles

| Role | Allowed Modules |
|---|---|
| admin | all_admin_modules |
| analyst_admin | web_performance_analytics, journey_analysis |
| support_admin | crm_customer_system, feedback_contact, communication_support |
| billing_admin | crm_billing_view, discount_and_coupon_system |
| product_admin | announcements, patch_notes, product_update_notifications |
| auditor | audit_read_only |

### Forbidden

- public_access
- member_access
- secret_values
- raw_tokens
- direct_database_mutation_without_service_contract
- cross_tenant_data

---

## Admin UI Audit Events

Every admin action must emit an audit event.

| Field | Requirement |
|---|---|
| event_id | required |
| timestamp | required |
| admin_actor_ref | required |
| role | required |
| route | required |
| module | required |
| action_type | required |
| target_object_type | required |
| target_object_ref | required |
| before_state_ref | required |
| after_state_ref | required |
| decision | required |
| reason | required |
| failure_state_if_any | required |

**Forbidden Fields:**

- raw_password
- raw_token
- credential_value
- secret_value
- full_payment_card

---

## Related

- [[05_PLATFORM/01_Website_App_Structure]] — App surface model
- [[05_PLATFORM/03_Service_Ownership]] — Service ownership matrix
- [[05_PLATFORM/04_Route_To_Contract_Map]] — Route registry
- [[04_GOVERNANCE/03_Secrecy_Classification]] — Secrecy classification