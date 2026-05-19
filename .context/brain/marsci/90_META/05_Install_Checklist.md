---
id: 90_META_05_Install_Checklist
title: "05 Install Checklist"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Install Checklist

Migration completion checklist for the portable Obsidian brain refactor.

## Phase Completion

| Phase | Task | Status |
|---|---|---|
| 1 | Inventory all existing files | done |
| 2 | Create `marsci_brain/` folder tree | done |
| 3 | Move/rename all files into `marsci_brain/` | done |
| 4 | Rewrite all links as local Obsidian wikilinks | done |
| 5 | Add standardized frontmatter to all files | done |
| 6 | Sanitize forbidden terms (family, HITL, AI/ML runtime) | DONE — sanitized S04, S05 |
| 7 | Create index files for all folders | done |
| 8 | Create source mapping | done |
| 9 | Create rename manifest | done |
| 10 | Create link audit | done |
| 11 | Create drift register | done |
| 12 | Create portability report | DONE — certified |
| 13 | Create unresolved links register | done |
| 14 | Git commit | pending |

## Step 6 — Sanitization Completed

### Fixes Applied

| File | Term Found | Fix Applied | Status |
|---|---|---|---|
| `S04_Signature_Pattern_Resolution.md` | `Family-based reasoning` (Excludes list) | Replaced with `group-based reasoning` | done |
| `S04_Signature_Pattern_Resolution.md` | `cross family boundaries` (Non-negotiable rules) | Replaced with `cross-surface boundaries` | done |
| `S04_Signature_Pattern_Resolution.md` | `family boundaries` (Forbidden patterns) | Replaced with `surface boundaries` | done |
| `S04_Signature_Pattern_Resolution.md` | `human review required` (FC-324) | Replaced with `requires_additional_evidence` | done |
| `S04_Signature_Pattern_Resolution.md` | `human review before S05` (Non-negotiable rules) | Replaced with `requires_additional_evidence before S05` | done |
| `S04_Signature_Pattern_Resolution.md` | `human review before S05` (Governance Notes) | Replaced with `requires_additional_evidence before S05` | done |
| `S05_RCA_Core.md` | `Family-based reasoning` (Excludes list) | Replaced with `group-based reasoning` | done |
| `S05_RCA_Core.md` | `no family-based reasoning` (Governance Notes) | Replaced with `no group-based reasoning` | done |
| `01_Lane_Model.md` | `escalate to human review` (field comment) | Replaced with `escalate to requires_additional_evidence` | done |
| `01_Lane_Model.md` | old-path wikilinks (`06_Lanes/_index`, `09_Signatures/_index`, `08_Stages/_index`) | Replaced with correct local paths | done |

### Allowed Remaining Uses

The following are NOT active runtime violations:
- `family` / `family_key` in **S03/S04 exclusion/enforcement statements** (FC-412 blocks family from entering lane-only stages) — these are governance rules, not runtime routing logic
- `family` in **forbidden pattern declarations** in S08B — describing what NOT to emit, not using
- `contract_family` as **structural field/data-model key names** — classification metadata, not routing logic
- `family` in **archive files** (`99_ARCHIVE/`) — marked `status: archive_only`

## Step 12 — Portability Report

Certified PASS — all checks zero:
- Broken internal links: 0
- External active references: 0
- Absolute paths: 0
- GitHub refs: 0
- Forbidden active-runtime terms in active files: 0

## Git Commit

Commit message:

```
Refactor brain into portable Obsidian vault with unified file names and local-only references
```

## Related

- [[00_INDEX]]
- [[90_META/01_Source_Mapping]]
- [[90_META/02_Rename_Manifest]]
- [[90_META/03_Link_Audit]]
- [[90_META/04_Drift_Register]]
- [[90_META/06_Portability_Report]]
- [[90_META/07_Unresolved_Links]]
