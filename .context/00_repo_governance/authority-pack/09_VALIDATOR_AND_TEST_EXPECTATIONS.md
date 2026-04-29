Title: VALIDATOR AND TEST EXPECTATIONS
Authority level: L0_VALIDATION
Scope: required validator behavior, required test behavior, required negative-path coverage, chain-proof expectations, fake-pass prevention expectations, and enterprise-tier validation discipline for the MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: deciding what validators and tests are required to prove structural correctness, decision correctness, runtime binding, chain continuity, confidence/claim control, and public-safe/IP-safe downgrade integrity
Not used for: repo path claims, stage semantics by itself, branding style, or UI design direction
Last updated: [fill date]

# 09_VALIDATOR_AND_TEST_EXPECTATIONS

## 1. Purpose

This file defines what validators and tests are expected to prove in MarSci.

Its purpose is to prevent fake confidence from:
- code presence alone
- validator presence alone
- happy-path-only tests
- CI presence alone
- structurally neat but semantically wrong outputs
- reports that overstate what was actually proven

This file answers:
- what validators must prove
- what tests must prove
- what kinds of negative paths are mandatory
- how structure proof differs from decision proof
- how runtime binding proof differs from chain proof
- how enterprise-tier validation differs from minimal smoke testing

## 2. Validation philosophy

MarSci validation must prove rights, not just existence.

This means:
- structure validators prove contract shape
- decision validators prove governed semantic behavior
- binding tests prove the real producing path
- chain tests prove cumulative continuity
- public-safe/IP-safe tests prove downgrade integrity
- reports must not claim stronger proof than these surfaces actually provide

The system must not treat “some tests passed” as equivalent to “the right thing was proven”.

## 3. Validator classes

The validation system should include distinct validator classes.

Canonical validator classes include:
- structure validators
- decision validators
- boundary validators
- formula/dependency validators
- chain validators
- confidence/claim validators
- public-safe/IP-safe validators
- governance/meta validators

Each validator class answers a different question.
No single validator class may be treated as proving all layers of truth.

## 4. Structure validator expectations

Structure validators must prove at minimum:
- required artifact presence
- required field presence
- controlled vocabulary compliance
- artifact shape compliance
- stage-local contract compliance
- forbidden-shape detection where relevant

Structure validators must not be treated as proving:
- semantic correctness
- correct admit/block decisions
- correct ambiguity handling
- correct contradiction handling
- correct claim gating
- correct runtime activation

A stage may pass structure validation and still fail the audit.

## 5. Decision validator expectations

Decision validators must prove at minimum:
- correct admit behavior
- correct block behavior
- correct unresolved behavior
- correct downgrade behavior
- correct class vocabulary use
- correct block reason vocabulary use
- correct ambiguity preservation
- correct contradiction preservation
- correct confidence ceiling behavior where relevant
- correct claim ceiling behavior where relevant

A decision validator is required whenever a stage makes governed semantic choices.
If a stage chooses but no decision validator exists,
the stage cannot be considered fully proven.

## 6. Boundary validator expectations

Boundary validators must prove:
- no silent family crossing
- no silent lane renaming
- no class collapse
- no unauthorized formula activation
- no unauthorized reconciliation overwrite
- no public-safe upgrade of truth rights
- no claim-right overreach

A boundary validator is especially important where:
- family binding exists
- lane binding exists
- formula gating exists
- reconciliation exists
- claim or public-safe outputs exist

## 7. Formula and dependency validator expectations

Formula/dependency validators must prove:
- formula_ref presence where required
- valid numerator/denominator structure
- dependency completeness
- support completeness
- zero-denominator handling compliance
- family/lane compatibility
- invalid-context blocking
- no silent support borrowing across wrong truth boundaries

It is not enough to prove that a formula can be computed.
Validators must prove that it is allowed to be computed.

## 8. Chain validator expectations

Chain validators must prove:
- adjacent handoff correctness
- required persistent objects survive downstream
- blocked reasons survive downstream
- ambiguity survives downstream
- contradiction survives downstream
- trust qualification survives downstream
- confidence ceiling survives downstream
- claim ceiling survives downstream

A chain validator must target the real chain, not an imagined or shadow chain.

## 9. Confidence and claim validator expectations

Confidence/claim validators must prove:
- confidence is not upgraded without authority
- contradiction caps confidence where required
- ambiguity caps confidence where required
- trust weakness caps confidence where required
- claim is blocked when diagnosis rights exceed claim rights
- public-safe packaging does not silently upgrade claim

These validators are especially important in later synthesis, downgrade, and claim-gate layers.

## 10. Public-safe and IP-safe validator expectations

Public-safe/IP-safe validators must prove:
- simplification does not remove material caution
- simplification does not hide contradiction where it changes meaning
- simplification does not hide ambiguity where it changes meaning
- public-safe language does not overclaim certainty
- protected IP logic is not exposed where forbidden
- downgraded naming remains truthful

A public-safe output that is simple but misleading must fail.

## 11. Governance/meta validator expectations

Governance/meta validators must prove:
- the correct artifact shape is being validated
- reports do not lie about what was changed or proven
- stale gates are not still present
- forbidden paths are not being used
- shadow runtime risk is not being ignored
- controlled vocabulary remains aligned
- final verdict language uses allowed statuses only

Governance/meta validators are not decorative.
They protect the audit from fake pass.

## 12. Test classes

The test system should include distinct test classes.

Canonical test classes include:
- stage runtime tests
- stage pipeline-binding tests
- local chain tests
- full integration tests
- negative-path tests
- boundary-break tests
- determinism tests
- regression tests
- downgrade/public-safe tests
- fake-pass prevention tests

Each class proves something different.
One class may not stand in for all the others.

## 13. Stage runtime test expectations

Stage runtime tests should prove:
- the stage can execute on valid input
- the stage emits required artifacts
- the stage preserves controlled vocabulary
- the stage behaves correctly for stage-local normal cases
- the stage behaves correctly for stage-local negative cases
- the stage is valid under edge conditions within its scope

Stage runtime tests do not by themselves prove:
- runtime binding
- chain activation
- end-to-end continuity

## 14. Pipeline-binding test expectations

Pipeline-binding tests should prove:
- the stage runtime home is callable
- the pipeline binder calls the correct runtime surface
- missing required upstream artifacts are rejected
- the emitted artifact shape is the one validators/tests expect
- artifact persistence works where required

Pipeline-binding tests are stronger than pure stage runtime tests.
They are still weaker than final chain proof.

## 15. Chain integration test expectations

Chain integration tests should prove:
- real upstream outputs feed real downstream inputs
- no synthetic final artifacts replace true upstream artifacts
- the intended chain path is the one actually being exercised
- cumulative truth and limits survive across the chain

A final chain proof must not be:
- skipped
- gated by stale flags
- downgraded to fixture-only proof
- marked pass while using `continue-on-error` behavior for the decisive proof surface

## 16. Determinism test expectations

Where determinism is expected, tests should prove:
- same input -> same output
- same input -> same status
- same input -> same block reason or admit path
- same input -> same controlled vocabulary use

If nondeterminism is legitimate, it must be explicitly scoped and documented.

## 17. Required negative-path categories

At minimum, the system should have negative-path coverage for:

Ownership failures
- unknown family ownership
- wrong family binding
- missing lane ownership where required
- illegal cross-family borrowing

Formula/dependency failures
- missing dependency
- missing support for support-gated derivation
- invalid denominator
- zero denominator without allowed fallback
- wrong formula class
- no formula_ref where required

Vocabulary and grammar failures
- illegal KPI class
- illegal block reason
- illegal lane token
- illegal status token
- illegal artifact shape

Chain failures
- missing upstream artifact
- stale gate still blocking final proof
- synthetic upstream substitute used in final integration
- persistent objects lost downstream

Trust and interpretation failures
- ambiguity hidden
- contradiction hidden
- measurement turned into primary lane by default
- confidence upgraded without rights
- claim emitted without readiness or evidence rights

Packaging failures
- public-safe wording deletes material caution
- IP-safe downgrade rewrites technical truth
- report claims stronger proof than repo truth

## 18. Required negative paths for universal KPI

Because MarSci uses universal KPI semantics, tests and validators must also prove:

- universal KPI candidate appears but family binding is missing -> block/unresolved
- universal KPI candidate appears but lane binding is missing -> block/unresolved
- universal KPI candidate exists in multiple families but no reconciliation rights exist -> local truth only
- universal KPI name is shared across families but formula admissibility differs -> no silent portability
- universal KPI semantic equivalence does not automatically become claim equivalence

## 19. Required negative paths for 5-family model

Because the system is calibrated to 5 families, validators/tests must prove that:
- all 5 families are recognized as canonical
- no family is silently omitted
- family-specific logic is not borrowed across families without governance
- family translation does not rename canonical lanes
- family-local truth is preserved before reconciliation

A validation system that never checks these cannot be considered family-safe.

## 20. Required negative paths for cross-lane logic

Validators/tests must prove:
- lane candidates survive when ambiguity remains
- cross-lane comparison does not silently overwrite lane-local truth
- measurement remains overlay by default
- lane renaming is blocked
- ambiguity is not hidden by signature or public-safe packaging

## 21. Required negative paths for formula grammar

Validators/tests must prove:
- formula activation is blocked when class grammar is invalid
- formula activation is blocked when dependency/support rules are not met
- formula activation is blocked when denominator semantics are wrong
- formula activation is blocked when family/lane scope is wrong
- formula existence in docs alone does not activate runtime use

## 22. Required negative paths for signature logic

Validators/tests must prove:
- signature is not emitted before bounded diagnosis exists
- signature does not erase contradiction
- signature does not erase ambiguity
- signature does not silently upgrade claim rights
- signature remains subordinate to confidence and trust limits

## 23. Required negative paths for statistical logic

Validators/tests must prove:
- no statistical interpretation occurs before admissibility
- wrong baseline scope is rejected or downgraded
- threshold without scope is rejected
- anomaly does not become diagnosis automatically
- persistence logic does not create false certainty by itself

## 24. Structure validation vs decision validation

Structure validation asks:
- are required artifacts and fields present?
- is stage order and vocabulary valid?
- is shape acceptable?

Decision validation asks:
- was the right decision taken?
- was the right block state emitted?
- was ambiguity preserved correctly?
- was contradiction preserved correctly?
- was confidence or claim capped correctly?

The audit must never confuse these two.

## 25. Chain validation vs runtime-binding validation

Chain validation asks:
- does the multi-stage sequence preserve truth, limits, and unresolved states?

Runtime-binding validation asks:
- is the actual runtime wired to the intended producing path rather than a shadow path?

A system can have chain-like tests while still validating the wrong producing path.
Both layers are required.

## 26. Evidence expectations for tests and validators

Validators and tests should produce evidence that is:
- replayable
- scoped
- explicit
- comparable to authority
- strong enough for the rights being claimed

Low-quality proof includes:
- vague summaries
- unstated assumptions
- skipped decisive tests
- happy-path-only reports

High-quality proof includes:
- direct runtime path exercise
- explicit block/unresolved assertions
- controlled vocabulary assertions
- chain continuity assertions
- report/repo consistency checks

## 27. CI expectations

CI should:
- run the relevant validators
- run the relevant tests
- fail on decisive proof failure
- not silently tolerate skipped final proofs unless explicitly and honestly scoped
- preserve audit artifacts where required
- prevent fake-pass merge conditions

CI must never be treated as stronger proof than the tests/validators it actually ran.

## 28. Fake-pass prevention expectations

Validators and tests should explicitly guard against fake pass.

At minimum they should catch:
- structure-only success reported as semantic proof
- stale gates still present
- synthetic final artifacts in final proof
- artifact-shape mismatch between runtime and validators
- overclaim in remediation reports
- path guards missing
- shadow runtime paths

## 29. Test and validator completeness rule

A stage or chain is not fully proven merely because “many tests passed”.
Completeness depends on whether the right proof classes exist.

A valid proof portfolio should include the right mix of:
- structure
- decision
- binding
- chain
- negative-path
- downgrade/public-safe
- governance/meta proof

## 30. Final rule

A valid MarSci validation system is one in which:
- validators prove the right layer
- tests prove the right layer
- negative paths are not optional
- decisive proofs are not skipped
- structure is not confused with truth
- chain proof is not confused with local proof
- reports do not overstate what was proven

This file succeeds only when it prevents the system from claiming audit completeness on the basis of weak, partial, or mis-scoped validation.