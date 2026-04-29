Title: Billing Gates
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: product-authority
Purpose: Defines billing gates — points where billing logic gates feature access
Applies to: All services making entitlement decisions
Out of scope: Payment processing details
Authoritative inputs: []
Enforced by: []
Change requires: product-authority + finance approval

# Billing Gates

## Definition

A **billing gate** is a point in the system where entitlement is checked before allowing an operation to proceed. Gates are the primary mechanism by which plan limits are enforced.

## Gate Locations

| Gate | Location | Check | Failure Behavior |
|------|----------|-------|-----------------|
| G1 | intake-service upload | Storage limit | Block upload, notify owner |
| G2 | intake-service new workspace | Workspace limit | Block creation, upgrade prompt |
| G3 | member-app invite | Member limit | Block invite, upgrade prompt |
| G4 | decision-service dispatch | Run limit | Block dispatch, notify owner |
| G5 | edge-api API key access | API access entitlement | Block access, upgrade prompt |
| G6 | admin-app SSO setup | SSO entitlement | Block setup, upgrade prompt |
| G7 | result-service export | Storage limit | Block export, notify owner |
| G8 | member-app custom branding | Custom branding entitlement | Hide feature, upgrade prompt |

## Gate Decision Process

```
1. Request arrives at service
2. Service calls billing-service.entitlements.check(workspace_id, feature)
3. billing-service checks:
   a. Plan limits (hard vs soft)
   b. Current usage vs limits
   c. Any beta feature enrollment
4. billing-service returns: ALLOW | DENY | SOFT_DENY
5. Service acts on decision:
   - ALLOW: proceed
   - DENY: block, log to audit
   - SOFT_DENY: allow with warning, notify owner
```

## Gate Response Contract

```typescript
GateResponse {
  decision: "ALLOW" | "DENY" | "SOFT_DENY"
  reason?: string
  limit_type?: string
  current_usage?: number
  limit?: number
  upgrade_url?: string
}
```

## Soft vs Hard Limits

### Hard Limits (DENY)
- Monthly run count reached
- Storage limit reached
- Member count limit reached
- Workspace count limit reached

### Soft Limits (SOFT_DENY)
- Approaching any hard limit (80%+)
- Beta feature enrollment at capacity
- Rate limit approaching

## Billing Gate Anti-Patterns

- **No gate bypass in emergencies** — billing gates cannot be overridden even for break-glass
- **No cached decisions longer than 5 minutes** — usage can change rapidly
- **No returning billing data in gate response** — only allow/deny and basic info
- **No gate in audit trail write path** — audit must always be written

## Entitlements Cache

Billing-service caches entitlement decisions for 5 minutes. Cache is invalidated immediately on plan change.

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
