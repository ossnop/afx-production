---
title: EPRP-0 Authority and Scope Lock
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: architecture-authority
purpose: Promote source authority and lock productization scope before any runtime folder creation
---

# EPRP-0 Authority and Scope Lock

## Objective

Convert the MarSci Engine working drafts into an explicit governed productization authority chain without claiming implementation readiness.

## Inputs

- `AGENTS.md`
- `README.md`
- `CLAUDE.md`
- `governance/architecture/SYSTEM_OVERVIEW.md`
- `governance/architecture/SAAS_ENTERPRISE_STRUCTURE.md`
- `archives/working-drafts/marsci-engine-2026-04-29/MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md`
- `archives/working-drafts/marsci-engine-2026-04-29/engine_runtime_spec_v_1.md`

## Scope

In scope:

- Authority index.
- Productization boundary statement.
- Current phase and forbidden-scope confirmation.
- Runtime folder creation gate.
- Readiness vocabulary.

Out of scope:

- Runtime code.
- Cloudflare deployment.
- Product runtime AI.
- Secrets or environment files.

## Deliverables

- `governance/architecture/MARSCI_ENGINE_PRODUCTIZATION_AUTHORITY.md`
- `docs/internal/marsci_engine_contract_inventory.md`
- `docs/internal/marsci_engine_folder_creation_gate.md`
- Source-to-authority map for master source, runtime spec, repo governance, and Cloudflare governance.
- Contradiction register for conflicts between working drafts, repo governance, Cloudflare governance, and security classification.
- Readiness vocabulary policy defining `proposed`, `approved`, `implemented`, `validated`, `production-ready`, and `market-ready`.
- Protected-surface list for every file family that later phases may touch.
- Phase approval record template used by EPRP-1 through EPRP-7.

## Required Decisions

| Decision | Required answer |
|---|---|
| Is the master source target-state authority? | Yes, but not implementation evidence |
| Is the runtime spec buildable contract? | Yes, after EPRP-1 extraction |
| Can runtime folders be created now? | No, not until EPRP-0 and EPRP-1 pass |
| Is product runtime AI authorized? | No |
| Is Layer 3 product runtime authorized? | No |

## Validation

- Authority files must not conflict with AGENTS scope.
- No target-state contract may be labeled implemented without evidence.
- All source files must be listed with authority level.
- Folder creation gate must explicitly block `apps/**`, `services/**`, `packages/**`, `infra/**`, and `observability/**` until approved.
- Every contradiction must resolve by documented authority order or remain explicitly blocked.
- Every later phase must name its dependency on EPRP-0 approval.
- Protected surfaces must include governance, security, audit, Cloudflare, schemas, and boundary rules.

## No-Gap Checklist

- Scope statement exists.
- Non-goals exist.
- Source authority map exists.
- Contradiction register exists.
- Folder creation gate exists.
- Readiness vocabulary exists.
- Protected surface list exists.
- Runtime AI remains unauthorized.
- Layer 3 runtime remains unauthorized.
- Product runtime folder creation remains blocked.
- Handoff template exists.

## Required Evidence Pack

- canonical coverage rows closed, blocked, or deferred from `CANONICAL_COVERAGE_MATRIX.md`.
- authority map file path.
- contradiction register file path.
- folder gate file path.
- validation command output.
- pass/fail decision.
- list of unresolved authority questions.

## Exit Gate

EPRP-0 passes only when:

- Authority order is documented.
- Scope boundaries are explicit.
- Protected surfaces are identified.
- Runtime folder creation remains blocked until EPRP-1.
- False-pass risk is recorded.
- No `implemented`, `production-ready`, or `market-ready` claim exists without evidence.
- EPRP-1 has a clear approved start condition.

## Blocking Fail Codes

- `FAIL_AUTHORITY_GAP`
- `FAIL_SCOPE_DRIFT`
- `FAIL_CONTRACT_GAP`

## Stop Condition

Stop if any stakeholder asks to scaffold runtime folders before authority and contract extraction are complete.
