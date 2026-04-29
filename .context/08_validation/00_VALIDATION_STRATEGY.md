# 00_VALIDATION_STRATEGY.md
Status: authoritative validation strategy  
Scope: repository-wide validation philosophy, validation layers, release-gate alignment, evidence requirements, failure classes, and the canonical order in which work must be checked before it is considered complete or releasable  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, release owners, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

Nothing in this repository is considered correct because:
- it compiles
- it runs
- a page renders
- a test passes
- a JSON shape exists
- a service returns something plausible

Work is complete only when it passes the validation layers relevant to its actual blast radius.

Validation in this repository must prove all of the following where relevant:
- ownership is correct
- phase fit is correct
- secrecy placement is correct
- contract shape is correct
- route/service mapping is correct
- data semantics are correct
- readiness behavior is correct
- history/lineage behavior is correct
- release and rollback posture are correct

If any one of these remains unknown, the work is not validated.

---

## 1. Why this file exists

This file exists to prevent the most common enterprise failures:

- accepting “runs fine” as proof of correctness
- validating only code and not boundaries
- validating only schemas and not semantics
- validating only routes and not secrecy
- validating only pages and not service ownership
- validating only current output and not history/replay behavior
- validating only one layer while another layer drifted
- shipping features that technically work but violate phase, plan, or route boundaries
- passing CI while architectural truth is still wrong
- treating validation as optional documentation instead of system control

This file is the canonical answer to:
- what validation means in this repo
- which validation layers exist
- what evidence each layer requires
- what counts as pass vs fail vs blocked
- how validation interacts with release readiness
- what order validation should follow

---

## 2. Core validation law

Validation is not one test suite.
Validation is a stack.

Every meaningful change must be validated through the layers that can be affected by that change.

Canonical validation stack:

1. authority and phase validation
2. ownership and architecture validation
3. secrecy and exposure validation
4. contract validation
5. service and route validation
6. data semantics validation
7. history/lineage/replay validation
8. state/error behavior validation
9. release/cutover/rollback validation

A change may pass lower layers and still fail higher layers.
Example:
- a contract may be syntactically valid
- but still fail secrecy placement or route ownership validation

---

## 3. Validation goals

The repository uses validation to achieve five goals:

### 3.1 correctness
The system behaves as governed.

### 3.2 consistency
The same concept means the same thing across files, services, and routes.

### 3.3 safety
The system does not leak truth to the wrong audience or surface.

### 3.4 traceability
Outputs can be traced back to sources, runs, and versions.

### 3.5 release fitness
The change is safe to deploy, cut over, or hold back.

Validation is not only about finding bugs.
It is about proving the system stayed inside its intended story.

---

## 4. What validation is not

Validation is not:
- ad hoc inspection
- “looks fine to me”
- UI-only smoke check
- one golden screenshot
- one unit test
- one schema validator
- one CI green badge
- free-form intuition from an agent

This repository explicitly rejects the idea that code correctness alone equals system correctness.

---

## 5. Canonical validation layers

The repository recognizes these validation layers.

### 5.1 authority validation
Checks whether the change is allowed by active phase, scope, and locked context.

### 5.2 architecture validation
Checks ownership, layer separation, route/service boundaries, and deploy-plane fit.

### 5.3 secrecy validation
Checks exposure class, placement class, and projection safety.

### 5.4 contract validation
Checks contract families, versioning, field semantics, and route compatibility.

### 5.5 service validation
Checks service scope, inputs, outputs, and forbidden behaviors.

### 5.6 app and route validation
Checks route ownership, route guards, route-safe states, and app-surface alignment.

### 5.7 data validation
Checks semantic correctness of profiles, KPI statuses, formula validity, readiness gates, and history comparability.

### 5.8 lineage and replay validation
Checks history identity, compare retrieval, supersession, replay anchors, and determinism.

### 5.9 release validation
Checks deploy bundle, cutover, rollback, and release-gate completeness.

All meaningful work must map to one or more of these layers.

---

## 6. Validation unit classes

Validation must operate on explicit units.

Canonical validation units:

- file
- contract family
- service
- route
- dataset class
- run/result/decision object
- deploy bundle
- release candidate

Rule:
A validation statement must name its unit.
“System is valid” is not a meaningful validation claim unless the unit and scope are explicit.

---

## 7. Validation evidence law

A validation result is not valid without evidence.

Every validation pass or fail must be supportable by one or more of:

- locked context reference
- code path reference
- route map reference
- contract family reference
- data model reference
- result/history/replay reference
- test or validator output
- explicit reasoning over governed rules

Evidence may be textual, structural, or executable.
But it may not be hand-wavy.

---

## 8. Canonical validation outcomes

Validation results must use this controlled vocabulary:

- `PASS`
- `FAIL`
- `BLOCKED`
- `NOT_APPLICABLE`
- `DEFERRED_BY_PHASE`

Definitions:

### `PASS`
The validation unit meets all relevant rules for this validation layer.

### `FAIL`
The validation unit violates one or more relevant rules.

### `BLOCKED`
Validation cannot be completed because required evidence, context, or implementation is missing.

### `NOT_APPLICABLE`
This validation layer does not apply to the unit.

### `DEFERRED_BY_PHASE`
The validation topic is architecturally recognized but intentionally not active in the current phase.

Rule:
Do not use vague results like:
- maybe
- mostly fine
- partial pass
- probably okay

If nuance is needed, place it in evidence notes, not in the outcome label.

---

## 9. Validation severity classes

Validation findings must also carry severity when relevant.

Approved severity classes:

- `low`
- `medium`
- `high`
- `critical`

Guidance:
- `critical` means release-blocking or boundary-breaking
- `high` means significant drift or unsafe behavior
- `medium` means real issue with bounded blast radius
- `low` means minor but real inconsistency or risk

Severity does not replace outcome.
A `FAIL` still needs severity.

---

## 10. Validation order

Validation must follow this order where relevant:

1. authority / phase
2. ownership / architecture
3. secrecy / exposure
4. contract
5. service
6. app / route
7. data semantics
8. history / replay
9. release gates

Why:
- there is no point validating route behavior if the route is not allowed in phase
- there is no point validating contract detail if ownership is wrong
- there is no point validating release readiness if core secrecy or data semantics are failing

---

## 11. Authority and phase validation

This layer checks whether the work is allowed at all.

Questions:
- is the work in scope for the active phase
- does it violate current layer lock
- is it trying to activate Layer 3
- is it widening Layer 2 beyond approved posture
- is it contradicting repo mission or active phase files

Typical fail examples:
- runtime Layer 3 feature added in current phase
- board package runtime behavior introduced early
- enterprise-plane logic activated in an active bundle

If this layer fails, downstream validation should usually stop.

---

## 12. Ownership and architecture validation

This layer checks whether the change belongs to the right owner and layer.

Questions:
- does the file/service/route still belong to the correct owner
- did the change create duplicate truth ownership
- did one route gain two competing primary contracts
- did one service begin owning another layer’s truth
- does the change fit its bundle and plane

Typical fail examples:
- edge-api computing Layer 2 recommendation
- result-service returning Layer 2 artifacts
- member route reading admin-safe payload
- one file touching two planes without explicit coordinated release story

---

## 13. Secrecy and exposure validation

This layer checks whether data and artifacts are in the right secrecy class and exposure projection.

Questions:
- is the artifact stored in the correct secrecy zone
- is the route exposing the right audience-safe projection
- are protected subtrees leaking into member/public routes
- are admin-safe contracts distinct from member-safe contracts
- are export-safe projections bounded correctly

Typical fail examples:
- protected trace embedded in member payload
- admin route reusing member contract with hidden extra fields
- raw intake payload exposed through member setup view

---

## 14. Contract validation

This layer checks whether contracts remain governed.

Questions:
- is contract family approved
- does route match contract family
- is versioning explicit
- are fields semantically correct
- are state/error contracts using governed grammar
- are fallback states valid for the route

Typical fail examples:
- ad hoc route-specific contract invented in handler code
- Layer 2 field inserted into Layer 1 contract
- denied/locked/not_ready meanings mixed together
- field labels claiming one meaning while data semantics represent another

---

## 15. Service validation

This layer checks whether service behavior stays inside service spec.

Questions:
- does service use only approved upstream truth
- does service emit only approved output families
- does it preserve forbidden boundaries
- does it obey history/replay/secrecy behavior
- does it fail closed on ambiguity where required

Typical fail examples:
- intake-service performs diagnostics
- result-service recomputes Stage 10
- decision-worker becomes member-facing owner
- edge-api becomes business truth owner

---

## 16. App and route validation

This layer checks whether the app surface matches route governance.

Questions:
- does route class match audience class
- does route owner match service owner
- are route guards correct
- do route-safe states map correctly
- does namespace still align to layer meaning
- is the route trying to smuggle another layer’s truth

Typical fail examples:
- `/diagnostics/*` surfacing decision recommendation
- member route consuming admin contract
- route lock using denial semantics
- page code inferring business state from missing fields

---

## 17. Data semantics validation

This layer checks whether data meaning is governed.

Questions:
- does source profile exist and match the input
- does capability mapping make semantic sense
- do KPI statuses align with data truth
- are formulas valid for source profile and outcome model
- do readiness gates match evidence strength
- do lane states and signature inputs follow governed construction
- is temporal comparison valid

Typical fail examples:
- unsupported metric treated as zero
- message-start treated as sale
- ROI-style formula built from weak value truth without caveat
- signature created directly from raw KPI delta
- 7D-only comparison used for structural claim

---

## 18. History, lineage, and replay validation

This layer checks system memory.

Questions:
- does object identity exist
- are run/result/decision links explicit
- does latest-preferred differ correctly from latest-created
- are compare sets governed
- are supersession relations explicit
- can replay or audit recover the source truth path

Typical fail examples:
- recompute overwrites historical result in place
- compare baseline chosen by nearest timestamp
- no lineage from decision back to source result
- result history stored but not indexable

---

## 19. State and error validation

This layer checks whether route-safe states and internal errors remain coherent.

Questions:
- are denied, locked, not_ready, downgraded, withheld, and failed used correctly
- do services map internal errors consistently
- does route-safe state carry reason and action summary
- are blocked or downgraded conditions explicit instead of hidden
- is UI prevented from inferring semantics from absence

Typical fail examples:
- access denial rendered as upsell lock
- internal persistence failure shown as not_ready
- downgraded artifact missing removed-claims summary
- debug subtree leaking protected internal error data

---

## 20. Release and deploy validation

This layer checks whether the change is actually releasable.

Questions:
- which deploy bundle owns this change
- is release class explicit
- do required bundle gates pass
- is cutover needed
- is rollback posture clear
- is phase fit satisfied
- does coordinated multi-bundle release need explicit ordering

Typical fail examples:
- code has no deploy bundle
- route activated before contract/service/boundary gates exist
- bundle coupling hidden as single-bundle release
- rollback impossible because old/new contract compatibility was ignored

---

## 21. Validation by change class

Different change classes require different validation depth.

### governance-only change
Minimum layers:
- authority
- consistency with existing context
- doc link/reference coherence

### contract change
Minimum layers:
- authority
- ownership
- secrecy
- contract
- route/service fit
- validation matrix update if required

### service change
Minimum layers:
- authority
- ownership
- secrecy
- contract
- service
- app/route
- history/replay if relevant
- release

### data-model or formula change
Minimum layers:
- authority
- ownership
- data semantics
- history/replay if relevant
- service/contract fit if outputs are affected
- release

### route change
Minimum layers:
- authority
- ownership
- secrecy
- contract
- route/app
- plan/role/entitlement fit
- release

### deploy/release change
Minimum layers:
- authority
- deploy bundle fit
- cutover/rollback
- release gates
- secrecy and route fit if exposure changes

---

## 22. Validation gate strategy

Validation must happen in two modes:

### 22.1 design-time validation
Before or while implementing:
- does the design fit governed context
- does the spec align with ownership and secrecy
- is the route/contract/service model correct

### 22.2 runtime/release validation
After implementation:
- do actual artifacts and behaviors match the design
- do routes and services emit what the context says
- do tests and validators prove the critical boundaries

The repository must use both.
Design-time alone is too weak.
Runtime alone is too late.

---

## 23. Validation evidence classes

Validation evidence should be categorized.

Approved evidence classes:

- `authority_evidence`
- `structure_evidence`
- `contract_evidence`
- `route_evidence`
- `service_evidence`
- `data_evidence`
- `history_evidence`
- `validator_output`
- `test_output`
- `release_evidence`

Each validation record should identify which evidence class supports the result.

---

## 24. Validation failure classes

Failures should also be classified by why they failed.

Approved failure classes:

- `phase_violation`
- `ownership_violation`
- `secrecy_violation`
- `contract_violation`
- `route_violation`
- `service_violation`
- `data_semantic_violation`
- `history_lineage_violation`
- `state_grammar_violation`
- `release_gate_violation`
- `missing_authority`
- `missing_evidence`
- `implementation_gap`

This keeps failures analyzable instead of being one generic bucket.

---

## 25. Blocking rules

Validation must block progress in the following cases:

1. active phase violation
2. duplicate truth ownership
3. secrecy leak
4. invalid contract family or route mismatch
5. data semantics that can materially corrupt diagnosis or decisioning
6. broken history/lineage on canonical objects
7. release change with no rollback posture
8. missing required authority file for claimed implementation
9. hidden Layer 2/3 leakage into earlier layers
10. inability to produce evidence for claimed pass

These are not “nice to fix later.”
They are stop conditions.

---

## 26. Minimum evidence for PASS

A `PASS` claim is valid only when the validation record can state:

- validation unit
- validation layer
- applied rule or authority reference
- evidence used
- outcome
- severity if failed
- notes if caveats remain

A simple statement like “validated” is not enough.

---

## 27. Validation and agent roles

Validation responsibilities split by agent role.

### repo-governor
Primary validation focus:
- phase
- ownership
- architecture
- deploy fit
- cutover need
- route/service truth ownership

### enterprise-boundary-auditor
Primary validation focus:
- secrecy
- exposure
- plan/role/audience fit
- route-safe state correctness
- export and admin/member/public boundary integrity

### implementation-builder
Primary validation focus:
- implementation against locked spec
- contract correctness
- service behavior correctness
- history/lineage handling
- validator/test evidence generation

No single agent should claim total validation alone unless all relevant layers are explicitly covered.

---

## 28. Validation and CI

CI is one validation delivery mechanism, not the whole validation strategy.

CI should eventually enforce:
- context pack validity
- contract validity
- secrecy boundary checks
- route-to-contract checks
- service ownership checks
- data semantic validators where automatable
- replay/lineage checks where automatable
- release-gate checks where automatable

But some validations remain review-backed:
- semantic correctness
- phase intention
- architecture drift detection
- release story coherence

Rule:
CI green does not cancel review-backed validation.

---

## 29. Validation and examples

Examples are not proof by themselves, but they are valid support material.

Good examples help validate:
- naming consistency
- expected contract shape
- secrecy placement
- compare-set semantics
- route-state grammar

Examples do not replace:
- validators
- lineage evidence
- service behavior evidence
- deploy gate evidence

---

## 30. Validation and deferred work

Some items are intentionally not active in current phase.
Those should be marked:
- `DEFERRED_BY_PHASE`

This is not the same as pass.
It means:
- recognized
- intentionally frozen
- not to be implemented or validated as active runtime behavior now

Examples:
- Layer 3 active release
- finance-core runtime truth
- board package runtime generation

---

## 31. Examples

### Example A — valid
Change:
- new Layer 2 contract family implemented in protected/member contracts
Validation:
- authority pass
- ownership pass
- secrecy pass
- contract pass
- service pass
- release bundle fit pass

Valid because the relevant layers were checked.

### Example B — invalid
Change:
- decision-service route returns correct JSON shape
But:
- route family lives under `/diagnostics/*`

Fail:
- route violation
- ownership violation

Invalid even if schema and tests pass.

### Example C — blocked
Change:
- new KPI-derived metric added
But:
- source profile mapping and formula authority are not yet defined

Outcome:
- `BLOCKED`

Correct because missing authority prevents meaningful validation.

### Example D — deferred
Topic:
- enterprise board package route

Outcome:
- `DEFERRED_BY_PHASE`

Correct because current phase does not activate Layer 3 runtime.

### Example E — invalid
Change:
- member route hides protected debug tree in UI
Validation:
- secrecy violation

Invalid because payload exposure is wrong even if page rendering seems fine.

---

## 32. Forbidden validation shortcuts

The following are always forbidden:

1. claiming pass because “it renders”
2. claiming pass because “tests are green”
3. claiming pass without naming the validation unit
4. skipping secrecy validation because the route is internal-facing
5. skipping route validation because contract exists
6. skipping data semantic validation because formula computes
7. skipping release validation because bundle is small
8. using one generic “validated” label for all layers
9. allowing CI success to override architecture failure
10. validating only the changed file while ignoring its boundary dependencies

---

## 33. Required outputs of future validation files

This strategy file governs the detailed validation files that follow.

Those files must eventually provide:
- validation matrix by layer
- validation matrix by contract family
- secrecy validation matrix
- page truth validation
- cutover gate validation
- gap audit template

Each downstream validation file must align to this strategy and may not invent a conflicting validation philosophy.

---

## 34. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. validation is layered, not singular
2. no meaningful work is complete without evidence-backed validation
3. phase, ownership, secrecy, contract, service, route, data, history, and release checks must be applied where relevant
4. pass/fail/blocked/deferred outcomes must use controlled vocabulary
5. CI is necessary but not sufficient
6. semantic correctness matters as much as structural correctness
7. missing authority blocks validation
8. broken secrecy or ownership blocks release
9. validation must name the unit and the evidence
10. if a change cannot explain why it is safe, it is not validated

## 35. Final sentence

In this repository, validation is the system that proves the work stayed inside the story.
Without that proof, “working” is just another form of drift.