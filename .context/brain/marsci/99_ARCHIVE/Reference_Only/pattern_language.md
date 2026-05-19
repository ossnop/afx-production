# ---
# id: archive_pattern_language
# title: Pattern Language — Mechanism Names, not Symptom Names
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
title: Pattern Language — Mechanism Names, not Symptom Names
type: atomic
status: canonical
tags: [atomic, foundations, pattern, signature]
---

# Pattern Language

> Every named signature must state its **mechanism**, not its **symptom**. The name is the ruling in miniature: reading the name tells the analyst which lane caused what effect by what causal pathway.

## The Naming Rule

A pattern name has three components:

```
<Originating Lane Mechanism>  →  <Chain Effect>  [→ <Observed Symptom, optional>]
```

Examples:

- `Creative Fatigue → CTR Decay` (mechanism: repeated exposure saturating hook response → effect at Funnel)
- `Audience Saturation → Frequency Ceiling → CPA Rise` (audience reach exhausted → funnel cost degradation)
- `Auction Pressure → CPM Spike → Reach Collapse` (auction densifies → downstream placement yield drops)

A name that states only the effect (`CTR Drop`) is **rejected** and returned for renaming.

## Mechanism-First Check

Before admitting a pattern, verify:

1. **Does the name identify an originating lane?** If no → reject.
2. **Does the name state a mechanism** (e.g., saturation, fatigue, selection, spillover)? If no → reject.
3. **Is the downstream effect stated on the chain?** (must be on a downstream lane relative to origin) If no → reject.
4. **Is the effect-to-symptom mapping falsifiable?** If not → reject.

See [[10-core-principles|Principle 4 — Signature = Mechanism, not Symptom]].

## Canonical Mechanism Vocabulary (partial)

| Category | Mechanisms |
|---|---|
| Exposure dynamics | saturation, fatigue, decay, novelty-drop |
| Audience dynamics | cohort-drift, frequency-ceiling, cannibalization, spillover |
| Auction dynamics | pressure, selection-bias, pacing-drag, bid-compression |
| Signal dynamics | capture-loss, intent-misclassification, volume-collapse |
| Placement dynamics | inventory-dilution, viewability-collapse, slot-devaluation |
| Funnel dynamics | drop-off, latency, abandon-spike, conversion-misattribution |
| Measurement dynamics | attribution-drift, calibration-decay, deduplication-gap |

## Signature Note Structure

Every signature note (`09_Signatures/<name>.md`) must contain:

1. **Name** — mechanism-first, chain-positioned.
2. **Originating lane** + **affected lane(s)**.
3. **Mechanism statement** — the causal story in one paragraph.
4. **Detection criteria** — numeric thresholds, volume gates, distribution checks.
5. **Confounders** — what could look like this pattern but isn't.
6. **Action implication** — which lane change resolves it, with expected downstream.
7. **Sources** — academic anchor(s).

## Anti-pattern Names (always rejected)

| Name | Why rejected |
|---|---|
| `CTR Drop` | Symptom only, no mechanism, no lane |
| `Bad Creative` | Vague, not a mechanism |
| `Audience Problem` | Lane-ambiguous, not a mechanism |
| `Engagement Dip` | Cross-lane composite, no origin |
| `AI Inefficiency` | Not falsifiable, no mechanism |

## Related

- [[causal-chain-reasoning]]
- [[10-core-principles]]
- [[diagnostic-framework]]
- [[../09_Signatures/_index|09 · Signatures]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]