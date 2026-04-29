# 03_L1_TO_L2_HANDOFF_CONTRACT.md
Status: authoritative Layer 1 to Layer 2 handoff contract  
Scope: repository-wide contract for transferring governed Layer 1 truth into Layer 2 decision services without mutating upstream truth or weakening secrecy, tenancy, or claim boundaries  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Canonical path rule

This file is the canonical path for the Layer 1 to Layer 2 handoff contract.

Rules:
1. `.context/04_contracts/03_L1_TO_L2_HANDOFF_CONTRACT.md` is the canonical authority path
2. `.context/04_contracts/04_L1_TO_L2_HANDOFF_CONTRACT.md` must be treated as legacy duplicate once references are migrated
3. no implementation, agent instruction, or validation file may reference both as active authorities
4. after migration, `04_L1_TO_L2_HANDOFF_CONTRACT.md` should be removed or replaced by an explicit deprecation stub that points to this file only

This rule exists to eliminate duplicate-authority drift.

---

## 1. Governing sentence

Layer 2 may consume governed Layer 1 truth.
Layer 2 may not redefine, rewrite, or impersonate Layer 1 truth.

The L1 -> L2 handoff exists to transfer immutable diagnostic truth, boundary context, and provenance into downstream decision services.
It does not exist to smuggle raw storage, internal runtime fragments, or unofficial convenience fields across the layer boundary.

If a downstream consumer cannot point to a governed Layer 1 source artifact with stable identity, the handoff is invalid.

---

## 2. Why this file exists

This contract exists to prevent the most dangerous cross-layer failures:

- Layer 2 reading raw reviewed rows and bypassing Layer 1
- Layer 2 using public/member page payloads as analytical inputs
- Layer 2 mutating Layer 1 signature, severity, or confidence fields
- Layer 2 inventing decision inputs that are not traceable to persisted Layer 1 truth
- mixed ownership between result-service and decision-service
- decision logic being hidden in pages because no formal handoff exists
- upstream/downstream drift when versions or artifact identities are not pinned
- overclaiming decision outputs based on weak or partial diagnostic inputs
- internal full artifacts leaking into customer exposure because no protected handoff boundary was defined
- replay, audit, and determinism failing because the handoff was implicit

This file is the canonical answer to:
- what Layer 2 is allowed to consume from Layer 1
- what Layer 2 is forbidden to consume from Layer 1
- how Layer 1 truth must be referenced, versioned, and scoped
- how downstream decision services preserve upstream immutability
- what must be present for a handoff to be considered valid

---

## 3. Contract purpose

The purpose of the L1 -> L2 handoff is to provide Layer 2 with:

1. a stable identity for the source Layer 1 result
2. a stable snapshot or reference to governed Layer 1 artifacts
3. a stable summary of Layer 1 claims
4. a stable summary of Layer 1 trust, coverage, and limitations
5. provenance and version anchors
6. enough structured context for Layer 2 to decide:
   - whether decisioning is allowed
   - what kind of decisioning is allowed
   - what must remain locked, downgraded, or withheld

This contract does not provide:
- raw storage truth
- raw connector truth
- direct Stage 01–08B internals as canonical handoff inputs
- direct UI payloads as input truth
- full enterprise finance truth
- permission to make decision claims without Layer 2 readiness checks

---

## 4. Contract parties

## 4.1 Upstream truth owner

The source of truth for Layer 1 remains:

- engine-core through Stage 10 for governed Layer 1 output production
- Layer 1 result persistence for durable result truth

Layer 1 truth ownership is not transferred by handoff.

## 4.2 Handoff assembly owner

The canonical handoff assembly must be produced only by approved protected components, such as:
- results-core internal adapters
- result-service internal retrieval/adaptation layer
- equivalent protected handoff builders explicitly approved later

The member UI is never a handoff assembler.
edge-api is never the business-truth handoff owner.
A page response is never the canonical handoff object.

## 4.3 Downstream consumers

The only approved consumers of this handoff are:
- decision-service
- decision-worker
- approved Layer 2 protected helpers such as decision-core or scenario-core through those services

No direct consumer outside approved Layer 2 protected zones is allowed.

---

## 5. Canonical handoff law

A valid Layer 2 decision process must begin from governed Layer 1 truth, not from convenience inputs.

Therefore:

Layer 2 must consume:
- persisted Layer 1 artifacts or protected references to them
- analysis records and governed Layer 1 metadata
- separately approved Layer 2 contextual inputs such as spend history, budget history, and outcome-supporting context

Layer 2 must not consume from Layer 1 handoff:
- raw reviewed rows as decision truth
- raw connector payloads
- page HTML / frontend state
- public-safe projections as analytical inputs
- unofficial debug payloads
- reconstructed pseudo-bundles assembled in UI code
- unversioned ad hoc dictionaries

---

## 6. Canonical handoff object

Every valid handoff must be representable as one protected contract object with the following sections:

1. handoff header
2. scope and identity
3. source Layer 1 references
4. source Layer 1 claim snapshot
5. source Layer 1 boundary and trust snapshot
6. provenance and version anchors
7. allowed downstream decision posture
8. forbidden downstream mutation rules
9. validation status

The repository may serialize this object in code-specific forms later, but conceptually every handoff must contain those sections.

---

## 7. Handoff header

Every handoff must include:

- `handoff_contract_name`
- `handoff_contract_version`
- `handoff_id`
- `generated_at`
- `generated_by_service`
- `generated_by_component`
- `source_layer = layer_1`
- `target_layer = layer_2`

Rules:
- `handoff_contract_version` is mandatory
- `handoff_id` must be stable for the specific generated handoff instance
- a handoff without version is invalid
- a handoff without generator identity is invalid

Purpose:
- traceability
- replay support
- contract evolution safety
- downstream version-aware behavior

---

## 8. Scope and identity section

Every handoff must include tenant/workspace/result identity.

Mandatory fields:

- `tenant_id`
- `workspace_id`
- `source_result_id`
- `source_run_id`
- `source_analysis_record_id` if available
- `source_family`
- `source_scope_key`
- `source_time_window`
- `source_entity_scope_summary`

Rules:
- `tenant_id` and `workspace_id` are mandatory
- Layer 2 may not accept a handoff missing tenant/workspace scope
- a handoff may not aggregate across workspaces or tenants unless a later enterprise rule explicitly allows it
- `source_family` must align with current active runtime family rules
- `source_time_window` must be explicit enough to make replay and comparison meaningful

Purpose:
- multi-tenancy safety
- route/service scope enforcement
- downstream history and decision correlation
- auditability

---

## 9. Source Layer 1 references

This section defines what exact Layer 1 artifacts the handoff may reference.

## 9.1 Required reference set

At minimum, a valid handoff must be able to identify these Layer 1 artifacts:

- `overview_bundle_ref`
- `general_dashboard_bundle_ref`
- `diagnostic_review_bundle_ref`
- `evidence_context_bundle_ref`
- `dashboard_summary_bundle_ref`
- `analysis_record_ref`

If a specific implementation stores embedded immutable snapshots instead of IDs only, those snapshots must still preserve their source refs and source versions.

## 9.2 Conditionally allowed reference set

The following may be included for protected internal use where explicitly approved:

- `internal_full_bundle_ref`
- `readiness_expression_ref`
- `public_safe_projection_ref` as reference metadata only, never as decision truth input

Rules:
- `internal_full_bundle_ref` may be consumed only within PROTECTED Layer 2 zones
- `public_safe_projection_ref` may never be treated as decisioning truth
- public-safe or member-safe rendered objects are not substitutes for protected source artifacts

## 9.3 Reference integrity rule

Every ref must resolve to:
- one persisted upstream artifact
- in the same tenant/workspace scope
- with a stable version anchor

If any ref resolves ambiguously or cross-scope, the handoff is invalid.

---

## 10. Source Layer 1 claim snapshot

Layer 2 needs a stable snapshot of what Layer 1 actually claimed.

Mandatory claim snapshot fields:

- `signature_label`
- `primary_condition_summary`
- `severity_band`
- `urgency_band`
- `confidence_band`
- `inspect_first`
- `action_now`
- `predictive_note`
- `hero_kpi_chain`
- `likely_pattern`
- `rca_summary`
- `optimization_direction_summary`

Rules:
- these fields are copied or snapped from governed Layer 1 truth
- Layer 2 may interpret them, but may not alter them in upstream storage
- if Layer 2 needs to disagree, it must emit a downstream interpretation note, not rewrite the source claim

Purpose:
- make Layer 2 traceable to the exact Layer 1 diagnosis it builds on
- prevent downstream rewriting of the diagnosis
- support explainability and audit

---

## 11. Source Layer 1 boundary and trust snapshot

Layer 2 must know not only what Layer 1 claimed, but how strong and limited the claim was.

Mandatory boundary/trust fields:

- `coverage_summary`
- `trust_summary`
- `freshness_summary`
- `history_support`
- `measurement_health`
- `attribution_clarity`
- `coverage_and_quality_summary`
- `contradiction_summary` if available in safe structured form
- `ambiguity_summary` if available in safe structured form
- `excluded_scope_summary` if available

Rules:
- these fields are boundary inputs, not optional decorations
- Layer 2 must use them to determine whether it can make stronger downstream claims
- absence of trust/boundary fields is not permission to assume strength

Purpose:
- protect against overclaiming
- enforce decision-readiness gating
- preserve Layer 1 limits as downstream inputs

---

## 12. Provenance and version anchors

Every handoff must include provenance sufficient for audit, replay, and deterministic interpretation.

Mandatory provenance fields:

- `source_result_version`
- `source_bundle_versions`
- `source_analysis_record_version`
- `source_engine_version` or equivalent run-version anchor
- `source_contract_versions`
- `source_generated_at`
- `source_persisted_at` if available
- `handoff_generated_at`
- `handoff_builder_version`

Rules:
- Layer 2 must know exactly which upstream versions it consumed
- a handoff that cannot pin upstream versions is invalid for controlled decisioning
- future schema evolution must not silently reinterpret old handoffs

Purpose:
- deterministic replay
- audit durability
- regression investigation
- scenario/version explainability

---

## 13. Allowed downstream decision posture

Layer 1 does not decide Layer 2 outputs, but it does constrain them.

The handoff must include an explicit downstream decision posture section with values such as:

- `l2_directional_decision_allowed`
- `l2_quantified_recommendation_allowed`
- `l2_scenario_comparison_allowed`
- `l2_export_recommendation_allowed`
- `l2_block_reasons`
- `l2_downgrade_reasons`

Important rule:
These are not the final business output.
They are gating posture signals derived from the handoff.
The final decision still belongs to Layer 2 services.

Purpose:
- distinguish “diagnostic truth exists” from “decision truth is allowed”
- avoid fake quantified recommendations
- support explicit downgrade states

---

## 14. Forbidden downstream mutation rules

The handoff must explicitly preserve these no-mutation rules:

Layer 2 may not mutate:
- `signature_label`
- `primary_condition_summary`
- `severity_band`
- `urgency_band`
- `confidence_band`
- `hero_kpi_chain`
- `overview_bundle`
- `general_dashboard_bundle`
- `diagnostic_review_bundle`
- `evidence_context_bundle`
- source analysis record contents

If Layer 2 emits a stronger or narrower interpretation, it must do so in:
- Layer 2 decision artifacts
- Layer 2 trace summaries
- explicit downstream fields only

Forbidden behaviors:
- back-editing Layer 1 bundles
- overwriting source confidence with decision confidence
- rewriting upstream narrative so downstream logic looks cleaner
- replacing diagnostic meaning with decision meaning

---

## 15. What Layer 2 is allowed to consume through this contract

Approved Layer 2 consumers may use the handoff to:
- understand the current diagnostic condition
- understand trust and limitation boundaries
- align scenario posture with diagnostic state
- decide whether quantified recommendation is allowed
- align decision explanation with upstream diagnosis
- preserve source refs in decision artifacts
- correlate decision outputs with result history

Layer 2 may combine the handoff with:
- spend history
- budget history
- outcome-supporting context
- approved scenario inputs
- approved schedule or timing context
- approved workspace/plan constraints

But those additional inputs are not part of Layer 1 truth.
They are Layer 2 contextual inputs and must remain distinguishable.

---

## 16. What Layer 2 is forbidden to consume through this contract

Forbidden as L1 handoff inputs:

1. raw reviewed storage rows as decision truth
2. raw upload payloads
3. raw platform API payloads
4. frontend state objects
5. public-safe projection artifacts as analytical input
6. member page response payloads as canonical input
7. internal debug payloads without contract identity
8. unversioned ad hoc bundle copies
9. unsupported guessed fields
10. any upstream field that was never part of governed Layer 1 output or approved analysis record

If a decision process depends on any of the above, it is not a valid governed Layer 2 process.

---

## 17. Handoff secrecy class

At rest:
- PROTECTED

In transit between protected services:
- PROTECTED

Standard member exposure:
- forbidden

Standard public exposure:
- forbidden

Admin/internal review:
- only through explicit admin/internal review contracts if later required

Rules:
- the handoff object itself is not a member-facing artifact
- even if some embedded fields are member-safe when separately projected, the handoff as a whole remains PROTECTED
- the handoff may contain internal refs or boundary summaries that must not be casually exposed

---

## 18. Handoff storage and delivery model

A valid handoff may be:
1. assembled on demand from persisted Layer 1 artifacts
2. persisted as a protected handoff record
3. snapshotted for replay/audit where policy allows

In all cases:
- tenant/workspace scope must be preserved
- version anchors must be preserved
- retention/deletion policy must apply
- audit hooks must exist where decision generation is triggered

The handoff may never be delivered:
- as a page payload to member/public routes
- as an export artifact by default
- as a debug dump in logs

---

## 19. Canonical failure states

The contract must support structured failure states.

Minimum canonical handoff failures:

- `L1_HANDOFF_SOURCE_NOT_FOUND`
- `L1_HANDOFF_SCOPE_MISMATCH`
- `L1_HANDOFF_VERSION_MISSING`
- `L1_HANDOFF_REQUIRED_ARTIFACT_MISSING`
- `L1_HANDOFF_ANALYSIS_RECORD_MISSING`
- `L1_HANDOFF_PUBLIC_PROJECTION_NOT_ALLOWED`
- `L1_HANDOFF_INTERNAL_ARTIFACT_UNSAFE`
- `L1_HANDOFF_MUTATION_ATTEMPT`
- `L1_HANDOFF_READINESS_POSTURE_INVALID`
- `L1_HANDOFF_UNSUPPORTED_SOURCE_FAMILY`

Rules:
- failure must be explicit
- fail closed
- do not fabricate defaults
- do not silently drop missing required upstream pieces and continue as if full truth exists

---

## 20. Decision-readiness interaction

This handoff is necessary but not sufficient for full Layer 2.

The existence of a valid handoff does not automatically authorize:
- quantified recommendation
- scenario comparison
- budget percentage recommendation
- exportable decision brief

Those require:
- Layer 2 contextual inputs
- Layer 2 readiness checks
- plan and role checks
- route/export checks

A valid handoff says:
“Layer 2 may begin from governed truth.”
It does not say:
“Layer 2 may claim everything.”

---

## 21. Contract validation requirements

A handoff is valid only if all of the following are true:

1. `tenant_id` exists
2. `workspace_id` exists
3. `source_result_id` exists
4. all required Layer 1 artifact refs exist
5. all refs resolve within the same tenant/workspace scope
6. source versions are pinned
7. source claim snapshot is complete
8. boundary/trust snapshot is complete enough for downstream gating
9. no forbidden artifact types were substituted
10. handoff secrecy class remains PROTECTED
11. no mutation of source artifacts occurred
12. the handoff can be audited and replayed

If any of these fail, Layer 2 must not proceed as if the handoff were valid.

---

## 22. Determinism and replay requirements

The handoff must support replay-safe decisioning.

That means:
- the source Layer 1 identity must be pinned
- the source versions must be pinned
- the handoff contract version must be pinned
- the handoff generation point must be pinned
- downstream decision jobs must store the handoff identity they consumed

Future replay should be able to answer:
- which Layer 1 result was consumed
- which version of each artifact was consumed
- which handoff version was used
- which decision artifact was produced from it

If that cannot be answered, the handoff is not enterprise-grade.

---

## 23. Audit requirements

Every Layer 2 job or retrieval that depends on a handoff must be auditable.

At minimum audit must support:
- who requested or triggered decision processing
- which source result_id was consumed
- which workspace/tenant was in scope
- which handoff version was used
- whether the request succeeded, downgraded, or failed
- whether exportable decision artifacts were later generated

Audit logs do not replace the handoff.
The handoff does not replace audit logs.
Both are required for enterprise traceability.

---

## 24. Contract examples

### Example A — valid

Source:
- persisted Layer 1 result set exists
- Overview, General Dashboard, Diagnostic Review, Evidence & Context, dashboard summary, and analysis record all exist
- versions are pinned
- trust/coverage summaries are present
- handoff is assembled in result-service internal adapter
- decision-service consumes it and generates a Budget Decision Brief

Why valid:
- upstream truth is governed
- downstream truth is traceable
- no mutation occurs
- readiness can be evaluated correctly

### Example B — invalid

Source:
- member page JSON from Overview route
- frontend passes this object to a decision endpoint

Why invalid:
- page response is not the canonical handoff
- member projection is not sufficient protected input truth
- trust, version, and internal refs may be missing or reduced

### Example C — invalid

Source:
- decision-service reads reviewed storage directly because the result-service is not ready yet

Why invalid:
- Layer 1 boundary is bypassed
- the system no longer has one active analytical truth path

### Example D — invalid

Source:
- decision-service consumes internal_full_bundle and then edits `signature_label` in upstream persisted storage to simplify explanation

Why invalid:
- upstream mutation
- ownership theft
- audit/replay corruption

---

## 25. Ownership summary

Source truth owner:
- engine-core Stage 10 + Layer 1 result persistence

Handoff assembly owner:
- protected results-core / result-service internal adapter layer

Downstream consuming owners:
- decision-service
- decision-worker

Non-owners:
- member-app
- public-web
- admin-web page code
- edge-api as business owner
- export-service
- notification-service
- scheduler-service

These services may interact with decision artifacts later, but they do not own or assemble the canonical L1 -> L2 handoff unless explicitly approved.

---

## 26. Forbidden shortcuts

The following are always forbidden:

1. using member-safe route payloads as handoff truth
2. using raw reviewed rows as decision truth
3. using public-safe projections as decision truth
4. omitting trust/coverage inputs and still emitting quantified recommendations
5. mutating upstream Layer 1 artifacts
6. hiding missing upstream artifacts behind default values
7. creating a parallel unofficial handoff format in UI code
8. creating an unversioned “temporary” handoff dictionary
9. embedding the handoff directly into member page contracts
10. treating a handoff success as automatic permission for full Layer 2 claims

---

## 27. Final enforcement rules

These rules are absolute unless superseded by approved governance:

1. Layer 2 begins from governed Layer 1 truth only
2. the handoff object is PROTECTED
3. the handoff must preserve tenant/workspace scope
4. the handoff must preserve source identity and version anchors
5. the handoff must include claim snapshot and trust/boundary snapshot
6. downstream services may consume upstream truth but may not mutate it
7. public/member route payloads are not canonical handoff inputs
8. raw reviewed storage is not canonical handoff truth
9. a valid handoff is necessary but not sufficient for quantified decisioning
10. any ambiguity in handoff identity, scope, version, or source integrity blocks the decision flow

## 28. Final sentence

Layer 2 is only trustworthy when every decision can point back to a governed, immutable, version-pinned Layer 1 truth source without ambiguity, mutation, or convenience shortcuts.