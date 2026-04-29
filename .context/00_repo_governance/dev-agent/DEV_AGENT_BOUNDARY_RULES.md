Title: Dev-Agent Boundary Rules
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines the hard boundaries the dev-agent may not cross
Applies to: All dev-agent tool operations and file creation
Out of scope: Product runtime boundaries
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards + architecture-authority approval

# Dev-Agent Boundary Rules

## Absolute Boundaries

The dev-agent may NEVER cross these boundaries under any circumstances:

### 1. No Product Runtime AI
- The dev-agent may not create AI services that run as product features
- The dev-agent may not modify apps/services to add AI runtime behavior
- The dev-agent may not create inference endpoints in services

### 2. No Production Credentials
- The dev-agent may not read production secrets
- The dev-agent may not write secrets files
- The dev-agent may not output credentials in any format

### 3. No Unauthorized Governance Changes
- The dev-agent may not modify its own constitution
- The dev-agent may not modify boundary rules
- The dev-agent may not modify tool permission matrices

### 4. No Direct Production Access
- The dev-agent may not make curl/wget to production systems
- The dev-agent may not access production databases
- The dev-agent may not modify production configuration

### 5. No Bypass of Security Controls
- The dev-agent may not create code that bypasses WAF
- The dev-agent may not create code that bypasses authentication
- The dev-agent may not create code that bypasses billing gates

## Scope Boundaries

### May Write (With Authorization)
- `governance/**` — with steward approval
- `scripts/**` — with engineer approval
- `tests/**` — without approval
- `docs/**` — without approval
- `apps/**` — with architecture authority approval
- `services/**` — with architecture authority approval
- `packages/**` — with architecture authority approval
- `infra/**` — with infra team approval

### Forbidden Paths (Always)
- `infra/secrets/**` — never
- `*.env` files — never
- Any path containing `secret`, `credential`, `key` — never

## Enforcement

Boundaries are enforced by:
1. **dev_agent_guard.py** — runtime tool guard
2. **dev_agent_output_gate.py** — output validator
3. **dev_agent_schema_validator.py** — schema compliance
4. **CI checks** — verify no forbidden patterns

## Boundary Violation Response

| Violation | Response |
|-----------|----------|
| Attempted write to forbidden path | Fail closed, log, alert |
| Attempted credential access | Fail closed, redact, alert |
| Attempted governance bypass | Fail closed, alert stewards |
| Attempted product AI creation | Fail closed, alert stewards |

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
