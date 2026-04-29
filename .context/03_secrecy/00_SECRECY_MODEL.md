# 00_SECRECY_MODEL.md
Status: authoritative secrecy and exposure model  
Scope: repository-wide secrecy classes, storage classes, audience exposure, projection rules, placement rules, export rules, tenancy-aware access boundaries, and validation requirements  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

This repository uses real secrecy classes as enforcement boundaries, not discussion labels.

Every page, route, service, package, contract, storage path, export artifact, audit artifact, and environment asset must belong to exactly one primary secrecy class at rest and one approved exposure class in transit.

No artifact is allowed to exist without:
- a secrecy class
- an owning audience
- an owning route or service boundary if exposed
- a projection rule if exported or rendered outside its native class

## 1. Why this file exists

The system must prevent these failure modes:

- protected runtime truth being exposed directly to member or public surfaces
- internal full artifacts being reused as member-facing contracts
- decision traces leaking into standard Layer 2 views
- audit artifacts being treated like ordinary business results
- public-safe exports being generated from raw internal objects without projection
- secret material drifting into docs, configs, examples, or runtime code
- admin support access being treated as equivalent to member access
- cross-tenant data leaking through logs, exports, caches, or shared object paths
- route-level overexposure caused by “temporary” debug fields
- ambiguity about what can be shown, stored, exported, copied, or logged

This file defines the one secrecy model that all other repo files must obey.

## 2. Core design rule

Secrecy is enforced at two levels:

1. surface secrecy
- who may directly see or interact with a surface

2. storage secrecy
- how an artifact must be stored, routed, exported, and retained

A file can be safe in one context and unsafe in another.
Therefore this model always distinguishes:
- at-rest class
- in-transit exposure class
- final rendered audience class

Example:
an internal full diagnostic artifact may be PROTECTED at rest and INTERNAL in retrieval tooling, while a projected summary derived from it may be MEMBER-safe.

The source artifact and the projected artifact are not the same object and must never be treated as interchangeable.

## 3. Canonical secrecy classes

The repository uses exactly six secrecy classes:

- PUBLIC
- MEMBER
- ADMIN
- INTERNAL
- PROTECTED
- SECRET

No seventh informal class is allowed.
Do not invent:
- semi-private
- safe-ish
- internal-lite
- trusted member
- hidden debug
- temporary confidential

If a use case does not clearly fit one of the six official classes, escalate.

## 4. Secrecy classes — definitions

## 4.1 PUBLIC

Meaning:
- safe for unauthenticated or broadly visible public consumption
- marketing, legal, public docs, signup, pricing, public-safe help

Public material must not:
- reveal protected runtime structure
- reveal internal field names not meant for exposure
- reveal internal scoring logic
- reveal internal traces, thresholds, or model internals
- expose member-only outputs
- expose admin-only operations
- reference secret bindings or protected storage paths

Examples:
- homepage copy
- pricing page
- public FAQ
- public product explanation
- legal pages
- public-safe documentation excerpts

## 4.2 MEMBER

Meaning:
- safe for authenticated customer-facing use within plan and role boundaries
- rendered to member-app only through approved services and approved contracts
- may include plan-gated and role-gated business outputs, but never raw protected internals

Member material must not:
- expose PROTECTED runtime internals directly
- expose internal full artifacts by convenience
- expose admin-only support fields
- expose secrets
- expose audit internals by default
- bypass route/service/plan/role gates

Examples:
- Layer 1 page-safe bundles
- entitled Layer 2 decision summaries
- member-safe export artifacts
- workspace settings visible to the customer
- billing summaries visible to the customer

## 4.3 ADMIN

Meaning:
- safe only for internal operational administration and support users under privileged access controls
- broader than MEMBER, narrower than INTERNAL in the sense of operational intent
- allows support review, audit review, billing support, workspace ops, and privileged diagnostics where approved

Admin material must not:
- be assumed safe for MEMBER
- be assumed safe for PUBLIC
- expose SECRET directly unless the admin surface is explicitly approved to do so, which should be extremely rare
- be used as a shortcut around proper policy or audit controls

Examples:
- admin review screens
- support case investigation surfaces
- audit review interfaces
- workspace administration tools
- internal billing support surfaces

## 4.4 INTERNAL

Meaning:
- internal knowledge, governance, planning, design, ADRs, context, and non-customer-facing documentation
- not intended for customers, public pages, or standard member/admin runtime paths
- may describe protected systems at a design level, but must not embed live secret material

Internal material may include:
- architecture locks
- context engineering files
- design rationale
- planning files
- governance files
- validation strategy
- examples intended for internal builders

Internal material must not:
- be served as runtime business output
- embed live credentials or secret bindings
- substitute for proper protected contracts or services

## 4.5 PROTECTED

Meaning:
- system-internal runtime truth, reviewed storage, service internals, packages, DB assets, tests, and operational assets that are not safe for direct member/public exposure
- default class for runtime internals unless a stronger class is required

Protected material may be used by:
- approved backend services
- approved workers
- internal tooling
- admin paths where explicitly projected or allowed
- test systems and internal operational flows

Protected material must not:
- be imported directly into PUBLIC or MEMBER UI
- be exposed directly through public/member routes
- be copied into docs/examples in raw form
- be exported without explicit projection rules

Examples:
- reviewed canonical rows
- engine-core internals
- result-service internals
- decision-service internals
- decision traces
- DB schemas
- migration assets
- tests
- policies
- run manifests
- internal export generation inputs

## 4.6 SECRET

Meaning:
- highest-restriction assets whose exposure would compromise security, cryptographic integrity, environment trust, or cross-system safety
- never member-safe, never public-safe, almost never admin-renderable

Secret material includes:
- crypto material
- private keys
- signing secrets
- environment secret values
- access tokens
- binding details
- secret rotation data
- high-risk security internals
- secret-scoped contracts or metadata

Secret material must never:
- be committed as live values
- be rendered in UI
- be placed in public/member/admin docs
- be embedded in examples
- be returned from normal runtime APIs
- be stored in markdown as actual secret content

The repository may store only secret metadata or secret handling rules, never live secret values.

## 5. Surface secrecy model

This section defines the normal secrecy class of repository surfaces.

## 5.1 PUBLIC surface

Default repo zones:
- apps/public-web
- docs/public
- packages/contracts/public

Purpose:
- marketing
- legal
- signup
- public product explanation
- public-safe documentation

Forbidden:
- direct access to PROTECTED runtime
- internal contract imports
- admin-only behavior
- member-only behavior
- debug exposure

## 5.2 MEMBER surface

Default repo zones:
- apps/member-app
- docs/member
- packages/contracts/member

Purpose:
- customer-facing product workflows
- Layer 1 diagnostics rendering
- Layer 2 decision rendering when entitled
- collection and workspace member utilities

Forbidden:
- direct import from PROTECTED runtime packages
- direct storage access
- use of admin-only contracts
- use of internal full artifacts as page truth
- secret material

## 5.3 ADMIN surface

Default repo zones:
- apps/admin-web
- docs/admin
- packages/contracts/admin

Purpose:
- support operations
- audit review
- workspace ops
- billing support
- privileged internal workflows

Forbidden:
- being treated as equivalent to INTERNAL or SECRET
- bypassing audit expectations
- member/public reuse by convenience

## 5.4 INTERNAL surface

Default repo zones:
- .context/**
- ADRs
- docs/internal
- PRPs
- planning material
- governance documentation

Purpose:
- architecture, planning, governance, decision logging

Forbidden:
- storing live secrets
- acting as runtime output surface
- being used as substitute for protected service contracts

## 5.5 PROTECTED surface

Default repo zones:
- services/**
- packages/** except secret-scoped packages
- db/**
- tests/**
- docs/protected
- policies/**
- packages/contracts/protected

Purpose:
- runtime truth
- internal computation
- reviewed storage
- service orchestration
- test infrastructure
- protected docs and policies

Forbidden:
- direct member/public rendering
- uncontrolled export
- public/member contract reuse without projection

## 5.6 SECRET surface

Default repo zones:
- packages/security-core
- infra/secrets metadata only
- packages/contracts/secret

Purpose:
- secret handling rules
- crypto and signing handling
- secret metadata and rotation rules

Forbidden:
- live secret commits
- UI rendering
- casual admin exposure
- raw inclusion in examples, docs, or tests

## 6. Storage secrecy model

Every stored artifact must have one at-rest class.

## 6.1 raw source payloads

Class:
- PROTECTED

Includes:
- raw API responses
- uploaded raw CSV/XLSX contents
- raw sheet fetches before normalization
- original platform payloads
- raw webhook bodies if used later

Rules:
- never member-facing
- never page truth
- may be retained only per policy
- may feed normalization, not direct diagnostics
- must not be exported except in tightly controlled admin/internal workflows

## 6.2 reviewed canonical rows

Class:
- PROTECTED

Includes:
- reviewed normalized datasets
- corrected structured rows
- canonical reviewed storage
- admitted analytical input rows

Rules:
- may feed Stage 00 intake
- may support replay if approved
- not member-rendered as diagnostic truth
- not a substitute for Layer 1 bundles
- must be tenant-aware
- export only via governed raw-data export rules if plan/role allow

## 6.3 Layer 1 page-safe bundles

Class:
- MEMBER at exposure
- PROTECTED or INTERNAL at internal storage depending artifact depth

Includes:
- Overview bundle
- General Dashboard bundle
- Diagnostic Review bundle
- Evidence & Context bundle
- dashboard summary bundle

Rules:
- page-safe variants may be MEMBER-safe
- internal fuller variants may remain PROTECTED or INTERNAL
- do not collapse internal full and member-safe variants into one untyped object
- Stage 10 remains the authority for Layer 1 exposure shaping

## 6.4 internal full Layer 1 artifacts

Class:
- PROTECTED or INTERNAL

Includes:
- internal-full bundle
- contradiction registers
- ambiguity detail
- diagnostics depth not intended for standard member display
- internal evidence traces

Rules:
- never default member output
- only projected excerpts may appear in member/admin views where explicitly approved
- must not be copied into member contracts under generic metadata fields

## 6.5 Layer 2 decision artifacts

Class:
- MEMBER-safe summary variants for entitled surfaces
- PROTECTED or INTERNAL for full decision traces

Includes:
- Budget Decision Brief
- scenario comparison bundle
- predicted outcome range
- risk flag bundle
- decision trace summary
- simulation inputs and outputs
- decision-worker job outputs

Rules:
- member-safe summary may be exposed only through approved Layer 2 contracts
- full decision traces remain PROTECTED or INTERNAL
- decision trace is not the same thing as decision summary
- recommendation internals must not leak through convenience fields

## 6.6 Layer 3 enterprise artifacts

Class:
- MEMBER-enterprise-safe summary variants for entitled enterprise users
- ADMIN-safe review variants where approved
- PROTECTED or INTERNAL for full enterprise detail

Includes:
- Marketing Financial Statement
- Board Proof Package
- Money Leak Audit
- Budget Optimization Plan
- enterprise rollups
- financial reconciliation intermediates

Rules:
- Layer 3 is next phase only unless activated
- full enterprise artifacts must not appear in current member runtime by stealth
- board-safe and internal-safe versions must be different artifacts or clearly distinct projections

## 6.7 audit artifacts

Class:
- PROTECTED by default
- ADMIN or INTERNAL only by approved retrieval path
- SECRET only if they carry secret-adjacent metadata, which should be minimized

Includes:
- append-only audit events
- export audit trails
- support/admin access logs
- entitlement-sensitive access logs
- policy-change events
- service action traces where auditable

Rules:
- audit visibility is not equivalent to business-result visibility
- audit artifacts are not ordinary member outputs
- audit paths must never be silently mixed into business contracts

## 6.8 export artifacts

Class:
- class determined by export projection, not by source artifact alone

Examples:
- public-safe PDF
- member-safe CSV
- admin-safe diagnostic export
- internal-safe full bundle export

Rules:
- every export must declare its export secrecy class
- export class may be narrower or broader than page class only if explicitly approved
- signed delivery and retention rules apply where relevant
- source artifact class does not automatically equal export class

## 6.9 secret material

Class:
- SECRET

Includes:
- secret env values
- private keys
- signing keys
- binding values
- tokens
- credentials
- high-risk security metadata where applicable

Rules:
- never committed as live values
- never used as example placeholders if they look real
- never placed in logs or UI
- never copied to docs outside secret-handling rules

## 7. Audience model

Secrecy class and audience are related but not identical.

Recognized audiences:
- public anonymous
- authenticated member
- member by plan tier: Free / Pro / Enterprise
- member by role within workspace
- admin/support
- internal engineering/governance
- privileged security/secret-handling processes

Every exposure path must answer:
1. who is the audience
2. what secrecy class is being exposed
3. what projection created the exposed form
4. what role and plan gates apply
5. what tenant/workspace scope applies

No exposure path may skip those answers.

## 8. Exposure rules by audience

## 8.1 Public audience
Allowed:
- PUBLIC only

Forbidden:
- MEMBER
- ADMIN
- INTERNAL
- PROTECTED
- SECRET

## 8.2 Member audience
Allowed:
- MEMBER-safe outputs only
- only within plan, role, and workspace scope
- only through approved service contracts

Forbidden:
- raw PROTECTED artifacts
- INTERNAL governance material
- ADMIN operational data
- SECRET

## 8.3 Admin audience
Allowed:
- ADMIN-safe outputs
- approved PROTECTED-derived review outputs
- approved audit review outputs

Forbidden:
- SECRET direct exposure except exceptional security workflows explicitly designed for it
- assuming cross-tenant authority without policy support

## 8.4 Internal audience
Allowed:
- INTERNAL
- approved PROTECTED design visibility
- governance and architecture materials

Forbidden:
- live secrets by default
- member rendering assumptions
- ungoverned production data reuse

## 8.5 Secret-handling processes
Allowed:
- SECRET only within dedicated secret management boundaries

Forbidden:
- casual developer-facing propagation
- runtime UI exposure
- non-essential duplication

## 9. Projection model

Projection is mandatory whenever an artifact crosses secrecy classes.

Projection means:
- take source artifact
- remove forbidden fields
- transform or summarize allowed fields
- apply audience, plan, role, and workspace restrictions
- produce a new exposure-safe artifact

Projection is not:
- passing through the same object and hiding fields in UI
- returning the full object and relying on frontend discretion
- reusing internal and member shapes interchangeably

## 9.1 projection classes

A source artifact may produce one or more of:
- public-safe projection
- member-safe projection
- admin-safe projection
- internal-safe projection

Each projection must be explicit.

## 9.2 projection rules

Every projection must declare:
- source artifact class
- target audience
- target exposure class
- allowed fields
- removed fields
- transformed fields
- retention/export implications if stored

If these are not defined, the projection is not valid.

## 10. Route secrecy rules

Every route must have:
- a primary audience
- a primary secrecy class for its response
- an owning service
- an owning primary contract

### 10.1 public routes
Must return:
- PUBLIC only

### 10.2 member routes
Must return:
- MEMBER-safe contracts only

They must not:
- return raw PROTECTED structures
- return INTERNAL debug traces
- return ADMIN-only fields
- return SECRET ever

### 10.3 admin routes
May return:
- ADMIN-safe contracts
- approved projections from PROTECTED artifacts
- approved audit review outputs

### 10.4 internal non-user-facing tooling
May use:
- INTERNAL and PROTECTED as appropriate
- but still must not casually surface SECRET

## 11. Service secrecy rules

Services must treat secrecy as part of contract design.

### 11.1 edge-api
Exposure class:
- never greater than the downstream route’s allowed audience class

Must enforce:
- auth
- workspace
- plan
- role
- route eligibility

Must not:
- widen secrecy class by convenience
- forward internal/protected payloads unchanged to member/public clients

### 11.2 intake-service
Primary class:
- PROTECTED

Must not expose:
- raw payloads to member/public

### 11.3 result-service
Primary class:
- PROTECTED internally
- MEMBER-safe or ADMIN-safe by explicit response contract

Must not:
- expose internal full Layer 1 artifacts directly to member routes

### 11.4 decision-service
Primary class:
- PROTECTED internally
- MEMBER-safe or ADMIN-safe only via approved decision contracts

Must not:
- expose full decision traces to standard member endpoints

### 11.5 decision-worker
Primary class:
- PROTECTED

Must not:
- act as direct user-facing surface

### 11.6 enterprise-intel-service
Primary class:
- PROTECTED internally
- enterprise-safe or admin-safe only when activated and projected

### 11.7 audit-service
Primary class:
- PROTECTED internally
- ADMIN-safe or INTERNAL-safe only where approved

### 11.8 export-service
Primary class:
- PROTECTED internally
- output secrecy depends on declared export projection class

## 12. Package secrecy rules

Packages are not automatically safe to import into UI just because they are shared.

General rule:
- shared runtime packages are PROTECTED unless specifically defined otherwise

Therefore:
- apps/public-web must not import PROTECTED runtime packages directly
- apps/member-app must not import PROTECTED runtime packages directly
- apps/admin-web must import only what is explicitly allowed and still respect contracts and service boundaries

Contracts packages:
- public contracts belong in contracts/public
- member contracts belong in contracts/member
- admin contracts belong in contracts/admin
- internal-only structures belong in contracts/internal
- protected-only runtime contracts belong in contracts/protected
- secret-only handling contracts belong in contracts/secret

## 13. File-placement model

This repository must place files by secrecy-aware purpose.

### 13.1 PUBLIC
- apps/public-web/**
- docs/public/**
- packages/contracts/public/**

### 13.2 MEMBER
- apps/member-app/**
- docs/member/**
- packages/contracts/member/**

### 13.3 ADMIN
- apps/admin-web/**
- docs/admin/**
- packages/contracts/admin/**

### 13.4 INTERNAL
- .context/**
- docs/internal/**
- ADRs
- PRPs
- planning files

### 13.5 PROTECTED
- services/**
- packages/** except explicitly secret-scoped packages and public/member/admin contract packages
- db/**
- tests/**
- docs/protected/**
- policies/**
- packages/contracts/protected/**

### 13.6 SECRET
- packages/security-core/**
- infra/secrets/** metadata only
- packages/contracts/secret/**

## 14. Logging and telemetry rules

Logs are a secrecy surface.

All logs must be classified at least PROTECTED unless a stricter class is needed.

Rules:
- no secret values in logs
- no unrestricted cross-tenant logs
- no full sensitive artifacts dumped into logs
- member-visible notifications must not replay raw protected errors
- audit logs and operational logs must not be conflated without policy

Metrics and alerts:
- are PROTECTED by default
- public status outputs, if any later exist, must be separately projected

## 15. Export and delivery rules

Every export must have:
- export class
- audience class
- plan/role eligibility
- tenant/workspace scope
- projection definition
- delivery method
- retention/deletion rule
- audit event

No export may be generated by “just serializing the object”.

### 15.1 signed delivery
Required when:
- artifact is not meant for permanent public/static access
- artifact is stored in object storage
- artifact contains member, admin, internal, or protected-derived content

### 15.2 export class examples
- PUBLIC export
- MEMBER export
- ADMIN export
- INTERNAL export

Use explicit names.
Do not call a file “final.pdf” without class context.

## 16. Tenancy and workspace isolation

Secrecy without tenancy is incomplete.

Every non-public stored artifact that belongs to a customer context must be scoped by:
- tenant
- workspace
- or both, according to domain rules

This applies to:
- reviewed rows
- result bundles
- decision artifacts
- exports
- audit traces
- caches
- background jobs where relevant

Forbidden:
- global export paths without tenant/workspace scoping
- cross-tenant result retrieval by convenience
- admin shortcuts that ignore tenant boundary without explicit policy and audit
- shared cache keys lacking tenant/workspace segmentation

## 17. Plan and role gating

Secrecy class does not replace plan or role.

A MEMBER-safe artifact may still be:
- Free-gated
- Pro-gated
- Enterprise-gated
- role-limited within the workspace

Therefore every member-facing exposure must satisfy:
- secrecy class is safe for MEMBER
- plan allows that depth
- role allows that operational visibility
- workspace scope allows that entity scope
- readiness rules allow that claim

## 18. Readiness and claim-right interplay

A secrecy-safe output can still be invalid to expose if claim-right rules are not satisfied.

Examples:
- a budget recommendation may be MEMBER-safe as a format but not allowed if outcome-truth readiness is insufficient
- an enterprise summary may be ENTERPRISE plan-safe in concept but not allowed if Layer 3 is phase-frozen
- a diagnostic confidence detail may be member-safe but still withheld if it relies on unsupported data conditions

Therefore exposure approval requires both:
- secrecy approval
- claim-right readiness approval

## 19. Data lifecycle rules by secrecy class

### 19.1 PUBLIC
May have broad retention, subject to ordinary product/legal rules.

### 19.2 MEMBER
Retention must follow product, billing, workspace, and policy constraints.

### 19.3 ADMIN
Retention must follow ops/support policy and audit expectations.

### 19.4 INTERNAL
Retention depends on governance/document lifecycle.

### 19.5 PROTECTED
Retention/deletion/archival must be explicitly governed.
Especially important for:
- raw uploads
- reviewed rows
- result artifacts
- audit traces
- exports
- worker job artifacts
- replay fixtures

### 19.6 SECRET
Retention must be minimized and governed through secret-handling policy.
Live values should not be retained in repo at all.

## 20. Explicit forbidden shortcuts

The following are always forbidden:

1. Returning PROTECTED runtime objects directly from member routes
2. Returning internal full artifacts and hiding fields in the frontend
3. Putting secrets into docs, examples, PR comments, ADRs, or markdown
4. Using admin routes to bypass missing member-safe projections
5. Reusing debug responses as customer responses
6. Exporting without class declaration and projection
7. Treating reviewed storage as page truth
8. Embedding protected traces in generic metadata blobs
9. Logging raw secret or protected payloads casually
10. Allowing plan/role entitlement to be decided only in frontend code
11. Treating INTERNAL docs as runtime-safe content
12. Creating new secrecy labels outside the official six
13. Storing active secret values in repo files
14. Crossing tenant/workspace boundaries in exports, caches, or result retrieval without explicit policy and audit

## 21. Secrecy decision test

Before adding a file, route, service response, export, or artifact, answer all of these:

1. What is the at-rest secrecy class?
2. What audience is allowed to see it?
3. Is a projection required?
4. What route or service owns the projected form?
5. Is the projected form plan-gated?
6. Is it role-gated?
7. Is it tenant/workspace scoped?
8. Is it exported?
9. Is its retention/deletion rule known?
10. Could it be mistaken for a different class later?

If any answer is unknown, do not implement. Escalate.

## 22. Validation requirements

Any secrecy-affecting change must be testable.

Minimum validation expectations:
- route exposure class check
- contract exposure class check
- service-to-surface boundary check
- tenant/workspace isolation check
- export projection check
- no public/member direct import of protected runtime packages
- no live secret commit check
- policy alignment check where applicable

Required future validation homes include:
- secrecy validation
- tenancy validation
- export validation
- cutover validation
- audit durability validation where exposure touches audit paths

## 23. Examples

### Example A — valid
Source:
- internal full Layer 1 artifact, PROTECTED

Projection:
- member-safe Overview bundle

Exposure:
- MEMBER route via result-service

This is valid because the protected source and member-safe projection are different artifacts with different classes.

### Example B — invalid
A member page imports a protected runtime package directly and uses it to render decision traces.

Invalid because MEMBER must consume approved contracts through approved services only.

### Example C — valid
An admin export is generated from a protected audit artifact using an admin-safe export projection and signed delivery.

Valid if plan/role/tenant scope and audit rules are satisfied.

### Example D — invalid
A board package PDF is generated from raw enterprise internals and exposed to a Pro member route because the user “needs more detail”.

Invalid because secrecy, plan, and phase all fail.

## 24. Final enforcement rules

These rules are absolute unless explicitly superseded by an approved ADR:

1. every artifact has one primary secrecy class
2. every exposure path has one approved audience class
3. projection is mandatory when secrecy class crosses downward
4. public/member surfaces never consume protected runtime objects directly
5. internal full artifacts are never default customer outputs
6. audit visibility is not equal to business-result visibility
7. secret values never belong in repo content
8. export artifacts require declared class and projection
9. tenancy/workspace scope is mandatory for non-public customer data
10. plan and role do not replace secrecy, and secrecy does not replace plan/role
11. readiness and claim-right rules still apply even when secrecy is satisfied
12. if secrecy is unclear, the change is blocked until clarified

## 25. Final sentence

A feature is not enterprise-safe because it works.
It is enterprise-safe only when the repository can prove that the right audience sees the right projection of the right artifact through the right boundary for the right reason.