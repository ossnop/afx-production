Title: System Overview
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: architecture-authority
Purpose: Defines this repo as governance-first bootstrap with AI development-time only
Applies to: Entire repository
Out of scope: Product runtime behavior, deployable code
Authoritative inputs: []
Enforced by: []
Change requires: architecture-authority approval

# System Overview — MARSCI AFx Platform

## Repository State

This repository is being bootstrapped **governance-first**. The authoritative structure, ownership rules, security boundaries, audit requirements, and development-agent governance are established before any product code is written.

This is not an accident — it is the intended initial condition.

## Current Repository State

**What exists:**
- Governance authority files under `governance/`
- Development-agent governance under `governance/dev-agent/`
- Dev-agent runtime helpers under `scripts/dev-agent/`
- Dev-agent tests under `tests/dev-agent/`
- CI/CD workflow stubs under `.github/workflows/`
- Developer documentation under `docs/internal/`

**What does NOT exist yet:**
- `apps/` — not created in this phase
- `services/` — not created in this phase
- `packages/` — not created in this phase
- `infra/` — not created in this phase
- `observability/` — not created in this phase
- Any Cloudflare Worker runtime code
- Any database migrations
- Any secret or credential files
- Any deploy manifests

## AI Usage — Development Time Only

AI usage in this repository is **development-time assistance** only. The development agent (dev-agent) assists human engineers with:

- Scaffolding code structure
- Reasoning about architecture
- Generating governance and policy documents
- Writing tests
- Performing code review
- Explaining existing code

The dev-agent is **NOT** part of the product runtime. It does not:
- Execute as a customer-facing service
- Make autonomous writes to production systems
- Replace product features with AI-driven alternatives
- Run as a deployed Cloudflare Worker

## Target Repository Shape

The final repository shape is defined in `SAAS_ENTERPRISE_STRUCTURE.md`. The governance layering established here is designed to be compatible with the target SaaS platform structure defined in the current design pack.

## Governance Layers

1. **Architecture** (`governance/architecture/`) — structural authority, domain ownership, import/export rules
2. **Security** (`governance/security/`) — data classification, access policy, secret boundaries
3. **Audit** (`governance/audit/`) — evidence requirements, replay rules, traceability
4. **Cloudflare** (`governance/cloudflare/`) — edge policy, service binding, WAF, R2, KV, Queues
5. **Product** (`governance/product/`) — feature gates, billing limits, plan boundaries
6. **Legal** (`governance/legal/`) — privacy, terms, data retention, subprocessors
7. **Dev-Agent** (`governance/dev-agent/`) — development agent constitution, rules, constraints

## Bootstrap Stop Condition

This bootstrap stops at governance-first phase. No product runtime scaffolding (apps, services, packages, infra) was created.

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
