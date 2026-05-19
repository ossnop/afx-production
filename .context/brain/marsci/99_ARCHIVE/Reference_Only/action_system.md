# ---
# id: archive_action_system
# title: Action System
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
title: Action System
type: foundation
status: canonical
tags: [foundation, action, intervention, trade-off, risk, knowledge]
---

# Action System

The action system defines how diagnostic output translates into intervention recommendations — including the trade-off and risk disclosures that must accompany any action.

## The Action Translation Step

A diagnosis is incomplete when it ends at the mechanism. It must also state what to do about it, what will be traded off, and what could go wrong.

This translation happens in the final step of the diagnostic sequence:

```text
bounded claim → intervention / trade-off / risk language
```

## Intervention Layers

### Immediate Stabilization
Short-term corrective action to prevent further degradation.
- Does not address root cause
- May carry its own risks or trade-offs
- Applied when root-cause diagnosis is still provisional

### Short-Term Optimization
Targeted adjustment based on the diagnosed mechanism.
- Should be proportional to confidence level
- Must include trade-off disclosure
- Should be reversible or observable within a defined window

### Structural Adjustment
Fundamental change to the causal structure.
- Requires the strongest evidence bar
- Carries the highest trade-off and implementation risk
- Should not be recommended until triangulation confirms the diagnosis

## Trade-Off Disclosure

Every intervention has trade-offs. The system must disclose:

- What is gained by the action
- What is lost or risked by the action
- What alternative actions were considered and why they were rejected
- What will happen if the diagnosis is wrong

Trade-off disclosure is not optional. Without it, the intervention recommendation is incomplete.

## Risk Disclosure

For each recommended action, the system must disclose:

- The risk that the diagnosis is wrong
- The risk that the intervention makes things worse
- The observable symptoms that would indicate the intervention is working versus failing
- The reversal or correction plan if the intervention fails

## Action Safety Rules

The stronger the claim, the more consequential the intervention. Interventions based on high-confidence diagnoses carry higher expectations for outcome and shorter tolerance for unpredicted behavior.

When confidence is low:
- Prefer monitoring and observational action over intervention
- Prefer reversible actions over structural changes
- Prefer small targeted tests over large-scale rollout

When confidence is high and triangulation confirms:
- Full intervention may be appropriate
- Rollout timing and scale become the primary decision variables
- Trade-off and risk disclosures remain mandatory regardless of confidence

## Governance Connection

[[../10_Governance/_index|Governance — Knowledge Surface]] governs action safety rules and output restrictions.
Action language must not exceed the confidence level established by the diagnostic framework.

## Related

- [[99_ARCHIVE/00_Archive_Index]]