# 00_CONTRACT_STRATEGY.md
Status: authoritative contract strategy lock
Scope: repository-wide contract family ownership, exposure class separation, storage classification, and forbidden mixing rules
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents
Last updated: 2026-04-16
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

Every externally consumed contract shape in this repository must belong to exactly one canonical family, live in the correct exposure-class folder, carry the correct storage classification, and never mix with another family in the same file without explicit separation.

If a contract cannot be placed cleanly into one family, the contract is not ready to exist.

---

## 1. Why this file exists

This file exists to stop the most common contract failures:

- member contracts and admin contracts living in the same shared file
- public-safe and protected-safe exports mixed in one undifferentiated object
- internal traces smuggled into member contracts under generic metadata names
- Layer 1 and Layer 2 contracts mixed in the same file because they share a route
- storage class left implicit, allowing PROTECTED artifacts to leak into MEMBER responses by convenience
- contracts created without knowing which service owns them

This file is the canonical answer to:
- which contract families exist
- which folder each family lives in
- which service owns each family
- what the storage class of each family is
- what may never be mixed inside one contract

---

## 2. Canonical contract family map

Every contract family must declare:
- owning service
- exposure class (PUBLIC / MEMBER / ADMIN / INTERNAL / PROTECTED / SECRET)
- storage class at rest
- primary route(s) it serves
- forbidden mixing rules

### 2.1 contracts/public/
Exposure class: PUBLIC
Storage class: PUBLIC (no sensitive content)
Owned by: public-web, edge-api public-safe routes
Purpose: marketing, pricing, signup, login, public docs surfaces
Forbidden in this folder: any MEMBER, ADMIN, INTERNAL, or PROTECTED content

### 2.2 contracts/member/
Exposure class: MEMBER
Storage class: MEMBER or PROTECTED at rest (varies by artifact depth)
Owned by: result-service, decision-service, export-service, billing-service, intake-service, notification-service depending on route
Purpose: customer-facing product routes under /diagnostics/*, /decision/*, /workspace/*, /operations/*, /collection/*, /exports/*
Forbidden in this folder: admin contracts, internal trace content, raw protected runtime fields

### 2.3 contracts/admin/
Exposure class: ADMIN
Storage class: PROTECTED at rest
Owned by: audit-service, result-service admin review, billing-service admin support, workspace-control service, export-service admin review, decision-service admin review
Purpose: internal operational surfaces under /admin/* routes
Forbidden in this folder: any MEMBER or PUBLIC content, any workspace-customer-facing artifact
Projection rule: admin-to-member safe projections must use explicit projection contracts, never raw admin contracts returned to member routes

Admin contract families:
- admin audit contract family
- admin Layer 1 review contract family
- admin billing support contract family
- admin workspace ops contract family
- admin export review contract family
- admin Layer 2 review contract family

### 2.4 contracts/internal/
Exposure class: INTERNAL
Storage class: INTERNAL or PROTECTED at rest
Owned by: governance, architecture, service specs, ADRs
Purpose: architecture lock files, service specs, decision records
Forbidden in this folder: runtime contracts, member-facing shapes

### 2.5 contracts/protected/
Exposure class: PROTECTED (runtime-only, not directly consumed by UI)
Storage class: PROTECTED at rest
Owned by: all PROTECTED runtime services
Purpose: internal service contracts, worker contracts, storage contracts, policy contracts
Forbidden in this folder: any contract that is safe for direct MEMBER or PUBLIC consumption without projection

### 2.6 contracts/secret/
Exposure class: SECRET
Storage class: SECRET at rest
Owned by: security-core, secret-handling components only
Purpose: cryptographic material contracts, key transport contracts, secret metadata contracts
Forbidden in this folder: anything other than truly secret material

---

## 3. Admin contract families (detailed)

### 3.1 admin audit contract
Owning service: audit-service
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/audit, /admin/audit/:event_id
Contains: audit event records, search results, event detail for internal support/admin
Forbidden: member activity log substitution, public exposure, workspace customer access

### 3.2 admin Layer 1 review contract
Owning service: result-service admin review path
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/results/:result_id
Contains: privileged Layer 1 result review for support/admin context, full internal bundle access where entitled
Forbidden: member contract reuse, workspace customer access, public exposure

### 3.3 admin billing support contract

Owning service: billing-service admin support path
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/billing/*
Contains: privileged billing state review, subscription support review, usage analysis for internal support
Forbidden: member billing contract reuse, workspace customer access

#### 3.3.1 admin-billing-discount contract (sub-case)
Owning service: billing-service
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/billing/discount/*
Status: NOT_BUILT — no discount capability exists anywhere in the repository
Contains: [reserved for future discount capability]
Forbidden until built: any discount implementation, any discount route, any discount contract shape

### 3.4 admin workspace ops contract
Owning service: workspace-control service
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/workspaces/*
Contains: privileged workspace operations review, cross-workspace admin view, auth review for internal staff, billing support review
Forbidden: workspace customer access, member product exposure, public exposure

### 3.5 admin export review contract
Owning service: export-service admin review path
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/exports/*
Contains: privileged export audit review, export lifecycle review for internal support
Forbidden: workspace customer access, member-safe export substitution

### 3.6 admin Layer 2 review contract
Owning service: decision-service admin review path
Exposure: ADMIN
Storage: PROTECTED at rest
Routes: /admin/decision/*
Contains: privileged Layer 2 decision review for internal support, scenario job review
Forbidden: member-facing Layer 2 routes substitution, workspace customer access

---

## 4. Projection rules

### 4.1 admin-to-member projection
Admin contracts must never be returned directly to MEMBER routes.
If admin-level data needs to surface in a member context, an explicit projection contract must be created in contracts/member/ that contains only the member-safe subset.
The projection must be declared in the route-to-contract map.

### 4.2 protected-to-member projection
Protected runtime contracts must never be returned directly to MEMBER or PUBLIC routes.
If protected data needs to surface in a member context, an explicit member-safe projection contract must be created.
Internal fields (traces, contradiction registers, protected identifiers) must never appear in member contracts under generic names such as metadata, debug, extra, internal, or context.

### 4.3 Layer 1 vs Layer 2 separation
Layer 1 contracts and Layer 2 contracts must never be mixed in the same file.
A route that needs both must use separate subordinate contracts, not one merged primary.

### 4.4 public vs member separation
Public contracts and member contracts must never be mixed in the same file.
Public-facing routes must use contracts/public/.
Member-facing routes must use contracts/member/.

---

## 5. Forbidden patterns

1. admin contract in same file as member contract without explicit separation
2. public contract in same file as protected contract
3. Layer 1 contract in same file as Layer 2 contract
4. internal trace fields smuggled into member contracts under generic names
5. protected identifier fields appearing in member-safe response shapes
6. raw worker traces appearing in any member, public, or admin-exposed contract
7. storage of any sensitive artifact class in a lower-security folder than its classification requires

---

## 6. Storage class by exposure class

| Exposure class | Storage class at rest |
|----------------|-----------------------|
| PUBLIC         | PUBLIC                |
| MEMBER         | MEMBER or PROTECTED   |
| ADMIN          | PROTECTED             |
| INTERNAL       | INTERNAL or PROTECTED |
| PROTECTED      | PROTECTED             |
| SECRET         | SECRET                |

---

## 7. Contract creation rules

A new contract family may be created only if all of the following are true:

1. the exposure class is fixed
2. the storage class is fixed
3. the owning service is fixed
4. the route(s) it serves are fixed
5. it does not duplicate an existing active family
6. it does not mix exposure classes inside one contract
7. repo-governor approves the addition
8. enterprise-boundary-auditor approves if secrecy/exposure impact exists

---

## 8. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. one contract family = one exposure class folder
2. admin contracts live in contracts/admin/ only, never contracts/member/
3. member contracts live in contracts/member/ only, never contracts/admin/
4. public contracts live in contracts/public/ only
5. protected runtime contracts live in contracts/protected/ only
6. secret contracts live in contracts/secret/ only
7. no contract may mix two exposure classes without explicit separation and naming
8. storage class must match or exceed exposure class (never lower)
9. admin-to-member projection must be explicit, not implicit
10. no internal trace, contradiction register, or protected identifier may appear in a member contract

---

## 9. Final sentence

If a contract cannot state its family, its exposure class, its storage class, and its owning service in three lines, the contract is not ready to exist.
