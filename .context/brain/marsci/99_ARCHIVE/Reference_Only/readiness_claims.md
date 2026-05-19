# ---
# id: archive_readiness_claims
# title: Readiness Claims — State Machine & Boundaries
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
uid: readiness-claims
title: Readiness Claims — State Machine & Boundaries
type: knowledge
status: canonical
tags: [readiness, claims, governance, measurement-maturity, state-machine]
source: MarSci_Engine_Consolidated_Master.md
source_section: Section 9, L4 responsibilities
---

# Readiness Claims — State Machine & Boundaries

> Governs what claims can be made based on measurement maturity, promotion status, and evidence confidence.

---

## Readiness State Machine

```
candidate → provisional → canonical → deprecated
    ↓            ↓            ↓           ↓
 (not ready) (bounded)   (full/limited) (alias only)
```

### State Definitions

| State | Description | Claim Ceiling |
|-------|-------------|---------------|
| `candidate` | First observed, vendor semantics unverified | `no_claim` |
| `provisional` | Vendor semantics verified, lane assigned, confidence building | `bounded` |
| `canonical` | Fully validated, automated_abstention_boundary satisfied, drift monitored | `standard_outcome` or lower |
| `deprecated` | Vendor no longer supports, alias exists | `bounded` |
| `rejected` | Evidence invalid, fraudulent, irreparably contradictory | `no_claim` |

---

## 10 Blocking Taxonomy

When any of these conditions are true, no claim may proceed:

1. **Provenance incomplete** — Required source_ref, lineage, or evidence_refs missing
2. **Measurement maturity undefined** — No maturity class assigned
3. **Vendor semantics unverified** — Metric definition not confirmed
4. **Lane confidence below threshold** — < 0.60
5. **Contradiction rate exceeds ceiling** — > 25%
6. **Ambiguity unresolved** — Semantic interpretation unclear
7. **Drift detected on canonical KPI** — Breaking change in progress
8. **Automated abstention required but not resolved** — Evidence boundary not satisfied
9. **Promotion status insufficient** — canonical required but provisional only
10. **Claim scope exceeds ceiling** — Proposed claim larger than maturity permits

---

## Source

- `readiness_gate_contract.yaml` (Section 4B.1 of Consolidated Master)
- `readiness_derivation_rule` (Section 9, L4 responsibilities)
- Section 13.3 — Measurement Maturity & Claim Boundaries

## Related

- [[99_ARCHIVE/00_Archive_Index]]