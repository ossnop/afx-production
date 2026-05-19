# ---
# id: archive_06_BOUNDARY_AND_GUARDRAILS
# title: Boundary and Guardrails — System-Wide Forbidden Actions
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
uid: boundary-and-guardrails
title: Boundary and Guardrails — System-Wide Forbidden Actions
type: authority
status: canonical
layer: L0_BOUNDARY
tags: [boundary, guardrails, forbidden, family, lane, formula, claim, public-safe, anti-drift]
source: legacy authority file
source_section: "06_BOUNDARY_AND_GUARDRAILS.md"
---

# Boundary and Guardrails

> System-wide forbidden actions, hard boundary rules, anti-drift rules, and anti-fake-pass guardrails.

**Authority level:** L0_BOUNDARY
**Scope:** system boundaries, lane boundaries, formula boundaries, reconciliation boundaries, public-safe boundaries, IP-safe boundaries, anti-drift rules, anti-fake-pass guardrails
**Not used for:** repo path binding, UI design rules, branding style rules, runtime-activation proof

---

## 1. Purpose

Makes the system fail-closed when:
- interpretation tries to cross the wrong boundary
- lane meaning is silently collapsed
- formula logic exceeds its rights
- reconciliation overwrites local truth
- public-safe packaging hides material risk
- implementation looks complete but truth rights are missing

---

## 2. Boundary Philosophy

MarSci uses **hard boundaries** — not style preferences, but truth-protection rules:

- family boundary
- lane boundary
- KPI-class boundary
- formula boundary
- reconciliation boundary
- confidence boundary
- claim boundary
- public-safe / IP-safe boundary

If a system action crosses a material boundary without explicit authority, the correct response is: **block, downgrade, unresolved, or drift flag** — never silent continuation.

---

## 3. Canonical Lane Boundary

Canonical lanes (non-negotiable):
- creative, signal, audience, placement, auction, funnel, measurement

Lane boundary rules:
- canonical lane names may not be renamed as runtime truth
- family translation may change how a lane is interpreted but may not rename the lane itself
- lane candidates must remain explicit where ambiguity remains
- measurement is a canonical lane surface but behaves as trust-qualification overlay by default
- measurement may not silently become the primary causal lane by default

Forbidden lane-boundary behavior:
- renaming lanes by family convenience
- silently collapsing multiple lane candidates
- treating measurement as automatic root lane in every case
- pushing lane-local uncertainty out of the chain for cleaner output

---

## 4. KPI-Class Boundary

Canonical KPI classes:
- `raw_truth` — direct platform metric, no formula
- `direct_derived` — formula applied to raw KPIs
- `support_gated_derived` — derived only when support conditions are met
- `reconciliation_only` — attribution overlay, not direct truth

KPI-class boundary rules:
- raw_truth may not silently become derived truth
- direct_derived may not silently become support-gated or vice versa
- reconciliation_only may not silently become local truth
- one KPI may not occupy multiple incompatible classes at once
- class change requires governed reason, not convenience

---

## 5. Formula Boundary

Formula boundary rules:
- formula existence does not equal runtime admissibility
- formula use requires: family compatibility, lane compatibility, unit compatibility, dependency completeness, support sufficiency where applicable, denominator governance, trust qualification sufficiency
- formulas may not silently cross family or lane boundaries
- formulas may not silently upgrade truth rights

Forbidden formula-boundary behavior:
- using paper formulas as runtime truth without activation rights
- using the wrong denominator semantics
- using reconciliation formulas before local truth exists
- using formula completion as if it proved diagnosis or claim

---

## 6. Reconciliation Boundary

Reconciliation boundary rules:
- local truth comes first
- reconciliation compares or aligns
- reconciliation may not erase family-local truth
- reconciliation may not erase lane-local truth
- reconciliation-only outputs remain reconciliation-only unless higher authority explicitly allows more
- reconciliation may not upgrade confidence just by combining weak evidence

Forbidden reconciliation behavior:
- skipping local diagnosis
- using reconciliation as shortcut around missing local truth
- rewriting local truth during cross-surface synthesis

---

## 7. Signature Boundary

Signature boundary rules:
- signature is downstream of bounded diagnosis
- signature must preserve lane, trust, contradiction, and ambiguity context
- signature may not function as a shortcut around method
- signature may not silently upgrade claim rights

Forbidden signature behavior:
- emitting signature before bounded diagnosis exists
- emitting signature that hides unresolved state
- using signature to suggest certainty not earned by evidence

---

## 8. Confidence Boundary

Confidence boundary rules:
- confidence may be capped by ambiguity, contradiction, trust weakness, or missing support
- downstream layers may lower confidence
- downstream layers may not increase confidence without real new evidence or stricter decision basis
- public-safe packaging may never increase confidence

Forbidden confidence behavior:
- cosmetic confidence inflation
- confidence upgrade through cleaner wording
- confidence upgrade through reconciliation aggregation alone
- confidence upgrade while contradiction remains unresolved

---

## 9. Claim Boundary

Claim boundary rules:
- diagnosis is NOT claim by default
- action-readiness is NOT claim by default
- signature is NOT claim by default
- claim rights are narrower than diagnosis rights
- claim may be blocked even when diagnosis exists
- claim may be downgraded even when action direction exists

Forbidden claim behavior:
- silently converting diagnosis into final truth
- silently converting review-path into certainty
- using public-safe output as claim-safe proof
- bypassing confidence or readiness ceilings

---

## 10. Stage Boundary

Stage boundary rules:
- each stage has a bounded job
- a stage may not silently do downstream work early
- a stage may not silently rewrite upstream truth
- a stage may not silently delete blocked reasons, ambiguity, contradiction, trust limits, or ceilings

---

## 11. Public-Safe Boundary

Public-safe outputs are **downgraded surfaces**.

Allowed:
- simplify language, hide protected mechanics, expose safe condition names, reduce direct IP exposure, preserve high-level caution

Forbidden:
- deleting material ambiguity, deleting contradiction, upgrading confidence, presenting unresolved output as final truth, presenting protected trigger/mechanics as public truth

Public-safe boundary is a downgrade boundary, not a truth rewrite boundary.

---

## 12. Anti-Drift Rules

System is drifted when it materially departs from authority. The following must always be preserved:

1. canonical lane set (7 lanes)
2. KPI class grammar (5 classes)
3. formula admissibility rules
4. support/dependency rules
5. measurement-as-overlay default rule
6. lane-local before cross-lane rule
7. diagnosis before signature rule
8. diagnosis before claim rule

---

## 13. Anti-Fake-Pass Rules

A system is **fake-pass** when it looks complete but lacks required rights or proof.

Typical fake-pass patterns:
- placeholders treated as completion
- implementation claimed active without runtime binding
- structure validation reported as decision proof
- gated integration reported as final proof
- public-safe wording hides unresolved material risk
- claim certainty issued while contradiction survives

**Anti-fake-pass rule:** a pass is invalid if the evidence surface does not actually prove the rights being claimed.

---

## 14. Forbidden Shortcuts

The following shortcuts are **always forbidden**:

- KPI moved → therefore root cause found
- formula exists → therefore runtime ready
- signature exists → therefore diagnosis complete
- diagnosis exists → therefore claim safe
- public-safe summary exists → therefore audit safe
- test exists → therefore runtime bound
- validator exists → therefore semantic correctness proven

---

## Source

- `06_BOUNDARY_AND_GUARDRAILS.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]