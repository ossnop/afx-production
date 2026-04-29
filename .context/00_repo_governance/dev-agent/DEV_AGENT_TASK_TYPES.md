Title: Dev-Agent Task Types
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines the categories of tasks the dev-agent is authorized to perform
Applies to: All dev-agent task routing
Out of scope: Product runtime tasks
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Task Types

## Task Categories

### T1 — Governance Authoring
Authorized tasks:
- Creating governance documents (this bootstrap phase)
- Updating existing governance documents
- Verifying governance consistency
- Generating governance-related documentation

### T2 — Code Scaffolding
Authorized tasks:
- Creating directory structures for apps, services, packages, infra
- Generating boilerplate code files
- Creating package.json, wrangler.toml, and similar config files
- Setting up TypeScript project references

### T3 — Feature Implementation
Authorized tasks:
- Implementing features from specification
- Writing business logic
- Creating API routes and handlers
- Implementing data models

### T4 — Testing
Authorized tasks:
- Writing unit tests
- Writing integration tests
- Writing golden tests
- Writing replay tests

### T5 — Code Review
Authorized tasks:
- Reviewing code for security issues
- Reviewing code for consistency with architecture
- Reviewing tests for coverage
- Reviewing governance compliance

### T6 — Documentation
Authorized tasks:
- Writing README files
- Writing API documentation
- Writing developer guides
- Writing architecture decision records

### T7 — Refactoring
Authorized tasks:
- Renaming functions and variables
- Extracting common code to packages
- Improving code organization
- Reducing duplication

## Task Authorization Matrix

| Task Type | May Execute | Requires Approval | Forbidden For |
|-----------|-------------|------------------|--------------|
| T1 | dev-agent-stewards | no | — |
| T2 | any engineer | yes | governance only |
| T3 | any engineer | yes | product runtime |
| T4 | any engineer | no | — |
| T5 | any engineer | no | — |
| T6 | any engineer | no | — |
| T7 | any engineer | yes | security core |

## Forbidden Task Categories

- **T-FORBIDDEN-1**: Product AI runtime development — developing AI that runs as a product service
- **T-FORBIDDEN-2**: Credential access — accessing or managing production secrets
- **T-FORBIDDEN-3**: Direct production deployment — bypassing human approval for deploys
- **T-FORBIDDEN-4**: Security control bypass — attempting to circumvent security controls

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
