Title: Dev-Agent Change Control
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines how changes to dev-agent governance are controlled
Applies to: All governance/dev-agent/** files
Out of scope: Product code change control
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards + architecture-authority approval

# Dev-Agent Change Control

## Change Control Principles

1. **Governance changes require governance process** — dev-agent cannot modify its own rules without human approval
2. **Two-person review** — significant changes require two approvers
3. **Backward compatibility** — changes should not break existing valid outputs
4. **Audit trail** — all changes are logged

## Change Classification

| Change Type | Examples | Approvers Required |
|------------|----------|-------------------|
| Minor | Documentation updates, typo fixes | 1 steward |
| Moderate | New skill, new tool permission | 2 stewards |
| Major | Constitution changes, boundary changes | 2 stewards + architecture-authority |
| Emergency | Security fix | 1 steward + security-authority |

## Change Process

### Minor Changes
1. Propose change
2. Steward reviews
3. If approved, implement and commit

### Moderate Changes
1. Propose change with rationale
2. Two stewards review
3. If approved, implement in isolated branch
4. Test with dev-agent test suite
5. Merge after tests pass

### Major Changes
1. Proposal document with impact analysis
2. Two stewards + architecture-authority review
3. Extended test period
4. Phased rollout
5. Rollback plan defined

### Emergency Changes
1. Identify security issue
2. Apply fix immediately
3. Notify stewards within 24 hours
4. Document rationale
5. Post-incident review

## Prohibited Changes

The following changes to dev-agent governance are permanently prohibited:
- Removal of the "not product runtime" constraint
- Addition of production credential access
- Authorization of autonomous production deployment
- Weakening of fail-closed behavior
- Removal of audit logging

---

Binding Status
This file is binding only when enforced by:
- governance/dev-agent/schemas/*
- scripts/dev-agent/runtime/*
- scripts/dev-agent/audit/*
- scripts/verification/dev-agent/*
- tests/dev-agent/security/*
- tests/dev-agent/replay/*
- tests/dev-agent/integration/*
- .github/workflows/dev-agent-policy-check.yml

This file does not authorize product runtime AI behavior or deployable customer-facing execution.
