# 01_INTAKE_SERVICE_SPEC.md
Status: authoritative service specification  
Scope: intake-service ownership, source admission, reviewed-data boundary control, import manifests, source-profile-aware intake normalization, ingestion state exposure, and boundary preservation between raw source input and governed analytical runtime  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

intake-service is the upstream admission and reviewed-data boundary owner.

It exists to:
- receive inbound source input through approved intake paths
- validate intake identity, scope, and admissibility
- normalize source input into governed reviewed-data structures
- preserve source profile identity and input lineage
- write admitted reviewed-data objects and import manifests
- expose intake-state and storage-state views for setup/control surfaces

It may not:
- perform Layer 1 diagnosis
- perform Stage 00–10 computation
- generate Layer 2 decisions
- act as a generic raw data browser for member routes
- silently bypass reviewed-data boundary rules
- reinterpret raw source input as business truth before governance passes

If intake-service begins acting like engine-core, result-service, or a raw-storage UI proxy, the architecture is broken.

---

## 1. Why this file exists

This file exists to prevent the most common upstream failures:

- raw uploads being treated as analysis-ready truth
- source data being admitted without source-profile identity
- connector and storage logic leaking directly into app surfaces
- raw and reviewed data being mixed together
- ingestion routes acting as hidden result routes
- source-specific semantics being lost before the ontology layer sees them
- invalid imports being allowed because intake rules are scattered
- no stable import/run lineage between source input and later analytical output
- intake status being inferred from storage existence alone
- manual uploads, connector pulls, and refreshes being handled with inconsistent rules

This file is the canonical answer to:
- what intake-service owns
- what intake-service may accept
- what counts as admitted reviewed data
- how intake state differs from analysis truth
- how source identity, manifests, and lineage are preserved
- how member/admin surfaces may safely interact with intake-service

---

## 2. Service identity

Service name:
- `intake-service`

Service class:
- PROTECTED

Primary layer:
- upstream intake and admission boundary
- not a business-result layer

Primary truth domain:
- governed admission of source input into reviewed-data state and intake-state retrieval

Primary deploy plane:
- intake-plane

Supporting surface planes:
- member-surface for setup/control routes
- admin-surface for approved intake review routes

Current phase status:
- active architecture scope
- implementation allowed now
- must remain upstream from engine-core
- must not absorb analytical or decision logic

---

## 3. Service mission

intake-service must answer these upstream questions synchronously or near-synchronously:

1. what source input is being submitted
2. who is submitting it and for which tenant/workspace
3. which source profile and outcome model does the input belong to
4. whether the input is admissible into reviewed-data state
5. what normalization, validation, and manifest records are required
6. what intake status the workspace currently has
7. what reviewed-data sets are available for later analytical use

It must do so without:
- diagnosing performance
- selecting signatures
- creating Layer 2 recommendations
- exposing raw source payloads as product truth
- bypassing governed reviewed-data admission rules

---

## 4. Non-goals

intake-service is not responsible for:

1. Layer 1 computation
2. Layer 1 retrieval truth ownership
3. Layer 2 decision truth ownership
4. Layer 3 enterprise truth ownership
5. export file generation
6. audit persistence ownership
7. route contract ownership for diagnostics or decisions
8. generic raw storage browsing as member product feature
9. formula interpretation or KPI derivation
10. history compare logic for analytical outputs

If a task fundamentally belongs to diagnostics, decisioning, export, or enterprise analysis, it does not belong in intake-service.

---

## 5. Canonical ownership statement

intake-service owns:
- inbound source admission
- upload admission
- connector-triggered import admission
- sheet/manual import admission
- source-profile-aware intake normalization
- reviewed-data boundary validation
- import manifest generation
- intake error classification
- intake status retrieval
- admitted reviewed-data dataset identity and retrieval for setup/control surfaces
- source-to-reviewed lineage preservation

intake-service does not own:
- engine-core analysis
- result-service retrieval truth
- decision-service truth
- arbitrary raw storage browsing
- page-level analytics
- downstream history and compare logic
- business KPI semantics beyond intake classification and profile preservation

---

## 6. Upstream dependencies

intake-service may consume only these approved upstream sources.

## 6.1 mandatory intake dependencies

### connector inputs
From:
- connector package
- source adapters
- upload endpoints
- sheet/manual import handlers

Required reason:
- all inbound source data enters through approved intake paths

### auth/session truth
From:
- auth-service
- auth-core

Required reason:
- no protected intake action without governed identity/session handling

### workspace and tenant truth
From:
- workspace-core
- tenant-core

Required reason:
- every admitted dataset must belong to one governed tenant/workspace scope

### plan and feature availability truth
From:
- billing-service
- billing-core

Required reason:
- source limits, storage depth, and intake feature access may vary by plan

### source-profile registry and capability model
From:
- governed `.context` authority translated into runtime config
- source profile registry
- paid media capability model
- outcome truth model where needed for metadata classification

Required reason:
- input must retain correct source identity and semantic posture before analysis

## 6.2 allowed supporting dependencies

intake-service may consume:
- storage package
- intake-core
- schema/format validation helpers
- manifest builders
- deduplication helpers for intake-stage identity
- reviewed-data writers
- upload metadata extractors
- source freshness metadata helpers

These are supporting dependencies, not alternative truth owners.

## 6.3 forbidden shortcuts

intake-service must never:
- read raw input and directly hand it to engine-core without reviewed-data admission
- infer source profile from filename only if stronger source identity is available
- skip manifest creation because import “looks valid enough”
- treat page-upload state as canonical storage truth
- expose raw uploads as normal member-facing data exploration

---

## 7. Canonical intake object classes

The repository recognizes these canonical intake object classes.

### 7.1 `raw_input_record`
Unreviewed source payload or file reference entering the system.

### 7.2 `intake_submission_record`
One governed intake attempt over a source input.

### 7.3 `import_manifest_record`
The canonical summary of what was admitted, rejected, normalized, and linked.

### 7.4 `reviewed_dataset_record`
A governed reviewed-data artifact ready for downstream analytical consumption.

### 7.5 `intake_error_record`
A structured protected error or rejection record for intake.

### 7.6 `source_identity_record`
The preserved identity of the incoming source/profile/objective/inventory context.

### 7.7 `dataset_lineage_record`
Lineage connecting raw input, reviewed dataset, and later analytical use.

No other intake object class may become canonical without governance update.

---

## 8. Canonical intake submission classes

The repository recognizes these intake submission classes.

### 8.1 `upload_submission`
User uploads file(s) directly.

### 8.2 `sheet_submission`
User connects or submits sheet-based structured data.

### 8.3 `connector_pull_submission`
Connector or source adapter pulls data from upstream system.

### 8.4 `manual_entry_submission`
User/operator enters structured data manually in governed format.

### 8.5 `refresh_submission`
Existing admitted dataset is refreshed from updated source input.

### 8.6 `repair_submission`
Governed intake repair or reprocessing over prior input after detected upstream/integrity issue.

Rules:
- submission class must be explicit
- refresh is not the same as a brand-new upload
- repair is not the same as normal refresh
- connector pull is not the same as manual upload

---

## 9. Canonical intake lifecycle states

Every intake submission must have one lifecycle state from this controlled set:

- `received`
- `admitted_for_validation`
- `normalizing`
- `awaiting_review_decision`
- `admitted_reviewed`
- `admitted_with_warnings`
- `rejected`
- `failed_retryable`
- `failed_terminal`
- `superseded`

Definitions:

### `received`
Input entered intake boundary but is not yet validated.

### `admitted_for_validation`
Identity and basic scope are valid; deeper validation begins.

### `normalizing`
Input is being transformed into reviewed-data-compatible structure.

### `awaiting_review_decision`
Input passed early checks but final admission classification is pending.

### `admitted_reviewed`
Reviewed dataset created and accepted for downstream use.

### `admitted_with_warnings`
Reviewed dataset created, but caveats materially affect later interpretation or completeness.

### `rejected`
Input is not admissible under current rules.

### `failed_retryable`
Failure occurred but a retry may succeed.

### `failed_terminal`
Failure occurred and intake may not proceed without changed input or intervention.

### `superseded`
A newer governed intake/reviewed dataset replaces the current one as the preferred upstream dataset for the same intake bucket.

Intake lifecycle state is not the same as route-safe response state.

---

## 10. Canonical admission rules

No input may become reviewed data unless all of these pass:

1. auth and scope identity
2. tenant/workspace ownership
3. source-family eligibility
4. source-profile resolution
5. minimum structural validity
6. minimum field/column/header validity where applicable
7. admissible time-window and scope integrity
8. admissible reviewed-data schema mapping
9. manifest generation capability
10. storage classification and secrecy placement rules

If any one fails, the input must not become an admitted reviewed dataset.

---

## 11. Source identity preservation rules

Before reviewed admission, intake-service must preserve source identity.

Mandatory identity fields include:

- `source_system`
- `source_profile_id`
- `source_family`
- `inventory_class` where available
- `objective_or_goal_class`
- `primary_interaction_model`
- `primary_outcome_model`
- `input_time_window`
- `workspace_id`
- `tenant_id`

Rules:
1. source identity must be preserved before normalization strips or reshapes fields
2. source profile identity must be explicit, not implicit
3. if profile identity is ambiguous, intake must downgrade, hold for review, or reject rather than guess
4. new media types may be admitted only if governed source-profile logic exists or the dataset is explicitly marked not-yet-modeled and blocked from downstream runtime use

---

## 12. Reviewed-data boundary model

The reviewed-data boundary is the line between:

- ungoverned source input
and
- governed analytical input state

### reviewed dataset must be
- scope-bound
- source-profile-tagged
- schema-normalized enough for downstream governed use
- manifest-backed
- lineage-backed
- secrecy-classified as PROTECTED
- admissible for downstream engine intake

### reviewed dataset must not be
- raw upload state
- free-form user spreadsheet mess
- route payload cache
- UI interpretation layer
- downstream analysis result

Rules:
1. reviewed-data admission is a first-class service responsibility
2. no later analytical service should have to guess whether input crossed reviewed boundary
3. reviewed boundary quality must be auditable

---

## 13. Import manifest model

Every successful or partially successful intake must create an import manifest.

Mandatory manifest fields:

- `import_manifest_id`
- `submission_id`
- `tenant_id`
- `workspace_id`
- `source_profile_id`
- `source_family`
- `input_snapshot_ref`
- `reviewed_dataset_ref`
- `admission_status`
- `time_window_start`
- `time_window_end`
- `row_or_record_count_summary`
- `validation_summary`
- `warning_summary`
- `rejection_summary` if partial
- `schema_mapping_summary`
- `freshness_summary`
- `generated_at`

Rules:
1. no reviewed dataset without manifest
2. manifest is the authoritative intake summary, not UI upload notes
3. partial warnings must remain explicit
4. manifest must preserve enough data for audit and replay of intake decisions

---

## 14. Reviewed dataset identity model

Every admitted reviewed dataset must have stable identity.

Mandatory fields:

- `reviewed_dataset_id`
- `submission_id`
- `import_manifest_id`
- `tenant_id`
- `workspace_id`
- `source_profile_id`
- `scope_key`
- `time_window_start`
- `time_window_end`
- `dataset_version`
- `dataset_status`
- `history_bucket_key`
- `supersession_group_key`
- `lineage_ref`

Rules:
1. reviewed datasets must be stable enough for engine-core to reference later
2. refresh or repair must create new dataset identity or explicit supersession, not overwrite silently
3. scope and source profile must remain attached to the dataset

---

## 15. Intake status retrieval rules

intake-service owns setup/control retrieval for intake state.

Member-safe intake state may include:
- what source profiles are connected
- most recent admitted dataset status
- freshness summary
- last submission summary
- validation warning summary
- reviewed dataset availability
- source-specific setup completeness status

Member-safe intake state must not include:
- raw upload payloads
- raw storage blobs
- arbitrary row-level browsing by default
- protected internal validation internals beyond approved projection

Admin-safe intake views may be richer, but must remain explicit admin-safe contracts.

---

## 16. Relationship to storage

storage is a protected supporting dependency.
It is not the product truth owner for intake routes.

Allowed:
- intake-service writes raw input records and reviewed dataset records through governed storage interfaces
- intake-service reads required intake metadata from storage

Forbidden:
- exposing storage layouts as product contracts
- letting member routes browse raw storage directly
- treating storage existence as admission success without manifest and reviewed-data classification

intake-service remains the owner of intake meaning.
storage only preserves the bytes and records.

---

## 17. Relationship to engine-core

engine-core is downstream from reviewed-data admission.

Allowed:
- engine-core consumes reviewed dataset refs and manifests
- intake-service exposes reviewed-data availability and lineage necessary for engine-core startup

Forbidden:
- intake-service performing Stage 00–10
- engine-core bypassing reviewed-data admission and reading raw uploads directly
- intake-service pre-computing diagnostic output inside admission flow

The boundary must remain:
source input -> intake-service -> reviewed dataset -> engine-core

---

## 18. Relationship to result-service and decision-service

Allowed:
- result-service and decision-service may rely indirectly on reviewed-data lineage and source identity
- result-service may show limited freshness or source-state notes sourced from intake metadata where explicitly governed

Forbidden:
- intake-service returning Layer 1 bundles
- intake-service returning Layer 2 decision artifacts
- result-service bypassing intake lineage to guess source freshness from raw storage
- decision-service using intake state as substitute for Layer 1 truth

---

## 19. History and supersession rules

intake-service must preserve upstream memory of datasets.

It must distinguish:
- latest created submission
- latest admitted reviewed dataset
- latest preferred reviewed dataset
- superseded dataset versions

Rules:
1. refresh or repair must not silently overwrite dataset history
2. supersession must be explicit
3. dataset lineage must remain queryable
4. latest preferred upstream dataset may differ from latest created submission if later one failed or was downgraded

This supports stable upstream memory for diagnostics and long-term retention.

---

## 20. Multi-tenancy and workspace rules

intake-service must be tenant-safe and workspace-safe by default.

Mandatory rules:
1. every submission is scoped to one tenant/workspace
2. every dataset write is scoped
3. no cross-tenant reuse of reviewed datasets
4. no member route may browse another workspace’s intake state
5. admin access still requires governed scope and audit
6. imported files and manifests must inherit correct secrecy and scope

A missing scope is a hard failure.

---

## 21. Secrecy model for intake-service

At rest:
- PROTECTED for raw input, manifests, reviewed datasets, lineage
- SECRET only for actual secret material such as tokens/credentials handled through proper secret systems, not general intake records

Allowed exposure classes:
- MEMBER-safe intake-state projections
- ADMIN-safe intake review projections

Forbidden direct exposure:
- raw files
- raw rows
- raw connector payloads
- protected validation internals
- secret credentials
- internal-only storage paths

intake-service must protect upstream data more strictly than downstream page summaries.

---

## 22. Error model

intake-service must use structured protected errors internally and route-safe/setup-safe states externally.

## 22.1 internal protected error classes
Minimum internal error classes include:
- invalid submission shape
- unsupported source family
- unresolved source profile
- invalid tenant/workspace scope
- schema validation failure
- required field failure
- time-window incoherence
- manifest generation failure
- storage write failure
- lineage write failure
- unsafe exposure attempt
- repair/refresh conflict

## 22.2 route-safe/setup-safe behavior
Member/admin routes must not receive raw protected intake errors.
They may receive:
- safe intake submission rejection summary
- safe locked/denied state where applicable
- safe failed state where truthful and governed
- safe warning summaries for admitted_with_warnings

## 22.3 fail-closed rule
If intake-service cannot determine:
- source identity
- workspace scope
- reviewed-data admissibility
- secrecy placement
- dataset lineage
it must fail closed.

---

## 23. Audit obligations

Every meaningful intake action must be auditable.

At minimum audit must capture:
- submission_id
- submission_class
- tenant_id
- workspace_id
- actor identity class
- source_profile_id if resolved
- admission outcome
- import_manifest_id if created
- reviewed_dataset_id if created
- rejection or warning class where relevant
- refresh/repair/supersession actions where relevant

intake-service does not own audit persistence, but it owns emitting auditable intake events to audit-service.

---

## 24. Traceability and lineage obligations

intake-service must preserve enough traceability for replay and support.

Mandatory anchors:
- `submission_id`
- `input_snapshot_ref`
- `import_manifest_id`
- `reviewed_dataset_id`
- `source_profile_id`
- `time_window`
- `scope_key`
- `dataset_version`
- `supersession_group_key`
- `lineage_ref`

No admitted reviewed dataset may exist without traceable origin.

---

## 25. Interaction with edge-api

edge-api is the gateway, not the intake truth owner.

Allowed:
- edge-api validates audience/plan/role/scope
- edge-api forwards connect/storage intake routes to intake-service
- edge-api enforces route class and exposure class

Forbidden:
- edge-api performing reviewed-data admission itself
- edge-api deciding import validity beyond gateway-level checks
- edge-api exposing raw upstream payloads

intake-service remains the owner of admission meaning.

---

## 26. Required internal sections of the implementation

Any implementation of intake-service must have clearly separated internal sections or modules for:

1. request/submission admission
2. scope and entitlement validation
3. source identity and source-profile resolution
4. schema and reviewed-boundary validation
5. normalization and reviewed dataset construction
6. import manifest generation
7. dataset persistence and supersession handling
8. intake-state retrieval
9. audit/event emission
10. response shaping

These may be implemented as modules or classes later, but they must remain conceptually separated.

---

## 27. Forbidden implementation shortcuts

The following are always forbidden:

1. admitting raw input directly to engine-core without reviewed-data boundary
2. inferring source profile from weak hints when ambiguity remains material
3. overwriting reviewed dataset versions in place
4. exposing raw file/row payloads to member routes by default
5. mixing intake-state routes with diagnostic routes
6. using storage existence as proof of successful admission
7. skipping manifest creation
8. embedding Layer 1 or Layer 2 logic in intake handlers
9. letting UI cache become canonical intake state
10. treating new media classes as existing source profiles without explicit profiling

---

## 28. Validation requirements

intake-service is not complete unless the following are testable:

1. submission admission by class
2. tenant/workspace scope enforcement
3. source-profile resolution
4. reviewed-boundary validation
5. manifest creation
6. reviewed dataset identity creation
7. supersession and refresh behavior
8. member-safe intake-state projection
9. admin-safe richer intake review projection
10. no raw payload leakage to member routes
11. audit event emission
12. lineage and traceability anchors

---

## 29. Examples

### Example A — valid
A workspace uploads a governed file for Meta social conversion.
intake-service:
- validates workspace scope
- resolves source profile
- validates structure
- normalizes into reviewed dataset
- writes import manifest
- returns member-safe intake success summary

Valid.

### Example B — valid
A connector refresh brings updated Google Search data for the same scope and time window.
intake-service:
- creates new submission
- creates new reviewed dataset version
- marks older reviewed dataset as superseded in the same group
- preserves lineage

Valid.

### Example C — invalid
A member uploads CSV and the service immediately runs diagnostics and returns overview bundle.

Invalid because intake-service is not result-service or engine-core.

### Example D — invalid
A marketplace export file is admitted without source-profile resolution and later treated as generic social traffic data.

Invalid because source identity was not preserved at intake.

### Example E — invalid
UI route shows raw uploaded rows from storage directly as member-safe intake state.

Invalid because raw storage is not member-safe intake product truth by default.

---

## 30. Final enforcement rules

These rules are absolute unless superseded by approved governance:

1. intake-service is the upstream admission and reviewed-data boundary owner
2. no input may become analytical truth without reviewed-data admission
3. source identity and source profile must be preserved before downstream use
4. every admitted reviewed dataset must have manifest, identity, and lineage
5. intake-service must not emit Layer 1 or Layer 2 business truth
6. intake-service must preserve secrecy and scope boundaries strictly
7. intake-service must preserve history and supersession of datasets
8. intake-service must fail closed on ambiguity
9. intake-service must not expose raw payloads to member routes by default
10. if the system cannot explain how an input became a reviewed dataset, that dataset is not governed

## 31. Final sentence

intake-service is correct only when every downstream analysis can point to one governed reviewed dataset, one preserved source identity, and one explicit admission path instead of a messy pile of uploaded bytes that happened to get through.