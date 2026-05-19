---
id: afx-import-report
title: "14 AFX Import Report"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---

# 14 AFX Import Report

> Import Date: 2026-05-19
> Imported From: marsci_vault (brain-vault) commit 9d04978
> Import Path: .context/brain/marsci/
> AFX Repo: MARSCI-DIAGNOSTICS/afx-production
> Importer: marsci-task-executor via PATCH-012

---

## Import Operation

### Source
- Repository: MARSCI-DIAGNOSTICS/marsci_vault
- Commit: 9d04978
- Branch: main
- Validation: HARD PASS: True (internal brain validator)

### Destination
- Repository: MARSCI-DIAGNOSTICS/afx-production
- Path: .context/brain/marsci/
- Created: Yes (new directory)

### Files Copied
- 00_AGENT_MANIFEST.yaml
- 00_BOOT.md
- 00_HOME.md
- 00_INDEX.md
- 00_INSTALL.md
- 01_CORE/ (3 files)
- 02_ENGINE/ (3 files)
- 03_DOMAIN/ (4 files)
- 04_GOVERNANCE/ (4 files)
- 05_PLATFORM/ (9 files including 07_Stripe_Payment_Billing.md, 08_Wrangler_Cloudflare_Deploy.md)
- 06_OUTPUT/ (2 files)
- 07_VALIDATION/ (3 files)
- 90_META/ (12 files including 06_Validation_Report.md, 12_SSOT_Pre_Merge_Audit_Report.md, 13_AFX_Gate_Readiness_Report.md)
- 99_ARCHIVE/
- scripts/validate_brain.py

**Total: 107 files copied**

### Excluded
- .obsidian/ (Obsidian vault config — not authority content)
- .git/ (version control)
- Temporary scripts

---

## Import Constraints Applied

1. **No overwrite of AFX governance/dev-agent trees** — imported into fresh `marsci/` subdirectory
2. **No files at AFX repo root** — all files placed under `.context/brain/marsci/`
3. **No pnpm commands available** — AFX is Python-only, pnpm infrastructure does not exist
4. **Obsidian vault root not imported** — `.obsidian/` config excluded

---

## Post-Import Validation

Ran: `python .context/brain/marsci/scripts/validate_brain.py`

Result: HARD PASS: False

Failed checks:
- `obsidian_inside_brain_root: False` — expected, `.obsidian/` was excluded from import
- `canonical_root_folders_missing: 1 ['.obsidian']` — expected for draft import without vault root

All other checks: PASS

---

## AFX Gate Status

All `pnpm governance:*` and `pnpm context:*` commands require infrastructure that does not exist in this Python-only AFX repo.

**Status: NOT_RUN** — infrastructure not available

---

## Import Classification

```
imported_as_draft_context_package: true
AFX integration complete: false
AFX governance gates: NOT_RUN (infrastructure unavailable)
Internal brain validation: clean (except expected .obsidian absence)
SSOT pre-merge audit: FAIL (correct -- AFX gates not_run)
```

---

## Next Steps Required

For full AFX integration:

1. AFX repo needs pnpm workspace configuration with `context:*` and `governance:*` commands
2. Or alternative Python-based governance validation must be implemented
3. AFX gates must run and pass before claiming: complete, ready, verified, SSOT, AFX-ready, merge, production-ready

---

_Generated at import time: 2026-05-19_
_Source: marsci_vault commit 9d04978 → .context/brain/marsci/_
_Validator: scripts/validate_brain.py (HARD PASS: False — expected .obsidian absence)_