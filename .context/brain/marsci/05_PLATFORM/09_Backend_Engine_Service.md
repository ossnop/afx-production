---

id: backend-engine-service
title: "09 Backend Engine Service"
type: platform
status: active_supporting
secrecy: PROTECTED
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 05_PLATFORM/05_MCP_API_Access_Layer
  - 05_PLATFORM/01_Website_App_Structure
  - 02_ENGINE/01_Runtime_Stages
---

# 09 Backend Engine Service

> Status: **active_supporting**
> Secrecy: PROTECTED
> Access: internal_only
> Language: Python 3

---

## Runtime Language Decision

**Python owns diagnostic truth. TypeScript owns boundary, projection, and UI.**

No diagnostic logic may live in TypeScript unless full parity test suite passes and user approves migration.

---

## Backend Engine Service

| Property | Value |
|---|---|
| **Language** | Python 3 |
| **Deployment** | Private backend service |
| **Secrecy** | PROTECTED |
| **Access** | internal_only |

---

## Diagnostic Truth Ownership

Python engine **owns**:

- KPI_formula_truth
- baseline_construction
- S00_to_S10_pipeline_execution
- lane_resolution
- signature_pattern_resolution
- RCA_core
- evidence_panel
- contradiction_register
- uncertainty_state
- claim_readiness_result
- recovery_eligibility_result
- result_artifact_generation

Python engine **does not own**:

- HTTP entrypoint
- API route
- MCP boundary
- auth/session
- rate limiting
- output projection
- UI

---

## Required Entrypoints

| Method | Route | Purpose |
|---|---|---|
| POST | `/internal/engine/jobs` | Submit diagnostic job |
| GET | `/internal/engine/jobs/{job_id}` | Check job status |
| GET | `/internal/engine/results/{result_id}` | Read result artifact |
| POST | `/internal/engine/run-sync` | Run synchronous diagnostic |

---

## Request Contract

All engine requests must contain:

| Field | Required | Description |
|---|---|---|
| job_id | required | Unique job identifier |
| tenant_id | required | Tenant scope |
| workspace_id | required | Workspace scope |
| actor_ref | required | Requesting actor |
| input_artifact_ref | required | Reference to input data artifact |
| entitlement_context | required | Member tier and window |
| requested_output_layer | required | O1, O2, or O3 |
| claim_boundary_context | required | Evidence and measurement maturity |
| audit_ref | required | Audit envelope reference |
| idempotency_key | required | Prevent duplicate jobs |

---

## Result Artifact Contract

All engine results must contain:

| Field | Required | Description |
|---|---|---|
| result_id | required | Unique result identifier |
| job_id | required | Associated job ID |
| pipeline_version | required | Engine version for regression |
| stage_outputs | required | S00-S10 stage results |
| diagnosis_state | required | Diagnostic conclusion state |
| evidence_summary | required | Supporting evidence |
| limiting_evidence | required | Most restrictive evidence |
| contradiction_state | required | Resolved, unresolved, material |
| claim_posture | required | full / bounded / no_claim / internal_only |
| allowed_output_layers | required | Approved output layers for this result |
| recovery_access | required | Authorized windows if any |
| validation_refs | required | L5 validation reference |
| audit_ref | required | Audit trail reference |

---

## Security Requirements

**Required:**

- service_to_service_auth
- tenant_workspace_scope_check
- request_schema_validation
- response_schema_validation
- audit_event

**Forbidden:**

- public_browser_access
- unauthenticated_access
- cross_tenant_artifact_access
- secret_values_in_result

---

## TypeScript Gateway Ownership

TypeScript (Cloudflare Workers/Functions) **owns**:

- HTTP entrypoint
- API route entry
- MCP route entry
- auth_session_check
- role_scope_gate
- tier_entitlement_gate
- request_schema_validation
- rate_limit
- Stripe_webhook_ingress_if_used
- engine_job_submission
- result_artifact_read
- output_projection
- audit_envelope

TypeScript **does not own**:

- KPI_formula_truth
- diagnostic_truth
- RCA_truth
- claim_readiness_truth
- recovery_truth
- evidence_weighting_truth

---

## Frontend Ownership

TypeScript frontend **owns**:

- public_web
- member_app
- admin_ui
- forms
- dashboards
- route_views

Frontend **does not own**:

- business_truth
- diagnostic_truth
- billing_truth
- entitlement_truth

---

## Runtime Flow

### Standard Request

```
1. user_or_mcp_calls_cloudflare_route
2. cloudflare_validates_auth_role_tier_scope
3. cloudflare_validates_request_schema
4. cloudflare_creates_or_calls_engine_job
5. python_engine_runs_diagnostic_pipeline
6. python_engine_writes_result_artifact
7. cloudflare_reads_result_artifact
8. cloudflare_applies_projection_gate
9. cloudflare_returns_allowed_output
```

### Heavy Job

```
1. cloudflare_writes_input_artifact
2. cloudflare_enqueues_or_submits_job
3. python_engine_processes_async
4. python_engine_writes_result_artifact
5. UI_polls_or_receives_status
```

---

## Non-Negotiable Rules

| Rule | Description |
|---|---|
| **Forbidden** | TypeScript gateway fabricates diagnosis |
| **Forbidden** | frontend computes diagnosis |
| **Forbidden** | API route expands claim_posture |
| **Forbidden** | MCP tool returns diagnosis without result_artifact |
| **Forbidden** | duplicate diagnostic logic in TypeScript and Python |
| **Forbidden** | entitlement_activation from checkout_success_url |
| **Forbidden** | runtime_truth from markdown only |
| **Required** | Python_engine_result_artifact before diagnostic output |
| **Required** | projection_gate after result_artifact |
| **Required** | audit_event for engine_job |
| **Required** | service_to_service_auth for engine_API |
| **Required** | regression_tests for engine_logic |
| **Required** | schema_contract between TS_gateway and Python_engine |

---

## TypeScript May Own Diagnostic Logic Only If

All conditions must be true before Python engine can be replaced:

1. Python_engine_is_formally_deprecated
2. TypeScript_engine_has_full_parity_tests
3. formula_outputs_match_reference_fixtures
4. RCA_outputs_match_reference_fixtures
5. contradiction_logic_matches_reference_fixtures
6. claim_readiness_matches_reference_fixtures
7. historical_regression_suite_passes
8. user_approves_runtime_migration

**Until all are true: Python remains diagnostic source of truth.**

---

## Validation Tooling

Python 3 owns:

- brain_validation
- Obsidian_link_audit
- frontmatter_scan
- forbidden_drift_scan
- fixture_validation
- regression_report

---

## Deployment Tooling

- Wrangler CLI (TypeScript/Node scripts)
- Python validation before deploy

Does not own runtime truth.

---

## Related

- [[05_PLATFORM/05_MCP_API_Access_Layer]] — MCP/API access layer
- [[05_PLATFORM/01_Website_App_Structure]] — App surface model
- [[02_ENGINE/01_Runtime_Stages]] — Stage model
- [[07_VALIDATION/03_Decision_Simulation_Tests]] — Runtime boundary tests