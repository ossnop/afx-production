Title: SYSTEM METHOD
Authority level: L0_METHOD
Scope: executable diagnostic method for truth ownership, universal KPI binding, formula admissibility, statistical interpretation, reconciliation, signature formation, confidence control, and claim control across the 5-family MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: deciding how the system is allowed to classify, bind, derive, block, compare, interpret, reconcile, prioritize, and downgrade outputs
Not used for: repo path binding, implementation file claims, CI status claims, runtime activation proof, or final UI wording
Last updated: [fill date]

# 02_SYSTEM_METHOD

## 1. Purpose

This file defines the system method of MarSci.

If `01_SYSTEM_THEORY.md` defines what the system fundamentally means,
this file defines how the system is allowed to operate.

Its purpose is to make the system auditable and fail-closed by defining:
- the order of reasoning
- the admissibility rules
- the classification rules
- the dependency and support rules
- the formula method
- the statistics and threshold method
- the ambiguity and contradiction method
- the cross-lane and cross-family method
- the signature method
- the confidence and claim method

This file is not allowed to make implementation-location claims.
It defines method, not repo truth.

## 2. Global method principle

The MarSci method is layered and governed.

The system may not:
- jump directly from metric observation to root-cause claim
- derive before ownership is known
- reconcile before local truth exists
- claim before confidence and readiness rights are earned

The correct method is always:

1. establish scope
2. establish ownership
3. establish admissibility
4. establish evidence state
5. establish interpretation
6. establish reconciliation if allowed
7. establish action/readiness only after bounded diagnosis exists
8. establish claim rights only after all higher gates are satisfied

Any implementation that breaks this order is method-drifted even if it produces neat outputs.

## 3. Canonical family method

The system operates across exactly 5 families:

- paid_media
- owned_earned_measurement
- brand_commerce_crm
- marketplace_commerce
- app_product_lifecycle

Method rule:
every runtime reading must first bind to one family before it may proceed.

This means:
- no KPI may be treated as family-free runtime truth
- no formula may silently cross families
- no threshold may silently cross families
- no lane interpretation may ignore family translation
- no reconciliation may be treated as local truth by default

If family cannot be determined with sufficient authority,
the system must block or downgrade, not guess.

## 4. Universal KPI method

Universal KPI is a semantic layer, not a permission layer.

The correct method for universal KPI is:

Step 1:
normalize source/platform names into universal semantic candidates

Step 2:
test candidate against family ownership

Step 3:
test candidate against lane ownership or lane candidate set

Step 4:
classify candidate into KPI class

Step 5:
test formula, dependency, and support admissibility if derivation is involved

Step 6:
test measurement/trust qualification if interpretation depends on trust conditions

Step 7:
only then admit the KPI into runtime interpretation

Hard rule:
universal KPI may exist semantically before family binding,
but it may not become runtime-admissible before family binding.

## 5. Method of classification

Every KPI or diagnostic object must be classified into a controlled layer.
The system may not treat all outputs as one flat metric layer.

Canonical KPI classes:
- raw_truth
- direct_derived
- support_gated_derived
- reconciliation_only

Additional output layers:
- diagnosis
- unresolved_register
- contradiction_register
- review_path
- signature
- claim

Method rule:
A system object must not move from one layer to another silently.

Examples:
- a raw metric may not silently become diagnosis
- a reconciliation-only result may not silently become local truth
- a diagnosis may not silently become claim
- a signature may not silently become certainty

## 6. Truth ownership method

Truth ownership must be established before interpretation.

The system must explicitly bind:
- family_owner
- lane_owner or lane_candidates
- KPI class
- formula_ref where applicable
- dependency set
- support-required set
- trust qualification state

If one of these is missing and required for interpretation,
the output must be blocked or unresolved.

The system must fail closed on ownership errors such as:
- unknown family_owner
- cross-family overwrite without reconciliation rights
- missing lane_owner where lane-local interpretation is required
- silent branch-to-lane substitution
- reconciliation being treated as raw truth

## 7. Lane method

Canonical lanes are:
- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

The method of lane handling is:

1. identify lane_owner where governed
2. preserve lane_candidates when multiple lanes remain plausible
3. rank candidate plausibility if possible
4. apply family translation without renaming canonical lanes
5. activate measurement as trust overlay when required
6. block or downgrade if lane resolution remains unsafe

Forbidden method:
- renaming canonical lanes for convenience
- silently collapsing lane candidates
- treating measurement as primary by default
- using branch-local wording as hidden truth anchor

## 8. Source normalization method

Before any semantic reading, the system must normalize:
- source names
- entity keys
- unit context
- currency context
- date/time fields
- granularity
- event names
- identifier variants

Normalization may standardize.
Normalization may not invent missing truth.

Normalization must preserve:
- source provenance
- original source names where needed for traceability
- unit/currency context
- ambiguity where two source names do not cleanly collapse

## 9. Formula admissibility method

A formula is admissible only when all of the following are valid:

- formula_ref exists
- numerator is valid in current family/lane context
- denominator is valid in current family/lane context
- dependency set is complete
- support-required set is complete where applicable
- unit semantics are compatible
- denominator handling is governed
- trust qualification does not block the attempted use
- the resulting KPI class is allowed in the target stage

The system must not use formula existence as runtime activation proof.

The correct result of missing formula prerequisites is:
- blocked
- unresolved
- downgraded
but never guessed

## 10. Dependency and support method

Dependencies and support metrics are not optional metadata.
They are part of method truth.

Dependency method:
- a derived output is invalid if required dependencies are missing
- dependency presence must be tested in the correct truth domain
- dependency presence must respect family and lane context

Support method:
- support_gated_derived outputs need support metrics explicitly declared and present
- missing support cannot be silently converted into low confidence and still admitted as if valid
- support absence must produce blocked or unresolved state depending on authority

Dependency borrowing across wrong family/lane boundaries is forbidden.

## 11. Zero-denominator and invalid-context method

A denominator problem is not just a math exception.
It is an admissibility problem.

Required handling:
- if denominator is zero and no allowed handling exists -> block
- if denominator is zero but an authority-approved fallback exists -> apply that fallback explicitly
- if denominator semantics are wrong for the family/lane context -> block
- if unit context is incompatible -> block
- if the required support state is absent -> block or unresolved, not substitute

Invalid-context handling must be explicit and auditable.

## 12. Statistical calculation method

Statistical calculations are allowed only after truth admissibility is established.

The statistical layer may include:
- mean
- median
- sd
- coefficient_of_variation
- percent_change
- rolling_mean
- rolling_median
- deviation scoring such as z-score or equivalent
- anomaly bands
- persistence windows
- volatility classification

The correct method order is:

1. confirm the KPI is admissible
2. confirm the baseline context is valid
3. confirm the time window and granularity are valid
4. compute descriptive or deviation statistics
5. interpret them under family/lane/trust context
6. downgrade if trust is weak
7. block claim upgrade if contradiction or ambiguity remains

Statistical movement alone is not diagnosis.
Statistical strength alone is not claim right.

## 13. Threshold method

Thresholds are scoped interpretive controls.
They are not free-floating numbers.

A threshold is valid only if it declares:
- threshold_id
- applies_to
- family_scope
- lane_scope
- operator
- value or band
- rationale
- consequence

Consequences may include:
- warning
- block
- confidence downgrade
- review-path escalation
- claim cap

A threshold without scope is invalid.
A threshold without consequence is invalid.
A threshold may never silently override theory.

## 14. Baseline, anomaly, and persistence method

The system must distinguish:
- baseline deviation
- one-off anomaly
- sustained drift
- cyclical or seasonal movement
- noise around stable state

The correct method is:
- determine the valid baseline context
- compute deviation against that context
- assess persistence window
- determine whether movement is transient, stable, or escalating
- keep trust/measurement qualification attached

An anomaly cannot become root cause by method alone.
It is only an interpretive signal that must still be placed inside the causal chain.

## 15. Ambiguity method

Ambiguity must be preserved explicitly when multiple plausible explanations remain.

Allowed ambiguity behaviors:
- rank candidates
- keep multiple candidates live
- lower confidence
- produce inspect-first path
- block claim upgrade

Forbidden ambiguity behaviors:
- collapsing ambiguity into certainty
- hiding ambiguity behind single-lane or single-family output
- translating ambiguity into a neat signature without unresolved markers

If ambiguity remains material, the output must say so.

## 16. Contradiction method

Contradiction means evidence pieces point to materially different explanations.

Required contradiction behavior:
- contradiction must remain visible
- confidence must not be upgraded while contradiction remains unresolved
- claim rights must be blocked or capped
- downstream layers must inherit contradiction unless it is actually resolved

Contradiction cannot be removed for the sake of cleaner packaging.

## 17. Cross-lane method

Cross-lane reading is allowed only after lane-local meaning exists.

Required rules:
- establish lane-local truth first
- preserve lane candidates
- keep family translation explicit
- measurement may qualify trust but not silently replace the lane hierarchy
- cross-lane comparison may qualify, rank, or reconcile
- cross-lane comparison may not erase lane-local truth

Cross-lane reading without established lane-local substrate is invalid.

## 18. Cross-family method

Cross-family reading is allowed only after family-local truth exists.

Required rules:
- family-local truth comes first
- cross-family logic is reconciliation, not local truth
- reconciliation may align or compare
- reconciliation may not overwrite family-owned outputs
- confidence may not be upgraded through aggregation alone
- contradiction across families must remain visible

Cross-family reading without local family truth is invalid.

## 19. Reconciliation-only method

reconciliation_only outputs are method-restricted objects.

They may:
- support cross-family comparison
- support cross-lane comparison
- support bounded synthesis

They may not:
- become local truth by default
- bypass local evidence limits
- override unresolved local ambiguity
- act as claim basis by themselves unless explicitly allowed by higher authority

## 20. Signature method

A signature may only be formed when bounded diagnosis already exists.

Required inputs to signature formation:
- family context
- lane context
- KPI state
- formula/derivation state
- trust qualification state
- ambiguity state
- contradiction state
- confidence band
- review-path or inspect-first direction

A signature must not:
- overwrite unresolved state
- hide contradiction
- create certainty not earned by evidence
- function as a shortcut around diagnosis

Signature is interpretive packaging, not epistemic promotion.

## 21. Confidence method

Confidence is bounded and evidence-weighted.

Confidence must be constructed from factors such as:
- completeness
- mechanics consistency
- source trust
- support completeness
- lane/family coherence
- contradiction
- ambiguity
- measurement weakness
- readiness constraints

Required method rule:
confidence may decrease downstream freely,
but it may increase only if the downstream stage adds real evidence or tighter decision basis.

Public-safe rendering may not increase confidence.

## 22. Readiness method

Readiness is not formula completion.
Readiness is the right to advance interpretation or action under controlled conditions.

Readiness may exist at multiple layers:
- data readiness
- truth readiness
- derivation readiness
- diagnosis readiness
- action readiness
- claim readiness

The system must not confuse these layers.

For example:
- a derived KPI may be formula-ready but not diagnosis-ready
- a diagnosis may be action-useful but not claim-safe
- an output may be public-safe but not technically final

## 23. Claim method

Claim rights are stricter than diagnosis rights.

A claim may be emitted only when:
- ownership is valid
- derivation is valid
- support is valid
- trust qualification allows the claim
- ambiguity is sufficiently controlled
- contradiction is sufficiently controlled
- confidence ceiling permits it
- readiness ceiling permits it

If any of these are not satisfied, the correct result is:
- downgrade
- block
- unresolved
but never silent upgrade

## 24. Review-path method

When final certainty is not admissible,
the system should still produce controlled next-step direction.

Review-path outputs may include:
- inspect-first lane
- inspect-first KPI set
- missing evidence list
- conflict-resolution path
- downgrade notice

Review-path is not a disguised claim.
It is a bounded continuation method.

## 25. Public-safe and IP-safe method

Public-safe or Lite-safe packaging may:
- simplify language
- hide proprietary mechanics
- present safe condition names
- reduce method exposure

Public-safe or Lite-safe packaging may not:
- remove material unresolved states
- remove contradiction
- upgrade confidence
- imply final truth where only bounded diagnosis exists

IP-safe behavior and public-safe behavior must remain subordinate to diagnostic truth.

## 26. Method of failure

The system must fail closed when one of the following occurs:
- invalid ownership
- invalid lane/family boundary crossing
- missing dependency
- missing support for support-gated derivation
- zero denominator without allowed handling
- incompatible unit context
- threshold without scope
- contradiction unresolved at claim layer
- ambiguity unresolved at claim layer
- trust qualification too weak for intended claim
- public-safe packaging would hide material risk

Fail-closed means:
do not guess,
do not silently downgrade into fake certainty,
do not promote design-only logic into runtime truth.

## 27. Method integrity rules

These are non-negotiable:

- no shortcut from KPI symptom to claim
- no formula promotion from design-only to runtime-active by existence alone
- no cross-family overwrite before reconciliation rights
- no cross-lane overwrite before lane-local truth
- no signature before bounded diagnosis
- no threshold use without scope
- no statistics use without admissibility
- no public-safe simplification that removes material unresolved meaning
- no hidden ambiguity collapse
- no hidden contradiction deletion

## 28. Final method statement

The MarSci method is valid only when the system:
- binds truth before interpretation
- binds universal KPI before runtime use
- derives only under admissible formula grammar
- applies statistics only after truth admissibility
- uses thresholds only with scope and consequence
- preserves ambiguity and contradiction honestly
- reconciles only after local truth exists
- emits signatures only after bounded diagnosis
- caps claims according to evidence rights

Any implementation or authority file that breaks this order is method-drifted even if its outputs appear complete.