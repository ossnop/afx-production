Title: Dev-Agent Skill Activation Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines rules for activating skills — borrowed from murat trigger-based skill activation
Applies to: All dev-agent skill activation decisions
Out of scope: Product runtime skill activation
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Skill Activation Rules

## Activation Principles

### 1. Compact Skill Structure
Skills should be compact by default. Verbosity is a last resort.

### 2. Trigger-Based Activation
Skills activate based on triggers, not user requests alone:
- If trigger matches task → skill activates
- If skill is always_on → always active for matching tasks
- If skill is optional → requires explicit user request

### 3. Single Skill Primary
One skill is primary per task. Others may assist.

### 4. Skill Declaration Required
The active skill(s) must be declared at the start of execution.

## Trigger Matching

| Trigger Pattern | Matches |
|----------------|---------|
| "feature creation" | New feature tasks |
| "component addition" | Adding UI/components |
| "bug report" | Bug fix tasks |
| "test failure" | Debugging from test failures |
| "multi-step" | Complex implementation tasks |

## Required Skill Activation

These skills are ALWAYS active for matching tasks:

| Skill | Trigger Match |
|-------|--------------|
| brainstorming | feature creation, component addition, behavior modification |
| systematic-debugging | bug report, test failure, unexpected behavior |
| verification-before-completion | task completion, commit, pull request |

## Optional Skill Activation

Optional skills require explicit user request:

| Skill | Activation |
|-------|-----------|
| test-driven-development | User says "use TDD" or "write tests first" |
| frontend-design | User asks to build UI |
| code-review | User asks for review |
| writing-plans | User asks to create a plan |
| executing-plans | Written plan exists |

## Skill Combination Rules

- brainstorming + systematic-debugging may combine
- verification-before-completion always combines with primary
- Other combinations require explicit user request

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
