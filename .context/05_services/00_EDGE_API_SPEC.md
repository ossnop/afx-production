# 00_EDGE_API_SPEC.md
Status: authoritative service specification  
Scope: edge-api ownership, request admission, audience/plan/role/tenant enforcement, service routing, route-safe state mapping, and boundary preservation between public/member/admin surfaces and protected business-truth services  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

edge-api is the cross-surface gateway, not a business-truth owner.

It exists to:
- admit or reject requests
- resolve audience, plan, role, tenant, and workspace scope
- route requests to the correct owning service
- map cross-service denial and lock semantics into approved route-safe behavior
- preserve secrecy and exposure boundaries at the gateway

It may not:
- compute Layer 1 diagnosis
- compute Layer 2 decisions
- compute Layer 3 enterprise intelligence
- invent contract families
- merge multiple layer truths into one unofficial payload
- act as a hidden replacement for result-service, decision-service, or other owning services

If edge-api begins making business conclusions instead of governing access and routing, the architecture is broken.

---

## 1. Why this file exists

This file exists to prevent the most common gateway failures:

- page code deciding access rules differently than services
- plan gating existing only in frontend UI
- role denial being confused with commercial lock
- tenant/workspace checks being applied inconsistently across routes
- edge-api starting to compute business recommendations “for convenience”
- mixing Layer 1 and Layer 2 payloads at the gateway
- services leaking protected payloads because no projection-safe gateway rules exist
- admin/member/public route behavior diverging without one gatekeeper
- request admission, routing, and exposure policy drifting across implementations
- hidden cross-surface shortcuts bypassing service ownership

This file is the canonical answer to:
- what edge-api owns
- what edge-api does not own
- how requests are admitted
- how routes are resolved
- how denials and locks are classified
- how gateway behavior interacts with secrecy, entitlement, and service contracts

---

## 2. Service identity

Service name:
- `edge-api`

Service class:
- PROTECTED

Primary layer:
- cross-layer gateway
- not a business-result layer

Primary truth domain:
- request admission, routing, entitlement enforcement, audience enforcement, and route-safe gateway response shaping

Primary deploy plane:
- member-surface
- admin-surface
- public-surface support where needed

Current phase status:
- active architecture scope
- implementation allowed now
- must remain a gateway only
- must not absorb analytical truth ownership from downstream services

---

## 3. Service mission

edge-api must answer these gateway questions synchronously:

1. who is calling
2. which surface and audience class is being requested
3. what tenant/workspace scope is in play
4. what plan and role apply
5. which owning service owns this route
6. whether the request should be denied, locked, admitted, or forwarded
7. what safe contract family should be expected back from the owner
8. whether the returned payload is exposure-safe for this route class

It must do so without:
- computing business metrics
- interpreting diagnosis
- selecting decision recommendations
- leaking protected subtrees
- mutating downstream service truth

---

## 4. Non-goals

edge-api is not responsible for:

1. Layer 1 computation
2. Layer 1 retrieval truth ownership
3. Layer 2 decision truth ownership
4. Layer 3 enterprise truth ownership
5. source ingestion truth
6. history or compare truth ownership
7. export generation
8. audit persistence ownership
9. page rendering
10. raw storage browsing
11. replacing service-local readiness logic with gateway heuristics

If a task fundamentally belongs to service-owned business truth, it does not belong in edge-api.

---

## 5. Canonical ownership statement

edge-api owns:
- request admission
- identity and session admission checks at the gateway boundary
- audience-class validation
- route-class validation
- plan gating
- role gating
- tenant and workspace gating
- route-to-service dispatch
- route-safe denial and lock posture mapping
- response exposure guardrails
- idempotent request handling where needed at the gateway boundary

edge-api does not own:
- Layer 1 result retrieval truth
- Layer 2 decision truth
- Layer 3 enterprise truth
- history selection logic as business truth
- compare-set construction as business truth
- export file lifecycle
- audit truth
- page-specific business semantics

---

## 6. Upstream dependencies

edge-api may consume only these approved upstream sources.

## 6.1 mandatory gateway dependencies

### auth/session truth
From:
- auth-service
- auth-core

Required reason:
- no protected route may be admitted without identity/session evaluation where required

### workspace and tenant truth
From:
- workspace-core
- tenant-core
- approved membership or workspace-resolution services

Required reason:
- no route may cross tenant/workspace boundaries

### plan and commercial entitlement truth
From:
- billing-service
- billing-core

Required reason:
- plan-based layer depth and export/feature availability must not live only in UI

### route and contract authority
From:
- route-to-contract map
- entitlement matrix
- secrecy model
- service ownership matrix
- active phase rules

Required reason:
- route dispatch and route-safe state mapping must follow governed authority

## 6.2 downstream owning services
edge-api may forward requests to:
- intake-service
- result-service
- decision-service
- export-service
- audit-service
- notification-service where applicable
- workspace/billing/auth service paths
- future enterprise-intel-service only when phase-activated

No route may be routed to a service that does not own its primary truth.

## 6.3 forbidden upstream or downstream shortcuts

edge-api must never:
- read raw storage as route truth
- call decision-worker as the primary member-facing decision route owner
- synthesize result-service or decision-service payloads from UI cache
- route public/member/admin paths to arbitrary internal debug endpoints
- bypass governed service ownership because “the data is already here”

---

## 7. Canonical route classes handled by edge-api

edge-api must recognize and enforce exactly these runtime route classes:

- `public_route`
- `member_route`
- `admin_route`

Each request must resolve to one route class only.

Rules:
1. a route may not be both member and admin at once
2. public routes may not silently escalate into member-like payloads
3. member routes may not consume admin-safe contract families
4. admin routes require stronger audience and role gates

---

## 8. Canonical audience classes handled by edge-api

edge-api must recognize exactly these route-facing audience classes:

- `PUBLIC`
- `MEMBER`
- `ADMIN`

These are route and exposure classes, not internal secrecy classes.

Rules:
- route audience class must align with route map
- audience mismatch triggers denial, not lock
- plan upgrade may not bypass audience class

---

## 9. Canonical gating order

Every request handled by edge-api must follow this order.

### Step 1 — route classification
Resolve:
- route namespace
- route class
- audience class
- owning service
- expected contract family

### Step 2 — authentication and session gate
Resolve:
- whether auth is required
- whether session/token is valid
- whether caller identity exists for protected surfaces

### Step 3 — tenant/workspace gate
Resolve:
- tenant_id
- workspace_id
- membership or delegated access
- scope fit

### Step 4 — plan gate
Resolve:
- commercial tier
- feature-layer availability
- plan-specific lock behavior

### Step 5 — role gate
Resolve:
- workspace role
- route/action role requirement

### Step 6 — phase gate
Resolve:
- whether route or feature is active in the current phase

### Step 7 — service dispatch gate
Confirm:
- route owner exists
- expected service contract family exists
- no illegal layer crossover is being attempted

### Step 8 — downstream response exposure gate
Validate:
- returned contract family matches route
- secrecy/exposure class is allowed for the route
- no protected subtrees are leaking

No implementation may reorder these steps casually.

---

## 10. Canonical gate outcomes

Gateway evaluation may produce one of these top-level gateway outcomes:

- `admit_and_route`
- `deny`
- `lock`
- `fail_closed`

Definitions:

### `admit_and_route`
Request passes gateway admission and is forwarded to the owning service.

### `deny`
Request is not allowed because of identity, audience, role, tenant, workspace, or forbidden route/action conditions.

### `lock`
Request belongs to a valid feature/route family, but plan or phase does not allow access.

### `fail_closed`
Gateway cannot resolve required authority, scope, or route ownership safely.

Important rule:
Gateway outcomes are not the same as all final service outcomes.
A routed request may still later return:
- not_ready
- downgraded
- failed
from the owning service.

---

## 11. Denial versus lock rules

edge-api must preserve strict distinction between denial and lock.

### denial
Use when:
- wrong audience
- wrong role
- wrong tenant/workspace scope
- missing auth for protected route
- forbidden route/action
- invalid route/service ownership combination

### lock
Use when:
- route is valid
- audience and scope are valid
- but current plan or phase does not allow the feature depth

Rules:
1. denial is not upsell
2. lock is not security failure
3. the same route must not randomly use both for the same reason
4. frontend copy must not override the real gateway reason class

---

## 12. Public route behavior

Public routes are the least privileged surface.

Allowed:
- public marketing pages
- public pricing
- public signup and login entry
- other explicitly public-safe informational routes

Forbidden:
- protected service payloads
- member contracts
- admin contracts
- workspace-scoped truth
- route parameters that imply protected identity without auth

Public routes may still use edge-api for gateway mediation, but only with PUBLIC-safe outputs.

---

## 13. Member route behavior

Member routes require:

- authenticated identity
- valid tenant/workspace scope
- route audience = MEMBER
- plan and role evaluation
- downstream service ownership alignment

Member routes may reach:
- intake-service
- result-service
- decision-service
- export-service
- workspace/billing/auth support routes

Member routes must never receive:
- ADMIN-safe payloads by default
- INTERNAL/PROTECTED raw structures
- secret materials
- arbitrary worker traces

---

## 14. Admin route behavior

Admin routes require stricter gating.

Mandatory requirements:
- approved admin identity class
- ADMIN route audience
- stronger role authorization
- auditability of access
- downstream admin-safe contract families only

Admin routes may reach:
- audit-service
- result-service admin review
- billing/workspace support services
- export-service admin-safe views
- future decision/admin review services
- future enterprise-intel admin-safe review only when phase-activated

Admin routes are not member routes with extra fields.

---

## 15. Route-to-service dispatch rules

Every routed request must map to one owning service only.

Examples:
- `/diagnostics/*` -> result-service
- `/decision/*` -> decision-service
- `/connect` -> intake-service
- `/workspace/billing` -> billing-service
- `/admin/audit/*` -> audit-service
- `/exports/*` -> export-service

Rules:
1. edge-api must not dispatch one route to multiple competing truth owners
2. if a route needs multiple backend calls, one service still owns the primary contract
3. gateway orchestration must not create a second business-truth owner

---

## 16. Contract expectation rules

Before routing, edge-api must know:
- expected contract family
- expected audience class
- expected route-safe fallback families

Examples:
- `/diagnostics/overview/:result_id`
  - expects Layer 1 overview contract family
  - may fallback to diagnostic denied/locked/not_ready state

- `/decision/brief/:decision_id`
  - expects Layer 2 decision brief family
  - may fallback to decision denied/locked/not_ready state

Rules:
1. edge-api must not forward a route without knowing which contract family is valid
2. edge-api must reject or fail closed if service response contract family does not match route expectation
3. page code must not infer contract family from payload shape alone

---

## 17. Exposure and secrecy guardrail rules

edge-api must enforce route-facing exposure discipline after downstream service response.

It must validate:
- route audience class
- allowed secrecy projection
- contract family alignment
- no protected/internal subtree leakage
- no admin-safe payload on member routes
- no member-safe payload widening through debug fields

Allowed:
- safe pass-through of approved contract families
- route-safe denial/lock wrappers if governed

Forbidden:
- silent field stripping that changes business meaning without governed projection rules
- hidden payload enrichment
- “temporary” pass-through of protected fields

---

## 18. Response mapping rules

edge-api may map gateway failures into route-safe state contracts.

### when gateway denies
Return:
- route-family-specific `*_denied_state`
or generic `denied_state` where governed

### when gateway locks
Return:
- route-family-specific `*_locked_state`
or generic `locked_state` where governed

### when gateway fails closed
Return:
- approved safe failure posture
- never raw exception dump

Rules:
1. edge-api may not convert downstream `not_ready` into `locked`
2. edge-api may not convert denial into upsell lock
3. edge-api may not rewrite service-owned business state into different business meaning

---

## 19. Idempotency and request identity

Where relevant, edge-api must provide request identity and idempotency support.

Mandatory concepts:
- `request_id`
- `route_key`
- `tenant_id`
- `workspace_id`
- `caller_identity_ref`
- `idempotency_key` where route/action semantics require it

Use cases:
- repeated export requests
- repeated job-trigger routes
- repeated state-changing actions
- audit correlation

Rules:
- idempotency at gateway does not replace downstream job idempotency
- request identity must remain traceable across routed services

---

## 20. Error model

edge-api must use structured protected errors internally and route-safe states externally.

## 20.1 internal protected error classes
Minimum internal error classes include:
- invalid route
- missing route authority
- missing auth context
- invalid session
- missing tenant/workspace context
- membership resolution failure
- plan resolution failure
- role resolution failure
- service ownership mismatch
- contract family mismatch
- unsafe exposure attempt
- downstream routing failure
- phase-forbidden route
- gateway misconfiguration

## 20.2 external safe behavior
Public/member/admin routes must not receive raw protected gateway errors.
They may receive:
- denied state
- locked state
- approved safe failed state
- downstream service-owned state if routing succeeded and the service returned one

## 20.3 fail-closed rule
If edge-api cannot determine:
- audience
- route class
- service owner
- tenant/workspace scope
- entitlement resolution
- exposure safety
it must fail closed.

---

## 21. Audit obligations

Every meaningful gateway decision must be auditable.

At minimum audit must capture:
- request_id
- route
- route class
- audience class
- actor identity class
- tenant_id
- workspace_id
- owning service
- gateway outcome
- denial or lock reason class if applicable
- forwarded service name if routed
- response contract family if successful

edge-api does not own audit persistence, but it owns emitting auditable gateway events to audit-service.

---

## 22. Multi-tenancy and workspace rules

edge-api must be tenant-safe and workspace-safe by default.

Mandatory rules:
1. no protected member/admin route without tenant/workspace resolution
2. workspace scope must be verified before service dispatch
3. cross-tenant routing is forbidden
4. admin support actions still require governed scope behavior and audit
5. request caches and rate controls must remain tenant/workspace aware where relevant
6. route params must not override resolved scope silently

A missing or ambiguous scope is a hard failure.

---

## 23. Relationship to result-service

Allowed:
- edge-api validates route and scope
- edge-api forwards Layer 1 route requests to result-service
- edge-api ensures returned contract family matches Layer 1 route

Forbidden:
- edge-api deciding latest preferred result itself
- edge-api composing Layer 1 truth from storage or page cache
- edge-api injecting Layer 2 fields into Layer 1 contracts

result-service remains the Layer 1 truth owner.

---

## 24. Relationship to decision-service

Allowed:
- edge-api validates route and entitlement
- edge-api forwards Layer 2 requests to decision-service
- edge-api ensures returned contract family matches Layer 2 route

Forbidden:
- edge-api generating decision recommendations
- edge-api calling decision-worker directly as standard member route owner
- edge-api merging decision output into Layer 1 route responses

decision-service remains the Layer 2 truth owner.

---

## 25. Relationship to intake-service

Allowed:
- edge-api mediates member-safe setup/control routes
- edge-api gates based on auth, role, and plan
- edge-api routes connect/storage-admission related requests to intake-service

Forbidden:
- edge-api performing ingestion or reviewed-storage logic itself
- edge-api becoming the primary truth owner for intake state

---

## 26. Relationship to export-service and audit-service

Allowed:
- edge-api may route export requests to export-service
- edge-api may route admin audit requests to audit-service
- edge-api may enforce export/audit route audience and role gates

Forbidden:
- edge-api generating files
- edge-api reading raw audit streams and presenting them as product truth
- edge-api widening export depth beyond approved artifact class

---

## 27. Required internal sections of the implementation

Any implementation of edge-api must have clearly separated internal sections or modules for:

1. route classification
2. auth/session resolution
3. tenant/workspace resolution
4. plan resolution
5. role resolution
6. phase and route ownership validation
7. service dispatch
8. response exposure validation
9. audit/event emission
10. safe failure/denial/lock mapping

These may be implemented as modules or middleware later, but they must remain conceptually separated.

---

## 28. Forbidden implementation shortcuts

The following are always forbidden:

1. frontend-only plan gating
2. frontend-only role gating
3. gateway-side business recommendation logic
4. gateway-side Layer 1 or Layer 2 truth synthesis
5. calling internal worker endpoints as standard member route owners
6. mixing contract families across route namespaces
7. silently passing protected fields because “the UI hides them”
8. treating route params as trusted scope without membership validation
9. using one generic fallback state for denial, lock, and failure
10. allowing debug mode to bypass secrecy or service ownership rules

---

## 29. Validation requirements

edge-api is not complete unless the following are testable:

1. route -> audience class mapping
2. route -> service owner mapping
3. auth/session gate behavior
4. tenant/workspace gate behavior
5. plan gate behavior
6. role gate behavior
7. denial versus lock mapping correctness
8. phase-forbidden route handling
9. contract-family alignment validation
10. no protected subtree leakage to public/member routes
11. request/audit traceability
12. no direct business-truth ownership drift into gateway code

---

## 30. Examples

### Example A — valid
A member requests `/diagnostics/overview/:result_id`.
edge-api:
- resolves MEMBER route
- validates auth and workspace scope
- checks plan/role
- routes to result-service
- verifies returned contract family is Layer 1 overview
- returns member-safe payload

Valid.

### Example B — valid
A Free user requests `/decision/brief/:decision_id`.
edge-api:
- confirms route is valid
- confirms audience and scope are valid
- plan gate fails for Layer 2
- returns `decision_locked_state`

Valid.

### Example C — valid
A viewer tries `/admin/audit`.
edge-api:
- detects ADMIN route
- role/audience gate fails
- returns `denied_state` or admin-family denied state

Valid.

### Example D — invalid
edge-api sees enough Layer 1 context and directly computes a budget increase recommendation to save a service hop.

Invalid because gateway is stealing Layer 2 truth ownership.

### Example E — invalid
edge-api forwards a member route and returns an admin-safe payload because “the page only displays part of it.”

Invalid because exposure safety must hold in the actual payload, not just the UI.

---

## 31. Final enforcement rules

These rules are absolute unless superseded by approved governance:

1. edge-api is a gateway, not a business-truth owner
2. edge-api must enforce audience, scope, plan, role, and phase gates before routing
3. edge-api must route each route to one primary owning service
4. edge-api must distinguish denied from locked
5. edge-api must preserve contract-family and exposure-class correctness
6. edge-api must fail closed on ambiguity
7. edge-api must not synthesize Layer 1, Layer 2, or Layer 3 truth
8. edge-api must not expose protected/internal payloads to public/member routes
9. edge-api must preserve auditability and request traceability
10. if the gateway cannot explain why a request was routed, denied, or locked, the gateway is not governed

## 32. Final sentence

edge-api is correct only when it decides who may ask, what they may ask, where the question belongs, and what class of answer may safely come back without ever pretending it owns the answer itself.