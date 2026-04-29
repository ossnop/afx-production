---
title: EPRP-5 SaaS Product Surfaces
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: product-platform-team
purpose: Build Pages product surfaces and controlled O1/O2/O3 projection APIs
---

# EPRP-5 SaaS Product Surfaces

## Objective

Expose a sellable SaaS product without leaking protected engine internals.

## Inputs

- EPRP-2 engine output package.
- EPRP-4 service runtime.
- `governance/security/classification/PROJECTION_RULES.md`
- `governance/product/FEATURE_EXPOSURE_MATRIX.yaml`

## Product Apps

| App | Cloudflare target | Exposure |
|---|---|---|
| `apps/public-web` | Pages | L0 public |
| `apps/member-app` | Pages | L1 authenticated O1 product-safe |
| `apps/admin-app` | Pages | L2 admin/review-safe O2/O3 gated |

## Output Layers

| Output layer | Audience | May show | Must suppress |
|---|---|---|---|
| O1 member-safe | operator, campaign manager, client-facing user | what changed, likely why, inspect first, action direction, confidence boundary | formulas, thresholds, tenant IDs, workspace IDs, raw audit refs, internal paths |
| O2 review-safe | analyst, reviewer | evidence panels, alternatives, contradictions, review checklist | secrets, uncontrolled raw dumps |
| O3 internal/audit | internal reviewers | full traces, suppression records, audit state | public/member exposure |

## Feature Release Mapping

| Release | Public feature | Gate |
|---|---|---|
| R1 | KPI Diagnostic Summary | EPRP-2 and O1 leakage tests |
| R2 | Top Driver Breakdown | driver evidence tests |
| R3 | Cause Lane Classification | projection safety test |
| R4 | Confidence + Evidence | O1/O2 exposure split |
| R5 | Recommended Actions | S09 action safety |
| R6 | Scenario / What-if | explicit Layer 3 enablement review |

## Required Product Controls

- Public web has no authenticated data dependency.
- Member app reads only projection APIs from result-service.
- Admin app gates O2/O3 by RBAC and workspace membership.
- Feature flags control every paid, experimental, or disabled surface.
- Entitlement checks run server-side before returning gated data.
- Empty, stale, permission-limited, blocked, and degraded states have distinct UI behavior.
- Copy must match actual validated capability.
- Tracking and analytics must not capture L2-L5 protected content.
- Export/download behavior must respect projection and classification rules.
- Support links and escalation paths must exist for blocked or degraded diagnosis.

## Validation

```text
API contract tests
O1/O2/O3 projection tests
feature flag tests
member auth tests
admin RBAC tests
browser cannot call engine core test
public route exposure test
billing entitlement tests
copy-to-capability review
tracking payload classification test
export/download safety test
```

## No-Gap Checklist

- Public/member/admin app boundaries exist.
- Route map exists.
- API projection map exists.
- UI state matrix exists.
- Feature flag map exists.
- Plan entitlement map exists.
- Admin RBAC map exists.
- Copy-to-capability review exists.
- Tracking classification review exists.
- Export safety rule exists.
- Accessibility baseline exists.
- Browser cannot import engine, storage, audit, billing secret, or tenant isolation internals.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- route exposure test output.
- projection leakage test output.
- auth/RBAC test output.
- billing entitlement test output.
- copy review record.
- tracking payload review.
- export safety test.
- unresolved product risks.

## Exit Gate

EPRP-5 passes only when:

- O1 is safe for member users.
- O2 and O3 are access controlled.
- Feature flags hide disabled features.
- Product UI uses result-service projections only.
- Billing gates can hide or disable plan-restricted features.
- Public, member, and admin surfaces have separate routes, auth posture, and exposure rules.
- Product copy does not overclaim unvalidated engine capability.

## Blocking Fail Codes

- `FAIL_EXPOSURE_LEAK`
- `FAIL_BILLING_ENFORCEMENT`
- `FAIL_MARKET_CLAIM`
- `FAIL_SCOPE_DRIFT`

## Stop Condition

Stop if member UI needs internal formulas, raw stage traces, raw audit refs, private storage paths, tenant IDs, workspace IDs, or direct engine invocation.
