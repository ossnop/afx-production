---
id: afx-gate-readiness-report
title: "13 AFX Gate Readiness Report"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---

# 13 AFX Gate Readiness Report

> Import Date: 2026-05-19
> Imported From: marsci_vault commit 9d04978
> Import Path: .context/brain/marsci/
> AFX Repo: MARSCI-DIAGNOSTICS/afx-production
> Status: **imported_as_draft_context_package**

---

## AFX Command Availability

AFX repo (MARSCI-DIAGNOSTICS/afx-production) is a **Python-only repository**:
- No package.json
- No pnpm workspace
- No Node.js runtime commands
- Python-based validation and testing only

The `pnpm context:*` and `pnpm governance:*` commands referenced in the SSOT audit are **not available** in this repo's current state.

---

## Command Gate Status

| Command | Status | Notes |
|---|---|---|
| pnpm context:inventory | **not_available** | AFX has no pnpm workspace |
| pnpm context:inventory:manifest | **not_available** | AFX has no pnpm workspace |
| pnpm governance:mirror | **not_available** | AFX has no pnpm workspace |
| pnpm governance:verify | **not_available** | AFX has no pnpm workspace |
| pnpm governance:contracts | **not_available** | AFX has no pnpm workspace |
| pnpm governance:bindings | **not_available** | AFX has no pnpm workspace |
| pnpm governance:replay | **not_available** | AFX has no pnpm workspace |
| pnpm yaml:verify | **not_available** | AFX has no pnpm workspace |
| pnpm context:capabilities | **not_available** | AFX has no pnpm workspace |
| pnpm authority:status | **not_available** | AFX has no pnpm workspace |
| pnpm engine:test | **not_available** | AFX has no Node.js runtime |
| pnpm engine:gate | **not_available** | AFX has no Node.js runtime |

---

## Internal Brain Validation

The imported brain was validated internally using its own validator:

```
python .context/brain/marsci/scripts/validate_brain.py
```

**Result**: HARD PASS: False

**Reason**: `.obsidian` not present in imported directory (expected — imported as draft without Obsidian vault root)

**All other checks**: PASS (broken_wikilinks, forbidden_terms, source_ids, secrecy, stage contracts, etc.)

---

## Import Summary

| Item | Status |
|---|---|
| Files imported | 107 |
| Directories imported | 9 sections + scripts |
| Import source | marsci_vault commit 9d04978 |
| Import path | .context/brain/marsci/ |
| Obsidian vault root | Not imported (config only) |
| AFX commands | Not available (Python-only repo) |
| Internal validator | HARD PASS: False (missing .obsidian expected) |
| AFX integration status | NOT_AFX_INTEGRATED |

---

## AFX Governance Gate Readiness

**Status: NOT_RUN**

All AFX governance commands require pnpm/Node.js infrastructure that does not exist in this repository.

Before AFX gates can run:
1. AFX repo must have pnpm workspace configured
2. `pnpm context:*` and `pnpm governance:*` commands must be implemented
3. Or alternative Python-based governance validation must be substituted

---

## Final Status

```
imported_as_draft_context_package: true
AFX gates pass/fail: NOT_RUN (infrastructure not available)
Internal brain validation: partially_clean (missing .obsidian expected)
SSOT audit: FAIL (correct -- AFX gates not_run)
```

**Still forbidden until AFX gates pass:**
complete, ready, verified, SSOT, AFX-ready, merge, production-ready

---

_Generated at import time: 2026-05-19_
_Source: marsci_vault commit 9d04978 → .context/brain/marsci/_