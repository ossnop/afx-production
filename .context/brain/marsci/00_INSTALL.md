---

id: install
title: "00 INSTALL"
type: core
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 00_BOOT
  - 90_META/05_Install_Checklist
  - 90_META/07_Portability_Report
---

# 00 INSTALL — Brain Portability and Installation Notes

> Status: **active_canonical**
> Secrecy: INTERNAL

---

## Brain Portability Guarantee

The `marsci_brain/` folder is **fully self-contained** and can be copied to any location without breaking active internal references.

### What This Means

- All links are local Obsidian wikilinks (`[[filename]]` or `[[filename|alias]]`)
- No external repo paths (`../`, `MARSCI-DIAGNOSTICS`, `cross-platform-intel`)
- No absolute filesystem paths (`C:\`, `/mnt/`)
- No GitHub URLs in active content
- No secrets or credentials in any active file

---

## Installation

### Option 1: Copy Folder

Copy `marsci_brain/` to any destination. All wikilinks will resolve locally.

### Option 2: Git Clone

```bash
git clone <repo-url> <target-folder>
cd <target-folder>/marsci_brain
```

### Option 3: Obsidian Vault

1. Copy `marsci_brain/` into your Obsidian vault root
2. Enable the vault in Obsidian
3. All wikilinks will resolve immediately

---

## Validation Commands

Run these to confirm portability after any move:

```powershell
# Find any markdown links with external URLs (should find nothing)
rg -o '\]\([^)]*https?://' marsci_brain --type md

# Find any GitHub URLs
rg -i 'https?://github\.com|https?://raw\.githubusercontent\.com' marsci_brain --type md

# Find any external repo references in active content
rg -i 'MARSCI-DIAGNOSTICS|cross-platform-intel|\.context/' marsci_brain --type md

# Find any absolute paths
rg -o '(?<![\[])//[a-zA-Z]:[/\\]' marsci_brain --type md

# Find wikilinks that point outside marsci_brain (relative ../ paths)
rg -o '\[\[[^]]*\.\./' marsci_brain --type md
```

---

## Folder Structure After Install

```
marsci_brain/
├── 00_BOOT.md
├── 00_INDEX.md
├── 00_INSTALL.md
├── 00_AGENT_MANIFEST.yaml
├── 01_CORE/
│   ├── 01_Principles.md
│   ├── 02_Authority_And_Abstention.md
│   └── 03_Agent_Reasoning_Protocol.md
├── 02_ENGINE/
│   ├── 01_Runtime_Stages.md
│   ├── 02_Stage_Contracts.md
│   └── 03_Diagnostic_Router.md
├── 03_DOMAIN/
│   ├── 01_Lanes_KPI_AFX.md
│   ├── 02_Evidence_Uncertainty_Contradiction.md
│   └── 03_Data_Readiness_Outcome_Truth.md
├── 04_GOVERNANCE/
│   ├── 01_Claim_Exposure_Gates.md
│   ├── 02_Entitlement_Recovery_Gates.md
│   ├── 03_Secrecy_Classification.md
│   └── 04_Forbidden_Drift.md
├── 05_PLATFORM/
│   ├── 01_Website_App_Structure.md
│   ├── 02_Cloudflare_Runtime_Model.md
│   ├── 03_Service_Ownership.md
│   ├── 04_Route_To_Contract_Map.md
│   └── 05_MCP_API_Access_Layer.md
├── 06_OUTPUT/
│   ├── 01_Output_Projection.md
│   └── 02_Public_Safe_Vocabulary.md
├── 07_VALIDATION/
│   ├── 01_Validation_Gates.md
│   ├── 02_Completion_Proof_Rules.md
│   └── 03_Decision_Simulation_Tests.md
├── 90_META/
│   └── (existing meta files — DO NOT OVERWRITE)
└── 99_ARCHIVE/
    └── (Archive Index — DO NOT OVERWRITE)
```

---

## Related

- [[90_META/05_Install_Checklist]] — Pre-install verification checklist
- [[90_META/06_Portability_Report]] — Formal portability certification
- [[00_BOOT]] — Brain load protocol