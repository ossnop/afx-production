---

id: portability-report
title: "06 Portability Report"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 90_META/05_Link_Audit
  - 90_META/04_Drift_Register
  - 00_BOOT
---

# 06 Portability Report

> Status: **pending_validation** — no self-certification applied
> brain_root: repository root (.)
> Vault root: `./.obsidian/` (configuration, not active content)

## Vault Root Structure

```
.                       ← BRAIN_ROOT = repository root
├── .obsidian/          ← Obsidian configuration (app.json, workspace.json, plugins)
├── 00_BOOT.md
├── 00_INDEX.md
├── 00_INSTALL.md
├── 00_AGENT_MANIFEST.yaml
├── 01_CORE/
├── 02_ENGINE/
├── 03_DOMAIN/
├── 04_GOVERNANCE/
├── 05_PLATFORM/
├── 06_OUTPUT/
├── 07_VALIDATION/
├── 90_META/
└── 99_ARCHIVE/
```

**Rule:** Repository root is the sole Obsidian vault root. Copying the repository root alone preserves brain content AND Obsidian configuration.

---

## Required Checks

| Check | Status | Evidence |
|---|---|---|
| brain_root = repository root (.) | SET | files moved from marsci_brain/ to repo root |
| All active links resolve inside brain root | pending | scan not yet re-run |
| No active file references external repo paths | pending | scan not yet re-run |
| No active file references marsci_brain/ | pending | scan not yet re-run |
| No active file references absolute local paths | pending | scan not yet re-run |
| No active file requires GitHub URL | pending | scan not yet re-run |
| All source provenance internalized in 90_META/ | pending | scan not yet re-run |
| Archive/source imports inside 99_ARCHIVE/ only | pending | scan not yet re-run |
| Obsidian graph can be rebuilt locally | pending | scan not yet re-run |
| .obsidian/ has no SECRET values | pending | scan not yet run |

---

## Vault Root Move (PATCH-005)

All files moved from `marsci_brain/` to repository root. `marsci_brain/` folder removed.

**Before:**
```
repo-root/marsci_brain/       ← nested brain root (NOT vault root)
repo-root/.obsidian/         ← config at repo root (NOT in vault)
```

**After:**
```
repo-root/                    ← BRAIN_ROOT = vault root
repo-root/.obsidian/         ← Obsidian config inside vault
repo-root/00_BOOT.md          ← boot at same level as .obsidian
repo-root/01_CORE/            ← etc.
```

---

## Validation Commands

```powershell
# 1. Find markdown links with external URLs (should find nothing)
rg -o '\]\([^)]*https?://' . --type md

# 2. Find GitHub URLs
rg -i 'https?://github\.com|https?://raw\.githubusercontent\.com' . --type md

# 3. Find marsci_brain references in active content
rg -i 'marsci_brain' . --type md

# 4. Find external repo references in active content
rg -i 'MARSCI-DIAGNOSTICS|cross-platform-intel|\.context/' . --type md

# 5. Find absolute paths
rg -o '(?<![\[])//[a-zA-Z]:[/\\]' . --type md

# 6. Find wikilinks pointing outside brain root
rg -o '\[\[[^]]*\.\./' . --type md

# 7. Check for SECRET values in .obsidian/
rg -i 'api_key|token|secret|password|credential' .obsidian/ --type json
```

---

## Do Not Claim

The following may NOT be claimed until `90_META/06_Validation_Report.md` shows `hard_pass: true`:
- portable
- complete
- ready
- passed
- zero broken links
- zero forbidden terms
- CERTIFIED

---

## Related

- [[00_BOOT]] — Brain load protocol
- [[90_META/05_Link_Audit]] — Link resolution report
- [[90_META/04_Drift_Register]] — Structural changes log