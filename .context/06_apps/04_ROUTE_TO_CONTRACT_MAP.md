# 04_ROUTE_TO_CONTRACT_MAP.md
Status: authoritative route-to-contract lock  
Scope: repository-wide route ownership, route audience class, plan/role/readiness gating, service owner mapping, primary contract mapping, and route-level boundary enforcement  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

Every route in this repository must have:
- one primary audience class
- one primary truth owner
- one primary contract family
- one service owner
- one plan/role/readiness posture
- one secrecy posture

A route may render supporting data, but it may not combine multiple competing primary truths into one page contract.
One route = one main contract = one main truth owner.

If a route cannot be mapped cleanly this way, the route is blocked.

---

## 1. Why this file exists

This file exists to prevent the most common route failures:

- one page mixing Layer 1 and Layer 2 truth without declaring ownership
- member pages reading raw protected runtime data directly
- routes widening commercial access without explicit entitlement rules
- decision outputs leaking into diagnostic routes by convenience
- admin review paths becoming silent customer-facing truth paths
- export or operations routes exceeding the depth of their underlying product layer
- multiple routes acting as shadow implementations of the same page
- missing readiness behavior for premium surfaces
- hidden cross-tenant exposure because route scope was never fixed
- app code inventing a second contract because the route had no canonical one

This file is the canonical answer to:
- which routes exist
- which layer each route belongs to
- which service owns the route’s truth
- which contract the route is allowed to return
- what plan/role/readiness rules apply
- which routes are active now and which are phase-frozen

---

## 2. Route design laws

## 2.1 one route = one main contract

A route may have secondary components or supporting fragments, but one primary contract must dominate the page or endpoint.
If two different truth systems both need to appear, one must remain subordinate and non-canonical.

## 2.2 one route = one truth owner

The primary truth owner of a route must be singular.

Examples:
- `/diagnostics/overview/:result_id` -> result-service
- `/decision/brief/:decision_id` -> decision-service
- `/workspace/billing` -> billing-service
- `/admin/audit/:event_id` -> audit-service

The page shell does not own the truth.
The service that owns the primary contract does.

## 2.3 routes must not bridge layers by convenience

A Layer 1 route must not become Layer 2 because a few decision fields were appended.
A Layer 2 route must not become Layer 3 because it added finance widgets.
A route that needs another layer’s truth must become a different route or a different contract family.

## 2.4 routes must obey secrecy before entitlement

A route that is MEMBER-facing can only return MEMBER-safe contracts.
Admin routes can return ADMIN-safe contracts.
Internal docs are not runtime routes.
No plan upgrade may bypass secrecy class.

## 2.5 route identity beats UI tab naming

Tabs, cards, side panels, and widgets are not the source of truth.
The route and its primary contract are the source of truth.

If the UI structure changes but the route/contract mapping stays the same, ownership stays the same.
If the UI structure causes a different truth owner or contract family, route review is required.

---

## 3. Canonical route classes

This repository recognizes the following route classes:

1. public routes
2. member product routes
3. admin operational routes
4. internal non-runtime documentation routes, which are not product routes and are outside this map

Only the first three count as runtime surface routes.

---

## 4. Canonical route namespace model

Top-level route namespaces are:

- `/`
- `/pricing`
- `/signup`
- `/login`
- `/connect`
- `/storage`
- `/diagnostics/*`
- `/decision/*`
- `/operations/*`
- `/collection/*`
- `/workspace/*`
- `/exports/*`
- `/admin/*`
- `/help`
- `/about`

No new top-level route namespace may be added without repo-governor review.

---

## 5. Route status classes

Every route must declare one of these statuses:

- active-now
- allowed-scaffold
- phase-frozen
- forbidden

Definitions:

### active-now
The route may be implemented and used in the current phase.

### allowed-scaffold
The route family may be scaffolded or documented in the current phase, but must still obey readiness and phase rules before real exposure.

### phase-frozen
The route is architecturally recognized but must not become active in the current phase.

### forbidden
The route does not belong in this repository’s current product/system model.

---

## 6. Audience classes by route

Every route must declare one audience class:

- PUBLIC
- MEMBER
- ADMIN

No mixed audience routes are allowed.

If a route needs both MEMBER and ADMIN behaviors, it must be split into separate routes or separate contract families with explicit audience-specific handling.

---

## 7. Member route layer classes

MEMBER product routes must also declare one product layer class:

- setup/control
- Layer 1
- Layer 2
- cross-product utility
- future Layer 3, phase-frozen only

This prevents routes from drifting across layers.

---

## 8. Route-to-service ownership summary

### PUBLIC routes
Primary owner:
- public-web through edge-api public-safe support where needed

### MEMBER Layer 1 routes
Primary owner:
- result-service

### MEMBER Layer 2 routes
Primary owner:
- decision-service

### MEMBER setup/control routes
Primary owner:
- intake-service, billing-service, auth-service, or workspace-related service depending route

### MEMBER export routes
Primary owner:
- export-service

### ADMIN routes
Primary owner:
- audit-service, result-service admin review, billing/auth/workspace support services, export-service admin endpoints, and later enterprise-intel-service admin review routes

No member route may be primarily owned by:
- decision-worker
- engine-core directly
- storage directly
- raw DB access
- audit-service unless the route is truly admin-like and explicitly separated

---

## 9. Public route matrix

### 9.1 `/`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- homepage / public entry

Primary owner:
- public-web

Primary contract family:
- public marketing content contract

Service owner:
- public-web
- optionally edge-api for dynamic public-safe content if needed

Plan gate:
- none

Role gate:
- none

Readiness gate:
- none beyond normal page availability

Forbidden:
- member-only content
- product outputs
- admin data
- protected runtime exposure

### 9.2 `/pricing`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- marketed plan comparison

Primary owner:
- public-web

Primary contract family:
- public pricing contract

Service owner:
- public-web
- may consume billing marketing metadata via approved public-safe path later

Plan gate:
- none

Role gate:
- none

Readiness gate:
- none

Forbidden:
- exposing real internal entitlement logic in protected detail
- exposing admin pricing or private sales mechanics

### 9.3 `/signup`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- signup/admission flow

Primary owner:
- auth-service or public-web orchestration depending final implementation
- edge-api may mediate

Primary contract family:
- public signup contract

Forbidden:
- exposing protected runtime state
- mixing member setup state from existing workspaces

### 9.4 `/login`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- auth entry

Primary owner:
- auth-service

Primary contract family:
- auth public-entry contract

Forbidden:
- business outputs
- workspace result exposure

### 9.5 `/help`
Audience:
- PUBLIC or MEMBER-safe depending final route split

Current rule:
- if public-facing, treat as PUBLIC
- if authenticated product help later exists, split route and do not overload this one

Status:
- active-now

Primary owner:
- public-web for public help
- future member-safe help routes must be separate

### 9.6 `/about`
Audience:
- PUBLIC

Status:
- active-now

Primary owner:
- public-web

Primary contract family:
- public informational contract

### 9.7 `/billing/success`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- informational checkout redirect only

Primary owner:
- billing-service

Primary contract family:
- public billing redirect informational contract

Plan gate:
- none

Role gate:
- none

Readiness gate:
- none

Informational only — no workspace-specific data, no entitlement-confirmed claim.
No authentication required. May link to sign-in and `/workspace/billing` for account status.

Forbidden:
- claiming plan activated
- showing workspace-specific details
- showing entitlement-confirmed state
- showing subscription details
- any claim that relies on webhook-confirmed entitlement state

### 9.8 `/billing/cancel`
Audience:
- PUBLIC

Status:
- active-now

Primary purpose:
- informational checkout cancel redirect

Primary owner:
- billing-service

Primary contract family:
- public billing redirect informational contract

Plan gate:
- none

Role gate:
- none

Informational only — no billing state details, no entitlement information.
May link back to `/pricing` and to sign-in.

Forbidden:
- any billing state details
- any entitlement information

---

## 10. Member setup/control route matrix

### 10.1 `/connect`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- setup/control

Primary purpose:
- connect sources, upload data, initiate ingestion flows

Primary owner:
- intake-service

Primary contract family:
- member intake/connect contract

Supporting services:
- edge-api
- auth-service
- workspace/billing gating where needed

Plan gate:
- yes, according to source/connect limits

Role gate:
- manager and above by default, or narrower/wider only by explicit policy

Readiness gate:
- not Layer 1/2 decision readiness
- intake eligibility only

Forbidden:
- showing diagnostic truth here
- using this route as a hidden results page
- exposing raw protected payloads

### 10.2 `/storage`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- setup/control

Primary purpose:
- reviewed dataset state, admitted imports, storage-facing user workflow

Primary owner:
- intake-service for ingestion-state truth
- not storage package directly

Primary contract family:
- member storage/intake-state contract

Supporting services:
- edge-api
- auth/workspace/billing support services

Plan gate:
- yes for storage depth/limits

Role gate:
- manager/analyst/viewer depending product policy; write actions narrower than read actions

Readiness gate:
- storage readiness only

Forbidden:
- rendering raw protected reviewed rows as product analytics truth
- acting as Layer 1 diagnostics route
- acting as admin review route

### 10.3 `/workspace/team`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- cross-product utility

Primary purpose:
- workspace team management

Primary owner:
- workspace-related service/control plane

Primary contract family:
- member workspace/team contract

Plan gate:
- yes if team size/features vary by plan

Role gate:
- workspace_owner or workspace_admin by default

Forbidden:
- billing truth mutation beyond allowed scope
- admin support-only behavior

### 10.4 `/workspace/billing`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- cross-product utility

Primary purpose:
- billing and subscription view

Primary owner:
- billing-service

Primary contract family:
- member billing contract

Role gate:
- workspace_owner or workspace_admin by default

Forbidden:
- exposing internal billing admin fields
- exposing support-only finance operations

### 10.5 `/workspace/settings`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- cross-product utility

Primary owner:
- workspace-related service(s)

Primary contract family:
- member workspace settings contract

Role gate:
- owner/admin by default

Forbidden:
- admin-only operational actions
- internal policy controls as product settings

### 10.6 `/workspace/notifications`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- cross-product utility

Primary owner:
- notification-service

Primary contract family:
- member notification preference/status contract

Role gate:
- user or workspace-level depending setting type

Forbidden:
- audit log visibility
- internal delivery pipeline debug fields

### 10.7 `/workspace/log`
Audience:
- MEMBER

Status:
- allowed-scaffold

Layer class:
- cross-product utility

Primary purpose:
- member-safe activity history only, not audit history

Primary owner:
- dedicated member activity source if implemented later
- not audit-service by default

Primary contract family:
- member activity-log contract

Forbidden:
- exposing protected audit stream
- reusing admin audit contracts

---

## 11. Layer 1 route matrix

### 11.1 `/diagnostics/overview/:result_id`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- Layer 1

Primary purpose:
- high-level governed Layer 1 summary

Primary owner:
- result-service

Primary contract family:
- Layer 1 Overview contract

Plan gate:
- Free / Pro / Enterprise
- Free gets Lite variant
- Pro/Enterprise get full member-safe variant

Role gate:
- viewer and above unless narrower policy exists

Readiness gate:
- valid persisted Layer 1 result exists
- route may return degraded trust messaging if Layer 1 run is limited, but remains Layer 1

Supporting contracts:
- subordinate presentation fragments only from the same Layer 1 family

Forbidden:
- Layer 2 decision fields
- budget recommendation percentages
- enterprise finance fields
- raw reviewed storage
- internal full bundle leakage

### 11.2 `/diagnostics/general/:result_id`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- Layer 1

Primary purpose:
- general dashboard diagnostics view

Primary owner:
- result-service

Primary contract family:
- Layer 1 General Dashboard contract

Plan gate:
- Pro/Enterprise full
- Free only if a clearly limited version is explicitly designed
- otherwise locked for Free

Role gate:
- viewer and above

Readiness gate:
- valid Layer 1 result exists

Forbidden:
- Layer 2 decisioning
- Layer 3 widgets
- hidden admin review detail

### 11.3 `/diagnostics/review/:result_id`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- Layer 1

Primary purpose:
- detailed diagnostic review

Primary owner:
- result-service

Primary contract family:
- Layer 1 Diagnostic Review contract

Plan gate:
- Pro/Enterprise
- Free denied or locked

Role gate:
- analyst and above by default, viewer only if explicitly allowed later

Readiness gate:
- valid Layer 1 result exists

Forbidden:
- Layer 2 recommendation engine output
- internal full traces unless explicitly summarized into member-safe fields
- admin-only review artifacts

### 11.4 `/diagnostics/evidence/:result_id`
Audience:
- MEMBER

Status:
- active-now

Layer class:
- Layer 1

Primary purpose:
- evidence and context view

Primary owner:
- result-service

Primary contract family:
- Layer 1 Evidence & Context contract

Plan gate:
- Pro/Enterprise
- Free denied or locked

Role gate:
- analyst and above by default, viewer only if explicitly allowed later

Readiness gate:
- valid Layer 1 result exists

Forbidden:
- raw reviewed rows
- raw contradiction registers
- protected internal evidence structures
- decision or enterprise overlays

### 11.5 `/diagnostics/*`
Catch-all rule:
All routes under `/diagnostics/*` are Layer 1 only unless explicitly superseded by governance.
No decision or enterprise artifact may be the primary contract under this namespace.

---

## 12. Layer 2 route matrix

### 12.1 `/decision/brief/:decision_id`
Audience:
- MEMBER

Status:
- allowed-scaffold in current phase, active once decision-service route is approved and implemented

Layer class:
- Layer 2

Primary purpose:
- Budget Decision Brief rendering

Primary owner:
- decision-service

Primary contract family:
- Layer 2 Budget Decision Brief contract

Plan gate:
- Pro/Enterprise only

Role gate:
- analyst and above by default, viewer only if explicitly approved later

Readiness gate:
- Layer 2 readiness required
- if not ready, route must return a structured locked/downgraded contract, not fake full output

Supporting services:
- edge-api
- billing/auth/workspace support services
- export-service for export entrypoints later

Forbidden:
- sourcing truth from result-service member payloads
- direct use of raw Layer 1 internals without governed handoff
- Layer 3 finance claims
- budget widgets embedded back into `/diagnostics/*`

### 12.2 `/decision/scenarios/:decision_id`
Audience:
- MEMBER

Status:
- allowed-scaffold in current phase, active once Layer 2 scenario contracts and worker flow exist

Layer class:
- Layer 2

Primary purpose:
- scenario comparison rendering

Primary owner:
- decision-service

Primary contract family:
- Layer 2 Scenario Comparison contract

Plan gate:
- Pro/Enterprise only

Role gate:
- analyst and above by default, narrower if scenario actions are high-impact

Readiness gate:
- Layer 2 scenario readiness required
- if insufficient history or support context, must lock or downgrade explicitly

Forbidden:
- implicit scenario generation in page state
- use of UI-only math
- enterprise allocation simulation under Layer 2 naming if it is really Layer 3

### 12.3 `/decision/history`
Audience:
- MEMBER

Status:
- allowed-scaffold

Layer class:
- Layer 2

Primary purpose:
- decision history retrieval

Primary owner:
- decision-service

Primary contract family:
- Layer 2 decision history contract

Plan gate:
- Pro/Enterprise only

Role gate:
- analyst and above by default

Readiness gate:
- decision artifacts exist for the workspace/scope

Forbidden:
- exposing full worker traces
- exposing audit logs instead of decision history

### 12.4 `/decision/*`
Catch-all rule:
All routes under `/decision/*` are Layer 2 only.
No Layer 1 bundle may be the primary contract under this namespace.
No Layer 3 artifact may be surfaced here as the main truth.

---

## 13. Operations route matrix

Operations routes are cross-product utility routes, but they must still declare one primary truth owner.

### 13.1 `/operations/compare`
Audience:
- MEMBER

Status:
- allowed-scaffold

Layer class:
- cross-product utility, Layer 1-centered in current phase

Primary purpose:
- compare governed Layer 1 results across runs or windows

Primary owner:
- result-service

Primary contract family:
- compare contract built from Layer 1 result history

Plan gate:
- Pro/Enterprise by default

Role gate:
- analyst and above

Readiness gate:
- comparison-safe Layer 1 results exist

Forbidden:
- pulling from current cards only
- ad hoc frontend comparisons without governed history
- mixing decision or enterprise truth as primary contract

### 13.2 `/operations/watchlist`
Audience:
- MEMBER

Status:
- allowed-scaffold

Layer class:
- cross-product utility, Layer 1-centered in current phase

Primary purpose:
- monitored items, recovery tracking, attention list

Primary owner:
- result-service or dedicated operations-safe Layer 1 support path once formally added
- not decision-service unless the watch object is truly a Layer 2 artifact

Primary contract family:
- watchlist/recovery contract

Plan gate:
- Pro/Enterprise by default

Role gate:
- analyst and above

Readiness gate:
- watch data exists and is tenant/workspace scoped

Forbidden:
- audit log substitution
- admin support views under member route
- Layer 2 truth unless the route is reclassified and remapped

---

## 14. Collection route matrix

### 14.1 `/collection`
Audience:
- MEMBER

Status:
- active-now or allowed-scaffold depending implementation state

Layer class:
- cross-product utility

Primary purpose:
- saved member-safe artifacts and collections

Primary owner:
- collection domain service or approved utility service once formalized
- until then, no unofficial shadow owner may appear

Primary contract family:
- member collection contract

Plan gate:
- Free limited
- Pro/Enterprise fuller depth

Role gate:
- viewer and above for own scope, broader actions narrower by role

Readiness gate:
- artifact must already exist and be member-safe for collection storage

Forbidden:
- collecting protected internals as if they were member-safe assets
- using collection as a backdoor to deeper outputs

### 14.2 `/collection/:item_id`
Audience:
- MEMBER

Status:
- allowed-scaffold

Primary owner:
- same as collection root

Primary contract family:
- member collection detail contract

Forbidden:
- becoming a second route for Layer 1 or Layer 2 truth outside canonical service contracts

---

## 15. Export route matrix

### 15.1 `/exports/:export_id`
Audience:
- MEMBER or ADMIN depending export class and route family

Current rule:
- member-safe and admin-safe exports must not share one ambiguous contract
- if needed, separate routes or separate route classes must exist

Status:
- allowed-scaffold

Layer class:
- cross-product utility

Primary purpose:
- export status / retrieval

Primary owner:
- export-service

Primary contract family:
- export status / delivery contract

Plan gate:
- according to underlying artifact plan entitlement

Role gate:
- according to export policy

Readiness gate:
- exportable artifact exists
- projection exists
- delivery access is still valid

Forbidden:
- direct object-store exposure without signed delivery where required
- exporting deeper than page entitlement
- exposing raw internal source artifact

---

## 16. Admin route matrix

All `/admin/*` routes are ADMIN-only and may never be treated as member routes.

### 16.1 `/admin/audit`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary purpose:
- audit review list/search

Primary owner:
- audit-service

Primary contract family:
- admin audit contract

Role gate:
- internal support/admin only, never workspace customer roles

Forbidden:
- reuse as member activity log
- exposing secret material
- exposing audit without proper tenant/workspace/internal scope enforcement

### 16.2 `/admin/audit/:event_id`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary owner:
- audit-service

Primary contract family:
- admin audit detail contract

Forbidden:
- member exposure
- public exposure
- direct secret leakage

### 16.3 `/admin/results/:result_id`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary purpose:
- privileged review of Layer 1 results in support/admin context

Primary owner:
- result-service

Primary contract family:
- admin Layer 1 review contract

Plan gate:
- not plan-gated; ADMIN surfaces are role-gated (not plan-gated)

Role gate:
- internal support/admin only, never workspace customer roles
- requires admin operational role with privileged result access

Readiness gate:
- valid Layer 1 result exists and is entitled to admin review access

Cross-tenant restriction:
- admin may only review results within workspaces they are entitled to administer
- cross-workspace review requires explicit policy authorization and emits audit event

Audit requirement:
- every access to this route emits an audit event with result_id, admin identity, workspace scope, and timestamp

Forbidden:
- using member contracts for admin-only data
- turning admin route into unofficial internal debug dump
- member or public exposure
- bypassing role gate by using plan as authorization

### 16.4 `/admin/billing/*`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary owner:
- billing-service

Primary contract family:
- admin billing support contract

Plan gate:
- not plan-gated; ADMIN surfaces are role-gated (not plan-gated)

Role gate:
- internal support/admin only, never workspace customer roles
- requires admin billing support role

Readiness gate:
- billing data must exist and be entitled to admin review access

Cross-tenant restriction:
- admin may only review billing within workspaces they are entitled to administer
- cross-workspace billing review requires explicit policy authorization and emits audit event

Audit requirement:
- every access to this route emits an audit event with scope, admin identity, and timestamp

Forbidden:
- member or public exposure
- workspace customer access to admin billing review
- bypassing role gate by using plan as authorization

### 16.5 `/admin/workspaces/*`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary owner:
- workspace-control service

Primary contract family:
- admin workspace ops contract

Plan gate:
- not plan-gated; ADMIN surfaces are role-gated (not plan-gated)

Role gate:
- internal support/admin only, never workspace customer roles
- requires admin workspace operations role with privileged access

Readiness gate:
- workspace data must exist and be entitled to admin review access

Cross-tenant restriction:
- cross-workspace admin access requires additional policy controls and explicit audit
- Zero Trust rule: no implicit trust based on network position
- every cross-tenant access emits a dedicated audit event

Audit requirement:
- every admin action emits audit events with full action details, admin identity, affected workspace, and timestamp

Forbidden:
- member or public exposure
- workspace customer roles (workspace_admin, workspace_owner) accessing this route
- bypassing role gate by using plan as authorization

### 16.6 `/admin/exports/*`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary owner:
- export-service

Primary contract family:
- admin export review contract

Contract file:
- `export-review.ts`

Plan gate:
- not plan-gated; ADMIN surfaces are role-gated (not plan-gated)

Role gate:
- internal support/admin only, never workspace customer roles
- requires admin export review role

Readiness gate:
- export data must exist and be entitled to admin review access

Cross-tenant restriction:
- admin may only review exports within workspaces they are entitled to administer
- cross-workspace export review requires explicit policy authorization and emits audit event

Audit requirement:
- every access to this route emits an audit event with export_id, admin identity, workspace scope, and timestamp

Forbidden:
- member or public exposure
- workspace customer access to admin export review
- bypassing role gate by using plan as authorization

### 16.7 `/admin/decision/*`
Audience:
- ADMIN

Status:
- allowed-scaffold

Primary owner:
- decision-service

Primary contract family:
- admin Layer 2 review contract

Contract files:
- `budget-decision-brief-admin.ts`
- `scenario-comparison-bundle-admin.ts`

Plan gate:
- not plan-gated; ADMIN surfaces are role-gated (not plan-gated)

Role gate:
- internal support/admin only, never workspace customer roles
- requires admin Layer 2 review role with privileged decision access

Readiness gate:
- decision artifacts must exist and be entitled to admin review access

Cross-tenant restriction:
- admin may only review decisions within workspaces they are entitled to administer
- cross-workspace decision review requires explicit policy authorization and emits audit event

Audit requirement:
- every access to this route emits an audit event with decision_id, admin identity, workspace scope, and timestamp

Forbidden:
- replacing member-facing Layer 2 routes
- acting as product route shortcut
- member or public exposure
- bypassing role gate by using plan as authorization

---

## 26. Worker-internal route matrix

Worker-internal routes are service-to-service endpoints used exclusively between Cloudflare Workers and their bound services. These routes are not exposed to member or admin surfaces.

### 26.1 `POST /session/create`
Audience:
- INTERNAL (worker-to-worker only; edge-api → auth-session-worker)

Status:
- active-now (Phase 3 unblocked once auth-session-worker is implemented)

Primary purpose:
- session creation: mint session token, write D1 session record, return session cookie

Primary owner:
- auth-session-worker

Primary contract family:
- SessionCreateResponse (internal)

Service binding:
- called via direct service binding from edge-api or other authorized workers

Plan gate:
- none (worker-internal)

Role gate:
- none (worker-internal; caller identity is asserted via JWT in x-verified-* headers)

Readiness gate:
- auth-session-worker must be runtime-proven before this route is active

Forbidden:
- member or admin surface exposure
- direct browser calls; must be called only via service binding or internal fetch

### 26.2 `GET /session/validate`
Audience:
- INTERNAL (worker-to-worker only; auth-service → auth-session-worker, edge-gateway-worker → auth-session-worker)

Status:
- active-now (Phase 3 unblocked once auth-session-worker is implemented)

Primary purpose:
- session validation: lookup session token in D1, check expiry/revocation, return session context

Primary owner:
- auth-session-worker

Primary contract family:
- SessionValidateResponse (internal)

Service binding:
- called via service binding from auth-service and edge-gateway-worker

Plan gate:
- none (worker-internal)

Role gate:
- none (worker-internal)

Readiness gate:
- auth-session-worker must be runtime-proven before this route is active

Forbidden:
- member or admin surface exposure
- direct browser calls

---

## 17. Forbidden route families

The following route patterns are forbidden unless governance explicitly changes the model:

1. `/diagnostics/decision-*`
2. `/diagnostics/budget-*`
3. `/decision/diagnostic-review-*`
4. `/member/raw-*`
5. `/member/internal-*`
6. `/storage/diagnostics-*`
7. `/admin/member-*` as a replacement for proper member routes
8. `/workspace/audit-*` as member-safe route
9. `/layer3/*` active member routes in the current phase
10. any route whose name implies one layer while its primary contract belongs to another

Reason:
route naming must reinforce truth ownership, not hide violations.

---

## 18. Route creation rules

A new route may be added only if all of the following are true:

1. the audience class is fixed
2. the primary layer class is fixed
3. the primary service owner is fixed
4. the primary contract family is fixed
5. the plan/role/readiness posture is fixed
6. the secrecy posture is fixed
7. the route does not duplicate an existing active route
8. the route has deploy-plane fit
9. the route does not create a second truth owner for an existing page concept
10. repo-governor approves the addition
11. enterprise-boundary-auditor approves if exposure/secrecy is involved

If any item is unresolved, the route must not be implemented.

---

## 19. Route modification rules

Changing a route is boundary-affecting if it changes any of:
- audience class
- primary layer class
- primary contract family
- primary service owner
- plan gate
- role gate
- readiness behavior
- secrecy behavior
- export relation
- route namespace

Boundary-affecting route changes require:
- route map update
- contract review
- ownership review
- secrecy review where applicable
- likely validation update
- possible ADR update

No silent contract widening.

---

## 20. Validation requirements

Every active route must be testable for:

1. route -> primary contract mapping
2. route -> service owner mapping
3. audience class correctness
4. plan gate correctness
5. role gate correctness
6. readiness behavior correctness
7. secrecy-safe response class
8. tenant/workspace isolation
9. no duplicate active route implementation
10. no protected runtime direct import into public/member UI

If these cannot be tested or reasoned about, the route is not enterprise-ready.

---

## 21. Route decision tests

Before approving any route, ask:

### Test 1 — owner test
Which service owns the route’s primary truth?

### Test 2 — contract test
Which contract family is the route’s main output?

### Test 3 — layer test
Is this route Layer 1, Layer 2, setup/control, utility, or admin?

### Test 4 — audience test
Is this route PUBLIC, MEMBER, or ADMIN?

### Test 5 — gate test
What plan, role, and readiness gates apply?

### Test 6 — duplication test
Does another active route already own this truth?

### Test 7 — drift test
Is this route smuggling another layer’s truth into the current namespace?

If any answer is unclear, do not implement.

---

## 22. Practical examples

### Example A — valid
`/diagnostics/overview/:result_id`
- MEMBER
- Layer 1
- result-service
- Overview contract
- Free/Lite/Pro/Enterprise with tier-specific depth

Valid because route, contract, owner, and layer all align.

### Example B — invalid
`/diagnostics/overview/:result_id`
returns `recommended_budget_change_pct` and scenario comparison because the user is Pro.

Invalid because the route remains Layer 1, but the contract has been widened into Layer 2.

### Example C — valid
`/decision/brief/:decision_id`
- MEMBER
- Layer 2
- decision-service
- Budget Decision Brief contract
- Pro/Enterprise only
- readiness downgrade if insufficient outcome support

Valid because commercial depth, service owner, and claim-right model all align.

### Example D — invalid
`/storage`
shows raw reviewed rows plus an inline diagnosis summary generated in page code.

Invalid because storage route is not a Layer 1 diagnostic route.

### Example E — invalid
`/admin/results/:result_id`
uses the exact same member contract but also includes hidden extra fields.

Invalid because admin and member audiences need distinct contract classes if the exposure depth differs.

---

## 23. Final route matrix summary

### PUBLIC
- `/`
- `/pricing`
- `/signup`
- `/login`
- `/help` if public
- `/about`

### MEMBER setup/control
- `/connect`
- `/storage`
- `/workspace/team`
- `/workspace/billing`
- `/workspace/settings`
- `/workspace/notifications`
- `/workspace/log` if member-safe activity route is formalized

### MEMBER Layer 1
- `/diagnostics/overview/:result_id`
- `/diagnostics/general/:result_id`
- `/diagnostics/review/:result_id`
- `/diagnostics/evidence/:result_id`

### MEMBER Layer 2
- `/decision/brief/:decision_id`
- `/decision/scenarios/:decision_id`
- `/decision/history`

### MEMBER utilities
- `/operations/compare`
- `/operations/watchlist`
- `/collection`
- `/collection/:item_id`
- `/exports/:export_id` where member-safe

### ADMIN
- `/admin/audit`
- `/admin/audit/:event_id`
- `/admin/results/:result_id`
- `/admin/billing/*`
- `/admin/workspaces/*`
- `/admin/exports/*`
- `/admin/decision/*`

### phase-frozen / not active
- any Layer 3 member route
- any enterprise board package route
- any route that makes Layer 3 active before phase change

---

## 24. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. every route has one primary audience class
2. every route has one primary contract family
3. every route has one primary truth owner
4. every route belongs to one primary layer or utility class
5. Layer 1 routes are owned by result-service
6. Layer 2 routes are owned by decision-service
7. setup/control routes are owned by their control-plane services
8. admin routes are never member routes in disguise
9. current phase forbids active Layer 3 member routes
10. no route may mix primary truths from multiple layers by convenience

## 25. Final sentence

If a route cannot clearly answer who it is for, what truth it shows, who owns that truth, and why that truth belongs in that namespace, the route is not ready to exist.