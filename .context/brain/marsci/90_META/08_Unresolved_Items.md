---

id: unresolved-items
title: 08 Unresolved Items
type: tracking
status: active_canonical
secrecy: INTERNAL
portable: true
external_refs_allowed: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 90_META/00_Source_Inventory
  - 90_META/09_Decision_Coverage_Map
---

# 08 Unresolved Items

> Status: **active_canonical**
> Secrecy: INTERNAL
> Purpose: Track missing sources, unresolved decisions, and items that require resolution before brain is complete.

---

## Purpose

When a required element is missing from available sources, mark it here as `missing_source` or `unresolved`. **Do NOT invent content.** When in doubt, mark it.

---

## Missing Source Entries

| ID | Missing Element | Source Needed | Priority | Status |
|---|---|---|---|---|
| MISSING-001 | S06 stage spec | AFX-S06 stage spec | high | unresolved |
| MISSING-002 | S09 stage spec | AFX-S09 stage spec | high | unresolved |
| MISSING-003 | Decision Service spec | AFX-DECISION-SERVICE | medium | unresolved |
| MISSING-004 | Evidence Confidence file content | AFX-EVIDENCE-CONFIDENCE full content | medium | unresolved |
| MISSING-005 | Contradiction Logic file content | AFX-CONTRADICTION-LOGIC full content | medium | unresolved |
| MISSING-006 | Readiness Gate Contract YAML content | AFX-READINESS-GATE full content | medium | unresolved |
| MISSING-007 | Recovery Tier Entitlement YAML content | AFX-RECOVERY-ENTITLEMENT-CONTRACT full content | medium | unresolved |
| MISSING-008 | Export Projection Contract content | AFX-EXPORT-PROJECTION full content | medium | unresolved |

---

## Unresolved Decisions

| ID | Decision Question | Options | Blocked By | Priority |
|---|---|---|---|---|
| UNRES-001 | S06 RCA Reconciliation spec | Needs S06 stage spec | MISSING-001 | high |
| UNRES-002 | S09 claim/readiness gate spec | Needs S09 stage spec | MISSING-002 | high |
| UNRES-003 | Decision Service boundary with Decision Worker | Needs Decision Service spec | MISSING-003 | medium |
| UNRES-004 | Evidence confidence thresholds | Needs Evidence Confidence full content | MISSING-004 | medium |
| UNRES-005 | Contradiction resolution rules | Needs Contradiction Logic full content | MISSING-005 | medium |
| UNRES-006 | Readiness gate contract YAML schema | Needs Readiness Gate full content | MISSING-006 | medium |
| UNRES-007 | Recovery tier entitlement YAML schema | Needs Recovery Entitlement full content | MISSING-007 | medium |
| UNRES-008 | Export projection contract schema | Needs Export Projection full content | MISSING-008 | medium |

---

## Rules for This File

1. **No Guessing** — Do not invent content to fill gaps. Mark as `missing_source` or `unresolved`.
2. **Traceability** — Every unresolved item must have a Source ID or decision question reference.
3. **Priority** — Mark high-priority items clearly; they block implementation.
4. **Resolution Path** — Each item must have a `Blocker` or `Resolution Path` field.

---

## Blocker Template

```
| Blocker | Description |
|---|
| MISSING-SOURCE | Required source not available in source inventory |
| UNRESOLVED-DECISION | Decision required before implementation |
| DEPENDENCY | Waiting on another unresolved item |
```

---

## Related

- [[90_META/00_Source_Inventory]] — Source registry
- [[90_META/09_Decision_Coverage_Map]] — Decision map