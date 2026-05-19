# ---
# id: archive_causal_chain_reasoning
# title: Causal Chain Reasoning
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
title: Causal Chain Reasoning
type: foundation
status: canonical
tags: [foundation, causal, chain, reasoning, knowledge]
---

# Causal Chain Reasoning

Causal chain reasoning is the discipline of tracing observed KPI movement to its most plausible mechanistic origin, then reasoning forward to confirm or rule out that explanation.

## The Core Question

When a KPI moves, the system must answer:
1. Where in the causal chain did the mechanism begin?
2. How does the observed KPI pattern follow from that origin?
3. What would be true if this mechanism were NOT the cause?

This is distinct from correlation reasoning, which asks only whether two things move together.

## Causal Direction Rule

**Downstream KPI movement never redefines the lane of origin.**

The funnel is downstream of the auction. The auction is downstream of placement. Placement is downstream of audience. Audience is downstream of signal. Signal is downstream of creative.

When creative degrades:
- signal quality may degrade
- audience quality may degrade
- auction pressure may shift
- funnel conversion may weaken
- KPI may collapse

But the KPI collapse does not mean the lane of origin was funnel. The origin was creative. Everything else is downstream consequence.

## Forward Chaining

From a plausible origin, reason forward to predict what should be true:

If creative fatigue is the origin:
- CTR should weaken first
- Repetition or saturation evidence should appear
- Downstream efficiency should follow
- Auction behavior may or may not shift depending on competitive response

If the observed pattern matches the prediction, confidence increases.

## Backward Chaining

From an observed KPI pattern, reason backward to identify plausible origins:

If CPM rises and CPC rises but CTR is stable:
- Auction pressure is a plausible explanation
- Creative degradation is less plausible (CTR would likely shift first)
- Funnel friction is less plausible (CTR and CPM would not lead)

## Confounding Check

Multiple mechanisms can produce similar KPI movement. A good causal chain reasoning process:

1. Identifies the most plausible primary lane
2. Rules out the most likely confounders
3. Binds the claim to the lane with the strongest forward-chaining support

If confounders cannot be ruled out, the claim must be downgraded or blocked.

## The paid_media Causal Spine

```text
Creative → Signal → Audience → Placement → Auction → Funnel → KPI
```

This spine defines the canonical within-family causal ordering for paid_media diagnosis.

Movement through this chain is directional. Downstream effects do not retroactively redefine upstream origins.

## Meta-Chain (Cross-Family)

At the system level:

```text
paid_media → owned_earned_measurement → marketplace_commerce / brand_commerce_crm → app_product_lifecycle
```

paid_media often acts as an upstream demand or traffic source. Cross-family causal claims require stronger evidence than within-family claims.

## Relationship to This Layer

This foundation establishes the reasoning primitive.
[[../06_Lanes/_index|Lanes]] apply this reasoning to specific causal positions.
[[../09_Signatures/_index|Signatures]] name recurring mechanism patterns that follow this reasoning discipline.

## Related

- [[99_ARCHIVE/00_Archive_Index]]