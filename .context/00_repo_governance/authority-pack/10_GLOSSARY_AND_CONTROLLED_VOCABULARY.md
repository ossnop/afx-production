Title: GLOSSARY AND CONTROLLED VOCABULARY
Authority level: L0_VOCABULARY
Scope: canonical terminology, controlled vocabulary, canonical family names, canonical lane names, KPI class vocabulary, block-reason vocabulary, artifact vocabulary, signature-safe naming rules, and forbidden synonym rules for the MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: enforcing consistent terminology across authority files, runtime outputs, validators, tests, reports, signatures, and public-safe surfaces
Not used for: repo path binding, implementation proof, or replacing stage-specific semantic authority
Last updated: [fill date]

# 10_GLOSSARY_AND_CONTROLLED_VOCABULARY

## 1. Purpose

This file defines the controlled vocabulary of MarSci.

Its purpose is to:
- stop semantic drift caused by loose wording
- stop false equivalence caused by synonyms
- stop authority conflicts caused by inconsistent labels
- force runtime, validators, tests, and reports to speak the same language
- protect family, lane, class, formula, signature, confidence, and claim meanings from silent mutation

This file is not a style guide.
It is a controlled vocabulary authority.

## 2. Vocabulary rule

If a term is controlled here,
it must be used consistently across:
- authority files
- stage specs
- runtime outputs
- validators
- tests
- reports
- public-safe outputs where allowed
- signature-safe outputs where allowed

No implementation, test, or report may introduce an alternative synonym that changes meaning silently.

## 3. Canonical families

The only canonical family names are:

- paid_media
- owned_earned_measurement
- brand_commerce_crm
- marketplace_commerce
- app_product_lifecycle

Rules:
- these names are system truth
- no frozen authority file may omit one silently
- no report may alias one to another as if equivalent
- family translation may change interpretation, not family identity

Forbidden substitutions:
- “media” when meaning `paid_media` unless clearly informal and non-authoritative
- “measurement” when meaning `owned_earned_measurement` unless the scope is explicit
- “CRM” when meaning `brand_commerce_crm` unless clearly scoped as short-form explanation
- “marketplace” when meaning `marketplace_commerce` unless clearly scoped as short-form explanation
- “app” when meaning `app_product_lifecycle` unless clearly scoped as short-form explanation

## 4. Canonical lanes

The only canonical lane names are:

- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

Rules:
- these are the runtime truth lane names
- family translation may change what a lane means in context
- family translation may not rename the lane itself
- aliases may exist only as explanation, not as runtime truth

Important note:
`measurement` is a canonical lane surface,
but its normal system role is trust qualification / overlay by default.
This does not remove it from the canonical lane vocabulary.

Forbidden lane substitutions when used as active truth:
- “measurement overlay” as a replacement lane token
- “targeting” as a replacement for `audience`
- “creative hook” as a replacement for `creative`
- “traffic” as a replacement for `signal`
- “inventory” as a replacement for `placement`
- “bid system” as a replacement for `auction`
- “conversion step” as a replacement for `funnel`

These may be explanatory phrases.
They may not replace canonical lane tokens.

## 5. Canonical KPI classes

The only canonical KPI classes are:

- raw_truth
- direct_derived
- support_gated_derived
- reconciliation_only

Definitions:

raw_truth
- source-owned metric admissible without formula derivation

direct_derived
- derived metric admissible under valid formula grammar and valid context

support_gated_derived
- derived metric admissible only when required support/dependency conditions are satisfied

reconciliation_only
- metric or derived result admissible only in reconciliation context, not as local truth by default

Rules:
- no runtime class alias may silently replace these in frozen authority
- no report may collapse these into one generic metric bucket
- no test may use stale class aliases without marking them as legacy/reference-only

Forbidden class substitutions:
- raw_truth_kpi
- direct_derived_kpi
- support_gated_derived_kpi
- constraint_metric
- measurement_overlay_metric
when used as live canonical class names

Legacy or migration references may mention them only as prior defects, not as current truth.

## 6. Canonical output layers

The following output-layer terms are controlled:

- truth
- diagnosis
- unresolved_register
- contradiction_register
- review_path
- signature
- claim
- reconciliation

Rules:
- these are not interchangeable
- a diagnosis is not a claim
- a signature is not a claim
- reconciliation is not local truth
- review_path is not certainty
- unresolved_register is not optional metadata

## 7. Canonical status names

The allowed audit/acceptance verdict names are:

- PASS
- DRIFT
- FAKE_PASS
- NOT_ACTIVE
- NOT_IMPLEMENTED
- FAIL
- UNKNOWN
- WEAK_ASSURANCE

Additional runtime or object-level states may include:
- BLOCKED
- UNRESOLVED
- WARNING
- OK
- REFERENCE_ONLY
- DESIGN_ONLY

Rules:
- do not invent casual verdicts in place of the allowed acceptance set
- do not use marketing language instead of verdict language
- do not use ambiguous labels like “mostly okay” in place of a verdict

Forbidden verdict substitutions:
- ACTIVE_OK
- PARTIAL_PASS
- SOFT_PASS
- BASICALLY_DONE
- LOOKS_FINE
unless explicitly scoped as informal commentary and not as the official audit verdict

## 8. Canonical truth terms

truth
- source-owned or validly derived evidence under authority rules

owned truth
- truth whose family/lane/class/formula rights are valid and explicit

local truth
- truth that belongs to a family-local and lane-local context before reconciliation

runtime truth
- truth emitted through the actual intended active runtime path

design truth
- authority-level intended meaning not yet proven active in runtime

reference-only truth
- contextual or stylistic material that may inform but may not govern runtime diagnostics

Rules:
- do not confuse design truth with runtime truth
- do not confuse reference-only material with authority truth
- do not confuse local truth with reconciliation output

## 9. Canonical interpretation terms

signal
- observable evidence that indicates a state inside the causal chain

diagnosis
- bounded interpretation of cause, mechanism, effect, and uncertainty

review_path
- bounded next-step or inspect-first direction

signature
- bounded condition expression built from governed evidence and preserved uncertainty

claim
- externally assertive conclusion subject to stricter rights than diagnosis

reconciliation
- governed cross-lane or cross-family comparison that preserves local truth

overlay
- qualifying layer that modifies trust or interpretation without becoming primary by default

ambiguity
- multiple materially plausible explanations remain alive

contradiction
- evidence supports materially different explanations

readiness
- controlled right to advance interpretation or action, not final certainty by default

confidence
- bounded evidence-weighted certainty level subject to caps

## 10. Canonical formula terms

formula_id
- canonical formula identity

formula_ref
- authoritative formula reference used for admissibility

numerator
- top-side metric or component in a formula

denominator
- bottom-side metric or component in a formula

dependency_kpis
- metrics that must exist for derivation to be admissible

support_required
- additional support condition set required for support-gated derivation

invalid_context
- family/lane/unit/trust context where the formula may not be used

zero_denominator_handling
- governed behavior when denominator is zero or invalid

Rules:
- these terms must be used consistently
- no formula may be called “active” without formula_ref and admissibility rights
- no test may use formula completion as synonym for diagnosis readiness

## 11. Canonical statistical terms

Allowed controlled statistical terms include:
- mean
- median
- sd
- coefficient_of_variation
- percent_change
- rolling_mean
- rolling_median
- deviation_score
- anomaly_band
- persistence_window
- volatility_state
- baseline_context

Rules:
- these terms are statistical aids, not diagnostic verdicts
- no report may treat them as self-validating causal conclusions
- no threshold may be used without explicit scope

Forbidden statistical shortcuts:
- anomaly = root cause
- volatility = diagnosis
- percent change = severity
unless explicitly and correctly qualified by higher-layer method

## 12. Canonical threshold terms

threshold_id
- identifier of a controlled threshold rule

applies_to
- metric, artifact, or state under threshold control

family_scope
- the family scope where the threshold is valid

lane_scope
- the lane scope where the threshold is valid

operator
- comparison operator

warning_effect
- what warning state is triggered

block_effect
- what block state is triggered

confidence_effect
- how confidence is capped or downgraded

Rules:
- threshold terms must not be vague
- threshold meaning must always include scope and effect
- thresholds may not silently override theory or formula rights

## 13. Canonical ambiguity and contradiction terms

ambiguity_preserved
- boolean or equivalent state showing ambiguity has been intentionally kept visible

unresolved_ambiguity_declared
- explicit flag or state that ambiguity remains unresolved

contradiction_present
- contradiction exists in the evidence set

contradiction_preserved
- contradiction remains visible downstream

Rules:
- ambiguity and contradiction must not be hidden behind softer synonyms
- “mixed signals” is not a valid replacement in authoritative runtime logic unless explicitly mapped
- “low confidence” is not a valid replacement for preserved contradiction by itself

## 14. Canonical trust and measurement terms

measurement
- canonical lane surface and trust-qualification domain

overlay_active
- trust-qualification overlay is active

weak_instrumentation
- instrumentation quality weakness present

weak_attribution
- attribution weakness present

weak_event_completeness
- event completeness weakness present

stitching_classification_risk_present
- stitching/classification risk present

trust_qualification_level
- full, partial, or none

overlay_behavior
- how trust overlay modifies downstream interpretation

Rules:
- measurement may qualify trust
- measurement does not automatically become primary cause
- trust terms must remain visible if they materially cap interpretation

## 15. Canonical artifact terms

Canonical artifact names must be explicit and stage-bounded.
Examples of valid artifact naming style include:
- source_truth_artifact
- lineage_artifact
- anchor_quality_artifact
- ontology_resolution_artifact
- permitted_kpi_plan
- blocked_kpi_declarations
- ownership_resolution_notes
- lane_scope_artifact
- lane_assignment_candidates
- lane_priority_context
- measurement_overlay_context
- lane_resolution_notes

Rules:
- artifact names must be explicit enough to audit
- artifact names may not silently compress multiple meanings
- generic names like `output_data` or `final_info` are not authority-safe
- if an artifact is optional/subordinate, it must be stated as optional/subordinate explicitly

## 16. Safe signature names

Some signature names may be safe for higher-level or public-safe use if separately governed.
Examples of high-level safe names may include:
- Curiosity Trap
- Intent Dilution
- Creative Fatigue
- Placement Drift
- Audience Drift
- Funnel Leak
- Traffic Quality
- Volatility Pattern

Rules:
- safe names must not expose protected internal trigger logic
- safe names must not pretend to be the full technical signature if they are downgraded
- safe names must not be used to erase contradiction or ambiguity

## 17. Forbidden synonym behavior

The following substitutions are forbidden when they change authority meaning:

- KPI = root cause
- formula exists = runtime active
- diagnosis = claim
- signature = certainty
- reconciliation = local truth
- measurement = default primary cause
- public-safe summary = full technical truth
- action direction = readiness earned
- review_path = final answer
- low confidence = contradiction resolved

Any wording that causes one of these meaning collapses is invalid.

## 18. Naming rules

The following naming rules are mandatory:

- preserve canonical family names
- preserve canonical lane names
- preserve canonical KPI class names
- preserve canonical verdict names
- preserve canonical artifact names where frozen
- label downgraded outputs as downgraded when needed
- label reference-only material as reference-only
- label design-only material as design-only
- label optional/subordinate artifacts as optional/subordinate explicitly

## 19. Alias rule

Aliases may exist only for explanation or user-friendly communication.

Alias behavior rules:
- alias may not replace canonical runtime truth token
- alias must not enter validators/tests as if canonical
- alias must not silently rewrite audit meaning
- alias must be explicitly governed where used

## 20. Vocabulary drift rule

Vocabulary drift exists when:
- two files use different tokens for the same controlled concept
- one file uses a softer synonym that deletes a boundary
- runtime and validator use different class names
- report and repo use different contract names
- public-safe output uses a name that upgrades certainty or deletes unresolved meaning

Vocabulary drift is not harmless.
It is an authority problem.

## 21. Final rule

A valid MarSci vocabulary system is one in which:
- every controlled term means one thing
- every runtime/test/report surface uses the same governed terms
- no synonym silently changes truth rights
- no alias silently changes family, lane, class, formula, signature, confidence, or claim meaning

This file succeeds only when it prevents semantic drift caused by language itself.