# 08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md
Status: authoritative structured error and state grammar lock  
Scope: repository-wide response-state grammar, protected error taxonomy, route-safe state contracts, denial/lock/readiness/failure distinctions, and cross-service consistency rules  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

This repository must never use vague, improvised, or overloaded response states.

Every route-safe response and every protected service failure must classify itself using a controlled grammar that makes these distinctions explicit:

- denied
- locked
- not_ready
- downgraded
- withheld
- failed

These are not synonyms.
They carry different meanings, different ownership, different security implications, and different UI consequences.

If a service or route cannot explain which one it is returning and why, the contract is invalid.

---

## 1. Why this file exists

This file exists to prevent the most dangerous drift patterns:

- services returning different meanings for the same status word
- readiness failure being disguised as commercial lock
- access denial being disguised as upsell
- internal compute failure being disguised as not-ready
- downgraded output being mistaken for fully ready output
- hidden protected errors leaking into member-facing responses
- member routes receiving raw error payloads from services
- UI needing to infer business meaning because the contract was vague
- edge-api, result-service, decision-service, and decision-worker each inventing their own state semantics
- audit, replay, and analytics becoming useless because states mean different things in different zones

This file is the canonical answer to:
- which state words exist
- what each state means
- which layer/service may emit which state
- what fields every state contract must include
- what is member-safe versus protected-only
- how internal errors map to route-safe states
- how state handling stays consistent across routes, services, and exports

---

## 2. Core grammar law

There are two separate but related systems:

1. protected internal error taxonomy
2. route-safe state contracts

Protected internal errors explain what failed inside the system.
Route-safe state contracts explain what the caller is allowed to know and what they should do next.

These systems must be connected, but they must not be collapsed into one object.

Example:
- internal error: `L2_HANDOFF_SCOPE_MISMATCH`
- route-safe state: `decision_denied_state`

The caller should not receive raw protected internal failure codes unless the route and audience explicitly allow that depth.

---

## 3. Canonical top-level response state classes

The repository recognizes exactly these route-safe top-level state classes:

- `ready`
- `downgraded`
- `locked`
- `denied`
- `not_ready`
- `withheld`
- `failed`

No other top-level route-safe state terms may be used without governance update.

Forbidden examples:
- `partial`
- `soft_fail`
- `warning_only`
- `beta_blocked`
- `unknown_state`
- `in_progress` as a final business response
- `debug_only`

If a route needs asynchronous progress semantics, those belong to a separate job-status system, not to final product-state grammar.

---

## 4. Canonical meaning of each top-level state

## 4.1 `ready`

Meaning:
- the requested artifact is allowed for the current audience, plan, role, scope, and readiness posture
- the contract is complete for its declared claim class

Implication:
- caller may rely on the contract within its stated trust and boundary conditions

Examples:
- Layer 1 full diagnostic view for entitled user
- Layer 2 Budget Decision Brief with quantified output when readiness passes

## 4.2 `downgraded`

Meaning:
- the caller is entitled to the feature or route
- but the system cannot truthfully support the strongest version of the requested claim
- so it returns a weaker but still valid contract variant

Implication:
- some expected fields are absent or weakened on purpose
- the artifact is still valid, but not at full strength

Examples:
- Layer 2 directional recommendation without quantified percent
- reduced prediction precision due to weak outcome-support context

## 4.3 `locked`

Meaning:
- the route/feature exists in the product model
- but the current commercial tier, phase status, or feature availability does not allow access

Implication:
- this is not an access-control denial
- this is not a system failure
- this is not a readiness failure

Examples:
- Free user opening a Pro-only Layer 2 route
- Enterprise-only Layer 3 route while current phase keeps it inactive

## 4.4 `denied`

Meaning:
- access is disallowed because of security, audience, role, tenant/workspace scope, or route-class mismatch

Implication:
- do not present this as an upsell state unless the denial reason truly is commercial
- denial is not a product teaser

Examples:
- wrong workspace scope
- wrong audience class
- viewer role trying privileged action
- member trying admin route

## 4.5 `not_ready`

Meaning:
- the user is entitled to the route/feature
- but the underlying truth, support context, or claim-right conditions are insufficient for the requested artifact
- the system is refusing to overclaim

Implication:
- feature exists and is allowed commercially
- but the analytical or decision posture is insufficient

Examples:
- Pro user requests Layer 2 quantified decision output without sufficient outcome-support context
- route exists, but current inputs cannot justify the requested decision artifact

## 4.6 `withheld`

Meaning:
- the artifact exists
- but some fields or sections are intentionally suppressed because of secrecy, claim-right, or exposure policy

Implication:
- this is not the same as not_ready
- this is not the same as locked
- this is not the same as denied

Examples:
- member-safe contract with internal trace removed
- admin-safe projection with some internal-only internals withheld
- export-safe artifact with protected fields removed

## 4.7 `failed`

Meaning:
- a real internal failure prevented the system from truthfully returning the expected artifact
- neither full output nor valid downgraded/not_ready/locked/denied state fully captures the situation

Implication:
- the user receives a safe failure contract
- the protected internal error is retained separately
- the failure must be auditable

Examples:
- artifact assembly failure
- persistence failure
- irrecoverable service dependency failure
- invalid internal contract version mismatch that prevents safe output

---

## 5. Separation between route-safe states and internal errors

Internal errors are never the same thing as route-safe states.

### internal errors answer:
- what failed inside the system
- where it failed
- what the protected root cause category is

### route-safe states answer:
- what the caller is allowed to know
- whether the artifact is usable
- what posture the caller should treat the route as being in
- what next action is appropriate at the surface level

Therefore:
- services may log or persist protected internal error codes
- routes may return safe state contracts
- state contracts may reference summarized reason classes
- state contracts must not dump protected internal error payloads by default

---

## 6. Canonical contract split

This repository must use four contract layers for error/state handling:

1. protected internal error records
2. protected service error envelopes
3. route-safe state contracts
4. export-safe state projections where applicable

No implementation may skip directly from raw exception to member-facing output.

---

## 7. Common route-safe state envelope

All route-safe state contracts must include this common envelope.

Mandatory fields:

- `contract_name`
- `contract_version`
- `layer`
- `artifact_type`
- `artifact_status`
- `tenant_id` when tenant-scoped
- `workspace_id` when workspace-scoped
- `audience_class`
- `secrecy_class`
- `route_class`
- `generated_at`
- `generated_by_service`
- `state_reason_code`
- `state_reason_summary`
- `user_action_summary`
- `traceability_ref_summary`

Rules:
- `artifact_status` must be one of the canonical top-level state classes
- `state_reason_code` must come from an approved reason-code family
- every state contract must tell the caller what happened in safe language
- every state contract must preserve enough traceability for audit and debugging through internal refs, not through raw internal dumps

---

## 8. Canonical reason-code families

Route-safe states and protected errors may use reason codes, but they must belong to controlled families.

Approved reason-code families:

- `ACCESS_*`
- `PLAN_*`
- `ROLE_*`
- `TENANT_SCOPE_*`
- `WORKSPACE_SCOPE_*`
- `PHASE_*`
- `READINESS_*`
- `SOURCE_*`
- `CONTRACT_*`
- `PERSISTENCE_*`
- `WORKER_*`
- `SERVICE_DEPENDENCY_*`
- `EXPORT_*`
- `AUDIT_*`
- `SECRECY_*`
- `VALIDATION_*`
- `UNSUPPORTED_*`
- `INTERNAL_*`

Rules:
- route-safe contracts may expose safe summarized reason codes
- protected internal errors may use deeper reason codes from the same families
- do not invent one-off reason strings in code

---

## 9. Canonical state contracts

The repository recognizes these named route-safe state contracts as canonical families:

### cross-route families
- `denied_state`
- `locked_state`
- `not_ready_state`
- `failed_state`

### optional supporting family
- `withheld_field_summary`

### route-specific named families
- `decision_denied_state`
- `decision_locked_state`
- `decision_not_ready_state`
- `diagnostic_denied_state` if explicitly needed
- `diagnostic_locked_state` if explicitly needed
- `diagnostic_not_ready_state` if explicitly needed
- `export_denied_state`
- `export_locked_state`
- `export_not_ready_state`

Rule:
Use generic family only if the route family truly does not need a narrower named variant.
Where a route family already has a named state contract, use the named family consistently.

---

## 10. `denied_state` contract

## 10.1 Purpose

Returned when access is not allowed due to:
- wrong audience class
- wrong role
- wrong tenant/workspace scope
- forbidden route/action
- security boundary violation

This is not a commercial lock.
This is not readiness insufficiency.

## 10.2 Required fields

Minimum fields:

- `artifact_status = denied`
- `denial_reason_code`
- `denial_reason_summary`
- `required_access_summary`
- `scope_summary` where relevant
- `user_action_summary`

## 10.3 Allowed user messaging

May say:
- you do not have access to this route
- this route requires a different role or scope
- this route is not available in this workspace context

Must not say:
- upgrade to Pro
unless the real reason is actually commercial lock and the contract is therefore `locked`, not `denied`

## 10.4 Typical ownership

Route-facing owner:
- edge-api or service-level gate depending where the denial is determined

Business meaning:
- still belongs to the route/service family, not to UI improvisation

---

## 11. `locked_state` contract

## 11.1 Purpose

Returned when the feature or route is intentionally unavailable due to:
- plan tier
- product availability
- phase lock
- feature rollout state

This is not security denial.
This is not readiness insufficiency.

## 11.2 Required fields

Minimum fields:

- `artifact_status = locked`
- `lock_reason_code`
- `lock_reason_summary`
- `unlock_path_summary`
- `user_action_summary`
- `phase_or_plan_summary` where relevant

## 11.3 Allowed messaging

May say:
- available on Pro
- available on Enterprise
- not active in current phase
- route exists but is not currently enabled

Must not say:
- insufficient data
- access forbidden by role
unless those are truly the reasons, in which case use `not_ready` or `denied`

---

## 12. `not_ready_state` contract

## 12.1 Purpose

Returned when the route/feature is commercially and access-wise allowed, but the system cannot truthfully support the requested claim level.

This is the anti-overclaim state.

## 12.2 Required fields

Minimum fields:

- `artifact_status = not_ready`
- `not_ready_reason_code`
- `not_ready_summary`
- `what_is_missing_summary`
- `what_is_available_now_summary`
- `next_best_action_summary`
- `next_review_trigger` where meaningful

## 12.3 Allowed messaging

May say:
- more outcome-support context is needed
- this recommendation cannot yet be quantified
- this scenario comparison is not supportable yet
- the system is withholding stronger claims until support improves

Must not:
- fake precision
- imply the artifact is just temporarily slow if the real issue is analytical insufficiency
- collapse into generic failure language

---

## 13. `downgraded` artifact rule

Downgrade is not a standalone generic contract family by default.
It is a posture of a real artifact family.

Examples:
- downgraded `budget_decision_brief`
- downgraded `scenario_comparison_bundle`

### mandatory downgraded fields

Every downgraded artifact must include:

- `artifact_status = downgraded`
- `downgrade_reason_codes`
- `downgrade_summary`
- `removed_claims_summary`
- `still_valid_claims_summary`

### rules

A downgraded artifact:
- must remain truthful and useful
- must not look identical to the fully ready version if key claim classes are missing
- must explicitly say what was removed and why

---

## 14. `withheld` artifact rule

Withheld is also a posture, not usually a standalone contract family.

It applies when:
- the artifact is otherwise usable
- but one or more fields/sections are intentionally omitted

### mandatory withheld fields

Every withheld artifact must include:

- `artifact_status = withheld` only if withholding defines the whole artifact posture
or
- `withheld_field_summary` if the artifact is otherwise ready/downgraded and only specific sections are withheld

- `withheld_reason_codes`
- `withheld_summary`
- `withheld_field_labels`

### rules

Withholding is appropriate for:
- secrecy protection
- claim-right protection
- admin/member projection difference
- export-safe projection difference

Withholding is not a substitute for:
- denial
- lock
- not_ready
- failure

---

## 15. `failed_state` contract

## 15.1 Purpose

Returned when a real internal failure prevents a truthful ready/downgraded/not_ready/locked/denied artifact from being returned.

## 15.2 Required fields

Minimum fields:

- `artifact_status = failed`
- `failure_reason_code`
- `failure_summary`
- `safe_recovery_summary`
- `retry_posture_summary`
- `user_action_summary`
- `support_ref_summary` if appropriate

## 15.3 Rules

A failed state:
- must not dump protected internal exceptions
- must preserve a safe user explanation
- must be auditable
- must not be used when a clearer locked/denied/not_ready meaning exists

---

## 16. Protected internal error record

Every meaningful internal service failure must map to a structured protected error record.

Mandatory fields:

- `error_record_id`
- `error_code`
- `error_family`
- `error_summary`
- `service_name`
- `service_component`
- `layer`
- `tenant_id` if relevant
- `workspace_id` if relevant
- `source_ref_summary`
- `request_or_job_id`
- `severity`
- `retryability`
- `generated_at`
- `contract_version`

Rules:
- protected internal error records are never member-safe by default
- they may be used for audit, admin review, and internal debugging
- they must map deterministically to route-safe states when surfaced externally

---

## 17. Protected service error envelope

Services may wrap protected internal errors in a service-local envelope before mapping them to route-safe output.

Mandatory fields:

- `service_name`
- `service_operation`
- `error_record_ref`
- `route_safe_state_target`
- `is_audited`
- `is_retryable`
- `is_terminal`
- `exposure_allowed_class`

Purpose:
- keep internal diagnosis structured
- make route mapping explicit
- avoid ad hoc exception handling

---

## 18. Canonical mapping rules

Internal errors must map to route-safe states consistently.

### 18.1 denial mapping
Examples:
- `ACCESS_*`
- `ROLE_*`
- `TENANT_SCOPE_*`
- `WORKSPACE_SCOPE_*`
-> map to `denied`

### 18.2 lock mapping
Examples:
- `PLAN_*`
- `PHASE_*`
- feature availability lock
-> map to `locked`

### 18.3 not-ready mapping
Examples:
- `READINESS_*`
- admissibility insufficiency
- insufficient support context
-> map to `not_ready`

### 18.4 failed mapping
Examples:
- `PERSISTENCE_*`
- unrecoverable `SERVICE_DEPENDENCY_*`
- corrupt contract version mismatch
- unrecoverable compute failure
-> map to `failed`

### 18.5 downgraded mapping
Downgrade is not usually mapped from a fatal internal error.
It is produced when the service truthfully determines that a weaker artifact is still valid.

---

## 19. Layer-specific rules

## 19.1 Layer 1

Layer 1 may use:
- ready
- downgraded
- locked
- denied
- not_ready
- withheld
- failed

But Layer 1 must never use state semantics to hide Layer 2 logic.
Example:
- a diagnostic route must not return `locked` because Layer 2 is unavailable and use that to mean “upgrade for decision.”
That belongs to Layer 2 surfaces.

## 19.2 Layer 2

Layer 2 must use the full grammar carefully because:
- it has commercial lock
- access denial
- readiness insufficiency
- downgrade due to weak support context
- true internal failure

Layer 2 is the most sensitive layer for state drift and must stay explicit.

## 19.3 Layer 3

Layer 3 is phase-frozen in the current phase.
Any Layer 3 route behavior in current phase should resolve to:
- locked
or
- forbidden by phase, depending route design

It must not silently return Layer 2-like substitute output under Layer 3 names.

---

## 20. Route-level rules

Every route must declare:
- which state contracts it may return
- which artifact families may be downgraded
- which state reason-code families are legal for that route

Example:
`/decision/brief/:decision_id` may return:
- `budget_decision_brief`
- downgraded `budget_decision_brief`
- `decision_not_ready_state`
- `decision_locked_state`
- `decision_denied_state`
- `failed_state` or route-specific failed variant if later approved

No route may improvise extra final states in page code.

---

## 21. Service-level rules

Every service must define:
- which internal error families it can emit
- which route-safe states it can map to
- which errors are terminal
- which errors are retryable
- which ones must audit
- which ones may downgrade instead of fail

Services must never:
- emit raw exceptions as contracts
- overload one state to mean many things
- let UI infer the difference between lock and denial

---

## 22. Export rules

Exports must obey the same state grammar.

Examples:
- export denied because role disallows export
- export locked because plan does not allow that export class
- export not_ready because source artifact is not exportable in current readiness posture
- export failed because file generation failed

Export state must never be silently inferred from page state.
Export-service must emit explicit export-safe state contracts or codes.

---

## 23. Audit rules

Every denied/locked/not_ready/failed path that matters for user-visible behavior must be auditable at the protected service level.

Minimum auditable categories:
- route denied
- plan lock
- readiness failure
- downgraded artifact produced
- internal failure surfaced as failed state
- export denied/locked/not_ready/failed
- admin route denial

Audit should not leak into member-facing contracts, but route-safe states must preserve enough traceability for internal correlation.

---

## 24. Common user-action grammar

All route-safe states must include a safe next-step field.
Approved action-summary styles:

- `upgrade_required`
- `insufficient_scope`
- `insufficient_role`
- `await_more_data`
- `review_inputs`
- `retry_later`
- `contact_workspace_admin`
- `contact_support`
- `no_action_available`

Do not improvise random action hint strings per route without mapping them to this grammar.

---

## 25. Common retry grammar

Every protected internal error and every failed state must declare retry posture.

Approved retry posture values:

- `no_retry_needed`
- `caller_may_retry`
- `system_retry_planned`
- `retry_after_dependency_ready`
- `retry_not_allowed`

Rules:
- not_ready is not the same as retryable failure
- lock is not a retry posture
- denial is not a retry posture

---

## 26. Common severity grammar

Protected errors may declare severity using:
- `low`
- `medium`
- `high`
- `critical`

Route-safe states may use safe surface-level severity only if product design truly needs it.
Do not expose protected incident severity casually to members.

---

## 27. Forbidden patterns

The following are always forbidden:

1. using `locked` when the real reason is `denied`
2. using `not_ready` when the real reason is internal failure
3. using `failed` when the real reason is plan lock
4. using `downgraded` without listing what was removed
5. using `withheld` to hide access control failure
6. returning raw exception text in member/admin contracts
7. inventing new state words in code without governance
8. letting frontend infer contract state from missing fields
9. putting protected internal reason payload under generic `debug` in member-safe contracts
10. mixing route-safe and protected internal error shapes in one undifferentiated contract

---

## 28. Validation requirements

This grammar is not complete unless validation can prove:

1. only approved top-level states are used
2. denied/locked/not_ready/downgraded/withheld/failed are distinct in contract behavior
3. internal errors map consistently to route-safe states
4. every route declares allowed state contracts
5. every service declares allowed internal error families
6. member-safe contracts do not leak protected internal errors
7. downgrade artifacts explain removed claim classes
8. export states follow the same grammar
9. audit hooks exist for meaningful state transitions
10. UI does not need to guess state semantics from missing fields

---

## 29. Examples

### Example A — valid
A Pro user opens a Layer 2 route.
Plan allows it.
Role allows it.
Readiness fails because outcome-support context is insufficient.
Route returns `decision_not_ready_state`.

Valid.

### Example B — valid
A Free user opens the same Layer 2 route.
Route returns `decision_locked_state`.

Valid.

### Example C — invalid
A viewer opens an admin route and the system returns “Upgrade to Pro.”

Invalid because the real issue is denial, not lock.

### Example D — valid
A decision artifact is returned with `artifact_status = downgraded` and explicitly lists:
- removed quantified change
- removed projected range
- still-valid directional recommendation

Valid.

### Example E — invalid
A service catches a persistence exception and returns `not_ready_state`.

Invalid because the real issue is failure, not readiness.

---

## 30. Final enforcement rules

These rules are absolute unless superseded by approved governance:

1. route-safe states and protected internal errors are different systems
2. denied, locked, not_ready, downgraded, withheld, and failed must remain distinct
3. every route-safe contract must include status, reason, and user-action summary
4. every protected internal error must include code, family, source, and retryability
5. missing fields must not force UI to infer state semantics
6. no service may invent ad hoc state grammar
7. commercial lock must never masquerade as access denial
8. readiness insufficiency must never masquerade as internal failure
9. downgraded artifacts must explicitly state what was removed and why
10. protected internal error details must never leak by convenience into member-safe contracts

## 31. Final sentence

A system becomes untrustworthy long before it becomes visibly broken when its states stop meaning the same thing everywhere.
This file exists to make that impossible.