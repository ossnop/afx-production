Title: BOUNDARY AND GUARDRAILS
Authority level: L0_BOUNDARY
Scope: system boundaries, family boundaries, lane boundaries, formula boundaries, public-safe boundaries, IP-safe boundaries, anti-drift rules, and anti-fake-pass guardrails across the 5-family MarSci system
Overrides: none
Overridden by: 00_MASTER_AUTHORITY_INDEX.md
Used for: deciding what the system is forbidden to do, what cross-boundary actions require special authority, and what conditions automatically invalidate an audit or runtime interpretation
Not used for: repo path binding, UI design rules, branding style rules, or runtime-activation proof
Last updated: [fill date]

# 06_BOUNDARY_AND_GUARDRAILS

## 1. Purpose

This file defines the boundaries and guardrails of MarSci.

Its purpose is to make the system fail-closed when:
- interpretation tries to cross the wrong family boundary
- lane meaning is silently collapsed
- formula logic exceeds its rights
- reconciliation overwrites local truth
- public-safe packaging hides material risk
- implementation looks complete but truth rights are missing

This file exists to answer:
- what the system must never do
- what must be blocked immediately
- what must be downgraded
- what may only happen under explicit governed authority
- what counts as drift
- what counts as fake pass

## 2. Boundary philosophy

A diagnostic system becomes dangerous when boundaries are treated as optional.

MarSci therefore uses hard boundaries:
- family boundary
- lane boundary
- KPI-class boundary
- formula boundary
- reconciliation boundary
- confidence boundary
- claim boundary
- public-safe / IP-safe boundary

A boundary is not a style preference.
A boundary is a truth-protection rule.

## 3. System-wide hard rule

If a system action crosses a material boundary without explicit authority,
the correct response is:
- block
- downgrade
- unresolved
- drift flag
but never silent continuation

No stage, test, validator, or report may act as if unauthorized boundary crossing is harmless.

## 4. Canonical family boundary

The canonical family set is exactly:

- paid_media
- owned_earned_measurement
- brand_commerce_crm
- marketplace_commerce
- app_product_lifecycle

Family boundary rules:
- every runtime interpretation must bind to one family before becoming local truth
- the same KPI concept may exist in multiple families
- the same KPI concept does not automatically carry the same formula rights in every family
- the same KPI concept does not automatically carry the same lane meaning in every family
- cross-family reading is not local truth by default
- reconciliation may compare family-local truth
- reconciliation may not overwrite family-local truth silently

Forbidden family-boundary behavior:
- treating a KPI as family-free runtime truth
- silently borrowing support metrics from another family
- silently borrowing formulas from another family
- silently claiming cross-family comparability without a governed basis
- overwriting one family’s truth with another family’s convenience output

## 5. Canonical lane boundary

Canonical lanes are:

- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

Lane boundary rules:
- canonical lane names may not be renamed as runtime truth
- family translation may change how a lane is interpreted
- family translation may not rename the lane itself
- lane candidates must remain explicit where ambiguity remains
- measurement is a canonical lane surface but behaves as trust-qualification overlay by default
- measurement may not silently become the primary causal lane by default

Forbidden lane-boundary behavior:
- renaming lanes by family convenience
- silently collapsing multiple lane candidates
- treating branch wording as hidden lane truth
- treating measurement as automatic root lane in every case
- pushing lane-local uncertainty out of the chain for cleaner output

## 6. Universal KPI boundary

Universal KPI is allowed at semantic level.
It is not allowed to bypass runtime binding.

Universal KPI boundary rules:
- a source metric may normalize to a universal semantic candidate
- a universal semantic candidate may not become runtime truth without:
  - family binding
  - lane binding
  - KPI class assignment
  - formula admissibility
  - dependency/support admissibility
  - trust qualification where relevant

Forbidden universal-KPI behavior:
- assuming the same universal KPI means the same runtime rights in all families
- assuming universal semantic equivalence means formula equivalence
- assuming universal name equivalence means claim equivalence
- using universal KPI language to bypass local truth boundaries

## 7. KPI-class boundary

Canonical KPI classes are:
- raw_truth
- direct_derived
- support_gated_derived
- reconciliation_only

KPI-class boundary rules:
- raw_truth may not silently become derived truth
- direct_derived may not silently become support-gated or vice versa
- reconciliation_only may not silently become local truth
- one KPI may not occupy multiple incompatible classes at once
- class change requires governed reason, not convenience

Forbidden KPI-class behavior:
- flattening all KPIs into one metric layer
- treating reconciliation-only as if it were family-local truth
- upgrading a blocked support-gated KPI into usable truth by low-confidence guess
- using implementation aliases that hide class drift

## 8. Formula boundary

Formula boundary rules:
- formula existence does not equal runtime admissibility
- formula use requires:
  - family compatibility
  - lane compatibility
  - unit compatibility
  - dependency completeness
  - support sufficiency where applicable
  - denominator governance
  - trust qualification sufficiency
- formulas may not silently cross family or lane boundaries
- formulas may not silently upgrade truth rights

Forbidden formula-boundary behavior:
- using paper formulas as runtime truth without activation rights
- using the wrong denominator semantics
- using borrowed support metrics from the wrong truth domain
- using reconciliation formulas before local truth exists
- using formula completion as if it proved diagnosis or claim

## 9. Dependency and support boundary

Dependency boundary rules:
- required dependencies must exist in the correct ownership domain
- support metrics must exist in the correct ownership domain
- dependency absence must be explicit
- support absence must be explicit
- blocked or unresolved behavior is mandatory where support is required

Forbidden dependency behavior:
- silent fallback when dependencies are missing
- support borrowing from another family/lane
- treating missing support as merely “lower confidence” when the class grammar requires block
- using untraceable support metrics

## 10. Statistical boundary

Statistics are subordinate to governed truth.

Statistical boundary rules:
- no statistical interpretation before admissibility
- no baseline comparison without valid baseline scope
- no threshold interpretation without threshold scope
- no anomaly interpretation as if it were root cause by itself
- no statistical significance language unless the system explicitly governs that layer

Forbidden statistical behavior:
- treating percent change as diagnosis
- treating volatility as certainty
- using anomaly labels without context
- using threshold bands without family/lane/KPI scope
- silently converting descriptive movement into claim

## 11. Reconciliation boundary

Reconciliation boundary rules:
- local truth comes first
- reconciliation compares or aligns
- reconciliation may not erase family-local truth
- reconciliation may not erase lane-local truth
- reconciliation-only outputs remain reconciliation-only unless higher authority explicitly allows more
- reconciliation may not upgrade confidence just by combining weak evidence

Forbidden reconciliation behavior:
- skipping local diagnosis
- using reconciliation as shortcut around missing family-local truth
- rewriting local truth during cross-family synthesis
- using reconciliation output as if it were source-owned truth

## 12. Signature boundary

Signature boundary rules:
- signature is downstream of bounded diagnosis
- signature must preserve family, lane, trust, contradiction, and ambiguity context
- signature may not function as a shortcut around method
- signature may not silently upgrade claim rights

Forbidden signature behavior:
- emitting signature before bounded diagnosis exists
- emitting signature that hides unresolved state
- using signature to suggest certainty not earned by evidence
- treating a signature label as self-validating proof

## 13. Confidence boundary

Confidence boundary rules:
- confidence may be capped by ambiguity
- confidence may be capped by contradiction
- confidence may be capped by trust weakness
- confidence may be capped by missing support
- downstream layers may lower confidence
- downstream layers may not increase confidence without real new evidence or stricter decision basis
- public-safe packaging may never increase confidence

Forbidden confidence behavior:
- cosmetic confidence inflation
- confidence upgrade through cleaner wording
- confidence upgrade through reconciliation aggregation alone
- confidence upgrade while contradiction remains unresolved

## 14. Claim boundary

Claim boundary rules:
- diagnosis is not claim by default
- action-readiness is not claim by default
- signature is not claim by default
- claim rights are narrower than diagnosis rights
- claim may be blocked even when diagnosis exists
- claim may be downgraded even when action direction exists

Forbidden claim behavior:
- silently converting diagnosis into final truth
- silently converting review-path into certainty
- using public-safe output as claim-safe proof
- bypassing confidence or readiness ceilings

## 15. Stage boundary

Stage boundary rules:
- each stage has a bounded job
- a stage may not silently do downstream work early
- a stage may not silently rewrite upstream truth
- a stage may not silently delete blocked reasons, ambiguity, contradiction, trust limits, or ceilings

Forbidden stage-boundary behavior:
- source stage deriving final diagnosis
- derivation stage packaging public-safe output
- rendering stage upgrading claim
- claim stage rewriting upstream truth
- downstream synthesis deleting upstream uncertainty

## 16. Chain boundary

Chain boundary rules:
- every adjacent handoff must preserve required truth and limits
- chain continuity must preserve:
  - provenance
  - ownership
  - blocked reasons
  - ambiguity
  - contradiction
  - trust qualification
  - confidence ceiling
  - claim ceiling
- no chain may silently switch to a shadow runtime
- no chain may silently validate a different artifact shape than the runtime emits

Forbidden chain-boundary behavior:
- happy-path-only proof reported as complete chain proof
- synthetic final artifacts used as fake upstream truth
- gated integration still reported as final pass
- validator/runtime contract mismatch hidden inside tests

## 17. Public-safe boundary

Public-safe and Lite-safe outputs are downgraded surfaces.

Allowed behavior:
- simplify language
- hide protected mechanics
- expose safe condition names
- reduce direct IP exposure
- preserve high-level caution

Forbidden behavior:
- deleting material ambiguity
- deleting contradiction
- upgrading confidence
- presenting unresolved output as final truth
- presenting protected trigger/mechanics as public truth

Public-safe boundary is a downgrade boundary, not a truth rewrite boundary.

## 18. IP-safe boundary

IP-safe rules apply when the system contains protected mechanics, formulas, signature internals, or diagnostic triggers.

Allowed IP-safe behavior:
- hide proprietary formula structure publicly
- hide signature triggers publicly
- expose safe names or public-safe aliases
- keep technical truth internally while reducing exposure externally

Forbidden IP-safe behavior:
- deleting caution to hide IP
- deleting technical meaning to hide IP
- rewriting truth into false certainty to avoid revealing detail
- exposing protected internal trigger logic on public-safe surfaces

## 19. Anti-drift rules

A system is drifted when it materially departs from authority.
The following must always be preserved to avoid drift:

- canonical family set
- canonical lane set
- KPI class grammar
- formula admissibility rules
- support/dependency rules
- measurement-as-overlay default rule
- family-local before cross-family rule
- lane-local before cross-lane rule
- diagnosis before signature rule
- diagnosis before claim rule

If any of these are violated, the system is drifted even if outputs still look clean.

## 20. Anti-fake-pass rules

A system is fake-pass when it looks complete but lacks required rights or proof.

Typical fake-pass patterns:
- placeholders treated as completion
- implementation claimed active without runtime binding
- structure validation reported as decision proof
- gated integration reported as final proof
- public-safe wording hides unresolved material risk
- claim certainty issued while contradiction survives
- formula design docs treated as runtime activation proof

Anti-fake-pass rule:
a pass is invalid if the evidence surface does not actually prove the rights being claimed.

## 21. Forbidden shortcuts

The following shortcuts are always forbidden:

- KPI moved -> therefore root cause found
- formula exists -> therefore runtime ready
- family packaged -> therefore reconciliation safe
- signature exists -> therefore diagnosis complete
- diagnosis exists -> therefore claim safe
- public-safe summary exists -> therefore audit safe
- test exists -> therefore runtime bound
- validator exists -> therefore semantic correctness proven

## 22. Boundary conflict rule

When a boundary conflict is found:
- do not silently merge conflicting claims
- mark the conflicting lower layer as drifted, blocked, unresolved, or reference-only
- escalate if the conflict changes:
  - theory
  - family ownership
  - lane meaning
  - formula admissibility
  - trust interpretation
  - confidence rights
  - claim rights

## 23. Boundary enforcement rule

Boundary enforcement is mandatory, not optional.

If a boundary is materially violated:
- block the action
- downgrade the action
- withhold pass
- or reopen the audit

The system may not continue silently just because output generation is technically possible.

## 24. Final rule

A valid MarSci system is one in which:
- every interpretation stays inside its rights
- every cross-boundary move is governed
- every unresolved limit survives honestly
- every downgrade is explicit
- every pass is earned
- and no convenience layer overrides truth boundaries

This file succeeds only when it prevents the system from appearing correct while crossing boundaries it was never authorized to cross.