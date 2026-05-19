---

uid: lanes-index
title: Lanes — Knowledge Surface
type: moc
status: canonical
tags: [moc, lanes, causal, paid_media, knowledge]
secrecy: INTERNAL
---

# 06 · Lanes

> Causal positions in the system — not KPI buckets, not reporting dimensions, not media labels.

## The Canonical paid_media Spine

```
Creative → Signal → Audience → Placement → Auction → Funnel → KPI
```

A lane sits **before the KPI**. The KPI is the downstream outcome of movement through the lanes.

> **Measurement is not a lane position.** Measurement is a separate validation overlay used to check whether the economic meaning of a ruling is supported.

## The 6 Lanes

| Lane | Definition | Typical Questions |
|------|------------|-------------------|
| **Creative** | Message, offer expression, visual hook, format that first presents intent | Is the message still persuasive? Has repetition eroded attention? |
| **Signal** | Quality and integrity of the optimization signal the platform receives | Is conversion feedback reliable? Is event capture broken? |
| **Audience** | Quality, fit, and saturation state of the user pool being reached | Has the audience diluted? Has saturation been reached? |
| **Placement** | Environment where delivery happens | Is inventory context aligned with user intent? Has placement quality eroded? |
| **Auction** | Market-clearing pressure that shapes cost and delivery | Has competitive pressure increased? Has bid strategy become misaligned? |
| **Funnel** | Post-click system that converts attention into action | Is the landing experience breaking? Is checkout friction rising? |

## Lane Discipline Rules

1. One mechanism begins in one primary lane
2. Downstream KPI movement does not redefine the lane of origin
3. Similar KPI symptoms may come from different lanes
4. Interventions should target the primary lane first unless evidence proves otherwise
5. Cross-lane claims require stronger evidence than single-lane claims

## Lane ≠ KPI Bucket

A lane is a causal slot, not a grouping of related metrics. KPIs are **downstream outcomes**, not lane positions.

## Why Lanes Matter

Without lane discipline:
- Symptom language replaces causal language
- KPI movement is mistaken for root cause
- Interventions are chosen too late in the chain
- Different mechanisms get collapsed into the same diagnosis

## Related

- [[09_Signatures/_index|09 · Signatures]] — Signature patterns anchored to lanes
- [[08_Stages/_index|08 · Stages]] — Reasoning steps that use lanes

## Source Files

Linked to: `brain/06_Lanes/`