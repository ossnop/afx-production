Title: RUNTIME TRUTH MAP
Authority level: L0_RUNTIME_BINDING
Scope: canonical runtime surface classes, binding rules, activation rules, artifact truth locations, validator/test truth locations, CI truth surfaces, report truth surfaces, and shadow-runtime prevention rules for the MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md and the frozen repo-calibrated runtime binding layer
Used for: determining what counts as runtime truth, where active runtime surfaces are allowed to exist, how runtime activation is proven, and how to distinguish canonical runtime from shadow runtime
Not used for: inventing stage meanings, replacing stage-spec semantics, or claiming that unbound design documents are live runtime truth
Last updated: [fill date]

# 08_RUNTIME_TRUTH_MAP

## 1. Purpose

This file defines what runtime truth means in MarSci.

Its purpose is to answer:
- what counts as runtime truth
- what kinds of runtime surfaces are canonical
- where runtime truth is allowed to live
- what counts as a bound stage
- what counts as an active chain
- what kinds of tests prove runtime behavior
- what kinds of validators prove runtime behavior
- how to detect shadow runtimes
- how to separate design authority from live runtime truth

This file is not allowed to invent stage meanings.
It governs runtime binding, not stage semantics.

## 2. Runtime truth principle

Runtime truth means:
the actual system path that produces governed outputs in the intended chain.

Runtime truth is stronger than:
- design documents
- stage sketches
- theoretical stage models
- validator existence
- test existence
- CI existence
when those things are not bound to the actual producing path

A runtime truth map must therefore show:
- what produces
- what binds
- what validates
- what tests
- what reports
- and how these are connected

## 3. Canonical runtime surface classes

A valid MarSci runtime should expose these canonical surface classes:

1. authority loading surface
2. stage semantic authority surface
3. stage implementation surface
4. runtime home surface
5. pipeline binder surface
6. structural validator surface
7. decision validator surface
8. stage runtime test surface
9. stage pipeline-binding test surface
10. chain integration test surface
11. governance / meta-validator surface
12. CI enforcement surface
13. remediation / acceptance report surface

If one of these is missing for a claimed-active stage or chain,
the stage or chain may be weak, not active, or incomplete.

## 4. Runtime truth hierarchy

Runtime truth should be read in this order:

Layer A — authority
- authority pack
- stage-spec set
- controlled grammar and boundary rules

Layer B — implementation
- stage code
- runtime homes
- pipeline binders

Layer C — validation
- structural validators
- decision validators
- governance/meta validators

Layer D — proof
- stage runtime tests
- pipeline binding tests
- real chain integration tests

Layer E — enforcement and evidence
- CI jobs
- remediation reports
- acceptance artifacts

No lower layer may rewrite the meaning of a higher layer.
No higher layer may be treated as proof of runtime activation by itself.

## 5. Canonical runtime path classes

The canonical runtime path must be composed from these types of objects:

authority load
-> stage semantic authority
-> stage implementation
-> runtime home
-> pipeline binder
-> governed stage artifact
-> next stage binder
-> chain integration proof
-> governance validation
-> CI enforcement
-> report evidence

This means:
a stage is not “runtime real” just because executor code exists.
A stage becomes runtime-real when the producing path is proven end to end.

## 6. Stage implementation surface

The canonical stage implementation surface is the stage-owned logic layer.

Expected class of location:
- `v2_lane_model/stages/stage_##/`

This surface may contain:
- executor
- stage logic
- structural validator
- helper logic

This surface defines how the stage thinks.
It does not alone prove that the stage is active in the intended runtime chain.

## 7. Runtime home surface

The runtime home is the callable runtime entry for a stage.

Expected class of location:
- `v2_lane_model/runtime/`

A runtime home should:
- consume governed upstream artifacts
- call the stage executor
- return wrapped stage output
- support optional artifact persistence where required
- reject missing required upstream artifacts

A stage without runtime home may still have internal code,
but it is not fully runtime-bound.

## 8. Pipeline binder surface

The pipeline binder is the chain-binding surface.

Expected class of location:
- `v2_lane_model/pipeline/run_stage_##.py`

A pipeline binder should:
- consume the correct upstream artifacts
- reject incomplete upstream artifacts
- call the correct runtime home
- persist canonical stage artifact if required
- preserve run_id / artifact-directory conventions where applicable

A pipeline binder must not:
- fabricate missing upstream truth
- re-read raw connector logic where governed upstream artifacts should be used instead
- silently transform artifact shapes

## 9. Artifact truth surface

Stage artifacts are runtime truth outputs.

A valid stage artifact should be:
- explicit
- stage-bounded
- contract-stable
- structurally predictable
- semantically governed
- auditable

The artifact surface must preserve:
- stage identity
- status
- inputs context where applicable
- outputs
- meta
- unresolved and blocked states where applicable

The artifact shape being emitted by runtime must be the same shape being validated and tested.
If runtime emits one shape but validators/tests assume another,
there is shadow-runtime risk.

## 10. Structural validator surface

The structural validator surface proves:
- required artifacts exist
- required fields exist
- vocabulary is controlled
- basic stage contract shape is valid

Expected class of location:
- `v2_lane_model/stages/stage_##/validator.py`
or equivalent canonical stage validator location

A structural validator does not prove:
- semantic correctness
- decision correctness
- runtime activation
- chain activation

It proves contract shape only.

## 11. Decision validator surface

The decision validator surface proves:
- correct admit/block/unresolved behavior
- correct class vocabulary use
- correct block reason use
- correct ambiguity handling
- correct contradiction handling
- correct claim or confidence ceilings where applicable

Expected class of location:
- `v2_lane_model/validators/validate_stage_##_decision_rules.py`

A stage may look structurally valid and still fail decision validation.

## 12. Stage runtime test surface

The stage runtime test surface proves:
- the stage can execute on realistic input
- the stage emits the expected artifacts
- the stage behaves correctly on stage-local normal and negative paths

Expected class of location:
- `v2_lane_model/tests/test_stage_##_runtime.py`

This surface should cover:
- normal cases
- negative cases
- edge cases
- vocabulary rules
- blocking/downgrade behavior

## 13. Stage pipeline-binding test surface

The pipeline-binding test surface proves:
- the runtime home is callable in the intended bound way
- the binder rejects missing upstream artifacts
- the binder emits the expected wrapped artifact shape
- stage artifact persistence works where required

Expected class of location:
- `v2_lane_model/tests/test_stage_##_pipeline_binding.py`
or equivalent local-binding naming

This is stronger than stage runtime proof.
It is still weaker than full chain proof.

## 14. Chain integration test surface

The chain integration surface proves:
- real upstream outputs feed into real downstream outputs
- no synthetic final artifacts are used in place of true upstream artifacts
- the intended chain runs in final proof mode
- cumulative truth/limits survive across the chain

Expected class of location:
- `v2_lane_model/tests/test_stage_##_to_stage_##_integration.py`
or equivalent chain-specific integration naming

Chain proof is the decisive runtime truth surface for activation claims.

## 15. Governance and meta-validator surface

The governance/meta-validator surface proves:
- canonical contracts remain aligned
- forbidden paths are not being used
- controlled vocabulary remains aligned
- reports are not lying about proof
- shadow runtime risk is detected

Expected class of location:
- `v2_lane_model/validators/`
for repo-wide or chain-wide validators

This layer is important,
but it still must target the real artifact shape and real runtime path.

## 16. CI enforcement surface

The CI surface proves:
- validators are run
- tests are run
- prohibited skips or stale gates are not silently tolerated
- failures can stop acceptance

Expected class of location:
- `.github/workflows/`

A CI workflow is not runtime truth by itself.
It is enforcement infrastructure for runtime truth.

CI may not be cited as proof of behavior if:
- the relevant test is skipped
- `continue-on-error` hides the failure
- the test is not the real final-proof path

## 17. Remediation and acceptance report surface

The report surface proves:
- what changed
- what was validated
- what commands were run
- what is still risky
- what exact verdict is being claimed

Expected class of location:
- `v2_lane_model/reports/`

A report is evidence packaging.
It is not stronger than the repo truth it describes.

If report claims exceed repo truth, the report fails even if improvements were made.

## 18. Stage activation requirements

A stage may be called active only if all are true:

- semantic authority exists
- implementation exists
- runtime home exists
- pipeline binder exists where required
- structural validator exists
- stage runtime tests exist
- pipeline-binding proof exists
- no stale gate blocks final use for the claimed scope
- report evidence does not overclaim

If any of these are materially absent,
the stage is not fully active.

## 19. Chain activation requirements

A chain may be called active only if all are true:

- every participating stage is sufficiently bound
- every adjacent binder is real
- the real chain proof exists
- no synthetic final substitution is used
- the emitted artifact shape matches the validated/tested artifact shape
- no stale gate remains
- no shadow runtime path competes with the canonical path

## 20. Shadow runtime definition

A shadow runtime exists when:
- multiple competing producing paths exist
- validators target a different artifact shape than the runtime emits
- tests prove a different chain than the one the binder actually uses
- public-safe output bypasses technical claim gates
- design-only formula logic is treated as active runtime truth
- report language describes stronger proof than the runtime surface actually provides

Shadow runtime is a governance failure.
It can create fake pass even when many files exist.

## 21. Legacy and reference-only surfaces

Legacy surfaces may exist.
Reference-only surfaces may exist.

They must be explicitly labeled as:
- legacy
- reference_only
- design_only
as applicable

No legacy or reference-only surface may silently compete with canonical runtime truth.

## 22. Runtime truth map for early calibrated stages

Where early stages are already calibrated,
the runtime truth map should explicitly bind them.

A correctly maintained runtime truth map should eventually be able to say things like:
- stage implementation surface for Stage 01 is here
- runtime home for Stage 01 is here
- pipeline binder for Stage 01 is here
- decision validator for Stage 01 is here
- integration proof for 1 > 2 is here
- integration proof for 1 > 2 > 3 is here

If this file cannot point to those bound surfaces after calibration,
it is incomplete.

## 23. Runtime truth map update rule

This file must be reopened whenever any of the following change:
- stage artifact shape
- stage runtime home path
- stage binder path
- validator path
- chain integration path
- CI workflow for final proof
- report location or report contract
- shadow runtime findings

A runtime truth map that is not updated after these changes becomes drift authority.

## 24. Runtime truth map quality rules

A valid runtime truth map must be:
- concrete enough to audit against
- strict enough to prevent shadow paths
- narrow enough not to invent semantics
- current enough to reflect actual calibrated runtime

It must not remain permanently generic once repo calibration has happened.

## 25. Final rule

A valid MarSci runtime truth map is one in which:
- semantic authority is separate from runtime proof
- runtime proof is separate from report claims
- tests and validators target the real produced artifact shape
- chain proof uses the actual intended path
- no shadow runtime competes with canonical truth

This file succeeds only when it makes runtime activation auditable instead of merely plausible.