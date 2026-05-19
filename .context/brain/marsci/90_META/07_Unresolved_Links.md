---
id: 90_META_07_Unresolved_Links
title: "07 Unresolved Links"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Unresolved Links Registry

Records any Obsidian wikilinks that could not be resolved to an existing local file at the time of migration.

## Schema

| Field | Description |
|---|---|
| `link` | The wikilink as it appears (e.g., `[[03_STAGES/S04_Something]]`) |
| `source_file` | File containing the unresolved link |
| `line` | Approximate line number |
| `reason` | Why it cannot be resolved |
| `action` | `ignore` \| `create_target` \| `redirect_to` \| `remove` |
| `resolved` | `yes` \| `no` |

## Currently Known Unresolved Links

| link | source_file | reason | action | resolved |
|---|---|---|---|---|
| `[[rca_registry]]` | `04_KNOWLEDGE/Lanes/01_Lane_Model/01_Lane_Model.md` | External RCA registry system — not a local file | `ignore` | yes |

**Note**: `[[rca_registry]]` is a reference to an external RCA registry system used by the lane resolution process. It is intentionally not a local Obsidian file and does not affect portability. It is recorded here for audit completeness.

## Resolution Actions

| Action | When to Use |
|---|---|
| `ignore` | The link is to a file that is intentionally external or archived — no local target needed |
| `create_target` | The target file is missing and should be created |
| `redirect_to` | The link should point to a different existing file |
| `remove` | The link is broken and should be removed from the source file |

## Related

- [[00_INDEX]]
- [[90_META/01_Source_Mapping]]
- [[90_META/02_Rename_Manifest]]
- [[90_META/03_Link_Audit]]
- [[90_META/04_Drift_Register]]
- [[90_META/05_Install_Checklist]]
- [[90_META/06_Portability_Report]]
