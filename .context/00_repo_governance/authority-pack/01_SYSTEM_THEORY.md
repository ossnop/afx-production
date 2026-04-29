Title: SYSTEM THEORY
Authority level: L0_THEORY
Scope: foundational theory for diagnostic truth, causal interpretation, family ownership, lane logic, universal KPI, reconciliation, signatures, confidence, and claim rights across the MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: defining what the system fundamentally is, what kinds of truth are allowed, what kinds of interpretation are allowed, and what the system is and is not allowed to mean
Not used for: repo path binding, implementation claims, runtime activation proof, validator path claims, CI claims, or file-location truth
Last updated: [fill date]

# 01_SYSTEM_THEORY

## 1. Purpose

This file defines the foundational theory of the MarSci diagnostic system.

Its job is to freeze the conceptual truth of the system before implementation is judged.
It answers questions such as:
- what the system fundamentally is
- what counts as truth
- what counts as signal
- what counts as diagnosis
- what counts as claim
- how KPI should be interpreted in a causal system
- how universal KPI relates to family ownership
- how lane logic, formula logic, statistical logic, and signature logic must be understood at theory level

This file is not allowed to make implementation claims.
It may define system meaning, but it may not assert that repo code already satisfies that meaning.

## 2. System identity

MarSci is a governed diagnostic system.

It is not:
- a generic dashboard
- a KPI wall
- a freeform explainer
- a black-box optimizer
- a formula library pretending to be runtime truth
- a public-safe simplifier that deletes unresolved ambiguity
- a silent recommender that upgrades confidence without evidence rights

MarSci is a bounded, layered, causal reading system whose purpose is to transform observed data into governed interpretation.

The system is meant to produce:
- truth-owned KPI meaning
- bounded diagnosis
- explicit uncertainty
- governed action direction
- claim-safe output
- audit-safe evidence structure

The system is not meant to turn every metric movement into final certainty.

## 3. Core theoretical stance

The system is based on the idea that KPI movement is a downstream expression of upstream mechanics.

This means:
- KPI is not root cause by default
- metrics must be interpreted through causal position
- interpretation must preserve upstream and downstream relationships
- confidence must be limited by evidence quality and unresolved ambiguity
- diagnosis rights and claim rights are not the same thing

A valid reading does not begin from “metric down = root cause found”.
A valid reading begins from controlled truth ownership, controlled context, and controlled interpretation rights.

## 4. Canonical family model

The canonical family set is exactly 5 families:

1. paid_media
2. owned_earned_measurement
3. brand_commerce_crm
4. marketplace_commerce
5. app_product_lifecycle

No authority file may define fewer than these five families in frozen form.
No authority file may silently merge one family into another.
No authority file may treat one family as optional unless that choice is explicitly declared as scope-limited and not system-wide truth.

The five-family model is not decorative taxonomy.
It is a theory-level truth ownership model.

This means:
- every KPI interpretation must be grounded in one family before it may participate in cross-family reconciliation
- the same KPI concept may behave differently by family
- family meaning is not a UI grouping convenience; it is a truth-boundary mechanism

## 5. Canonical lane model

The canonical lane set is:

- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

These lane names are canonical truth surfaces.
They may be translated in meaning by family context, but they may not be renamed as active truth.

Examples:
- creative may mean ad asset logic in paid_media
- creative may mean merchandising or offer framing in brand_commerce_crm
- placement may mean inventory surface in paid_media
- placement may mean channel/referrer context in owned_earned_measurement
- auction may be central in paid_media and marketplace_commerce
- measurement may qualify trust in any family

The lane identity remains stable while family meaning may shift.

Measurement is controlled as an overlay or trust-qualification layer by default.
It does not automatically become the primary causal lane simply because instrumentation is weak.

## 6. Canonical causal model

The default causal reading rule is:

Creative -> Signal -> Audience -> Placement -> Auction -> Funnel -> KPI

This rule does not mean every run must pass through every lane equally.
It means KPI is treated as a downstream expression and should not be read as a self-sufficient root cause.

A second theoretical layer exists for trust qualification:

Measurement and attribution may qualify whether a reading is strong, weak, partial, degraded, or blocked.

Measurement and attribution do not automatically replace the primary lane of causality.
They qualify trust.
They do not erase family-local or lane-local causal structure by default.

## 7. Truth ownership theory

Truth must be owned before it is calculated.

Ownership is not one thing.
Truth ownership has multiple dimensions:

- family ownership
- lane ownership
- KPI class ownership
- formula ownership
- support/dependency ownership
- measurement qualification
- reconciliation boundary ownership

A KPI is not runtime truth merely because a number exists.
A KPI becomes governed truth only after the system knows:
- which family owns it
- which lane owns or qualifies it
- what KPI class it belongs to
- whether its formula is admissible
- whether support requirements are met
- whether trust conditions allow interpretation

Cross-family or cross-lane reading is not raw truth by default.
It belongs to reconciliation or qualification only when explicitly allowed.

## 8. Universal KPI theory

Universal KPI is a semantic layer, not a shortcut around truth ownership.

Universal KPI means:
a KPI concept may exist above source names, connector names, and platform-specific labels.

Examples of universal KPI concepts include:
- cost-like spend
- clicks
- impressions
- conversions
- revenue
- retention
- engagement
- progression rates
- efficiency ratios
- quality-like intermediate signals

But universal KPI is not executable truth by itself.

A universal KPI becomes runtime-admissible only after binding to:
- family_owner
- lane_owner or lane_candidates
- KPI class
- formula grammar
- dependency/support requirements
- denominator semantics
- trust qualification
- claim rights

Therefore:
- universal KPI means semantic portability
- universal KPI does not mean unrestricted runtime portability
- universal KPI does not cancel family-local meaning
- universal KPI does not authorize cross-family comparison without reconciliation rights

## 9. KPI class theory

The system must preserve KPI class separation.

At theory level, the core KPI classes are:

- raw_truth
- direct_derived
- support_gated_derived
- reconciliation_only

These classes are not formatting choices.
They are truth-rights classes.

raw_truth:
- source-owned metric under valid ownership and context
- does not depend on formula derivation for existence

direct_derived:
- valid derivation from admissible numerator/denominator and supporting context
- may be computed only under allowed formula grammar

support_gated_derived:
- derivation whose meaning depends on additional support conditions
- absence of support does not authorize guessing

reconciliation_only:
- output admissible only in reconciliation context
- not allowed to act as local truth simply because it is mathematically possible

Theory rule:
no implementation is allowed to collapse these classes into one flat metric layer without losing truth rights.

## 10. Formula theory

Formula is not truth by itself.
Formula is an admissibility-governed transformation.

A formula becomes valid only when:
- the correct family context is known
- the correct lane context is known
- numerator semantics are valid
- denominator semantics are valid
- units are compatible
- dependencies exist
- support conditions are satisfied where required
- zero-denominator behavior is governed
- trust qualification does not block the interpretation being attempted

Formula existence on paper does not create runtime truth.
Formula libraries are design authority.
Runtime formula admissibility is a governed act.

## 11. Signature theory

A signature is not a metric.
A signature is not merely a pattern label.
A signature is a bounded condition expression that compresses governed evidence into a controlled diagnostic meaning.

A valid signature must be composed from:
- family context
- lane context
- KPI state
- formula state
- support/trust state
- ambiguity/contradiction state
- confidence band
- inspect-first direction
- claim limits if relevant

Signature is therefore downstream of governed interpretation.
It is not a shortcut around truth ownership, lane logic, formula logic, or uncertainty.

A signature may help action or review prioritization.
It may not silently overwrite unresolved ambiguity.

## 12. Statistical theory

Statistical calculations are interpretive aids.
They are not self-justifying truth.

Theoretical statistical layer may include:
- mean
- median
- standard deviation
- coefficient of variation
- percent change
- rolling mean / rolling median
- z-score or equivalent deviation logic
- anomaly bands
- persistence windows
- volatility logic
- baseline deviation logic

But statistical calculations must remain subordinate to:
- truth ownership
- family context
- lane context
- KPI class
- formula admissibility
- trust qualification
- confidence ceilings

A strong deviation score does not prove causal root by itself.
A statistically unusual move still requires governed interpretation.

## 13. Threshold theory

Thresholds are not universal truth by default.
A threshold must be understood as scoped interpretive control.

A threshold is valid only when it is attached to:
- explicit family scope
- explicit lane scope
- explicit KPI or artifact scope
- explicit rationale
- explicit effect on warning / block / confidence / action / claim

A threshold without scope is not theory-safe.
A threshold without consequence is not audit-safe.

## 14. Signal theory

Signal is not identical to metric.
Signal means evidence that meaningfully indicates a state change inside the causal chain.

Signal may appear in different forms:
- engagement quality
- click quality
- intent density
- traffic quality
- funnel continuity
- placement behavior
- auction pressure
- volatility behavior
- measurement trust degradation

A signal may strengthen or weaken interpretation.
Signal alone does not bypass ownership, class, or formula rules.

## 15. Diagnosis theory

Diagnosis is a bounded interpretation that links:
- observed KPI movement
- probable mechanism
- causal location in the chain
- sufficiency or insufficiency of evidence
- unresolved ambiguity
- contradiction state
- inspect-first path

Diagnosis is not:
- a metric label
- a formula output
- a public-safe slogan
- a final claim by default

Diagnosis rights are broader than claim rights but narrower than freeform explanation rights.

## 16. Claim theory

A claim is any statement that upgrades interpretation into asserted certainty, final readiness, external truth, or final action confidence.

Claim rights are stricter than diagnosis rights.

A system may have:
- valid source truth
- valid formula
- bounded diagnosis
- useful inspect-first direction

while still being forbidden to issue:
- final certainty
- final causation claim
- final readiness claim
- final external-safe conclusion

Therefore:
claim is not the default end state of diagnosis.
Claim is a restricted right earned only under stronger evidence conditions.

## 17. Ambiguity theory

Ambiguity is not noise to be hidden.
Ambiguity is a first-class theoretical object.

Ambiguity exists when:
- multiple lanes remain plausible
- multiple family interpretations remain alive
- support evidence is incomplete
- measurement trust prevents clean ranking
- two or more mechanisms remain materially possible

Allowed behavior:
- preserve ambiguity
- rank candidates
- lower confidence
- specify what evidence would break the tie

Forbidden behavior:
- collapsing ambiguity into certainty for convenience
- hiding ambiguity inside confident wording
- deleting ambiguity at public-safe layer when material meaning is lost

## 18. Contradiction theory

Contradiction means evidence pieces support materially different explanations.

Required behavior:
- contradiction must remain visible
- contradiction must block confidence upgrade
- contradiction must block claim upgrade when unresolved
- contradiction must survive downstream until resolved or explicitly accepted as unresolved

Contradiction is not failure of the system.
Hiding contradiction is failure of the system.

## 19. Reconciliation theory

Reconciliation is a bounded cross-scope activity.

Allowed reconciliation types:
- cross-lane comparison
- cross-family comparison
- trust-qualified alignment or mismatch reading
- reconciliation-only formula use where explicitly allowed

Forbidden reconciliation behavior:
- erasing family-local truth
- erasing lane-local truth
- upgrading confidence because multiple weak outputs were aggregated
- pretending reconciliation is raw truth
- letting reconciliation overwrite local unresolved states

Reconciliation is downstream of local truth, not upstream of it.

## 20. Confidence theory

Confidence is bounded and evidence-dependent.
Confidence is not a style choice and not a cosmetic score.

Confidence must be limited by:
- truth completeness
- mechanics consistency
- support completeness
- trust quality
- ambiguity
- contradiction
- measurement weakness
- readiness ceilings
- claim ceilings

A later stage may lower confidence.
A later stage may increase confidence only if it adds legitimate new evidence or tighter decision basis.
Rendering or public-safe packaging may never increase confidence.

## 21. Public-safe and IP-safe theory

Public-safe or Lite-safe output is a downgraded surface, not a new truth layer.

Allowed behavior:
- simplify wording
- hide protected mechanics
- expose high-level safe conditions
- preserve caution

Forbidden behavior:
- deleting material unresolved states
- deleting contradiction
- upgrading confidence during simplification
- implying final truth where only bounded diagnosis exists
- exposing protected IP triggers/mechanics where forbidden

Public-safe output must remain subordinate to diagnostic truth.

## 22. System-wide non-goals

The system is not trying to be:
- a passive report generator
- a metric vanity dashboard
- an unconstrained AI analyst
- a black-box decision engine
- a universal formula activation engine
- a public-safe simplifier that removes hard truth
- a claim engine that upgrades evidence rights automatically

## 23. Foundational theory rules

The following are non-negotiable theory rules:

- KPI is downstream, not root cause by default
- truth ownership precedes derivation
- universal KPI is semantic, not automatically operational
- family-local interpretation precedes cross-family reconciliation
- lane-local interpretation precedes cross-lane reconciliation
- measurement qualifies trust by default; it is not automatically the primary causal lane
- formula existence does not equal runtime admissibility
- signature is downstream of governed meaning
- statistics support interpretation; they do not replace it
- uncertainty is first-class output
- ambiguity and contradiction must survive until honestly resolved
- diagnosis rights and claim rights must remain separate

## 24. Final theoretical statement

MarSci is a governed causal interpretation system operating across 5 families, canonical lane logic, universal KPI semantics, class-controlled derivation, trust-qualified interpretation, and bounded claim rights.

It succeeds theoretically only when:
- truth is owned before use
- KPI is interpreted through causal structure
- universal KPI is bound before runtime use
- formulas and statistics remain subordinate to governed meaning
- ambiguity and contradiction are preserved honestly
- signatures remain bounded
- claims never exceed evidence rights