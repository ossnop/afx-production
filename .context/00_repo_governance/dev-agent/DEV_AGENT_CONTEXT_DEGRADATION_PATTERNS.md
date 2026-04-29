Title: Dev-Agent Context Degradation Patterns
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines patterns for gracefully degrading context when budget is exceeded
Applies to: All dev-agent context management
Out of scope: Product runtime context
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Context Degradation Patterns

## Degradation Triggers

Context degradation begins when:
1. Context budget exceeds 80% (soft trigger)
2. Context budget exceeds 95% (hard trigger)
3. Single file exceeds 25% of available budget

## Degradation Tiers

### Tier 1 — Soft Degradation (80-95%)

Actions taken:
- Remove comments from loaded code files
- Remove verbose test fixtures
- Summarize older chat history to key facts
- Remove whitespace-heavy content

### Tier 2 — Moderate Degradation (95-99%)

Actions taken:
- Remove all but essential files
- Keep only relevant sections of code files
- Drop documentation references
- Summarize all but critical memory

### Tier 3 — Hard Degradation (99%+)

Actions taken:
- Keep only: current task, constitution, active governance
- Drop all but current task-related source files
- Use line-specific reads for needed code
- Suspend memory loading until budget clears

## File-Type Degradation Priority

| File Type | Drop First | Keep Last |
|-----------|-----------|-----------|
| Test fixtures | yes | no |
| Documentation | yes | no |
| Comments in code | yes | no |
| Full code files | no | yes |
| Governance files | never | never |
| Task description | never | never |

## Degradation Not Allowed

These are never degraded regardless of budget:
- Dev-Agent Constitution
- Active boundary rules
- Current task description
- Skill activation declarations
- Failure grammar

## Recovery

After degradation:
1. Acknowledge context limitation to user
2. Request line-specific reads for needed code
3. Proceed with task using available context
4. If task cannot proceed, ask user for clarification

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
