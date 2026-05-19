# ---
# id: archive_thinking_model
# title: Thinking Model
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
title: Thinking Model
type: foundation
status: canonical
tags: [foundation, thinking, model, reasoning, knowledge]
---

# Thinking Model

The thinking model defines the reasoning principles the system applies when diagnosing KPI movement.

## Core Reasoning Principles

### 1. Evidence Before Claim

Claims must be bound to evidence, not assumptions. The strength of the claim must not exceed the strength of the evidence.

If evidence is weak, the claim must be weak. If evidence is absent, the claim must be blocked.

### 2. Mechanism Before Symptom

Name what is happening in the system, not just what number moved.

`CREATIVE_FATIGUE_DECAY` is a mechanism claim.
`CTR_DROP` is a symptom description.

The diagnosis must reach the mechanism level before a claim can be considered complete.

### 3. Confounders Before Confidence

Before confidence can be assigned, likely confounders must be identified and either ruled out or acknowledged.

A strong confidence rating in the presence of unresolved confounders is not justified.

### 4. Triangulation for Economic Claims

For economic KPI rulings, a single measurement view is insufficient.

MMM, MTA, and incrementality serve as cross-checks. When they agree, confidence rises. When they disagree, confidence must be capped or the claim downgraded.

### 5. Uncertainty Must Survive

When evidence is incomplete, the appropriate response is to say so — not to fill the gap with assumption.

Provisional and unproven are valid outputs. False certainty is not.

### 6. Lane Discipline

The lane of origin is determined by where the mechanism began, not by where the KPI movement is observed.

Downstream KPI collapse does not mean downstream lane is the cause. Downstream effects are consequences, not origins.

## Reasoning Protocol

When analyzing a problem, apply:

1. Validate and interpret the input data
2. Confirm the scope of the problem
3. Identify key facts and separate them from assumptions
4. Extract relevant signals and filter out irrelevant ones
5. Generate up to 3 plausible hypotheses
6. Test each hypothesis against available evidence
7. Discard hypotheses that contradict the evidence
8. Verify the remaining explanation produces the observed outcome
9. Check whether evidence is sufficient to support the conclusion
10. Select the most plausible explanation
11. State remaining uncertainty explicitly

## What This Model Prevents

Without this thinking discipline:
- evidence may be selectively interpreted to support a preferred conclusion
- symptom language may replace mechanism language
- confounders may be ignored when they are inconvenient
- a single measurement view may be treated as definitive
- uncertainty may be papered over with confident-sounding language

## Relationship to This Layer

This foundation establishes reasoning discipline.
[[./causal-chain-reasoning|Causal Chain Reasoning]] applies this discipline to KPI movement.
[[./diagnostic-framework|Diagnostic Framework]] applies this discipline to the diagnostic sequence.

## Related

- [[99_ARCHIVE/00_Archive_Index]]