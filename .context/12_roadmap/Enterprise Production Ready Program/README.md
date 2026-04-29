---
title: MarSci Engine EPRP Index
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: platform-team
purpose: Index for the phase-separated Enterprise Production Ready Program files
---

# MarSci Engine EPRP Index

Generated: 2026-04-29

This folder splits the MarSci Engine Enterprise Production Ready Program into phase-owned execution files.

The split is intentional: each phase has a clear owner, input authority, deliverables, exit gate, validation path, and stop condition.

## Current Constraint

These files do not authorize runtime scaffolding.

The repo remains in `GOVERNANCE_FIRST_BOOTSTRAP`. Runtime folders such as `apps/**`, `services/**`, `packages/**`, `infra/**`, and `observability/**` must not be created until EPRP-0 and EPRP-1 are explicitly approved.

## Phase Files

| Phase | File | Purpose |
|---|---|---|
| Coverage | `CANONICAL_COVERAGE_MATRIX.md` | Maps canonical master source sections to EPRP phase ownership |
| EPRP-0 | `EPRP_0_AUTHORITY_SCOPE_LOCK.md` | Promote source authority, lock scope, prevent false implementation claims |
| EPRP-1 | `EPRP_1_FOLDER_CONTRACT_LOCK.md` | Lock folder structure and extract buildable contracts |
| EPRP-2 | `EPRP_2_DETERMINISTIC_ENGINE_CORE.md` | Build deterministic local engine core and 10-stage runtime |
| EPRP-3 | `EPRP_3_DATA_STORAGE_REPLAY_SUBSTRATE.md` | Build L1 data, storage, tenant, lineage, and replay substrate |
| EPRP-4 | `EPRP_4_CLOUDFLARE_SERVICE_RUNTIME.md` | Separate Cloudflare Workers, bindings, queues, storage, and deployment units |
| EPRP-5 | `EPRP_5_SAAS_PRODUCT_SURFACES.md` | Build Pages product surfaces and O1/O2/O3 projection APIs |
| EPRP-6 | `EPRP_6_ENTERPRISE_HARDENING.md` | Add security, observability, audit, rollback, DR, support, legal gates |
| EPRP-7 | `EPRP_7_MARKET_LAUNCH.md` | Prepare sellable launch, plan gates, onboarding, support, and production release |

## Source Summary

Primary internal sources:

- `docs/internal/marsci_engine_eprp_roadmap.md`
- `archives/working-drafts/marsci-engine-2026-04-29/MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md`
- `archives/working-drafts/marsci-engine-2026-04-29/engine_runtime_spec_v_1.md`
- `governance/architecture/SAAS_ENTERPRISE_STRUCTURE.md`
- `governance/cloudflare/CLOUDFLARE_SERVICE_BINDING_MATRIX.yaml`
- `governance/cloudflare/QUEUE_TO_SERVICE_MATRIX.yaml`
- `governance/security/classification/DATA_CLASSIFICATION_MATRIX.yaml`
- `governance/security/classification/SURFACE_EXPOSURE_MATRIX.yaml`
- `governance/security/classification/PROJECTION_RULES.md`

Cloudflare source docs:

- `https://developers.cloudflare.com/workers/wrangler/configuration/`
- `https://developers.cloudflare.com/workers/configuration/bindings/`
- `https://developers.cloudflare.com/pages/functions/`
- `https://developers.cloudflare.com/pages/functions/bindings/`
- `https://developers.cloudflare.com/durable-objects/get-started/`
- `https://developers.cloudflare.com/queues/examples/use-queues-with-durable-objects/`

## Global Execution Rule

Each phase must produce evidence before the next phase begins.

No phase may upgrade readiness language from `proposed` to `ready`, `production-ready`, `enterprise-ready`, or `market-ready` without the validation evidence named in that phase file.

## No-Gap Program Controls

Every phase must close the following controls before handoff:

| Control | Required evidence |
|---|---|
| Authority | Source files, authority level, contradiction resolution, and explicit approval boundary |
| Scope | In-scope, out-of-scope, forbidden-scope, and stop condition |
| Contract | Input/output schemas, versioning, compatibility, and exposure classification |
| Runtime | Entrypoints, execution order, failure behavior, deterministic behavior, and disabled features |
| Data | Tenant/workspace scoping, storage routing, lineage, replay, retention, and deletion behavior |
| Security | Auth, RBAC, secrets handling, rate limiting, WAF/Access posture, and leakage checks |
| Billing | Plan gates, entitlement checks, metering, downgrade behavior, and webhook safety |
| Deployment | Build target, Cloudflare binding manifest, staging/prod separation, rollback, and kill switch |
| Observability | Logs, metrics, traces/events, dashboards, alerts, SLOs, and incident runbooks |
| Audit | Append-only records, hash/signature where required, replay proof, and release evidence |
| Product | O1/O2/O3 projection safety, feature flags, copy-to-capability review, and support readiness |

If any control is not applicable in a phase, the phase file must say `not applicable` and explain why. Silent omission is a phase gap.

## Handoff Evidence Rule

Each phase must emit a handoff record with:

- completed deliverables.
- validation commands and results.
- unresolved risks.
- files created or modified.
- contracts added or changed.
- downstream dependencies for the next phase.
- explicit pass/fail decision.

Without that record, the next phase must not start.

## Canonical Coverage Rule

`CANONICAL_COVERAGE_MATRIX.md` is mandatory for every phase.

Before a phase can pass, it must list which canonical rows it closed, which rows remain blocked, and which rows are deferred with explicit reason.

If the phase cannot trace its work back to the canonical master source, the completion decision must be `FAIL`.

## Phase Dependency Matrix

| Phase | May start only after | Must produce before next phase |
|---|---|---|
| EPRP-0 | Existing repo authority and working drafts are read | authority map, contradiction register, folder gate, readiness vocabulary |
| EPRP-1 | EPRP-0 authority and folder gate pass | locked folder map, contract inventory, exposure classification, binding manifest draft |
| EPRP-2 | EPRP-1 contract inventory and folder authorization pass | deterministic engine package, S01-S10 tests, golden cases, projection leakage proof |
| EPRP-3 | EPRP-2 engine contracts are stable | L1 intake/storage substrate, tenant/workspace enforcement, lineage, replay, audit events |
| EPRP-4 | EPRP-3 storage and replay contracts pass | Cloudflare service boundaries, wrangler configs, binding manifest, staging deploy proof, rollback proof |
| EPRP-5 | EPRP-4 service runtime is staged and protected | public/member/admin surfaces, projection APIs, feature flags, billing gates, copy review |
| EPRP-6 | EPRP-5 product surfaces pass exposure and entitlement checks | enterprise security, observability, audit/replay, backup/restore, rollback, support/legal evidence |
| EPRP-7 | EPRP-6 hardening has explicit pass or bounded pass | production release record, launch runbook, billing/onboarding/support/legal readiness, post-release monitoring |

Starting a phase with a missing predecessor artifact is `FAIL_AUTHORITY_GAP` or `FAIL_CONTRACT_GAP`, depending on the missing artifact.

## Completion Decision Format

Every phase must end with exactly one of:

- `PASS`: all required evidence exists and validation passed.
- `PASS_WITH_BOUNDARY`: evidence exists, validation passed, and remaining risks are explicitly bounded.
- `FAIL`: required evidence or validation is missing.
- `BLOCKED`: work cannot continue because a required upstream decision or artifact is missing.

No phase may use informal completion language such as `looks good`, `mostly done`, or `ready enough`.

## Blocking Fail Codes

Use these normalized fail labels when a phase cannot pass:

| Fail code | Meaning |
|---|---|
| `FAIL_AUTHORITY_GAP` | Authority source, order, or approval boundary is incomplete |
| `FAIL_SCOPE_DRIFT` | Phase created or authorized work outside its allowed scope |
| `FAIL_CONTRACT_GAP` | Required schema, version, or compatibility contract is missing |
| `FAIL_EXPOSURE_LEAK` | O1/O2/O3 or L0-L5 boundary is violated |
| `FAIL_TENANT_SCOPE` | Tenant/workspace scoping is missing or unproven |
| `FAIL_REPLAY_GAP` | Lineage, audit, or replay evidence is incomplete |
| `FAIL_CLOUDFLARE_BINDING` | Worker/Page binding, queue, DO, D1, R2, or KV mapping is incomplete |
| `FAIL_SECRET_EXPOSURE` | Secret appears in source, logs, config, or response |
| `FAIL_BILLING_ENFORCEMENT` | Entitlement, metering, or plan limit is not enforced |
| `FAIL_OBSERVABILITY_GAP` | Required logs, metrics, alerts, SLOs, or runbooks are missing |
| `FAIL_ROLLBACK_GAP` | Rollback, kill switch, backup, or restore path is missing |
| `FAIL_MARKET_CLAIM` | Launch copy claims capability not implemented and validated |
