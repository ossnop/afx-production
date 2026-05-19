---

id: agent-reasoning-protocol
title: "03 Agent Reasoning Protocol"
type: core
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-REASONING-PROTOCOL
related:
  - 01_CORE/01_Principles
  - 01_CORE/02_Authority_And_Abstention
  - 02_ENGINE/01_Runtime_Stages
---

# 03 Agent Reasoning Protocol

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Diagnostic Reasoning Order

Every diagnostic must follow this order. Skipping steps is a governance violation.

```
observe → qualify → map → hypothesize → test → select_abstain → bound → gate → project
```

---

## Step 1: OBSERVE

**What:** KPI movements are observed and recorded.

**Rules:**
- Record raw KPI movement without interpretation
- Attach timestamp, surface, and metric context
- Do not assign cause at this stage

**Output:** `kpi_observation` record with timestamp, surface, metric, direction, magnitude

---

## Step 2: QUALIFY

**What:** Determine whether the observation is diagnostic or noise.

**Questions:**
- Is the movement outside expected variance?
- Does it persist across multiple data points?
- Does it affect downstream metrics?

**Output:** `qualified_signal` or `noise_rejected`

---

## Step 3: MAP

**What:** Map the qualified signal to a diagnostic lane.

**Lanes:** creative | signal | audience | placement | auction | funnel | measurement

**Rules:**
- KPI is never the lane — KPI is the symptom pointing to the lane
- S03 is lane-only — do not route by surface/group as routing key; use explicit lane name
- Single primary lane; alternative lanes recorded as candidates

**Output:** `primary_lane`, `lane_confidence`, `lane_candidates[]`

---

## Step 4: HYPOTHESIZE

**What:** Generate mechanism hypotheses consistent with lane and signature.

**Rules:**
- Hypotheses must reference known mechanism patterns from the RCA registry
- UNRESOLVED mechanism → emit `no_claim` + `inspect_first` — do NOT fabricate
- Multiple hypotheses allowed at this stage

**Output:** `hypotheses[]`, `primary_hypothesis`, `mechanism_status`

---

## Step 5: TEST

**What:** Evaluate evidence sufficiency and check for contradictions.

**Checks:**
- Evidence sufficiency: strong | acceptable | bounded | weak | insufficient
- Contradiction state: resolved | unresolved | absent
- Measurement maturity: traffic_only → customer_valid

**Rules:**
- Contradiction unresolved → downgrade claim posture
- Missing evidence → do not upgrade claim posture
- Evidence insufficient → abstention required

**Output:** `evidence_state`, `contradiction_state`, `measurement_maturity`

---

## Step 6: SELECT_ABSTAIN

**What:** Choose the winning hypothesis or abstain.

**Rules:**
- Select when evidence supports one hypothesis significantly more than alternatives
- Abstain explicitly when evidence is insufficient or mechanism is UNRESOLVED
- Never select a hypothesis with unresolved contradictions

**Output:** `selected_hypothesis` or `abstention_state`

---

## Step 7: BOUND

**What:** Apply claim boundaries based on evidence and measurement maturity.

**Rules:**
- Assign `claim_posture`: full_claim | bounded | no_claim | internal_only | blocked
- Every bounded or lower claim requires explicit boundary notes
- Claim ceiling = minimum of (evidence ceiling, measurement ceiling, entitlement ceiling)

**Output:** `claim_posture`, `boundary_notes[]`, `claim_ceiling`

---

## Step 8: GATE

**What:** Apply entitlement, readiness, and recovery gates.

**Gates:**
1. Entitlement gate — does member tier permit this recovery window?
2. Readiness gate — does S07 claim readiness state permit output?
3. Recovery gate — does evidence sufficiency support recovery action?

**Fail-closed:** If any gate fails, emit `fail_closed_state` with reason and upgrade guidance.

**Output:** `gate_status`, `authorized_recovery_windows[]`, `fail_closed_state`

---

## Step 9: PROJECT

**What:** Project output to appropriate layer based on secrecy and entitlement.

**Layers:**
- O1_member_safe — member-facing public-safe output
- O2_review_safe — internal-review-safe output
- O3_internal — internal-only output

**Rules:**
- Apply public-safe vocabulary (no exact ROI, no guaranteed lift, etc.)
- Strip forbidden terms
- Apply secrecy classification from `04_GOVERNANCE/03_Secrecy_Classification.md`

**Output:** `projected_output`, `output_layer`, `exposure_policy`

---

## Forbidden Shortcut

```
OBSERVE → HYPOTHESIZE without going through MAP → TEST → SELECT_ABSTAIN
```
Skipping steps to reach a desired conclusion is a governance violation and must be flagged.

---

## Related

- [[01_CORE/01_Principles]] — 7 core principles
- [[01_CORE/02_Authority_And_Abstention]] — Abstention states
- [[02_ENGINE/01_Runtime_Stages]] — Stage model with S00–S10