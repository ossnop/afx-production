---
id: 90_META_03_Link_Audit
title: "03 Link Audit"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Link Audit

> Status: **stale** — scan was run when files were in `marsci_brain/`. Files have since been moved to repository root. Validator must re-run.

Reports the result of scanning all markdown files in the repository for broken internal links, external references, absolute paths, GitHub URLs, and forbidden active-runtime terms.

## Scan Summary

| Check | Result |
|---|---|
| Total files scanned | ~138 |
| Broken internal links | pending re-run |
| External active references (markdown links with http/https) | pending re-run |
| Absolute paths in active content | pending re-run |
| GitHub blob/raw links in active content | pending re-run |
| Forbidden active-runtime terms (family/HITL/AI-ML) in active files | pending re-run |
| Files with `source:` frontmatter referencing external paths | 0 (frontmatter metadata only, no active link dependency) |

## Notes

The validator (`scripts/validate_brain.py`) must be run to produce fresh metrics.

This file was produced when the brain lived in `marsci_brain/`. All files have since been moved to the repository root. Wikilinks that resolved inside `marsci_brain/` now resolve inside the repo root — same content, different path prefix.

## Remediation Rules Applied (historical)

| Term | Replacement | Files Fixed |
|---|---|---|
| `family-based reasoning` | `group-based reasoning` | S04, S05 |
| `cross family boundaries` | `cross-surface boundaries` | S04 |
| `family boundaries` | `surface boundaries` | S04 |
| `route-family` | `route surface` | 13 service spec files |
| `contract_family` | `contract surface` | ROUTE_TO_CONTRACT_MAP, ADMIN_APP_SPEC |
| `family_mismatch` | `surface_mismatch` | SERVICE_COMMUNICATION_RULES |
| `source_family` | `source_platform_domain` | EDGE_API_SPEC, INTAKE_SERVICE_SPEC |
| `human review required` | `requires_additional_evidence` | S04 |
| `human review before S05` | `requires_additional_evidence before S05` | S04 |
| `cross-surface boundaries` (forbidden patterns) | `surface boundaries` | S04 |

## Validation Commands

```powershell
# Markdown link check (no external http/https links found)
rg -o '\]\([^)]*https?://' . --type md

# GitHub URL check (none found)
rg -i 'https?://github\.com|https?://raw\.githubusercontent\.com' . --type md

# marsci_brain reference check (should find nothing after move)
rg -i 'marsci_brain' . --type md

# External repo path check (none in active content — only in frontmatter provenance)
rg -i 'MARSCI-DIAGNOSTICS|cross-platform-intel|\.context/' . --type md

# Wikilinks found (all local)
rg -o '\[\[[^\]]+\]\]' . --type md

# Forbidden terms scan (clean in active files — only in enforcement statements and archives)
rg -i 'family|HITL|human.review|AI.runtime|ML.runtime|DeepSHAP|autoencoder|LLM.agent|neural.network' . --type md
```

## Related

- [[00_INDEX]]
- [[90_META/01_Source_Mapping]]
- [[90_META/02_Rename_Manifest]]
- [[90_META/04_Drift_Register]]
- [[90_META/06_Portability_Report]]
- [[90_META/07_Unresolved_Items]]