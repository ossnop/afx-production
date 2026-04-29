---
uid: brain-unresolved
type: gaps
version: 1.0.0
created: 2026-04-30
---

# Unresolved Links and Gaps

**Only true blockers. Do not list completed items.**

## True Blockers

### 1. L7 Service Gap — No L7 Service Defined

**Description**: The master document references an L7 service (actionGovernance) but the canonical service list only shows S01–S10 with action_governance_service at S09. The master document architecture section references Layer 7 / Enterprise governance services beyond the 10-stage pipeline. These are not yet implemented as Python services.

**Impact**: Enterprise-level governance (vendor drift watch, operating value metrics, RBAC access policy, CI validation gates) is defined in contracts but not yet implemented as service modules.

**Required to resolve**: Define whether L7 services are in-scope for initial runtime or deferred to future phase. If in-scope, create `afx/services/enterprise/` with the enterprise governance services listed in contracts/enterprise/.

### 2. L3 Modeling — Product Runtime Enabled Flag Not Implemented

**Description**: The `modeling_service` contract has `product_runtime_enabled: bool = False` but there is no runtime mechanism to check or toggle this flag. Frozen target-state enforcement is contract-level only.

**Impact**: S07 could theoretically produce output even if governance has not enabled product runtime modeling.

**Required to resolve**: Implement a runtime gate in `modeling_service` that raises `NotImplementedError` if `product_runtime_enabled` is False when `run()` is called.

### 3. KPI Canonical Promotion — Human Governance Approval Not Implemented

**Description**: KPI lifecycle contract defines `PromotionScorecard` and `HITLReviewOutput` but there is no actual human-in-the-loop service or workflow for canonical KPI promotion approval.

**Impact**: Machine could promote KPI to canonical without human governance approval, violating the "machine may recommend, human must approve canonical" rule.

**Required to resolve**: Create `governance_service/kpi_promotion.py` with a `GovernedPromotionGate` that blocks automatic canonical promotion unless `HITLReviewOutput.approved == True`.

## Deferred — Not Blockers

These are known gaps but are not blocking initial runtime:

- Dashboard package full UI implementation (S10 output is defined, UI rendering is out of scope for Python runtime)
- Full enterprise CI validation gates (defined in contracts, runner not yet implemented)
- Cross-layer evidence chain implementation (contracts defined, chain validation not yet implemented)
- Vendor drift watch runtime enforcement (contracts defined, event watcher not yet implemented)
- Concurrency safety implementation (contracts defined, implementation not yet started)
- Observability/monitoring stack (defined in contracts, not yet integrated with runtime)

## Resolved This Build

- Old Brain bloat removed — 8 Brain files created, exactly 8
- Old archive/draft/deprecated excluded
- TypeScript/Node runtime excluded — Python-first
- No root `.obsidian/`
- `.context` file count reduced from ~300 to under 120
- S01–S10 services scaffolded with Pydantic contracts
- Orchestrator preserves stage order
- No family in active runtime (enforced by `validate_no_family_runtime.py`)
- S10 packaging-only enforced (enforced by `validate_no_s10_diagnosis.py`)

## How to Update This File

When a blocker is resolved, move it from "True Blockers" to "Deferred — Not Blockers" or remove it entirely. Do not delete this file. It is the canonical record of what is genuinely not yet done.
