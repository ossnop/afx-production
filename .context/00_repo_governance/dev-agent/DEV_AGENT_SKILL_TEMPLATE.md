Title: Dev-Agent Skill Template
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Provides a compact skill structure template — borrowed from murat context engineering
Applies to: All dev-agent skill authoring
Out of scope: Product runtime skills
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Skill Template

## Skill Structure

Every skill should have this minimal structure:

```yaml
name: <skill-name>
trigger: <when this skill activates>
activation: always_on | optional | forbidden
description: <one sentence>
compact: true | false
```

## Minimal vs Full Skills

### Compact Skills (recommended)
```yaml
name: systematic-debugging
trigger: bug report, test failure, unexpected behavior
activation: always_on
description: Structured debugging with hypothesis testing
compact: true
```

### Full Skills
```yaml
name: feature-dev
trigger: new feature implementation
activation: optional
description: Guided feature development with codebase understanding
compact: false
sections:
  - name: requirements
    description: Capture and validate requirements
  - name: architecture
    description: Design architecture for the feature
  - name: implementation
    description: Implement feature code
  - name: testing
    description: Write and verify tests
  - name: verification
    description: Verify implementation against requirements
```

## Skill Invocation

```markdown
Using <skill-name> skill to <purpose>...

<skill-specific content>
```

## Required Skill Sections

### Trigger
What activates this skill?
- Explicit user request
- Task type match
- Always on

### Activation Mode
- `always_on`: Activated for every relevant task
- `optional`: Requires explicit user request
- `forbidden`: Cannot be used (for prohibited approaches)

### Description
One sentence maximum. What does this skill do?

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
