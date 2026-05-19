---

uid: meta-index
title: Meta — Governance & Tracking
type: moc
status: canonical
tags: [moc, meta, governance, source-tracking, drift]
secrecy: INTERNAL
---

# _meta — Governance & Tracking

> Governance, extensibility, source tracking, and system metadata.

## Governance Files

| File | Purpose |
|------|---------|
| [[source_mapping|source-mapping]] | Source file tracking — maps every note to governing source tier |
| [[truth_resolution_policy|truth-resolution-policy]] | Truth resolution rules — how conflicts are resolved |
| [[drift-register|drift-register]] | Change log — all arbitrated drifts and demotions |
| [[public-safe-rules|public-safe-rules]] | Public output rules |
| [[_INDEX|meta-index]] | This file |

## Extensibility Files

| File | Purpose |
|------|---------|
| [[extensibility/candidate_kpi_register|candidate-kpi-register]] | KPI promotion pipeline |
| [[extensibility/promotion_pipeline|promotion-pipeline]] | 7-stage gate-based promotion |
| [[extensibility/new_media_onboarding|new-media-onboarding]] | New platform onboarding |

## Source Tracking Convention

All files track their origin:

```yaml
source: [original file reference]
source_alternates: [backup sources]
```

## Drift Handling

Drift arbitration results:
- Losing versions → demoted to `source_alternates::`
- Never silently deleted
- Never upgraded into authority by implication

See: [[drift-register|Drift Register]]

## Related

- [[../authority/_index|Authority Index]] — Claim governance
- [[HOME|HOME]] — Brain home
- [[CONSOLIDATED_SYSTEM_ARCHITECTURE|System Architecture]] — Architecture reference

## Source Files

Linked to: `brain/_meta/`