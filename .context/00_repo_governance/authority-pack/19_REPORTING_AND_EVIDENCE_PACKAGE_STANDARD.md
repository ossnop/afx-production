Title: REPORTING AND EVIDENCE PACKAGE STANDARD
Authority level: L0_REPORTING
Scope: audit report structure, remediation report structure, evidence package requirements, proof labeling rules, command-log expectations, claim precision rules, and report-to-repo consistency rules for the MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: deciding how audit and remediation reports must be written, what evidence must be included, what claims are allowed, and how reports are checked against actual repo/runtime truth
Not used for: replacing runtime proof, replacing validators/tests, or inventing stronger acceptance than the underlying evidence supports
Last updated: [fill date]

# 19_REPORTING_AND_EVIDENCE_PACKAGE_STANDARD

## 1. Purpose

This file defines the standard for:
- audit reports
- remediation reports
- acceptance reports
- evidence packages
- command-log reporting
- proof labeling
- residual-risk reporting
- reopen-condition reporting

Its purpose is to prevent reporting from becoming:
- vague
- inflated
- misleading
- stronger than the code/tests actually support
- cleaner than the truth actually allows

This file governs how evidence is packaged and claimed.
It does not replace the evidence itself.

## 2. Core principle

A report may summarize proof.
A report may not substitute for proof.

This means:
- a report is downstream of repo truth, not upstream of it
- a report cannot claim a file changed if it did not
- a report cannot claim a test proves a path it did not actually execute
- a report cannot claim activation while the decisive gate remains stale or skipped
- a report cannot claim PASS for a wider scope than the evidence supports

Report polish is never stronger than repo truth.

## 3. What counts as an evidence package

An evidence package is the minimum governed set of materials needed to justify a verdict.

An evidence package may include:
- authority basis
- changed files
- inspected files
- validator outputs
- test outputs
- command logs
- artifact examples
- report narrative
- residual risks
- final verdict

An evidence package is incomplete when one of these is missing for the rights being claimed.

## 4. Report object types

Different report types serve different purposes.

Main report types:
- authority pack audit report
- single-file authority audit report
- stage acceptance audit report
- chain acceptance audit report
- stage remediation report
- chain remediation report
- public-safe/IP-safe review report
- governance/meta audit report

A report must clearly declare which object type it is.
A stage remediation report is not the same as a chain acceptance report.

## 5. Mandatory report identity block

Every report should clearly state at minimum:
- object being audited or remediated
- exact scope
- authority basis
- evidence surfaces reviewed
- whether this is audit, remediation, or both
- the exact verdict being claimed

If a report lacks scope identity,
it is not report-complete.

## 6. Scope rule

Scope must be explicit.

A report must say:
- what is included
- what is excluded
- what was actually read
- what was not inspected
- whether the verdict is stage-local, chain-local, pack-local, or system-wide

Forbidden scope behavior:
- “all good now”
- “fixed”
- “complete”
without defined scope

## 7. Authority basis section

Every report must declare its authority basis.

At minimum it should identify:
- which authority file(s) governed the judgment
- whether the authority was draft or frozen
- whether project-doc authority was loaded first
- whether repo binding was part of the authority judgment

A report that does not identify its authority basis cannot justify a governed verdict.

## 8. Evidence surfaces section

A valid report must identify which evidence surfaces were actually reviewed.

Examples:
- runtime code files
- stage spec files
- validator files
- test files
- CI workflow files
- reports
- governance/meta files
- chain integration files

Forbidden behavior:
- implying broad repo proof while only a narrow subset was actually inspected
- claiming proof from files not actually read

## 9. Change section

A remediation report must explicitly distinguish:
- files created
- files modified
- files deleted
- files intentionally untouched

Rules:
- do not claim a file changed if it did not
- do not hide untouched files if they were relevant to the claimed fix
- do not omit created files when they are part of the proof surface

## 10. Command-log section

A report should include the exact validation commands run where relevant.

Examples:
- py_compile commands
- pytest commands
- validator execution commands
- grep/search verification commands
- governance/meta validator commands

Rules:
- command text should be explicit
- the result should be explicit
- skipped decisive proof must be called skipped
- gated proof must be called gated

A report may summarize command outputs.
It may not fabricate them.

## 11. Result labeling rule

The result section must distinguish clearly between:
- what was proven
- what was improved but not fully proven
- what remains risky
- what is still blocked
- what verdict is being claimed

Forbidden behavior:
- blending proven and assumed outcomes together
- reporting “all fixed” while material residual drift remains
- treating cleanup of one defect as proof of all downstream rights

## 12. Residual-risk section

A valid report must state residual risks honestly.

Residual risks may include:
- unrelated validator failures
- not-yet-inspected CI runs
- remaining shadow runtime risk
- draft authority not yet frozen
- partial chain coverage
- known but tolerated optional outputs
- pending calibration of adjacent files

Residual risks may not be omitted merely because the report wants a cleaner ending.

## 13. Reopen-condition section

A good report should state what would force the object to be reopened.

Examples:
- authority changes
- artifact shape changes
- validator/test path changes
- class vocabulary changes
- chain-binding changes
- CI path changes
- report precision defects found later

This keeps acceptance governed rather than sentimental.

## 14. Proof labeling rule

Every proof claim must be labeled at the correct strength.

Examples of acceptable proof labels:
- code presence proven
- structure validation proven
- decision validation proven
- runtime binding proven
- chain proof proven
- CI execution not independently observed
- report precision corrected
- final proof still gated
- final proof run for real

These labels help prevent false equivalence between weak and strong proof.

## 15. Structure vs decision proof reporting rule

Reports must explicitly distinguish:
- structure proof
from
- decision proof

Allowed report language:
- structural validator passes
- decision validator aligns with runtime
- structure only; semantic proof not yet complete
- stage shape corrected but final chain proof still pending

Forbidden report language:
- validator passed, therefore stage is correct
when only structure was checked

## 16. Local proof vs chain proof reporting rule

Reports must explicitly distinguish:
- stage-local proof
- local binder proof
- final chain proof

Examples:
- stage runtime tests passed
- pipeline-binding tests passed
- final 1 > 2 chain proof passed

These are not interchangeable.
A report that blurs them is misleading.

## 17. Optional vs required reporting rule

If a surface or artifact is optional/subordinate,
the report must say so clearly.

Rules:
- do not present optional artifacts as required contract truth
- do not understate required artifacts as optional
- do not leave the distinction ambiguous

This is important because many drift defects arise from promoting optional outputs into required contract truth.

## 18. Report precision rule

Report precision is mandatory.

Material precision defects include:
- wrong commit hash
- wrong file-modified claim
- wrong test count claim
- wrong artifact shape claim
- wrong final verdict label
- wrong gate status
- wrong description of what a test actually executed
- wrong description of optional vs required artifacts

A report with material precision defects may not receive clean PASS as evidence package.

## 19. Repo-consistency rule

A report must match current repo truth.

This means:
- if the file changed, the report may say it changed
- if the file did not change, the report may not say it changed
- if the test still contains old wording, the report may not claim it was rewritten
- if the gate is still on, the report may not claim final proof ran
- if the report is outdated, it must be corrected or downgraded

Repo truth beats report wording.

## 20. Authority-consistency rule

A report must also match authority truth.

This means:
- report language may not promote extra required artifacts when authority defines fewer
- report may not use stale class vocabularies
- report may not use stale verdict vocabularies
- report may not claim stronger comparability than authority allows
- report may not overclaim confidence or claim rights

A report may be consistent with code yet still drift from authority.
That still matters.

## 21. Public-safe reporting rule

If a report is intended for public-safe or reduced-detail use:
- it may simplify
- it may hide protected internals
- it may not hide material caution
- it may not hide blocked or unresolved meaning if material
- it may not use softer language to overclaim certainty

Public-safe reporting is still reporting.
It is not truth replacement.

## 22. Evidence-package completeness rule

An evidence package is complete only when it includes enough proof for the rights being claimed.

Examples:
- a stage PASS claim needs more than code presence
- a chain PASS claim needs real chain proof
- a report precision fix needs repo-verifiable correction
- a final remediation report needs actual validation outputs, not just intention

A package may be useful before it is complete.
It may not be treated as final evidence before it is complete.

## 23. Fake-pass patterns in reporting

Typical fake-pass reporting patterns include:
- “all passed” while decisive proof was skipped
- “integration proven” while test used synthetic final artifacts
- “file updated” when file was untouched
- “CI proves it” when CI path was not actually checked
- “none remaining” while material risks still exist
- “chain pass” while prior stage is still not active
- “optional artifact” still treated as required elsewhere

These must be explicitly guarded against.

## 24. Minimal section template for audit reports

A minimum audit report should contain:

1. OBJECT
2. SCOPE
3. AUTHORITY BASIS
4. EVIDENCE SURFACES REVIEWED
5. CHECKS PERFORMED
6. FINDINGS
7. VERDICT
8. RESIDUAL RISKS
9. REOPEN CONDITIONS

This is the minimum general standard.

## 25. Minimal section template for remediation reports

A minimum remediation report should contain:

1. ACTION PERFORMED
2. FILES CREATED
3. FILES MODIFIED
4. VALIDATION RUN
5. RESULT
6. REMAINING RISKS
7. EXACT REPORT PATH

This may be expanded,
but the minimum sections should remain identifiable.

## 26. Strong section template for stage remediation reports

A stronger stage remediation report should also include:
- root cause closed
- implementation path proof
- pipeline binding proof
- decision validation proof
- negative-case proof
- exact final verdict claim
- exact chain verdict claim where applicable

This is especially important for stages claimed PASS or chains claimed CHAIN_PASS.

## 27. Reporting downgrade rule

If evidence is not strong enough for the desired verdict,
the report must downgrade the verdict,
not stretch the evidence.

Examples:
- use WEAK_ASSURANCE instead of PASS
- use NOT_ACTIVE instead of PASS if final proof is missing
- use DRIFT instead of PASS if authority mismatch remains
- use UNKNOWN instead of guessing

Honest downgrade is higher-quality reporting than false pass.

## 28. Final rule

A valid MarSci reporting and evidence package system is one in which:
- scope is explicit
- authority basis is explicit
- evidence surfaces are explicit
- file-change claims are exact
- command claims are exact
- local proof is not confused with chain proof
- structure proof is not confused with decision proof
- residual risks are not hidden
- report language never outruns repo truth or authority truth

This file succeeds only when it makes reports strong enough to summarize truth without pretending to create truth.