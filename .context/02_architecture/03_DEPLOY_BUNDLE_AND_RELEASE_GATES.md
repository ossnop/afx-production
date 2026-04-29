# 03_DEPLOY_BUNDLE_AND_RELEASE_GATES.md
Status: authoritative deploy bundle and release-gate lock  
Scope: repository-wide deploy grouping, release bundles, environment fit, CI gate requirements, cutover rules, rollback posture, and phase-safe release boundaries  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, release owners, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

Nothing in this repository is deployable merely because the code exists.

Every change must belong to an explicit deploy bundle, every bundle must have an owning plane, every plane must have release gates, and every release gate must be satisfied before the change is considered releasable.

If a file, service, route, contract, or package cannot answer:
- which bundle owns it
- which environment receives it
- which gates must pass
- how it rolls back
then it is not release-ready.

---

## 1. Why this file exists

This file exists to prevent the most expensive enterprise release failures:

- files being created without any deploy home
- routes going live before their service/contract bundle is ready
- Layer 2 leaking into Layer 1 surfaces because bundle ownership was never fixed
- release logic being inferred from folders instead of declared planes
- CI passing while deploy grouping is still incoherent
- a service shipping without secrecy review or route/contract validation
- one PR silently changing multiple planes with no cutover plan
- rollback being impossible because artifacts were bundled loosely
- phase-frozen features being partially deployed by accident
- environment drift because dev/staging/prod bundle fit was never declared

This file is the canonical answer to:
- what deploy bundles exist
- what each bundle owns
- what may be released together
- what release gates must pass
- what counts as a boundary-affecting release
- how cutover, rollback, and CI fit are enforced

---

## 2. Core release law

The repository must release in coherent planes, not random folders.

A deploy bundle is the smallest production-meaningful release grouping that:
- has one primary runtime purpose
- has one primary blast radius
- has one release owner class
- can be validated and rolled back coherently

A deploy bundle may contain many files, services, packages, and routes.
But those components must still tell one release story.

If a proposed change forces unrelated concerns to deploy together without clear reason, the bundle model is wrong.

---

## 3. Canonical deploy planes

The repository recognizes exactly these deploy planes:

1. public-surface plane
2. member-surface plane
3. admin-surface plane
4. intake-plane
5. diagnostic-plane
6. decision-plane
7. audit-export-plane
8. enterprise-plane

No additional plane may be created without governance update.

Each plane may have one or more deploy bundles, but plane identity must remain stable.

---

## 4. Canonical deploy bundles

The repository recognizes these canonical bundle classes.

### 4.1 `public-surface.bundle`
Purpose:
- deploy public marketing and public-safe entry routes

Expected ownership:
- public-web
- any public-safe edge routing glue explicitly approved

Primary audience:
- PUBLIC

Primary risk:
- public availability and public content correctness

### 4.2 `member-surface.bundle`
Purpose:
- deploy member-facing application shell and member-safe route wiring

Expected ownership:
- member-app
- edge-api route wiring relevant to member surfaces
- member-surface configuration

Primary audience:
- MEMBER

Primary risk:
- member route availability
- plan/role/readiness exposure correctness

### 4.3 `admin-surface.bundle`
Purpose:
- deploy admin-facing operational surfaces

Expected ownership:
- admin-web
- admin routing and admin-safe exposure logic

Primary audience:
- ADMIN

Primary risk:
- admin review correctness
- privileged access boundary integrity

### 4.4 `intake-plane.bundle`
Purpose:
- deploy ingestion, admission, normalization, and reviewed-storage entry flow

Expected ownership:
- intake-service
- connector
- storage
- intake-core
- related protected contracts and policies

Primary risk:
- source admission correctness
- reviewed-storage integrity
- upstream blast radius

### 4.5 `diagnostic-plane.bundle`
Purpose:
- deploy governed Layer 1 analytical runtime and retrieval fit

Expected ownership:
- engine-core
- results-core
- result-service
- Layer 1 protected runtime dependencies
- Layer 1 contract and retrieval alignment

Primary risk:
- diagnostic truth correctness
- Stage 10 boundary integrity
- Layer 1 route fidelity

### 4.6 `decision-plane.bundle`
Purpose:
- deploy Layer 2 synchronous and asynchronous decision systems

Expected ownership:
- decision-service
- decision-worker
- decision-core
- scenario-core
- Layer 2 protected contracts and policies

Primary risk:
- Layer 2 claim-right correctness
- readiness behavior correctness
- async/sync coherence
- no Layer 3 leakage

### 4.7 `audit-export-plane.bundle`
Purpose:
- deploy export generation, audit capture, audit retrieval, and notification-support integrations where relevant

Expected ownership:
- audit-service
- export-service
- audit-core
- export-core
- approved notification-service integrations

Primary risk:
- audit durability
- export secrecy correctness
- signed delivery safety
- retention/deletion correctness

### 4.8 `enterprise-plane.bundle`
Purpose:
- deploy Layer 3 enterprise intelligence components

Expected ownership:
- enterprise-intel-service
- enterprise-intel-core
- finance-core
- Layer 3 contracts and protected supports

Primary risk:
- enterprise financial truth correctness
- portfolio/board artifact correctness
- high blast radius across entities

Current phase status:
- phase-frozen
- bundle definition allowed
- active release forbidden in current phase

---

## 5. Bundle ownership matrix

Each bundle must declare:
- owning plane
- primary owner service or app
- supporting packages
- supporting contracts
- supporting policies
- primary audience
- allowed environments
- rollback scope

### 5.1 public-surface.bundle
Owning plane:
- public-surface plane

Primary owners:
- public-web

Supporting components:
- public-safe contracts
- approved public-safe edge gateway pieces

Allowed environments:
- dev
- staging
- prod

Rollback scope:
- public routes only

### 5.2 member-surface.bundle
Owning plane:
- member-surface plane

Primary owners:
- member-app
- approved member-facing route gateway code

Supporting components:
- member contracts
- member route wiring
- plan/readiness surface guards
- shared UI-only components that do not own runtime truth

Allowed environments:
- dev
- staging
- prod

Rollback scope:
- member route surfaces only, not protected truth stores

### 5.3 admin-surface.bundle
Owning plane:
- admin-surface plane

Primary owners:
- admin-web

Supporting components:
- admin contracts
- admin route wiring
- admin access guards

Allowed environments:
- dev
- staging
- prod, with stronger access requirements

Rollback scope:
- admin surfaces only

### 5.4 intake-plane.bundle
Owning plane:
- intake-plane

Primary owners:
- intake-service

Supporting components:
- connector
- storage
- intake-core
- intake contracts
- reviewed-storage admission policy

Allowed environments:
- dev
- staging
- prod

Rollback scope:
- intake behaviors and admission logic only

### 5.5 diagnostic-plane.bundle
Owning plane:
- diagnostic-plane

Primary owners:
- result-service
- engine-core runtime fit

Supporting components:
- results-core
- Layer 1 contracts
- Stage 00–10 runtime dependency chain
- retrieval adapters
- Layer 1 validation logic

Allowed environments:
- dev
- staging
- prod

Rollback scope:
- Layer 1 computation/retrieval changes only

### 5.6 decision-plane.bundle
Owning plane:
- decision-plane

Primary owners:
- decision-service
- decision-worker

Supporting components:
- decision-core
- scenario-core
- Layer 2 contracts
- L1 -> L2 handoff logic
- readiness gating policies

Allowed environments:
- dev
- staging
- prod, only after release gates pass

Rollback scope:
- Layer 2 decision behaviors only

### 5.7 audit-export-plane.bundle
Owning plane:
- audit-export-plane

Primary owners:
- audit-service
- export-service

Supporting components:
- audit-core
- export-core
- export projection rules
- signed delivery lifecycle
- notification hooks where approved

Allowed environments:
- dev
- staging
- prod

Rollback scope:
- export and audit paths only

### 5.8 enterprise-plane.bundle
Owning plane:
- enterprise-plane

Primary owners:
- enterprise-intel-service

Supporting components:
- enterprise-intel-core
- finance-core
- Layer 3 contracts
- enterprise policies

Allowed environments:
- dev
- staging
- prod only after phase activation and explicit governance

Rollback scope:
- Layer 3 only

Current phase:
- not releasable

---

## 6. File-to-bundle placement law

Every meaningful file must belong to one primary deploy bundle, even if it is a shared dependency.

This does not mean every shared package deploys independently.
It means every shared package must name the plane that operationally depends on it first.

Examples:
- `packages/scenario-core/**` -> decision-plane.bundle
- `packages/results-core/**` -> diagnostic-plane.bundle
- `packages/export-core/**` -> audit-export-plane.bundle
- `apps/member-app/**` -> member-surface.bundle
- `.context/**` -> not directly deployable; governance-only
- `policies/**` -> indirect release dependencies, must still name which bundles they govern

If a file or package claims to belong equally to everything, ownership is unclear and release risk is too high.

---

## 7. Non-deployable zones

The following zones are not deployed as standalone production bundles:

- `.context/**`
- PRPs/**
- docs/**
- governance/ADR files
- planning artifacts

However:
- changes in those zones may block a release
- they still influence release gates
- they may require CI validation before code deployment proceeds

Governance can be non-deployable and still release-critical.

---

## 8. Release unit classes

Every release must be classified as one of:

1. governance-only
2. single-bundle release
3. coordinated multi-bundle release
4. cutover release
5. phase-activation release

Definitions:

### 8.1 governance-only
Changes docs/context/ADR/policy files only.
No production runtime artifact changes.
May still block future releases if incomplete.

### 8.2 single-bundle release
Changes only one canonical deploy bundle and its directly owned files.
No cross-plane cutover needed.

### 8.3 coordinated multi-bundle release
Changes more than one deploy bundle and requires coordinated validation.
Must name bundle order and blast radius.

### 8.4 cutover release
Changes runtime boundaries, ownership semantics, route owners, contract families, or persistence interfaces such that old/new paths cannot safely coexist without explicit migration/cutover notes.

### 8.5 phase-activation release
Activates a phase-frozen capability or plane.
Requires explicit governance approval.
Current phase forbids enterprise-plane activation.

---

## 9. Canonical release gates

No bundle is releasable until all applicable release gates pass.

The repository uses these canonical gates:

1. phase gate
2. ownership gate
3. secrecy gate
4. contract gate
5. route gate
6. readiness gate
7. tenant/isolation gate
8. determinism/replay gate
9. auditability gate
10. deploy-fit gate
11. CI gate
12. cutover/rollback gate

All gates do not always apply equally to every bundle, but none may be ignored when relevant.

---

## 10. Gate definitions

## 10.1 phase gate
Question:
- is this bundle or feature allowed in the current phase

Examples:
- Layer 3 release in current phase -> fail
- Layer 2 scaffold or approved bounded implementation -> may pass

## 10.2 ownership gate
Question:
- does every changed file still have one clear owner
- does the release preserve service/bundle ownership

If a change causes mixed ownership or duplicate active implementation, fail.

## 10.3 secrecy gate
Question:
- does the release preserve PUBLIC/MEMBER/ADMIN/INTERNAL/PROTECTED/SECRET boundaries
- are projections still correct
- are bundle surfaces exposing only their allowed classes

If a member surface can now pull protected runtime truth directly, fail.

## 10.4 contract gate
Question:
- do changed routes/services still emit approved contract families
- are contract versions and route-to-contract maps still coherent

If a route widens fields without contract update, fail.

## 10.5 route gate
Question:
- does route ownership still match service ownership
- does one route still have one main contract and one main truth owner

If a Layer 1 route now returns Layer 2 primary truth, fail.

## 10.6 readiness gate
Question:
- are claim-right behaviors still correct
- do downgraded/not_ready/locked behaviors still map correctly after the release

Particularly critical for decision-plane.

## 10.7 tenant/isolation gate
Question:
- does the release preserve tenant/workspace isolation
- are caches, exports, queries, and routes still scoped correctly

If any bundle change weakens isolation, fail.

## 10.8 determinism/replay gate
Question:
- does the release preserve version pinning, lineage, replay anchors, and deterministic job/result identity where required

Critical for decision-plane and audit/export-plane.

## 10.9 auditability gate
Question:
- are meaningful state transitions and critical actions still auditable
- do new paths emit required audit events

Critical for decision-plane, audit-export-plane, and admin-surface.

## 10.10 deploy-fit gate
Question:
- is every changed file still in a coherent bundle
- does this change accidentally require another bundle that is not included

If deploy coupling is hidden, fail.

## 10.11 CI gate
Question:
- did required CI validations pass for the changed bundle classes

A bundle cannot be released on intuition.

## 10.12 cutover/rollback gate
Question:
- if old and new behaviors cannot safely coexist, is a cutover plan defined
- if release fails, is rollback coherent and bounded

If rollback is unclear, fail.

---

## 11. Bundle-specific required gates

### 11.1 public-surface.bundle
Required minimum gates:
- ownership
- secrecy
- contract
- deploy-fit
- CI
- rollback

### 11.2 member-surface.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- contract
- route
- tenant/isolation
- deploy-fit
- CI
- rollback

### 11.3 admin-surface.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- contract
- route
- tenant/isolation
- auditability
- deploy-fit
- CI
- rollback

### 11.4 intake-plane.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- tenant/isolation
- auditability
- deploy-fit
- CI
- rollback

### 11.5 diagnostic-plane.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- contract
- route
- tenant/isolation
- auditability
- deploy-fit
- CI
- rollback

### 11.6 decision-plane.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- contract
- route
- readiness
- tenant/isolation
- determinism/replay
- auditability
- deploy-fit
- CI
- rollback

### 11.7 audit-export-plane.bundle
Required minimum gates:
- phase
- ownership
- secrecy
- contract
- tenant/isolation
- determinism/replay where export lineage matters
- auditability
- deploy-fit
- CI
- rollback

### 11.8 enterprise-plane.bundle
Required minimum gates:
- all gates
- plus explicit phase activation approval

Current phase:
- automatic fail for active release

---

## 12. Environment model

The repository assumes at least these environments:

- dev
- staging
- prod

Rules:

### dev
Purpose:
- local/integration testing
- early bounded implementation validation

Requirements:
- must still obey bundle ownership
- may relax some rollout concerns
- may not bypass secrecy architecture or contract ownership

### staging
Purpose:
- pre-production release validation
- bundle fit validation
- route/contract verification
- cutover rehearsal where needed

Requirements:
- bundle composition must match prod-intended topology closely enough to validate release
- readiness, contract, secrecy, and isolation behavior must be meaningful

### prod
Purpose:
- user-facing or operational runtime

Requirements:
- all required release gates pass
- rollback posture exists
- audit/trace obligations preserved
- phase-frozen capabilities remain inactive

No environment may become a justification for mixed ownership or hidden truth paths.

---

## 13. CI fit model

CI is not a single yes/no test.
CI must align to bundle class and release class.

Minimum CI classes this repository must support over time:

1. governance/context validation
2. contract validation
3. secrecy placement validation
4. route-to-contract validation
5. service ownership validation
6. entitlement/readiness validation
7. tenant/isolation validation
8. determinism/replay validation where relevant
9. auditability validation where relevant
10. deploy bundle validation
11. cutover gate validation for boundary-affecting changes

A change may pass unit tests and still fail release if bundle/contract/secrecy gates fail.

---

## 14. Required release metadata

Every non-trivial release candidate must be able to declare:

- `release_class`
- `changed_bundles`
- `primary_bundle`
- `affected_routes`
- `affected_contract_families`
- `affected_services`
- `phase_impact`
- `secrecy_impact`
- `tenant_scope_impact`
- `rollback_scope`
- `cutover_required = true|false`
- `ci_gates_required`
- `audit_impact`
- `export_impact` if any

If release metadata cannot be stated clearly, the release is not ready.

---

## 15. Cutover rules

A cutover release is required when any of the following occur:

1. route owner changes
2. service owner changes
3. contract family changes incompatibly
4. old and new artifacts cannot coexist safely
5. bundle composition changes in a way that affects live traffic path
6. persistence interface changes incompatibly
7. entitlement behavior changes incompatibly
8. export delivery model changes incompatibly

A cutover release must include:
- old path
- new path
- switchover point
- validation before cutover
- rollback point
- rollback conditions
- post-cutover verification

No “quiet cutover” is allowed for boundary-affecting changes.

---

## 16. Rollback rules

Every releasable bundle must have rollback posture.

Rollback must answer:
- what is rolled back
- what data is affected
- whether rollback is code-only or code+state
- whether rollback preserves contract compatibility
- whether rollback requires migration reversal or only traffic reversal
- whether old bundle can safely consume new artifacts

If rollback cannot be described, the release is blocked.

Special rule:
rollback must never require mutating upstream truth to appear safe.
Example:
- decision-plane rollback must not rewrite Layer 1 artifacts

---

## 17. Bundle coupling rules

Bundles may depend on one another, but coupling must be explicit.

Allowed:
- member-surface.bundle depending on diagnostic-plane.bundle for Layer 1 views
- member-surface.bundle depending on decision-plane.bundle for Layer 2 routes
- audit-export-plane.bundle depending on diagnostic or decision artifact refs for export generation
- decision-plane.bundle depending on diagnostic-plane.bundle outputs through governed handoff

Forbidden:
- hidden coupling where a bundle requires another changed bundle to function but the release metadata says single-bundle
- cross-plane convenience imports that bypass route/service ownership
- enterprise-plane logic quietly bundled into decision-plane

If two bundles must move together, declare coordinated multi-bundle release.

---

## 18. Phase rules for release

### current phase allowed
Allowed:
- governance-only releases
- single-bundle releases for active-now bundles
- coordinated releases across active-now bundles when explicit
- decision-plane bounded release work
- audit/export baseline hardening
- member/admin/public surface hardening

### current phase forbidden
Forbidden:
- enterprise-plane activation
- Layer 3 route activation
- board package runtime release
- finance-core runtime release as active product behavior

No release process may bypass phase lock just because code exists.

---

## 19. Bundle manifest expectations

Each canonical deploy bundle must eventually have a machine-readable or reviewable manifest.

Minimum manifest fields:
- `bundle_name`
- `bundle_version`
- `owning_plane`
- `primary_owners`
- `included_services`
- `included_packages`
- `included_routes`
- `included_contract_families`
- `secrecy_classes_touched`
- `required_ci_gates`
- `cutover_required`
- `rollback_scope_summary`

Until manifests exist as runtime artifacts, every release review must still be able to state these fields explicitly.

---

## 20. Examples

### Example A — valid single-bundle release
Change:
- member-app route shell tweaks for `/diagnostics/*`
- no contract family change
- no service ownership change

Bundle:
- member-surface.bundle

Why valid:
- single plane
- route owner unchanged
- no hidden decision-plane dependency

### Example B — valid coordinated release
Change:
- new `/decision/brief/:decision_id` route activation
- member surface route wiring
- decision-service retrieval
- Layer 2 contract family activation

Bundles:
- member-surface.bundle
- decision-plane.bundle

Why valid:
- cross-bundle coupling is explicit
- both planes named
- coordinated release is acknowledged

### Example C — invalid release
Change:
- decision recommendation fields added to `/diagnostics/overview/:result_id`
- only member-surface bundle listed

Invalid because:
- route is now crossing into decision-plane truth
- contract and ownership changed silently
- hidden multi-bundle boundary drift

### Example D — invalid release
Change:
- enterprise package code shipped inside decision-plane because “it is not exposed yet”

Invalid because:
- phase-frozen Layer 3 logic is being operationally bundled into current active plane without governance

### Example E — invalid release
Change:
- export-service updated
- no secrecy or audit gate review
- release called “small export tweak”

Invalid because:
- audit-export-plane requires secrecy and auditability review by definition

---

## 21. Required review behavior for agents

### repo-governor
Must use this file to decide:
- which bundle owns a change
- whether a release is single-bundle or multi-bundle
- whether a cutover release is required
- whether phase allows release
- whether hidden coupling exists

### enterprise-boundary-auditor
Must use this file to decide:
- which bundle touches which secrecy classes
- whether member/admin/public projections remain valid after release
- whether export/audit planes preserve exposure boundaries

### implementation-builder
Must use this file to decide:
- where implementation belongs
- which bundle manifest or release metadata must be updated
- what validations are required before claiming completion

No agent may say “it compiles so it’s deployable.”

---

## 22. Mandatory validation before releasable status

A change may only be called releasable when all applicable checks are true:

1. changed bundle(s) identified
2. ownership preserved
3. contract families preserved or explicitly versioned
4. route ownership preserved or explicitly cut over
5. secrecy class and projection safety preserved
6. tenant/workspace isolation preserved
7. readiness behavior preserved where applicable
8. determinism/replay preserved where applicable
9. audit events preserved where applicable
10. rollback posture exists
11. CI gate set is known and passed
12. phase fit is confirmed

If any of these are unknown, do not call the change release-ready.

---

## 23. Forbidden release shortcuts

The following are always forbidden:

1. releasing code that has no named bundle
2. calling a cross-plane release “single-bundle” to simplify paperwork
3. shipping Layer 2 behavior through Layer 1 routes without declaring decision-plane impact
4. releasing phase-frozen Layer 3 logic into active bundles
5. skipping secrecy review because the route is “internal”
6. skipping rollback planning because the change is “small”
7. assuming unit tests equal release gates
8. bundling unrelated concerns together because they were edited in the same PR
9. activating a route before its service/contract/bundle gates are ready
10. relying on dev-only behavior as proof of prod release safety

---

## 24. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. every change belongs to a primary deploy bundle
2. every bundle belongs to one canonical plane
3. no release is valid without passing applicable release gates
4. CI fit is necessary but not sufficient for release
5. route, contract, and ownership drift are release blockers
6. hidden bundle coupling is a release blocker
7. enterprise-plane is phase-frozen in current phase
8. rollback posture is mandatory
9. cutover is mandatory when old/new paths cannot safely coexist
10. code existence does not equal deployability

## 25. Final sentence

A repository becomes operationally dangerous when release is inferred from folders instead of declared from bundles, gates, and rollback truths.
This file exists to stop that before implementation scale begins.