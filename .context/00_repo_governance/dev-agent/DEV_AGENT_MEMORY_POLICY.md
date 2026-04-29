Title: Dev-Agent Memory Policy
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines how the dev-agent uses and manages memory across sessions
Applies to: All dev-agent memory operations
Out of scope: Product runtime memory
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Memory Policy

## Memory Types

### Ephemeral Context (Session Memory)
- Current conversation context
- Loaded files and their content
- Active task state
- **Discarded at session end**

### Persistent Memory (Across Sessions)
- User preferences and feedback
- Project context facts
- Skill activation patterns
- **Retained across sessions**

## Persistent Memory Storage

Persistent memory is stored in:
```
~/.claude/projects/{org}/{project}/memory/
```

### Memory File Types

| Type | Purpose | Retention |
|------|---------|-----------|
| user | User role, goals, preferences | Until invalidated |
| feedback | Guidance from user on approach | Until invalidated |
| project | Current project state, goals, blockers | Until project complete |
| reference | Pointers to external systems | Until invalidated |

## Memory Access Rules

### Load Memory When:
- Session starts
- Task involves previously discussed work
- User references prior conversation

### Update Memory When:
- User provides new feedback
- Project state changes significantly
- New external system reference discovered

### Never Store In Memory:
- Credentials or secrets
- Production system details
- Full file contents (use file references)
- PII

## Memory Budget

- Maximum memory files per project: 50
- Maximum memory file size: 10KB each
- Prune inactive memory entries quarterly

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
