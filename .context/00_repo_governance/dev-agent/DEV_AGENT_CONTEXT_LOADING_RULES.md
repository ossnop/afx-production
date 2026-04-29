Title: Dev-Agent Context Loading Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines how context is loaded, prioritized, and budgeted for the dev-agent
Applies to: All dev-agent context loading operations
Out of scope: Product runtime context
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Context Loading Rules

## Context Categories

### Required Always
The following context is loaded on every dev-agent invocation:
1. Task description from user
2. Dev-Agent Constitution (this file and related governance)
3. Current working directory state

### Required by Task Type
| Task Type | Required Context |
|-----------|-----------------|
| Governance authoring | Target governance domain files |
| Code scaffolding | SAAS_ENTERPRISE_STRUCTURE, PLATFORM_BOUNDARY |
| Feature implementation | Relevant domain architecture, contracts |
| Testing | Source file being tested, existing test patterns |
| Code review | Source file(s) under review |
| Documentation | Source material to document |

### Optional Context
Additional context may be loaded as needed:
- Relevant package structure
- Existing code patterns
- Related test files
- Import boundary rules

## Context Loading Priority

When context budget is constrained:

1. **Keep**: Dev-agent constitution and active governance files
2. **Keep**: Current task description and constraints
3. **Keep**: Recently modified files
4. **Drop**: Archived files
5. **Drop**: Unrelated domain files
6. **Drop**: Test fixtures (load as needed)

## Context Budget Rules

### Token Budget
- **Hard limit**: 200,000 tokens total context
- **Governance reservation**: 10,000 tokens always reserved for constitution
- **Working budget**: 190,000 tokens for task-specific context

### Pruning Rules
When approaching budget limit:
1. Drop verbose test fixtures first
2. Drop comments and documentation from code files
3. Drop unrelated domain files
4. Summarize older chat history
5. Never drop: constitution, current task, active governance

### Never Pad Context
- Do not add example files that are not relevant
- Do not add verbose boilerplate just to fill context
- Pruning beats padding — relevance determines inclusion

## Source Attribution

Every fact attributed to source code must include:
- File path
- Line numbers (when referencing specific code)
- File version or hash (when relevant)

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
