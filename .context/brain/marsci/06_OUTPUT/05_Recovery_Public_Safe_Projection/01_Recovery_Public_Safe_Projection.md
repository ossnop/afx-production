---

uid: recovery-public-safe-projection
title: Recovery Public-Safe Projection — Forbidden Phrases and Safe Output Templates
type: governance
status: canonical
layer: L4
tags: [public-safe, projection, recovery, forbidden-phrases, safe-replacements, output-sanitization]
secrecy: INTERNAL
source_ids:
  - USER-DIR-001
---

# Recovery Public-Safe Projection — Forbidden Phrases and Safe Output Templates

> Governs what language may and may not appear in recovery-related public-facing output.
> All recovery outputs must be sanitized before delivery. No guaranteed claims, no AI runtime language, no human-review framing.
> S10 must not fabricate recovery logic — only package outputs authorized by the recovery entitlement gate.

---

## Non-Negotiable Rules

1. **No guaranteed recovery claims.** Recovery is always framed as "expected improvement path under current assumptions."
2. **No exact lift or exact ROI claims.** Use "estimated lift range" or "estimated return based on available data."
3. **No proven root cause language.** Use "likely primary factor based on evidence."
4. **No AI runtime claims.** "AI recommends" → "diagnostic recommendation."
5. **No human review / HITL language.** "Human review required" → "additional evidence required."
6. **No family dependency.** "Family" → "group."
7. **No threshold matrix exposure.** Use "internal diagnostic rule."
8. **No internal scoring exposure.** Use "confidence band."
9. **S10 must not create new recovery logic.** S10 may only package authorized outputs.

---

## Forbidden Public Phrases

The following phrases are **forbidden in all public-facing recovery output**:

| Forbidden Phrase | Category |
|---|---|
| `guaranteed recovery` | outcome_claim |
| `exact lift` | outcome_claim |
| `exact ROI` | outcome_claim |
| `root cause proven` | causal_claim |
| `AI recommends` | AI_runtime |
| `AI approved` | AI_runtime |
| `human review required` | HITL |
| `HITL` | HITL |
| `human-in-the-loop` | HITL |
| `human approval` | HITL |
| `family` | family_dependency |
| `family_key` | family_dependency |
| `threshold_matrix` | internal_exposure |
| `internal scoring` | internal_exposure |
| `black-box decision` | internal_exposure |
| `proven` | causal_claim |
| `definite` | causal_claim |
| `certain` | causal_claim |

---

## Safe Replacements

| Forbidden | Safe Replacement |
|---|---|
| `guaranteed recovery` | `expected improvement path under current assumptions` |
| `exact lift` | `estimated lift range` |
| `exact ROI` | `estimated return based on available data` |
| `root cause proven` | `likely primary factor based on evidence` |
| `AI recommends` | `diagnostic recommendation` |
| `AI approved` | `governed diagnostic output` |
| `human review required` | `additional evidence required before proceeding` |
| `HITL` | `governance boundary` |
| `human-in-the-loop` | `automated abstention boundary` |
| `human approval` | `governed authorization gate` |
| `family` | `group` or `platform_domain` |
| `family_key` | `group_key` |
| `threshold_matrix` | `internal diagnostic rule` |
| `internal scoring` | `confidence band` |
| `black-box decision` | `algorithmic recommendation` |
| `proven root cause` | `likely primary factor` |
| `definite improvement` | `expected improvement path` |

---

## Lite Output Template

**Title:** Low-Intensity Structural Recovery

Required sections:

1. **what_changed** — What was observed to change, in bounded language
2. **likely_diagnostic_center** — Bounded mechanism hypothesis; not a proven cause
3. **why_this_is_bounded** — Explicit explanation of why the claim is limited by available evidence
4. **30d_structural_fix_direction** — Structural repair direction; no urgent action framing
5. **what_to_inspect_first** — Inspection priority; observational only
6. **what_not_to_change_yet** — Explicit list of actions not yet warranted
7. **validation_needed** — What evidence would support a stronger claim

**Boundary note required on every Lite recovery output:**

> "Lite includes low-intensity structural recovery guidance only. Urgent stabilization and active optimization workflows are not included. All recommendations are bounded by available data and measurement readiness."

---

## Pro / Govern Output Template

**Title:** Recovery Protocol

Required sections:

1. **what_changed** — Observed diagnostic change
2. **likely_diagnostic_center** — Primary mechanism hypothesis with evidence summary
3. **evidence_summary** — What evidence supports the recommendation
4. **limiting_evidence** — What evidence gaps constrain the claim ceiling
5. **recovery_window** — Which window is active (W1/W2/W3)
6. **action_sequence** — Ordered action recommendations with evidence backing
7. **risk** — What could go wrong; explicit risk acknowledgment
8. **validation_path** — How to confirm the recommendation is working
9. **success_criteria** — What success looks like, expressed as measurable conditions

**Govern-only additional sections:**

10. **audit_trail** — Evidence chain for governance review
11. **claim_boundary_pack** — Explicit claim ceiling and limitations

**Boundary note required on every Pro/Govern recovery output:**

> "Action depth depends on evidence sufficiency, measurement maturity, and contradiction state. All recovery recommendations remain bounded by available evidence and measurement readiness gates."

---

## Output Sanitization Checklist

Before any recovery output is delivered:

- [ ] No `guaranteed`, `proven`, `exact`, `definite`, `certain` language in outcome claims
- [ ] No `family`, `family_key`, `threshold_matrix`, `internal_scoring`, `black-box` language
- [ ] No `AI recommends`, `AI approved`, `AI runtime`, `ML runtime`, `DeepSHAP`, `neural network`, `autoencoder`, `agentic AI`, `LLM agent` language
- [ ] No `human review`, `HITL`, `human-in-the-loop`, `human approval` language
- [ ] All `family` references replaced with `group` or `platform_domain`
- [ ] All outcome claims capped with uncertainty language ("estimated", "expected path", "likely")
- [ ] Claim ceiling documented and displayed
- [ ] Validation path required for all recovery recommendations
- [ ] Lite boundary note included for Lite-tier outputs
- [ ] S10 has not introduced new recovery logic — only repackaged authorized outputs

---

## S10 Packaging Constraint

**S10 must not create new recovery logic.**

S10 may only:
- Repackage recovery outputs authorized by the recovery entitlement gate
- Apply public-safe projection sanitization to authorized recovery content
- Map authorized recovery outputs to dashboard bundle fields
- Apply bundle exposure policy to recovery content

S10 must not:
- Generate new diagnostic claims
- Create new recovery recommendations
- Introduce causal claims not present in upstream outputs
- Expose internal scoring or threshold language
- Remove required boundary notes

**Violation:** Any S10 output that introduces new recovery logic or removes required boundary notes is a governance failure and must be flagged in the audit trail.

---

## Source

- `recovery-tier-entitlement-supplement.md` (user-supplied canonical)
- `06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md` — public-safe vocabulary rules
- `FULL_LIST_INTEGRATION_MATRIX.md` — HITL/family sanitization mapping
- `06_OUTPUT/_index.md` — output bundle structure and S10 constraints