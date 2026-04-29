# 03_DECISION_SERVICE_SPEC.md
Status: authoritative service specification  
Scope: decision-service ownership, interfaces, allowed inputs, allowed outputs, request lifecycle, readiness gating, secrecy boundaries, failure behavior, auditability, determinism, and deploy-plane fit  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

decision-service is the synchronous Layer 2 truth owner.

It exists to turn governed Layer 1 truth plus approved Layer 2 context into governed Layer 2 decision artifacts.
It may retrieve, assemble, validate, gate, and expose Layer 2 outputs.
It may not:
- produce Layer 1 truth
- mutate Layer 1 truth
- impersonate Layer 3 enterprise truth
- bypass entitlement or secrecy boundaries
- push decision logic into UI, edge-api, or Stage 10 by convenience

If a proposed behavior would make decision-service anything other than the canonical synchronous Layer 2 decision owner, that behavior is out of scope.

---

## 1. Why this file exists

This file exists to prevent the most common decision-layer failures:

- result-service or Stage 10 gradually absorbing decision logic
- edge-api becoming a hidden decision engine
- member-app calculating decision outputs locally
- decision-worker becoming the de facto user-facing service
- scenario logic being duplicated between sync and async paths
- readiness and downgrade behavior being improvised per route
- member-safe outputs being built directly from protected traces with no governed projection
- Layer 2 drifting into enterprise finance or board-language outputs
- commercial plan, role, tenant, and readiness gates being applied inconsistently
- decision outputs being returned without stable source Layer 1 refs
- exports diverging from on-screen decision truth

This file is the canonical answer to:
- what decision-service owns
- what decision-service does not own
- what inputs it may consume
- what contracts it may emit
- how it handles readiness, lock, denial, and downgrade states
- how it coordinates with decision-worker
- how it preserves auditability and replay integrity

---

## 2. Service identity

Service name:
- `decision-service`

Service class:
- PROTECTED internally
- emits MEMBER-safe or ADMIN-safe Layer 2 projections through approved contracts

Primary layer:
- Layer 2 — Decision Intelligence

Primary truth domain:
- synchronous retrieval, assembly, gating, and exposure of Layer 2 decision artifacts

Primary deploy plane:
- decision-plane

Supporting surface planes:
- member-surface through approved member routes
- admin-surface through approved admin review routes

Current phase status:
- active architecture scope
- implementation allowed in the current phase only within approved Layer 2 boundaries
- must not activate Layer 3 or widen Layer 1

---

## 3. Service mission

decision-service must answer these business questions synchronously:

1. given what Layer 1 diagnosed, what should be done with budget now
2. is a quantified recommendation allowed
3. which decision artifact is valid for this user and this scope
4. what scenario outputs are supportable
5. what risks and invalidation conditions must accompany the recommendation
6. if the system is not ready, what explicit downgraded, locked, or not-ready state should be returned instead

It must do so without:
- editing upstream diagnostic truth
- inventing unsupported precision
- leaking protected traces
- confusing Layer 2 with Layer 3

---

## 4. Non-goals

decision-service is not responsible for:

1. Stage 10 output generation
2. Layer 1 result persistence
3. Layer 1 diagnostic computation
4. raw intake or reviewed storage admission
5. auth/session truth
6. billing/subscription truth
7. workspace/team administration truth
8. export file generation
9. append-only audit storage ownership
10. enterprise finance or board package generation
11. full asynchronous heavy compute ownership beyond orchestration with decision-worker

If any task fundamentally belongs to those domains, it does not belong in decision-service.

---

## 5. Canonical ownership statement

decision-service owns:
- synchronous Layer 2 retrieval
- Budget Decision Brief assembly
- scenario comparison retrieval/orchestration
- Layer 2 readiness evaluation at service-output level
- decision downgrade, lock, denial, and not-ready contract selection within its truth domain
- member-safe and admin-safe Layer 2 projection selection
- traceability-preserving assembly of Layer 2 outputs from governed inputs
- coordination with decision-worker for async Layer 2 compute state

decision-service does not own:
- Stage 10
- result-service retrieval
- decision-worker job execution ownership
- export file lifecycle
- Layer 3 enterprise outputs
- raw storage truth
- page-level UI behavior
- protected internal worker telemetry as public/member output

---

## 6. Upstream dependencies

decision-service may consume only these approved upstream sources.

## 6.1 mandatory upstream source classes

### governed Layer 1 truth
From:
- L1 -> L2 handoff contract
- persisted Layer 1 result artifacts
- analysis records
- protected source refs to Layer 1 bundles

Required reason:
- every Layer 2 output must anchor to governed Layer 1 truth

### scope and entitlement context
From:
- edge-api request context
- auth-service identity/session truth
- billing-service plan truth
- workspace/tenant scope truth
- role resolution inputs

Required reason:
- no output without correct audience, plan, role, and scope

## 6.2 approved Layer 2 support context

decision-service may consume these as decision-supporting inputs when they exist and are approved:

- spend history
- budget history
- decision history
- outcome-supporting context
- scheduling/timing support context
- policy/readiness controls
- scenario support inputs already normalized for Layer 2 use

These are Layer 2 contextual inputs, not replacements for Layer 1 truth.

## 6.3 forbidden upstream dependencies

decision-service must never treat the following as canonical decision truth inputs:

- member page JSON
- public-safe projection artifacts
- raw reviewed rows
- raw upload payloads
- raw platform payloads
- ad hoc UI-calculated metrics
- debug payloads
- Layer 3 enterprise artifacts
- admin review contracts reused as standard business inputs
- secret material except minimal internal service-level usage that never becomes part of product truth

---

## 7. Downstream outputs

decision-service may emit only approved Layer 2 contract families.

Canonical output families:

1. `budget_decision_brief`
2. `scenario_comparison_bundle`
3. `predicted_outcome_range`
4. `risk_flag_bundle`
5. `decision_trace_summary` in admin/internal-safe contexts only
6. `decision_not_ready_state`
7. `decision_locked_state`
8. `decision_denied_state`
9. `decision_history_summary`

decision-service must not invent route-specific ad hoc output families outside this list unless governance updates the contract registry.

---

## 8. Route ownership

decision-service is the primary truth owner for these route families:

### member routes
- `/decision/brief/:decision_id`
- `/decision/scenarios/:decision_id`
- `/decision/history`

### admin review routes
- `/admin/decision/*` when such routes are activated

decision-service is never the primary truth owner for:
- `/diagnostics/*`
- `/storage`
- `/connect`
- `/workspace/*`
- `/admin/audit/*`
- Layer 3 future enterprise routes

---

## 9. Primary request types

decision-service supports five canonical request classes.

## 9.1 retrieve decision brief
Purpose:
- fetch or assemble a Budget Decision Brief for a specific decision scope

Primary output:
- `budget_decision_brief`
or fallback:
- `decision_not_ready_state`
- `decision_locked_state`
- `decision_denied_state`

## 9.2 retrieve scenario comparison
Purpose:
- fetch or assemble scenario comparison for a specific decision scope

Primary output:
- `scenario_comparison_bundle`
or fallback:
- `decision_not_ready_state`
- `decision_locked_state`
- `decision_denied_state`

## 9.3 retrieve decision history
Purpose:
- fetch history/list summary of Layer 2 artifacts in scope

Primary output:
- `decision_history_summary`
or fallback:
- `decision_locked_state`
- `decision_denied_state`

## 9.4 retrieve admin-safe decision review
Purpose:
- expose richer Layer 2 review surfaces for admin/internal audiences

Primary output:
- admin-safe `budget_decision_brief`
- admin-safe `scenario_comparison_bundle`
- `decision_trace_summary`
or fallback:
- `decision_denied_state`

## 9.5 start or rehydrate async-backed decision context
Purpose:
- coordinate with decision-worker when synchronous retrieval needs async backing or refresh

Primary output:
- immediate decision artifact if already available
- locked/not-ready/pending-compatible response if not yet available under the approved contract model

decision-service must not expose raw worker state as a substitute for product contract.

---

## 10. Required request context

Every request handled by decision-service must have:

- `tenant_id`
- `workspace_id`
- authenticated subject or approved admin identity
- plan context
- role context
- target decision scope
- target source Layer 1 result identity or equivalent approved decision identity
- route audience class
- route secrecy class
- route contract expectation

If any of these are missing or ambiguous, decision-service must fail closed.

---

## 11. Processing pipeline

All synchronous decision-service requests must follow this canonical processing order.

### Step 1 — request admission
Validate:
- caller identity presence
- tenant/workspace scope presence
- route audience compatibility
- required params
- request shape correctness

### Step 2 — plan and role validation
Check:
- is Layer 2 available for this plan
- is the caller’s role allowed for this route/action
- is the request inside the workspace scope

If not, return:
- `decision_denied_state` for security/access issues
or
- `decision_locked_state` for commercial or phase lock issues

### Step 3 — source Layer 1 resolution
Resolve:
- source_result_id
- source_run_id
- canonical handoff
- source analysis refs
- source Layer 1 claim snapshot
- source trust/boundary snapshot

If unresolved, fail closed with structured protected error and route-safe denial or not-ready output as appropriate.

### Step 4 — decision eligibility resolution
Check:
- is there a valid Layer 1 handoff
- does the requested decision artifact belong to this scope
- is the request asking for a Layer 2 artifact or something actually Layer 3
- is the necessary contextual support available

### Step 5 — readiness evaluation
Evaluate:
- diagnostic support sufficiency
- outcome-supporting context sufficiency
- history support
- timing/scenario support
- claim-right sufficiency for quantitative output

This step determines:
- `ready`
- `downgraded`
- `not_ready`

### Step 6 — output contract selection
Select one and only one primary contract family based on:
- route
- plan
- role
- readiness
- audience class

### Step 7 — artifact assembly
Assemble:
- member-safe or admin-safe output
- source Layer 1 summary
- decision basis summary
- risk/invalidation information
- traceability refs
- export eligibility summary

### Step 8 — audit and lineage hooks
Record:
- request type
- source result identity
- decision artifact identity if emitted
- status class
- downgrade/lock/denial reason class where relevant

### Step 9 — response shaping
Return the final approved contract shape only.
No protected extra payloads.
No mixed member/admin output.
No trace leakage.

---

## 12. Readiness model

decision-service must implement readiness as a first-class service behavior.

## 12.1 readiness states

Canonical readiness states:
- `ready`
- `downgraded`
- `not_ready`

These are distinct from artifact status classes such as denied or locked.

## 12.2 what readiness controls

Readiness determines whether the service may emit:
- quantified recommendation
- predicted outcome range
- scenario comparison depth
- timing recommendation strength
- decision export eligibility for premium artifact classes

## 12.3 readiness inputs

Readiness must be computed using:
- governed Layer 1 handoff
- trust/boundary snapshot from Layer 1
- Layer 2 contextual support
- policy thresholds
- supported scope/family constraints

## 12.4 forbidden readiness shortcuts

Forbidden:
- defaulting missing support to zero
- assuming readiness because plan = Pro
- assuming readiness because a historical run exists
- using UI flags as readiness source
- skipping trust/boundary inputs from Layer 1

---

## 13. Decision modes

decision-service must support explicit decision modes.

Canonical modes:

1. `directional_only`
2. `quantified_recommendation`
3. `scenario_comparison`
4. `history_summary`
5. `admin_review`

Mode must be explicit in the internal service flow.
The service must not silently upgrade from one mode to another.

### 13.1 directional_only
Used when:
- readiness does not support numeric precision
- but enough truth exists for a defensible directional recommendation

### 13.2 quantified_recommendation
Used only when:
- readiness supports numeric recommendation output

### 13.3 scenario_comparison
Used only when:
- scenario support is present
- comparison claims are admissible

### 13.4 history_summary
Used for list/history retrieval only

### 13.5 admin_review
Used for approved admin-safe review paths only

---

## 14. Canonical contract selection rules

decision-service must select contracts according to this table:

### route: `/decision/brief/:decision_id`

If:
- plan/role/scope denied
then:
- `decision_denied_state`

If:
- feature commercially or phase locked
then:
- `decision_locked_state`

If:
- route allowed but readiness insufficient
then:
- `decision_not_ready_state`
or
- downgraded `budget_decision_brief` if directional-only is explicitly allowed

If:
- readiness sufficient
then:
- `budget_decision_brief`

### route: `/decision/scenarios/:decision_id`

If:
- plan/role/scope denied
then:
- `decision_denied_state`

If:
- feature locked
then:
- `decision_locked_state`

If:
- scenario readiness insufficient
then:
- `decision_not_ready_state`
or downgraded scenario contract if explicitly defined

If:
- scenario readiness sufficient
then:
- `scenario_comparison_bundle`

### route: `/decision/history`

If:
- plan/role/scope denied
then:
- `decision_denied_state`

If:
- route locked
then:
- `decision_locked_state`

If:
- allowed
then:
- `decision_history_summary`

No other route may coerce a different primary contract without governance update.

---

## 15. Layer 1 preservation rules

decision-service must preserve the Layer 1 boundary.

Mandatory rules:

1. never rewrite `signature_label`
2. never rewrite `primary_condition_summary`
3. never rewrite Layer 1 confidence as if it were a Layer 2 value
4. never back-edit persisted Layer 1 artifacts
5. never append decision outputs into Layer 1 result storage by convenience
6. never use member-projected Layer 1 route payloads as analytical source truth

If Layer 2 disagrees or narrows a recommendation posture, it must express that disagreement as Layer 2 output, not upstream mutation.

---

## 16. Coordination with decision-worker

decision-service and decision-worker must have distinct roles.

### decision-service owns
- synchronous request handling
- contract selection
- member/admin-safe output shaping
- readiness interpretation for current request
- retrieval of already-available decision artifacts
- coordination logic

### decision-worker owns
- asynchronous heavy compute
- long-running scenario or recalculation jobs
- generation of persisted Layer 2 artifacts in async contexts
- job status internals

### decision-service must not
- duplicate the full heavy async compute path in page-request code
- expose raw worker jobs as product truth
- let worker-own internals become the canonical member response

### allowed coordination pattern
decision-service may:
- trigger or request worker jobs
- poll or retrieve worker-owned results
- expose a governed contract that says the result is pending/not-ready/available
- assemble a member-safe or admin-safe contract from persisted worker outputs

---

## 17. Secrecy model for decision-service

At-rest class:
- PROTECTED

Allowed exposure classes:
- MEMBER-safe
- ADMIN-safe
- INTERNAL-safe for certain review or governance paths only if explicitly added

decision-service must never expose directly:
- protected trace internals
- raw handoff objects
- raw worker payloads
- secret values
- raw reviewed storage
- Layer 3 finance/reconciliation internals

The service must maintain explicit separation between:
- member-safe decision output
- admin-safe review output
- protected internal trace state

---

## 18. Multi-tenancy and workspace rules

decision-service must be tenant-safe and workspace-safe by default.

Mandatory rules:

1. every retrieval is tenant/workspace scoped
2. every source_result_id must resolve within caller scope
3. every decision artifact must preserve tenant/workspace identity
4. history queries must not cross workspace/tenant boundaries
5. admin review must still respect approved scope and audit
6. no cache key may be shared without tenant/workspace scoping
7. no export handoff may cross tenant/workspace boundaries

A missing tenant/workspace boundary is a hard failure.

---

## 19. Plan and role rules

decision-service must never trust frontend-only gating.

It must apply:
- plan checks
- role checks
- route checks
- readiness checks

Examples:

### Free
- may not receive Layer 2 artifacts
- must receive `decision_locked_state` or route-level lock behavior as appropriate

### Pro
- may receive Layer 2 only if readiness passes or valid downgrade exists

### Enterprise
- same as Pro for Layer 2 in the current phase
- must not receive Layer 3 through this service

Roles may narrow allowed actions.
Role may not widen beyond plan/secrecy/readiness.

---

## 20. Error model

decision-service must use structured errors internally and structured route-safe states externally.

## 20.1 internal protected error classes

Minimum internal error classes include:
- invalid request shape
- missing scope identity
- source result not found
- handoff invalid
- unsupported artifact request
- unsupported family/scope
- worker coordination failure
- projection failure
- illegal layer crossover
- unsafe exposure attempt

## 20.2 route-safe fallback behavior

Member/admin routes must not receive raw protected errors.
They must receive one of:
- `decision_denied_state`
- `decision_locked_state`
- `decision_not_ready_state`
- safe generic failed state only when truthful and contractually defined

## 20.3 fail-closed rule

If the service cannot determine:
- scope
- plan
- role
- secrecy
- readiness
- source Layer 1 integrity
then it must fail closed.

No silent partial success.
No fabricated output.

---

## 21. Audit obligations

Every meaningful decision-service action must be auditable.

At minimum audit must capture:
- request type
- tenant_id
- workspace_id
- actor identity class
- source_result_id
- decision artifact id if produced
- returned contract family
- returned artifact_status
- downgrade/lock/denial class when relevant
- export-related follow-on triggers where relevant

decision-service does not own audit persistence, but it owns emitting auditable events to audit-service.

---

## 22. Determinism and replay obligations

decision-service must preserve enough lineage for replay and review.

Mandatory lineage anchors:
- source Layer 1 handoff ref
- source result id
- source versions
- contract version
- service version/build anchor where feasible
- decision job ref if worker-backed
- decision artifact id

The service must never emit a decision artifact that cannot be tied back to:
- a specific Layer 1 source
- a specific request scope
- a specific contract version

---

## 23. Export relation

decision-service does not own file generation.
But it does own:
- export eligibility posture for Layer 2 artifacts
- export-class summary in its outputs
- coordination with export-service through approved artifact refs

Allowed pattern:
- decision-service emits governed Layer 2 artifact
- export-service receives export request against approved artifact ref
- export-service generates member-safe or admin-safe export using approved projection

Forbidden pattern:
- decision-service generating ad hoc files itself as a substitute for export-service

---

## 24. Interaction with edge-api

edge-api is a gateway, not the decision owner.

Allowed:
- edge-api handles auth/session/plan/role routing setup
- edge-api forwards scoped request context
- edge-api returns service-owned contract output

Forbidden:
- edge-api computing business recommendation itself
- edge-api merging Layer 1 and Layer 2 output families into one unofficial contract
- edge-api widening service output visibility beyond the contract

---

## 25. Interaction with result-service

result-service owns Layer 1 retrieval.
decision-service owns Layer 2 retrieval.

Allowed:
- decision-service consumes governed L1 -> L2 handoff assembled from Layer 1 truth
- decision-service references source Layer 1 artifacts in its outputs

Forbidden:
- result-service returning Layer 2 artifacts
- decision-service re-implementing Layer 1 retrieval semantics for member pages
- either service stealing the other’s primary contract family

---

## 26. Interaction with admin surfaces

Admin routes may request richer review output from decision-service, but this must use:
- ADMIN-safe contract families
- explicit admin route mapping
- explicit secrecy classification
- audit hooks

Admin-safe review is not a shortcut to expose protected traces to members.

---

## 27. Required internal sections of the service spec implementation

Any implementation of decision-service must have clearly separated internal sections or modules for:

1. request admission
2. scope and entitlement validation
3. source Layer 1 handoff resolution
4. readiness evaluation
5. decision mode selection
6. contract family selection
7. artifact assembly
8. audit/event emission
9. response shaping

These may be implemented in code modules or classes later, but they must remain conceptually separated.

---

## 28. Forbidden implementation shortcuts

The following are always forbidden:

1. computing Layer 2 outputs in page state
2. copying decision logic into edge-api
3. reading reviewed storage directly instead of governed handoff
4. mixing member-safe and admin-safe output in one untyped response
5. returning raw worker traces for convenience
6. calling enterprise-intel logic from decision-service to “enhance” outputs
7. appending decision output into Layer 1 result storage
8. fabricating quantified output when readiness is weak
9. using hidden feature flags to bypass current phase lock
10. returning ad hoc JSON outside canonical Layer 2 contract families

---

## 29. Validation requirements

decision-service is not complete unless all of the following are testable:

1. route -> decision-service ownership
2. source Layer 1 handoff requirement
3. plan gate behavior
4. role gate behavior
5. readiness gate behavior
6. denied/locked/not-ready/downgraded/ready path behavior
7. tenant/workspace isolation
8. no mutation of Layer 1 truth
9. no Layer 3 claim leakage
10. no protected trace leakage to member routes
11. correct contract family selection by route
12. audit event emission
13. traceability anchors in outputs
14. export eligibility posture consistency

---

## 30. Examples

### Example A — valid
A Pro analyst requests `/decision/brief/:decision_id`.
decision-service:
- validates scope and plan
- resolves valid L1 -> L2 handoff
- checks readiness
- assembles `budget_decision_brief`
- includes source Layer 1 summary, risk flags, confidence, and invalidation conditions

Valid.

### Example B — valid
A Pro analyst requests `/decision/brief/:decision_id`.
Readiness is insufficient for quantified output.
decision-service returns downgraded directional Layer 2 output or `decision_not_ready_state` according to contract policy.

Valid.

### Example C — invalid
decision-service reads the member Overview page payload and computes recommendation directly from the JSON.

Invalid because member projection is not canonical decision truth input.

### Example D — invalid
decision-service returns `board_proof_package_summary` as part of a decision brief for Enterprise users.

Invalid because that is Layer 3 territory.

### Example E — invalid
decision-service exposes raw worker replay trace in the member response under `debug`.

Invalid because protected trace is leaking into member-safe output.

---

## 31. Final enforcement rules

These rules are absolute unless superseded by approved governance:

1. decision-service is the synchronous Layer 2 truth owner
2. decision-service begins from governed Layer 1 handoff, not convenience inputs
3. decision-service may not mutate Layer 1 truth
4. decision-service may emit only approved Layer 2 contract families
5. decision-service must enforce plan, role, scope, secrecy, and readiness
6. decision-service must fail closed on ambiguity
7. decision-service must not emit Layer 3 claims
8. decision-service must not expose protected traces to member routes
9. decision-service must coordinate with decision-worker without surrendering synchronous contract ownership
10. decision-service must preserve auditability, traceability, and replay integrity

## 32. Final sentence

decision-service is correct only when every Layer 2 output can prove three things at once:
it came from governed Layer 1 truth,
it stayed inside Layer 2 claim rights,
and it reached the caller through the right contract for the right audience under the right readiness posture.