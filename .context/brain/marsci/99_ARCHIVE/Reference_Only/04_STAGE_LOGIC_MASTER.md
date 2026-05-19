# ---
# id: archive_04_STAGE_LOGIC_MASTER
# title: Stage Logic Master — Stage-Model Invariants & Calibration Rules
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
uid: stage-logic-master
title: Stage Logic Master — Stage-Model Invariants & Calibration Rules
type: authority
status: canonical
layer: L0_STAGE_MODEL
tags: [stage, authority, invariants, stage-rights, handoff, calibration, governance]
source: legacy authority file
source_section: "04_STAGE_LOGIC_MASTER.md"
---

# Stage Logic Master

> Master logic rules for stages — what every valid stage must contain, stage-rights model, blocking/downgrade rules, handoff requirements, and chain invariants.

**Authority level:** L0_STAGE_MODEL
**Scope:** stage-model invariants, stage-boundary rules, stage-handoff rules, stage-rights rules, calibration rules
**Overrides:** none
**Overridden by:** 00_MASTER_AUTHORITY_INDEX.md and the frozen calibrated stage-spec set

---

## 1. Purpose

This file defines the master logic rules for stages in MarSci.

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

---

## 2. Hard Rule

This file may not assert a concrete Stage S00–S10 meaning unless that meaning is calibrated to the current frozen stage-spec set.

If this file conflicts with the frozen calibrated stage-spec layer, this file is wrong.

---

## 3. What a Stage Is

A stage is a **governed transformation layer**.

A valid stage must:
- receive bounded upstream truth
- operate only inside its declared scope
- emit explicit outputs
- preserve required unresolved states
- preserve required safety and confidence ceilings
- hand off results without silently rewriting upstream truth

---

## 4. What Every Valid Stage Must Define

1. why the stage exists
2. what the stage is allowed to do
3. what the stage is not allowed to do
4. required upstream inputs
5. minimum required outputs
6. blocking conditions
7. downgrade conditions
8. handoff requirements
9. final success rule

---

## 5. Stage Rights Model

A stage has rights only inside its scope.

**Allowed stage rights:**
- normalize, bind ownership, classify, derive, block, downgrade
- preserve ambiguity, preserve contradiction
- reconcile where authorized
- synthesize bounded outputs where authorized
- gate claims where authorized

**Forbidden stage rights:**
- doing downstream work early
- silently changing upstream truth
- inventing certainty
- deleting ambiguity, deleting contradiction
- bypassing family or lane ownership
- renaming canonical lanes or controlled classes
- converting design-only logic into runtime truth without authority

---

## 6. Stage-Model Invariants

These invariants must hold across any valid MarSci stage model:

1. truth ownership precedes derivation
2. lane-local truth precedes cross-lane reconciliation
3. class grammar precedes formula activation
4. dependency/support truth precedes support-gated derivation
5. trust qualification precedes confidence upgrade
6. confidence ceiling precedes claim rights
7. unresolved ambiguity must survive downstream until honestly resolved
8. contradiction must survive downstream until honestly resolved
9. reconciliation may not overwrite local truth
10. rendering/public-safe layers may never upgrade evidence rights

---

## 7. Stage Boundary Rules

Every stage must have a hard boundary:
- the stage has a bounded job
- the stage may not silently borrow downstream rights
- the stage may not silently redo upstream truth differently
- the stage may not hide missing upstream requirements

---

## 8. Stage Input Rules

A valid stage may consume only:
- governed upstream outputs
- allowed external control inputs
- allowed authority references
- allowed calibration/threshold/trust references

A valid stage may NOT consume:
- raw connector truth again if upstream governed truth already exists
- hidden branch-local shortcuts
- UI-only hints as if they were truth
- public-safe downgraded output as if it were technical truth

---

## 9. Stage Output Rules

A valid stage must emit outputs that are: explicit, bounded, auditable, structurally predictable, semantically aligned to stage authority.

A valid stage may NOT emit:
- silent certainty
- silent fallback
- silent overwrite
- hidden downgrade
- hidden reconciliation
- hidden claim upgrade

---

## 10. Blocking Rules

A stage must block when:
- required upstream truth is missing
- ownership is invalid
- lane or family context is invalid where required
- formula or support rights are invalid
- trust is too weak for attempted interpretation
- ambiguity or contradiction makes the attempted output unsafe
- stage scope is exceeded

Blocking must be explicit. A blocked stage may not pretend to succeed.

---

## 11. Downgrade Rules

A stage may downgrade when:
- evidence is usable but incomplete
- lane meaning is plausible but not fully certain
- trust qualification weakens interpretation without fully destroying it
- ambiguity is still live but bounded review-path remains possible

Downgrade is not the same as success. Downgrade must be explicit.

---

## 12. Handoff Rules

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

---

## 13. Stage Completeness Rules

A stage is complete only when all of the following are true:

- authority is defined
- required inputs are explicit
- outputs are explicit
- structural validator exists
- decision validation exists or is intentionally declared absent
- negative-path coverage exists
- handoff expectations are explicit
- runtime binding is proven if the stage is claimed active
- report evidence exists if the stage is claimed accepted

---

## 14. Stage Activation Rules

A stage may be considered active only when:
- implementation exists
- runtime entry exists
- pipeline binding exists
- required upstream artifact checks exist
- required downstream handoff artifact shape exists
- at least one real chain proof exists at the appropriate level

---

## 15. Stage Chain Rights

A stage is not isolated. Its rights are part of a chain.

Valid chain behavior requires:
- each stage inherits only what upstream has earned
- each stage adds only the rights it is allowed to add
- downstream stages do not exceed upstream evidence rights
- chain-level pass requires stage-level coherence plus chain-level continuity

---

## 16. Stage Success Criteria

A stage succeeds only when:
- it does the work it is supposed to do
- it does not do work it is forbidden to do
- it emits the required outputs
- it preserves unresolved states honestly
- it hands off the right substrate downstream
- it does not overclaim certainty
- it does not delete preserved limits

---

## 17. Stage Failure Criteria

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

---

## 18. Relationship to Stage-Spec Files

This file is the master rule set for what stage logic is allowed to be.

Concrete stage meaning is frozen in the stage-spec layer. That layer must inherit all the invariants and rules defined here.

---

## Source

- `04_STAGE_LOGIC_MASTER.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]