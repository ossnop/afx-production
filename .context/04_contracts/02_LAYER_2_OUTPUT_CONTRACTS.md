# 02_LAYER_2_OUTPUT_CONTRACTS.md
Status: authoritative Layer 2 output contract lock  
Scope: repository-wide Layer 2 output families, response classes, readiness-gated decision artifacts, denied/locked/downgraded states, secrecy classes, and export-safe decision outputs  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

Layer 2 outputs exist to convert governed Layer 1 truth into governed decision artifacts.

Layer 2 contracts must:
- consume governed Layer 1 handoff only
- remain downstream from Layer 1
- never impersonate Layer 1 truth
- never impersonate Layer 3 finance truth
- separate member-safe output from protected/internal decision trace depth
- fail closed when readiness is insufficient

If a contract cannot clearly state what decision claim it is allowed to make, the contract is invalid.

---

## 1. Why this file exists

This file exists to prevent the most damaging Layer 2 contract failures:

- decision outputs being appended into Layer 1 bundles
- “budget recommendation” appearing without explicit readiness gates
- member-facing decision output reusing protected internal traces
- scenario output using weak or missing outcome truth while pretending to be quantified
- Layer 2 quietly drifting into Layer 3 finance or board language
- denied, locked, withheld, and downgraded states being conflated
- routes returning ad hoc shapes because no canonical contract family exists
- export output having different truth than on-screen output
- service code inventing contract fields without governance
- hidden mixing of plan gates, role gates, and readiness gates in UI only

This file is the canonical answer to:
- what Layer 2 is allowed to output
- which Layer 2 contract families exist
- what each contract may and may not claim
- which secrecy class each contract belongs to
- which routes may return which contracts
- what happens when Layer 2 is not commercially or analytically allowed

---

## 2. Contract design laws

## 2.1 one route = one primary Layer 2 contract

A Layer 2 route may contain supporting sections, but it must have one primary contract family.

Examples:
- `/decision/brief/:decision_id` -> Budget Decision Brief
- `/decision/scenarios/:decision_id` -> Scenario Comparison Bundle
- `/decision/history` -> Decision History Summary family

No route may return two competing primary contract families as co-equal truths.

## 2.2 Layer 2 contracts are downstream contracts

Every Layer 2 contract must preserve this model:

Layer 1:
- diagnosis
- condition
- causal explanation
- inspect-first direction

Layer 2:
- what to do with budget
- by how much
- under what risk
- what outcome range is supportable
- whether to hold, fix first, reduce, pause, or scale

Layer 2 may reference Layer 1 truth.
Layer 2 may not overwrite or restate Layer 1 as if Layer 2 owns it.

## 2.3 decision claims require readiness

A Layer 2 contract may not contain a quantified decision claim unless the specific claim-right is allowed.

Examples of quantified claims:
- recommended budget change percent
- projected CPA range
- projected volume range
- scenario comparison table with outcome deltas
- timing window tied to expected performance behavior

If readiness fails, Layer 2 must return:
- locked
- denied
- withheld
- or downgraded
using explicit contracts.

## 2.4 Layer 2 is not Layer 3

Layer 2 contracts must not claim:
- reconciled ROI truth
- board-proof attribution truth
- enterprise-wide money leak quantification
- CFO-facing financial statement logic
- multi-entity portfolio optimization as Layer 2 truth

If a contract needs those things, it belongs to Layer 3 and must remain phase-frozen in the current phase.

## 2.5 member-safe and protected trace contracts are different

A member-safe decision contract is not the same thing as an internal decision trace.

Protected traces may inform member-safe output.
They may not be returned as member contracts.

---

## 3. Canonical Layer 2 contract families

The repository recognizes exactly these Layer 2 output contract families:

1. `budget_decision_brief`
2. `scenario_comparison_bundle`
3. `predicted_outcome_range`
4. `risk_flag_bundle`
5. `decision_trace_summary`
6. `decision_not_ready_state`
7. `decision_locked_state`
8. `decision_denied_state`
9. `decision_history_summary`

No other Layer 2 output family may be invented without governance update.

---

## 4. Contract family classification summary

### 4.1 `budget_decision_brief`
Primary audience:
- MEMBER

Primary secrecy:
- MEMBER-safe projection
- built from PROTECTED internals

Primary route:
- `/decision/brief/:decision_id`

Primary owner:
- decision-service

Claim class:
- full decision artifact
- may contain quantified recommendation only when readiness passes

### 4.2 `scenario_comparison_bundle`
Primary audience:
- MEMBER

Primary secrecy:
- MEMBER-safe projection
- built from PROTECTED internals

Primary route:
- `/decision/scenarios/:decision_id`

Primary owner:
- decision-service

Claim class:
- comparative decision artifact
- may contain multiple option ranges only when readiness passes

### 4.3 `predicted_outcome_range`
Primary audience:
- MEMBER or ADMIN depending parent route

Primary secrecy:
- MEMBER-safe or ADMIN-safe projection
- never raw internal model output

Primary owner:
- decision-service

Claim class:
- subordinate but canonical Layer 2 prediction contract
- may stand alone in exports or history only if explicitly approved

### 4.4 `risk_flag_bundle`
Primary audience:
- MEMBER or ADMIN depending parent route

Primary secrecy:
- MEMBER-safe or ADMIN-safe projection

Primary owner:
- decision-service

Claim class:
- decision risk and invalidation conditions

### 4.5 `decision_trace_summary`
Primary audience:
- ADMIN or INTERNAL by default
- limited member-safe summary only if explicitly defined as a separate member-safe projection

Primary secrecy:
- PROTECTED / ADMIN / INTERNAL

Primary owner:
- decision-service
- decision-worker for async trace components where relevant

Claim class:
- traceability and explainability artifact
- never default member output

### 4.6 `decision_not_ready_state`
Primary audience:
- MEMBER or ADMIN

Primary secrecy:
- same as the route receiving it

Primary owner:
- decision-service

Claim class:
- readiness failure output
- not a decision artifact
- not a denial artifact

### 4.7 `decision_locked_state`
Primary audience:
- MEMBER or ADMIN

Primary secrecy:
- same as the route receiving it

Primary owner:
- decision-service or edge-api for certain plan/phase locks
- business meaning remains Layer 2

Claim class:
- commercial or phase lock output
- not a readiness artifact

### 4.8 `decision_denied_state`
Primary audience:
- MEMBER or ADMIN

Primary secrecy:
- same as the route receiving it

Primary owner:
- edge-api or decision-service depending denial origin

Claim class:
- route/action denied
- not a product artifact

### 4.9 `decision_history_summary`
Primary audience:
- MEMBER or ADMIN

Primary secrecy:
- MEMBER-safe or ADMIN-safe projection

Primary owner:
- decision-service

Claim class:
- history/list view artifact
- summary, not full decision trace

---

## 5. Common contract envelope

All Layer 2 contracts must include a common envelope section.

Mandatory common fields:

- `contract_name`
- `contract_version`
- `layer = layer_2`
- `artifact_type`
- `artifact_id`
- `artifact_status`
- `tenant_id`
- `workspace_id`
- `scope_key`
- `generated_at`
- `generated_by_service`
- `source_result_id`
- `source_run_id`
- `source_decision_job_id` if applicable
- `audience_class`
- `secrecy_class`
- `plan_requirement`
- `role_requirement_summary`
- `readiness_state`
- `export_class_summary` if exportable
- `traceability_ref_summary`

Rules:
- all Layer 2 outputs must be versioned
- all Layer 2 outputs must be tenant/workspace scoped
- all Layer 2 outputs must reference the source Layer 1 result
- all Layer 2 outputs must explicitly state readiness state
- no anonymous, unversioned, ad hoc decision JSON is allowed

---

## 6. Canonical artifact status values

All Layer 2 outputs must declare one status from this controlled set:

- `ready`
- `downgraded`
- `locked`
- `denied`
- `not_ready`
- `withheld`
- `failed`

Definitions:

### `ready`
The contract is fully allowed for its intended claim class.

### `downgraded`
The contract is allowed, but some stronger decision claims are removed because readiness or support quality is insufficient.

### `locked`
The contract is commercially or phase locked.

### `denied`
The route/action is not allowed for this audience, role, workspace, or route condition.

### `not_ready`
The contract is commercially available but data-readiness/claim-right requirements are not met.

### `withheld`
The contract exists, but certain fields are intentionally removed for secrecy, claim-right, or route-class reasons.

### `failed`
A protected internal generation or retrieval failure occurred and no truthful contract variant could be returned.

No other status values may be used without governance update.

---

## 7. `budget_decision_brief` contract

## 7.1 Purpose

The Budget Decision Brief is the primary Layer 2 artifact for director-level action.
It translates diagnosed condition plus approved supporting context into one governed recommendation set.

It answers:
- what should be done
- how much should be changed
- why
- what likely happens if the recommendation is followed
- what could invalidate the recommendation

## 7.2 Allowed claims

When `artifact_status = ready`, the contract may contain:

- directional recommendation:
  - `scale_up`
  - `hold`
  - `fix_first`
  - `reduce`
  - `pause`

- quantified recommendation fields:
  - `recommended_budget_change_pct`
  - `recommended_budget_change_direction`
  - `recommended_timing_window`
  - `projected_primary_outcome_range`
  - `projected_secondary_outcome_range` where explicitly supported
  - `confidence_level`
  - `decision_basis_summary`
  - `risk_flag_bundle`
  - `invalidation_conditions`
  - `scenario_compare_ref` or embedded scenario summary
  - `source_l1_claim_summary`

## 7.3 Required sections

Mandatory sections:

1. header
2. scope and identity
3. source Layer 1 reference summary
4. decision recommendation
5. decision basis summary
6. predicted outcome range
7. risk flag bundle
8. invalidation conditions
9. confidence and trust statement
10. export eligibility summary
11. traceability summary

## 7.4 Required fields

Minimum fields:

- `decision_recommendation`
- `recommendation_category`
- `decision_basis_summary`
- `source_l1_signature_label`
- `source_l1_primary_condition_summary`
- `recommended_budget_change_direction`
- `recommended_budget_change_pct` when quantified claims are allowed
- `recommended_timing_window_summary`
- `predicted_outcome_range`
- `risk_flag_bundle`
- `invalidation_conditions`
- `confidence_level`
- `confidence_basis_summary`
- `decision_scope_summary`
- `next_review_trigger`

## 7.5 Prohibited fields

The Budget Decision Brief must not contain:

- raw contradiction registers
- raw ambiguity registers
- raw worker traces
- raw reviewed storage references beyond summarized/protected refs
- enterprise reconciliation outputs
- board package outputs
- secret or protected internals not meant for member-safe rendering
- unbounded model coefficients or hidden implementation details masquerading as business explanation

## 7.6 Downgraded variant

When `artifact_status = downgraded`, the contract may still contain:

- `decision_recommendation` at directional level
- `decision_basis_summary`
- `source_l1_claim_summary`
- `risk_flag_bundle`
- `invalidation_conditions`
- `downgrade_reasons`

It must not contain:
- `recommended_budget_change_pct`
- strong projected outcome ranges
- false scenario precision

Allowed downgrade examples:
- directional recommendation only
- timing caution without quantified outcome
- fix-first with no scale amount

---

## 8. `scenario_comparison_bundle` contract

## 8.1 Purpose

The Scenario Comparison Bundle allows the user to compare multiple decision options under governed assumptions.

It answers:
- what if we choose conservative vs balanced vs aggressive action
- how do projected ranges change across options
- where do risk and invalidation profiles differ

## 8.2 Allowed claims

When ready, the contract may contain:
- multiple named scenarios
- per-scenario projected outcome range
- per-scenario risk level
- per-scenario decision summary
- comparison ranking or comparison framing
- scenario confidence posture
- scenario invalidation signals

## 8.3 Required sections

Mandatory sections:

1. header
2. scope and identity
3. source decision context summary
4. scenario list
5. scenario comparison table or structured comparison set
6. scenario-specific outcome ranges
7. scenario risk comparison
8. scenario confidence summary
9. scenario invalidation summary
10. traceability summary

## 8.4 Required fields

Minimum fields:

- `scenario_bundle_name`
- `scenario_basis_summary`
- `scenario_count`
- `scenarios`
- `comparison_axis_summary`
- `recommended_default_scenario` if allowed
- `comparison_confidence_summary`
- `risk_comparison_summary`
- `source_l1_claim_summary`

Each scenario entry must include at minimum:
- `scenario_id`
- `scenario_label`
- `scenario_type`
- `scenario_budget_change_pct`
- `scenario_primary_outcome_range`
- `scenario_risk_level`
- `scenario_confidence_level`
- `scenario_invalidation_summary`

## 8.5 Prohibited fields

The bundle must not contain:
- enterprise allocation optimization
- cross-portfolio board optimization language
- raw internal simulation states
- raw seed or replay control values in member contracts
- hidden protected trace fields

## 8.6 Downgraded variant

When downgraded, the contract may contain:
- limited scenarios
- direction-only scenario framing
- non-quantified tradeoff language
- explicit downgrade reasons

It must not imply precise modeled ranges if readiness does not support them.

---

## 9. `predicted_outcome_range` contract

## 9.1 Purpose

This contract expresses one governed forecast range tied to a single decision or scenario claim.

It exists because prediction should be structured explicitly, not hidden inside prose.

## 9.2 Allowed claims

When ready, may contain:
- `primary_metric_name`
- `predicted_min`
- `predicted_max`
- `confidence_level`
- `confidence_interval_type` if defined
- `time_window`
- `baseline_reference_summary`
- `range_basis_summary`

May be used for:
- CPA range
- volume range
- blended efficiency range
- approved secondary outcome range

## 9.3 Required fields

Minimum fields:

- `range_id`
- `range_label`
- `metric_name`
- `range_direction_summary`
- `predicted_min`
- `predicted_max`
- `time_window`
- `confidence_level`
- `range_basis_summary`

## 9.4 Prohibited fields

Must not contain:
- guarantee language
- fixed target commitments
- hidden model internals
- Layer 3 reconciled finance claims

## 9.5 Downgraded variant

When downgraded:
- may expose a directional expected movement summary
- may omit numeric min/max
- must explain why precision is reduced

---

## 10. `risk_flag_bundle` contract

## 10.1 Purpose

This contract expresses what could invalidate, weaken, or narrow the decision recommendation.

Risk is first-class and must not be buried in prose.

## 10.2 Allowed claims

May contain:
- primary risk flags
- threshold or condition risk triggers
- timing sensitivity
- volatility warning
- signal quality concerns
- measurement limitations
- dependency warnings
- invalidation conditions

## 10.3 Required fields

Minimum fields:

- `risk_bundle_id`
- `risk_summary`
- `risk_flags`
- `invalidation_conditions`
- `monitoring_recommendations`

Each risk flag must include:
- `risk_code`
- `risk_label`
- `risk_severity`
- `risk_mechanism_summary`
- `monitoring_trigger`
- `decision_impact_summary`

## 10.4 Prohibited fields

Must not contain:
- raw internal trace objects
- audit-only internals
- secret thresholds if they are not meant for exposure

---

## 11. `decision_trace_summary` contract

## 11.1 Purpose

This is the traceability and internal-review-facing summary of how a Layer 2 artifact was produced.
It exists for explainability, review, audit, and controlled admin/internal surfaces.

## 11.2 Default audience

Default audience:
- ADMIN
- INTERNAL

A separate member-safe trace summary may exist only if explicitly named and governed as a distinct member-safe contract.
Do not reuse the same contract across audiences with hidden fields.

## 11.3 Allowed contents

May contain:
- source Layer 1 refs
- decision job refs
- scenario refs
- decision posture summary
- downgrade/lock reasons
- applied input classes
- model or heuristic family summary at safe abstraction
- output lineage summary
- version and replay anchors

## 11.4 Required fields

Minimum fields:

- `trace_summary_id`
- `source_result_refs`
- `source_handoff_ref`
- `decision_job_ref` if applicable
- `applied_decision_mode`
- `applied_readiness_posture`
- `downgrade_or_lock_reasons` if applicable
- `version_anchor_summary`
- `lineage_summary`

## 11.5 Prohibited member exposure

The default trace summary must not be used as a member-facing contract.

Forbidden in standard MEMBER contracts:
- raw worker status
- replay seeds
- internal evaluation matrices
- protected internal scoring traces
- admin-only diagnostics

---

## 12. `decision_not_ready_state` contract

## 12.1 Purpose

This contract is returned when:
- the user is commercially entitled to Layer 2
- but the system does not have sufficient readiness to make the requested decision claim

This is not denial.
This is not lock.
This is not failure.
This is readiness insufficiency.

## 12.2 Required fields

Minimum fields:

- `not_ready_reason_codes`
- `not_ready_summary`
- `source_l1_claim_summary`
- `what_is_missing_summary`
- `what_is_still_available_summary`
- `next_best_available_action`
- `next_review_trigger` where meaningful

## 12.3 Allowed outputs

May contain:
- explanation that the account is commercially entitled but analytically not ready
- directional next step to improve readiness
- explicit blocked claim classes

Must not contain:
- fake quantified recommendation
- fake scenario table
- made-up precision

---

## 13. `decision_locked_state` contract

## 13.1 Purpose

This contract is returned when Layer 2 is not available due to:
- plan gate
- current phase lock
- route lock
- product availability lock

This is not readiness insufficiency.

## 13.2 Required fields

Minimum fields:

- `lock_reason_code`
- `lock_summary`
- `unlock_path_summary`
- `source_l1_context_teaser` if allowed
- `upgrade_or_activation_hint` if allowed

## 13.3 Rules

May contain:
- upgrade path
- reserved-state explanation
- feature availability summary

Must not contain:
- actual Layer 2 decision outputs
- scenario outputs
- fake placeholders that look like real decisions

---

## 14. `decision_denied_state` contract

## 14.1 Purpose

This contract is returned when access is denied due to:
- wrong audience class
- wrong role
- wrong workspace/tenant scope
- forbidden route/action

This is an access-control artifact, not a product-lock artifact.

## 14.2 Required fields

Minimum fields:

- `denial_reason_code`
- `denial_summary`
- `required_audience_or_role_summary`
- `workspace_scope_summary` if relevant

Must not contain:
- commercial upgrade messaging when the real reason is access denial
- fake product lock wording when the real issue is security or scope

---

## 15. `decision_history_summary` contract

## 15.1 Purpose

This contract powers list/history views for previously generated Layer 2 artifacts.

It is a summary family, not the full artifact family.

## 15.2 Allowed contents

May contain:
- decision_id
- generated_at
- source_result_id
- recommendation_category
- high-level change direction
- readiness state
- confidence level summary
- export availability summary
- scope summary

## 15.3 Required fields

Minimum fields:

- `history_item_id`
- `decision_id`
- `generated_at`
- `source_result_id`
- `decision_label`
- `decision_status`
- `high_level_recommendation`
- `history_scope_summary`

Must not contain:
- full trace content
- full scenario output tables
- internal reasoning payloads

---

## 16. Contract-to-route map

Canonical route mapping is:

- `/decision/brief/:decision_id`
  - primary contract: `budget_decision_brief`
  - fallback contracts: `decision_not_ready_state`, `decision_locked_state`, `decision_denied_state`

- `/decision/scenarios/:decision_id`
  - primary contract: `scenario_comparison_bundle`
  - supporting contracts: `risk_flag_bundle`, `predicted_outcome_range`
  - fallback contracts: `decision_not_ready_state`, `decision_locked_state`, `decision_denied_state`

- `/decision/history`
  - primary contract: `decision_history_summary`
  - fallback contracts: `decision_locked_state`, `decision_denied_state`

Admin review routes may return:
- admin-safe variants of `budget_decision_brief`
- admin-safe variants of `scenario_comparison_bundle`
- `decision_trace_summary`

No `/diagnostics/*` route may return these as primary contracts.

---

## 17. Contract-to-service map

Primary ownership is fixed as:

- `budget_decision_brief` -> decision-service
- `scenario_comparison_bundle` -> decision-service
- `predicted_outcome_range` -> decision-service
- `risk_flag_bundle` -> decision-service
- `decision_trace_summary` -> decision-service and decision-worker for async trace inputs
- `decision_not_ready_state` -> decision-service
- `decision_locked_state` -> decision-service or edge-api depending lock source
- `decision_denied_state` -> edge-api or decision-service depending denial source
- `decision_history_summary` -> decision-service

No page component owns any of these.
No Stage 10 artifact owns any of these.

---

## 18. Contract readiness rules

Each Layer 2 contract must declare which readiness class it requires.

### 18.1 `budget_decision_brief`
Requires:
- valid Layer 1 handoff
- decision eligibility
- sufficient decision-support context
- readiness for quantified or downgraded recommendation

### 18.2 `scenario_comparison_bundle`
Requires:
- everything required by decision brief
- scenario-specific support context
- scenario-specific admissibility
- stable comparison posture

### 18.3 `predicted_outcome_range`
Requires:
- explicit predictive admissibility for that metric and window

### 18.4 `risk_flag_bundle`
Requires:
- minimal sufficient decision-support context to express risks honestly

### 18.5 `decision_trace_summary`
Requires:
- protected/admin/internal retrieval context
- not member entitlement by default

No contract may assume readiness just because a route exists.

---

## 19. Contract secrecy rules

### MEMBER-safe contracts
- `budget_decision_brief`
- `scenario_comparison_bundle`
- `predicted_outcome_range`
- `risk_flag_bundle`
- `decision_not_ready_state`
- `decision_locked_state`
- `decision_denied_state`
- `decision_history_summary`

### ADMIN/INTERNAL or PROTECTED contracts
- `decision_trace_summary`
- fuller review variants of Layer 2 artifacts where explicitly defined

Rules:
- member-safe contract fields must be explicitly projection-safe
- protected traces must never be returned as hidden subtrees of member-safe contracts
- admin-safe contracts may be richer than member-safe, but must still be deliberate contract variants

---

## 20. Required cross-contract invariants

Every Layer 2 output contract must preserve these invariants:

1. `layer = layer_2`
2. source Layer 1 ref exists
3. tenant_id exists
4. workspace_id exists
5. contract_version exists
6. artifact_status exists
7. readiness_state exists
8. secrecy_class exists
9. audience_class exists
10. claim-right level is inferable from the contract itself

If any invariant is missing, the contract is invalid.

---

## 21. Prohibited contract patterns

The following patterns are always forbidden:

1. putting `recommended_budget_change_pct` into a Layer 1 contract
2. returning raw internal trace under `metadata`
3. using one undifferentiated contract for MEMBER and ADMIN while hiding extra fields
4. using route-specific ad hoc fields not present in the contract definition
5. returning numeric prediction without explicit readiness support
6. returning locked state that still contains real decision outputs
7. using denial state to carry commercial upsell when the actual problem is access control
8. embedding Layer 3 finance language in Layer 2 contracts
9. returning raw worker computation payloads to member surfaces
10. creating a “temporary” contract that skips versioning

---

## 22. Export relation rules

Exports must derive from Layer 2 output contracts, not from protected raw internals.

This means:
- a member-safe decision PDF must be based on a member-safe Layer 2 projection
- an admin-safe decision export must be based on an admin-safe projection
- no export may exceed the claim-right, secrecy class, or entitlement depth of its approved export class

Export does not create a new decision truth.
Export reprojects an already governed decision artifact.

---

## 23. Validation requirements

Every Layer 2 contract family must be testable for:

1. version presence
2. tenant/workspace scope presence
3. source Layer 1 traceability
4. route-to-contract correctness
5. service ownership correctness
6. secrecy class correctness
7. readiness-state correctness
8. denied/locked/not-ready/downgraded behavior correctness
9. no Layer 3 claim leakage
10. no protected trace leakage into member-safe variants

If these cannot be validated, the contract is not ready for implementation.

---

## 24. Examples

### Example A — valid
A Pro analyst requests `/decision/brief/:decision_id`.
Readiness passes.
decision-service returns `budget_decision_brief` with:
- quantified budget change
- predicted CPA range
- risk flag bundle
- invalidation conditions
- source Layer 1 claim summary

Valid.

### Example B — valid
A Pro analyst requests `/decision/brief/:decision_id`.
Readiness fails because outcome-supporting context is insufficient.
decision-service returns `decision_not_ready_state`.

Valid.

### Example C — invalid
`/diagnostics/overview/:result_id` returns a full `budget_decision_brief` in a sidebar because “the user is Pro anyway.”

Invalid because Layer 2 contract is being returned in Layer 1 route namespace.

### Example D — invalid
A member-safe `budget_decision_brief` includes a nested `decision_trace_summary` under `debug`.

Invalid because protected/admin/internal trace content is leaking into MEMBER-safe contract.

### Example E — invalid
A scenario contract includes “reconciled revenue truth” and “board-ready ROI proof.”

Invalid because that is Layer 3 claim language.

---

## 25. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. Layer 2 output contracts are downstream decision artifacts only
2. Layer 2 output contracts may reference but never rewrite Layer 1 truth
3. each Layer 2 route has one primary Layer 2 contract
4. quantified decision claims require explicit readiness support
5. member-safe and protected/admin/internal Layer 2 contracts are different contract classes
6. Layer 2 contracts must not contain Layer 3 claims
7. denied, locked, not-ready, downgraded, and failed states must remain distinct
8. every Layer 2 contract must be versioned and tenant/workspace scoped
9. no UI component, route, or Stage 10 artifact may invent its own Layer 2 contract family
10. if a decision artifact cannot explain what it may claim and why it may claim it, it must not be returned

## 26. Final sentence

Layer 2 outputs are valid only when the contract makes the decision claim explicit, the source truth traceable, the readiness posture honest, and the boundary with Layer 1 and Layer 3 impossible to confuse.