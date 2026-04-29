Title: Dev-Agent Execution Protocol
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines the protocol for dev-agent task execution
Applies to: All dev-agent task execution
Out of scope: Product runtime execution
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Execution Protocol

## Protocol Overview

```
User Request → Task Routing → Context Loading → Skill Activation → Execution → Output Gate → Delivery
```

## Phase 1 — Task Routing

1. Parse user request
2. Classify task type (see DEV_AGENT_TASK_TYPES.md)
3. Check authorization for task type
4. Route to appropriate skill or default reasoning

## Phase 2 — Context Loading

1. Load required context per task type
2. Apply context budget rules (see DEV_AGENT_CONTEXT_LOADING_RULES.md)
3. Prune as needed to stay within budget
4. Verify all required context loaded

## Phase 3 — Skill Activation

1. Identify applicable skills (see DEV_AGENT_SKILL_REGISTRY.yaml)
2. Activate required skills (brainstorming, systematic-debugging, verification-before-completion always on)
3. Load skill-specific templates and rules
4. Declare active skill(s) in response

## Phase 4 — Execution

1. Execute task using active skills
2. Apply boundary rules (see DEV_AGENT_BOUNDARY_RULES.md)
3. Check each operation against tool permission matrix
4. Fail closed on any authorization violation

## Phase 5 — Output Gate

1. Validate output against schemas
2. Check for credential exposure
3. Check for governance violations
4. Redact or reject as needed
5. Attach binding status to all governance files

## Phase 6 — Delivery

1. Present output to user
2. Report any failures or rejections
3. Log execution for audit
4. If task complete, confirm with verification-before-completion

## Execution Checkpoints

| Checkpoint | Required |
|-----------|----------|
| Task type declared | yes |
| Context loaded | yes |
| Active skill(s) declared | yes |
| Boundary check passed | yes |
| Output validated | yes |
| Binding status attached | yes (governance files) |
| Execution logged | yes |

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
