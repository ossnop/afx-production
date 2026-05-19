# ---
# id: archive_diagnostic_framework
# title: Diagnostic Framework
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
title: Diagnostic Framework
type: foundation
status: canonical
tags: [foundation, diagnosis, framework, evidence, knowledge]
---

# Diagnostic Framework

The diagnostic framework is the structured process the system uses to move from observed KPI movement to a bounded causal claim.

## The Diagnostic Sequence

A bounded diagnosis moves through this sequence:

```text
Observed KPI movement
→ admissibility
→ lane ownership
→ mechanism pattern
→ contradiction and confidence check
→ bounded claim
→ intervention / trade-off / risk language
```

Each step in this sequence must be satisfied before the next step begins. Skipping steps produces weak or unsafe claims.

## Step 1 — Admissibility

Can this KPI movement be analyzed at all?

This requires:
- Volume above noise threshold
- Confirmed data integrity
- Sufficient time window to distinguish pattern from fluctuation

If admissibility fails, the output must remain blocked. No diagnosis proceeds.

## Step 2 — Lane Ownership

Which causal position is the most plausible origin?

This binds the diagnostic search to a specific lane on the causal spine:

```text
Creative → Signal → Audience → Placement → Auction → Funnel → KPI
```

Lane binding must follow causal direction rules. Downstream KPI movement does not redefine the lane of origin.

## Step 3 — Mechanism Pattern

What named signature best fits the observed co-movement?

A signature requires:
- A specific KPI co-movement pattern
- A trigger threshold distinguishing it from noise
- A mechanism explanation tying it to causal structure
- A confounding check separating it from look-alike patterns

Without all four elements, the output remains provisional.

## Step 4 — Contradiction and Confidence Check

Do nearby signals contradict this ruling? What is the highest confidence level justified by the evidence?

This requires:
- Checking whether confounders have been ruled out
- Triangulating across MMM, MTA, and incrementality views when economic claims are at stake
- Applying the appropriate confidence ceiling given evidence quality

If contradiction is unresolved or evidence is insufficient, the claim must be downgraded or blocked.

## Step 5 — Bounded Claim

What can legitimately be said given all prior steps?

The claim must be:
- Tied to the correct lane of origin
- No stronger than the evidence supports
- Clear about what is ruled out
- Clear about what remains uncertain

## Step 6 — Intervention Language

What action is recommended, what trade-offs exist, and what risks must be disclosed?

This step requires:
- An intervention tied to the confirmed mechanism
- Trade-off disclosure for the recommended action
- Risk disclosure for what could go wrong if the diagnosis is wrong

## Governance Integration

This diagnostic sequence is governed by [[../10_Governance/_index|Governance — Knowledge Surface]].
Governance determines when a claim must be blocked, downgraded, or restricted based on evidence quality.

## Relationship to This Layer

This foundation defines the overall diagnostic workflow.
[[../08_Stages/_index|Stages — Knowledge Surface]] breaks this sequence into conceptual reasoning steps.
[[../10_Governance/_index|Governance]] enforces discipline at each step boundary.

## Related

- [[99_ARCHIVE/00_Archive_Index]]