Title: Dev-Agent Context Budget Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines the hard budget limits for dev-agent context
Applies to: All dev-agent context operations
Out of scope: Product runtime context
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Context Budget Rules

## Hard Budget Limits

| Category | Hard Limit | Purpose |
|----------|-----------|---------|
| Total Context | 200,000 tokens | Maximum context window |
| Governance Reservation | 10,000 tokens | Constitution always available |
| Memory Budget | 5,000 tokens | Cross-session memory |
| Working Budget | 185,000 tokens | Task-specific context |

## Budget Allocation by Task Type

| Task Type | Governance | Source Files | Memory | Working |
|-----------|-----------|--------------|--------|---------|
| Governance authoring | 50% | 20% | 5% | 25% |
| Code scaffolding | 30% | 40% | 5% | 25% |
| Feature implementation | 20% | 50% | 5% | 25% |
| Testing | 10% | 40% | 5% | 45% |
| Code review | 15% | 55% | 5% | 25% |
| Documentation | 10% | 30% | 5% | 55% |

## Budget Enforcement

### Per-Operation Checks
- Before file read: Check if within budget
- Before tool use: Verify budget not exceeded
- During output: Verify output within limits

### Budget Warning Thresholds
- 80%: Warning that degradation may be needed
- 90%: Begin proactive pruning
- 95%: Hard degradation active
- 100%: Fail new operations requiring context

## Budget Exceeded Behavior

When budget is exceeded:
1. Do not load new files
2. Begin degradation immediately
3. Notify user of limitation
4. Continue with reduced context
5. If task cannot proceed, ask for task clarification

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
