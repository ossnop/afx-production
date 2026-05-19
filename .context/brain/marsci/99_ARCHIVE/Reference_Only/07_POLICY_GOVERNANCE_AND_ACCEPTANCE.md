# ---
# id: archive_07_POLICY_GOVERNANCE_AND_ACCEPTANCE
# title: Policy, Governance, and Acceptance — Verdict Logic, Evidence Standards, and Enterprise-Tier Control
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
uid: policy-governance-and-acceptance
title: Policy, Governance, and Acceptance — Verdict Logic, Evidence Standards, and Enterprise-Tier Control
type: authority
status: canonical
layer: L0_GOVERNANCE
tags: [governance, acceptance, verdict, evidence, audit, pass, drift, fake-pass, stop-condition, reopen]
source: legacy authority file
source_section: "07_POLICY_GOVERNANCE_AND_ACCEPTANCE.md"
---

# Policy, Governance, and Acceptance

> Governance rules, acceptance logic, audit statuses, evidence standards, report requirements, stop conditions, reopen conditions, and enterprise-tier control expectations.

**Authority level:** L0_GOVERNANCE
**Scope:** governance rules, acceptance logic, audit statuses, evidence standards, report requirements, stop conditions, reopen conditions, enterprise-tier control
**Not used for:** repo path claims, UI/copy direction, branding style, runtime implementation proof by itself

---

## 1. Purpose

This file defines the governance and acceptance logic of the MarSci system.

Its purpose is to answer:
- what kinds of verdicts are allowed
- what evidence is required for each verdict
- when an audit must stop
- when an audit must reopen
- how to separate theory from implementation
- how to separate structure proof from decision proof
- how to separate stage acceptance from chain acceptance
- what enterprise-tier audit discipline requires

This file governs acceptance. It does not prove implementation by itself.

---

## 2. Governance Philosophy

The MarSci system must be governed under these first principles:

- determinism where determinism is expected
- fail-closed behavior on unsafe or unknown states
- no silent failures
- no silent authority conflicts
- evidence before pass
- no upgrade of rights without proof
- auditability
- replayability
- boundary preservation
- downgrade honesty
- clear distinction between design truth and runtime truth

A governed system is not merely one that has rules.
It is one that refuses to pretend it has proven what it has not proven.

---

## 3. Governance Layers

Governance must operate across multiple layers:

**Layer 1 — authority governance**
- theory, method, boundaries, formulas, thresholds, grammar, and rights are controlled

**Layer 2 — implementation governance**
- runtime, validators, tests, pipeline binders, and reports are controlled

**Layer 3 — audit governance**
- verdict logic, stop conditions, and evidence standards are controlled

**Layer 4 — output governance**
- public-safe/IP-safe downgrade rules and claim controls are enforced

A system may be strong in one layer and weak in another.
Acceptance must judge the right layer, not hide weakness by mixing layers.

---

## 4. Audit Object Types

There are multiple kinds of audit objects. They must not be collapsed into one generic "review".

Main audit object types:
- authority pack audit
- single-file authority audit
- stage acceptance audit
- chain acceptance audit
- runtime activation audit
- validator/test audit
- report/evidence-package audit
- public-safe/IP-safe output audit

Each object type requires different evidence.
A stage pass does not automatically prove chain pass.
A chain pass does not automatically prove public-safe correctness.

---

## 5. Allowed Verdicts

Only the following verdicts are allowed for governed acceptance:

| Verdict | Meaning |
|---------|---------|
| `PASS` | authority-aligned and evidence-sufficient for the exact audited scope |
| `DRIFT` | materially deviates from authority but is still intelligible enough to judge |
| `FAKE_PASS` | appears complete or passed, but the claimed rights are not actually proven |
| `NOT_ACTIVE` | designed or implemented but not yet proven active in the real intended chain |
| `NOT_IMPLEMENTED` | defined in authority but not materially built or not materially present |
| `FAIL` | violates boundary, method, formula, trust, claim, or acceptance rules |
| `UNKNOWN` | evidence is insufficient to judge |
| `WEAK_ASSURANCE` | limited evidence suggests partial alignment, but proof is not strong enough for PASS |

No custom verdict may be invented casually in place of this vocabulary.

---

## 6. Status Interpretation Rules

**PASS** means: the exact scope under review is both authority-aligned and sufficiently proven — not just structurally present, not just apparently plausible, actually supported by the right evidence.

**DRIFT** means: the object is materially understandable but departs from authority or calibrated truth. Drift may exist in theory, method, contract, runtime, chain continuity, or reporting.

**FAKE_PASS** means: the object claims rights it did not prove, or appears complete while required truth layers are missing, or passes structurally while semantically wrong.

**NOT_ACTIVE** means: the object may exist in code or design, but the intended live path is not yet proven.

**NOT_IMPLEMENTED** means: the object is defined in authority but no materially sufficient implementation exists.

**FAIL** means: a hard rule is violated or the object is too broken to be accepted for the reviewed scope.

**UNKNOWN** means: the auditor does not have enough evidence. The correct behavior is to stop, not guess.

**WEAK_ASSURANCE** means: there is some positive evidence but not enough to legitimately upgrade to PASS.

---

## 7. Scope-Lock Rule

Every audit must lock its scope before issuing a verdict.

Scope must explicitly state:
- what object is being judged
- what authority sources are being used
- what evidence surfaces were actually read
- what was not inspected
- what verdict is being issued for exactly that scope

No verdict is valid if the scope is vague.

---

## 8. Authority-Load Rule

No audit may start without loading authority first.

Required authority sequence:
1. load master authority hierarchy
2. load the relevant authority documents for the scope
3. confirm which authority level governs the object
4. only then inspect implementation, runtime, validators, tests, or reports

If authority is not loaded first: do not issue PASS, mark the audit incomplete or weak, do not guess.

---

## 9. Evidence Sufficiency Rule

A valid verdict requires evidence that matches the rights being claimed.

Examples:
- code presence can prove implementation exists
- validator existence can prove structure-check capacity exists
- runtime binding proof requires binder/runtime evidence
- chain pass requires real chain proof
- claim-safe output requires claim-boundary evidence
- public-safe pass requires downgrade-boundary evidence

Wrong evidence for the right claim is still invalid.

---

## 10. Evidence Quality Hierarchy

Higher-strength evidence:
- direct reading of authority file
- direct reading of runtime code
- direct reading of validator/test code
- direct runtime integration proof
- real chain proof
- direct report mismatch against repo truth

Lower-strength evidence:
- vague summaries
- unstated assumptions
- inferred path without proof
- style or confidence of explanation
- generic "all tests passed" claims without matching proof surface

When stronger evidence conflicts with weaker evidence, stronger evidence wins.

---

## 11. Structure Proof vs Decision Proof

**Structure proof** asks:
- are required artifacts present?
- are fields present?
- is vocabulary controlled?
- is file shape valid?

**Decision proof** asks:
- did the system choose the correct admit/block/unresolved/downgrade action?
- did it preserve ambiguity correctly?
- did it cap confidence correctly?
- did it avoid forbidden claim upgrade?
- did it preserve trust and contradiction correctly?

A structurally correct object may still fail semantically.
No PASS may be issued when only structure was proven but decision truth was not.

---

## 12. Stage Acceptance Rule

A stage may be accepted only when all stage-relevant conditions are satisfied for the reviewed scope.

A valid stage acceptance judgment should cover:
- authority alignment
- method alignment
- implementation existence
- contract correctness
- decision correctness
- negative-path handling
- runtime activation if the stage is claimed active
- handoff readiness for downstream use

A stage with code but no runtime binding is not fully active.
A stage with structure but no decision proof may be WEAK_ASSURANCE or FAKE_PASS, not PASS.

---

## 13. Chain Acceptance Rule

A chain may be accepted only when:
- all required stages in that chain are acceptable for the claimed scope
- each adjacent handoff is real and governed
- no stale gate remains
- no synthetic final substitute remains
- ambiguity, contradiction, trust, confidence, and claim ceilings survive correctly
- the chain being proven is the actual intended chain

Chain pass requires chain-specific proof.
Stage passes do not automatically sum into chain pass.

---

## 14. Runtime Activation Rule

Runtime activation is a governance question, not just a code-presence question.

An object may be called active only when:
- implementation exists
- runtime entry exists
- binder exists where required
- expected artifacts are emitted
- intended validator/test surfaces apply to the actual path
- shadow runtime risk is addressed
- real proof exists for the claimed activation scope

No "looks wired enough" language is allowed for activation claims.

---

## 15. Public-Safe and IP-Safe Acceptance Rule

Public-safe or IP-safe output may pass only when:
- protected internals are not overexposed
- downgrade does not hide material risk
- confidence is not upgraded
- ambiguity and contradiction are not deleted if material
- the output remains truthful after simplification

A public-safe output that is clean but misleading must fail.

---

## 16. Enterprise-Tier Expectations

Enterprise-tier acceptance requires at minimum:
- deterministic behavior where expected
- explicit fail-closed logic
- structured error reporting
- validator/test auditability
- evidence retention
- replayability
- chain continuity awareness
- shadow runtime awareness
- acceptance artifacts
- no placeholder or TODO fraud

Enterprise-tier acceptance is not satisfied by "the code runs".

---

## 17. Report Requirements

Every valid audit report must include at minimum:
1. object being audited
2. scope of audit
3. authority basis
4. evidence surfaces reviewed
5. checks performed
6. findings
7. verdict
8. residual risks
9. reopen conditions

A stage/chain remediation report should additionally include:
- files created
- files modified
- validation commands run
- exact proof used for runtime/chain activation where claimed

A report is invalid if it claims stronger proof than the repo or evidence surface actually supports.

---

## 18. Report Precision Rule

Reports must be exact.

Report errors that matter include:
- claiming a file was modified when it was not
- claiming a test proves a path it did not execute
- claiming final proof when the test was skipped or gated
- claiming a runtime contract shape that differs from actual emitted artifact shape
- using non-authorized final verdict language

A report with material overclaim is not passable even if the code improved.

---

## 19. Stop Conditions

Stop and do not PASS when:
- authority conflict changes system meaning
- family ownership boundary is broken
- lane meaning is silently rewritten
- formula activation is claimed from design-only material
- contradiction or ambiguity is hidden
- claim rights exceed evidence rights
- runtime activation is unproven
- chain proof is gated, synthetic, or shadowed
- public-safe packaging hides material caution
- evidence is insufficient for the verdict being attempted

When stop conditions are triggered, the correct action is: DRIFT, FAIL, UNKNOWN, WEAK_ASSURANCE, or NOT_ACTIVE — depending on the actual scope and evidence — but never PASS.

---

## 20. Reopen Conditions

An accepted object must be reopened when:
- authority changes
- family model changes
- lane model changes
- KPI class grammar changes
- formula grammar changes
- threshold/statistics logic changes
- runtime artifact shape changes
- stage ordering changes
- CI/runtime path changes
- public-safe/IP-safe rules change

Acceptance is never immune to material upstream change.

---

## 21. Draft vs Frozen Rule

**Draft** means: still under calibration, still under conflict resolution, still missing final binding or final proof.

**Frozen** means: authority is calibrated, contradictions are resolved, scope is clear, intended use is stable enough for controlled audits.

A draft authority pack must not be treated as frozen audit base unless explicitly promoted under governance.

---

## 22. Reference-Only Rule

Reference-only material may inform style or context. It may not define diagnostic truth.

Reference-only examples may include: writing style guidance, branding systems, UI tone systems, freeform authoring guides, design direction packs.

Reference-only material may never override: theory, method, family ownership, lane logic, formula grammar, signature rights, confidence rights, claim rights.

---

## 23. Audit Integrity Rules

These rules are non-negotiable:
- do not guess
- do not silently merge conflicting authority
- do not issue PASS on incomplete authority load
- do not issue PASS on structure-only evidence where decision proof is required
- do not claim active chain proof from synthetic artifacts
- do not let clean writing hide weak evidence
- do not let "many tests passed" substitute for correct scope proof
- do not let report polish substitute for truth

---

## 24. Final Governance Rule

A valid MarSci acceptance system is one in which:
- authority is loaded first
- scope is locked
- evidence matches the rights being claimed
- no verdict exceeds its proof
- no report exceeds the repo truth
- no public-safe layer exceeds technical truth
- no stage or chain is accepted without the correct level of proof

This file succeeds only when it prevents the system from calling something complete, active, or passable before the evidence has actually earned that right.

---

## Source

- `07_POLICY_GOVERNANCE_AND_ACCEPTANCE.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]