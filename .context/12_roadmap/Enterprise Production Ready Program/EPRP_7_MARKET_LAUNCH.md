---
title: EPRP-7 Market Launch
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: product-lead
purpose: Prepare market launch, commercial packaging, onboarding, support, and production release
---

# EPRP-7 Market Launch

## Objective

Release a sellable MarSci / AFX product without overclaiming capability or readiness.

## Inputs

- EPRP-6 enterprise hardening evidence.
- Product plan gates.
- Legal and support readiness.
- Production release boundary record.

## Deliverables

- Free/Lite/Pro/Enterprise plan behavior.
- Pricing and entitlement gates.
- Usage metering and invoice-impact review.
- Customer onboarding flow.
- Demo workspace using synthetic data.
- Customer documentation.
- Admin/operator documentation.
- Security and data handling summary.
- Support intake and escalation.
- Data processing and deletion workflows.
- Launch runbook.
- Production release record.
- Post-release monitoring plan.
- Customer rollback/communication plan.
- Terms, privacy, DPA, and SLA status record where applicable.

## Market Claims Boundary

Allowed launch claims:

- Bounded KPI diagnostic summary.
- What changed.
- Likely why, with confidence and boundary notes.
- What to inspect first.
- Governed action direction where S09 allows.

Forbidden launch claims unless separately validated:

- Full causal certainty.
- Automated final decision authority.
- Financial reconciliation runtime.
- Enterprise optimization runtime.
- Layer 3 scenario runtime.
- Unbounded cross-family reasoning.
- Public exposure of proprietary formulas or thresholds.

## Validation

```text
production release gate
billing gate test
onboarding test
support workflow test
data deletion test
synthetic demo test
copy-to-capability review
post-release monitoring readiness
rollback readiness
usage metering test
invoice-impact test
customer documentation review
security/data handling review
launch comms review
```

## No-Gap Checklist

- Plan matrix exists.
- Entitlement gates are tested.
- Usage metering exists for billable events.
- Onboarding flow works with synthetic demo data.
- Customer documentation exists.
- Admin/operator documentation exists.
- Support process is live or bounded.
- Data deletion and retention workflow is tested.
- Launch runbook exists.
- Production release record exists.
- Rollback and customer communication plan exists.
- Post-release dashboards and alerts are active.
- Marketing copy is matched to validated capability.
- Legal/privacy/SLA status is explicit.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- production release gate record.
- billing and metering test output.
- onboarding test output.
- demo workspace verification.
- support workflow verification.
- data deletion test output.
- copy-to-capability review.
- monitoring readiness record.
- rollback readiness record.
- launch decision.

## Exit Gate

EPRP-7 passes only when:

- Production release boundary is `ready` or `ready_with_boundary`.
- Rollback is available.
- Kill switch is available.
- Post-release monitoring is active.
- Support is staffed or explicitly bounded.
- Marketing copy matches actual product capability.
- Billing, onboarding, deletion, support, documentation, and legal readiness are explicitly evidenced.

## Blocking Fail Codes

- `FAIL_BILLING_ENFORCEMENT`
- `FAIL_MARKET_CLAIM`
- `FAIL_ROLLBACK_GAP`
- `FAIL_OBSERVABILITY_GAP`

## Stop Condition

Stop if launch language implies capabilities not enabled, not validated, or blocked by previous phases.
