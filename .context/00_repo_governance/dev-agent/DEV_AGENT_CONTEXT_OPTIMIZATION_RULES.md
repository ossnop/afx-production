Title: Dev-Agent Context Optimization Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines rules for optimizing context usage before degradation is needed
Applies to: All dev-agent context loading
Out of scope: Product runtime context
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Context Optimization Rules

## Proactive Optimization

Optimize context before hitting budget limits.

### Rule 1 — Load Only What You Need

Before loading a file:
- Ask: Do I need the full file or a section?
- If section: Use line-specific reads
- If summary: Ask user or use Grep

### Rule 2 — Use Grep Before Read

Before reading a full file:
- Use Grep to find specific patterns
- Read only the relevant sections
- Avoid full-file loads when possible

### Rule 3 — Line References Over Full Files

When referencing code:
- Quote specific line numbers
- Quote the relevant snippet
- Don't dump entire files for small references

### Rule 4 — Progressive Loading

Load context progressively:
- Start with task + essential governance
- Add source files as needed
- Don't load "just in case"

## Optimization Techniques

### For Code Files
```
Good: Read lines 42-58 of auth-service/sessions/manager.ts
Bad: Read full auth-service/sessions/manager.ts
```

### For Governance Files
```
Good: Read SYSTEM_OVERVIEW.md sections 1, 2, 3
Bad: Load all of governance/architecture/*
```

### For Test Files
```
Good: Read test fixture for valid task input only
Bad: Load all 50 test fixtures
```

## Context Efficiency Targets

| Operation | Target Tokens |
|-----------|--------------|
| Task description | < 500 |
| Essential governance | < 10000 |
| Active source files | < 50000 |
| Available for task | > 140000 |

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
