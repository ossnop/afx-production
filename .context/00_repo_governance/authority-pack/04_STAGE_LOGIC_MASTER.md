Title: STAGE LOGIC MASTER
Authority level: L0_STAGE_MODEL
Scope: stage-model invariants, stage-boundary rules, stage-handoff rules, stage-rights rules, and calibration rules for the MarSci diagnostic system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md and the frozen calibrated stage-spec set
Used for: defining what any valid stage architecture is allowed to do, what every stage definition must contain, how stages inherit and hand off truth, and what conditions must be met before concrete stage meanings can be frozen
Not used for: inventing a parallel stage architecture from uncalibrated project memory, asserting repo paths, or claiming runtime activation
Last updated: [fill date]

# 04_STAGE_LOGIC_MASTER

## 1. Purpose

This file defines the master logic rules for stages in MarSci.

Its purpose is not to invent a new stage architecture.
Its purpose is to govern how stage logic is allowed to exist.

It defines:
- what a stage is
- what a valid stage must contain
- what rights a stage has
- what rights a stage does not have
- how stages inherit truth from upstream
- how stages hand off governed outputs downstream
- what makes a stage complete
- what makes a stage drifted
- when a stage model may be considered frozen

This file is the stage-model control layer.
It is not allowed to fabricate a concrete stage sequence that conflicts with the calibrated system.

## 2. Hard rule

This file may not assert a concrete Stage 01–10 meaning unless that meaning is calibrated to the current frozen stage-spec set.

If this file conflicts with the frozen calibrated stage-spec layer,
this file is wrong.

Therefore:
- this file defines stage-model invariants and calibration rules first
- concrete stage meanings must be aligned to the frozen stage-spec set
- this file must never become a competing stage architecture

## 3. What a stage is

A stage is a governed transformation layer.

A valid stage must do all of the following:
- receive bounded upstream truth
- operate only inside its declared scope
- emit explicit outputs
- preserve required unresolved states
- preserve required safety and confidence ceilings
- hand off its results without silently rewriting upstream truth

A stage is not just a code module.
A stage is a rights-bound interpretation layer.

## 4. What every valid stage must define

Every stage definition must explicitly define:

1. why the stage exists
2. what the stage is allowed to do
3. what the stage is not allowed to do
4. required upstream inputs
5. minimum required outputs
6. blocking conditions
7. downgrade conditions
8. handoff requirements
9. final success rule

A stage definition that omits any of these is incomplete authority.

## 5. Stage rights model

A stage has rights only inside its scope.

Allowed stage rights may include:
- normalize
- bind ownership
- classify
- derive
- block
- downgrade
- preserve ambiguity
- preserve contradiction
- reconcile where authorized
- synthesize bounded outputs where authorized
- gate claims where authorized

Forbidden stage rights include:
- doing downstream work early
- silently changing upstream truth
- inventing certainty
- deleting ambiguity
- deleting contradiction
- bypassing family or lane ownership
- renaming canonical lanes or controlled classes
- converting design-only logic into runtime truth without authority

## 6. Stage hierarchy principle

A stage hierarchy exists because different rights belong at different layers.

The valid hierarchy is always:

- authority and scope control before interpretation
- ownership before derivation
- derivation before diagnosis
- family-local diagnosis before cross-family reconciliation
- bounded diagnosis before signature
- bounded diagnosis and confidence before claim
- truth before public-safe downgrade

No stage may compress this hierarchy into one jump.

## 7. Stage-model invariants

The following invariants must hold across any valid MarSci stage model:

- truth ownership precedes derivation
- family-local truth precedes cross-family reconciliation
- lane-local truth precedes cross-lane reconciliation
- class grammar precedes formula activation
- dependency/support truth precedes support-gated derivation
- trust qualification precedes confidence upgrade
- confidence ceiling precedes claim rights
- unresolved ambiguity must survive downstream until honestly resolved
- contradiction must survive downstream until honestly resolved
- reconciliation may not overwrite local truth
- rendering/public-safe layers may never upgrade evidence rights

If a proposed stage architecture violates any invariant, it is invalid even if technically runnable.

## 8. Stage boundary rules

Every stage must have a hard boundary.

Boundary means:
- the stage has a bounded job
- the stage may not silently borrow downstream rights
- the stage may not silently redo upstream truth differently
- the stage may not hide missing upstream requirements

A stage may enrich, qualify, filter, block, reconcile, synthesize, or gate only inside the rights assigned to that stage.

## 9. Stage input rules

A valid stage may consume only:
- governed upstream outputs
- allowed external control inputs
- allowed authority references
- allowed calibration/threshold/trust references

A valid stage may not consume:
- raw connector truth again if upstream governed truth already exists and the system design forbids re-read
- hidden branch-local shortcuts
- UI-only hints as if they were truth
- public-safe downgraded output as if it were technical truth

## 10. Stage output rules

A valid stage must emit outputs that are:
- explicit
- bounded
- auditable
- structurally predictable
- semantically aligned to stage authority

A stage output may include:
- admitted truth
- blocked truth
- unresolved registers
- downgraded states
- synthesis artifacts
- controlled notes
- handoff context

A valid stage may not emit:
- silent certainty
- silent fallback
- silent overwrite
- hidden downgrade
- hidden reconciliation
- hidden claim upgrade

## 11. Blocking rules

A stage must block when:
- required upstream truth is missing
- ownership is invalid
- lane or family context is invalid where required
- formula or support rights are invalid
- trust is too weak for attempted interpretation
- ambiguity or contradiction makes the attempted output unsafe
- stage scope is exceeded

Blocking must be explicit.
A blocked stage may not pretend to succeed.

## 12. Downgrade rules

A stage may downgrade when:
- evidence is usable but incomplete
- lane or family meaning is plausible but not fully certain
- trust qualification weakens interpretation without fully destroying it
- ambiguity is still live but bounded review-path remains possible

Downgrade is not the same as success.
Downgrade is not the same as block.
Downgrade must be explicit.

## 13. Handoff rules

Each stage handoff must preserve:
- provenance
- ownership
- class meaning
- blocked reasons
- ambiguity state
- contradiction state
- trust qualification state
- confidence ceiling
- claim ceiling
- downgrade notes where applicable

A downstream stage may add new interpretation rights only if the stage model explicitly allows that.
A downstream stage may not silently remove preserved limitations.

## 14. Stage completeness rules

A stage is complete only when all of the following are true:

- authority is defined
- required inputs are explicit
- outputs are explicit
- structural validator exists
- decision validation exists or is intentionally declared absent and therefore the stage is not final-pass-ready
- negative-path coverage exists
- handoff expectations are explicit
- runtime binding is proven if the stage is claimed active
- report evidence exists if the stage is claimed accepted

A stage can be:
- designed but not active
- implemented but drifted
- active but weak-assurance
- pass-ready
depending on which completeness dimensions are satisfied

## 15. Stage activation rules

A stage may be considered active only when:
- implementation exists
- runtime entry exists
- pipeline binding exists
- required upstream artifact checks exist
- required downstream handoff artifact shape exists
- at least one real chain proof exists at the appropriate level

A stage with executor code but no runtime home or binder is not fully active.

## 16. Stage validation layers

A valid stage should be judged across multiple layers:

Layer A — theory alignment
- does the stage mean the right thing?

Layer B — method alignment
- does the stage apply the correct method?

Layer C — logic alignment
- does the stage’s internal reasoning match authority?

Layer D — contract alignment
- are inputs/outputs correct and explicit?

Layer E — runtime activation
- is the stage actually wired and used?

Layer F — chain integration
- does the stage participate honestly in the multi-stage chain?

A stage may look correct at one layer and still fail another layer.

## 17. Structural vs decision stage validation

Structural validation asks:
- are the required artifacts present?
- are fields shaped correctly?
- is vocabulary controlled?

Decision validation asks:
- did the stage choose the correct admit/block/unresolved/downgrade behavior?
- did it preserve ambiguity when required?
- did it avoid forbidden certainty?
- did it preserve trust and claim limits correctly?

A structurally complete stage may still be a fake pass if decision behavior is wrong.

## 18. Stage chain rights

A stage is not isolated.
Its rights are part of a chain.

Valid chain behavior requires:
- each stage inherits only what upstream has earned
- each stage adds only the rights it is allowed to add
- downstream stages do not exceed upstream evidence rights
- chain-level pass requires stage-level coherence plus chain-level continuity

A chain may fail even when individual stages look structurally fine.

## 19. Stage-model calibration rule

This file cannot be frozen alone.
It must be calibrated against:
- the current intended stage architecture
- the frozen stage-spec set
- the family model
- the lane model
- the formula grammar
- the signature and claim model

If any of these are missing, this file must remain non-frozen.

## 20. What this file must not do

This file must not:
- invent a generic stage sequence and call it final
- rename real stages to fit old project memory
- merge multiple stage rights into one convenience stage
- separate stage rights in a way that destroys chain logic
- rewrite repo-calibrated stage truth from theory-only memory

## 21. What this file should do during calibration

During calibration, this file should:
- define invariants
- define stage-rights model
- define stage completeness rules
- define activation rules
- define chain handoff rules
- define what must be true before a concrete stage sequence is frozen

It may temporarily defer exact stage meanings to the stage-spec set if those meanings are still under calibration.

## 22. Stage categories

A useful way to understand stages is by category, not by number.

Possible stage categories include:
- authority/scope stages
- ownership/binding stages
- derivation-admissibility stages
- truth-compilation stages
- diagnosis stages
- reconciliation stages
- synthesis stages
- downgrade/projection stages
- claim-gate stages

A concrete frozen system may distribute these categories across its numbered stages.
This file defines the category logic, not a false substitute numbering.

## 23. Stage success criteria

A stage succeeds only when:
- it does the work it is supposed to do
- it does not do work it is forbidden to do
- it emits the required outputs
- it preserves unresolved states honestly
- it hands off the right substrate downstream
- it does not overclaim certainty
- it does not delete preserved limits

## 24. Stage failure criteria

A stage fails when:
- it performs downstream work early
- it bypasses upstream governance
- it hides ambiguity
- it hides contradiction
- it upgrades confidence without rights
- it upgrades claim without rights
- it rewrites local truth during reconciliation
- it lets design-only logic act as runtime truth
- it claims active status without runtime binding
- it claims pass without evidence

## 25. Relationship to stage-spec files

This file is the master rule set for what stage logic is allowed to be.

Concrete stage meaning should ultimately be frozen in the stage-spec layer.
That layer must inherit all the invariants and rules defined here.

If a concrete stage-spec conflicts with this file because this file still contains uncalibrated generic logic,
this file must be corrected.
This file may not dominate with wrong generic memory.

## 26. Final rule

A valid MarSci stage model is one in which:
- every stage has bounded rights
- every handoff preserves truth and limits
- no stage silently borrows downstream rights
- no stage silently erases upstream unresolved states
- activation is proven, not assumed
- pass is earned, not declared

This file succeeds only when it prevents wrong stage architecture from being frozen as audit truth.