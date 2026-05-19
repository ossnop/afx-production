---
id: 90_META_04_Drift_Register
title: "04 Drift Register"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---
# Drift Register

Records structural changes, canonical decisions, and sanitization events that occurred during the portable Obsidian brain migration.

## Schema

| Field | Description |
|---|---|
| `date` | ISO date of drift entry |
| `drift_id` | Unique stable ID |
| `type` | `sanitization` \| `structural` \| `canonical_decision` \| `stage_normalization` \| `naming_change` |
| `description` | What changed |
| `before` | State before |
| `after` | State after |
| `files_affected` | List of affected files |
| `validated` | `yes` \| `no` |

## Sanitization Drift Entries

| Date | Drift ID | Type | Description | Files Affected | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | SANITIZE-001 | sanitization | Removed `Family-based reasoning` → `group-based reasoning` | `S04_Signature_Pattern_Resolution` | yes |
| 2026-05-19 | SANITIZE-002 | sanitization | Removed `cross family boundaries` → `cross-surface boundaries` | `S04_Signature_Pattern_Resolution` | yes |
| 2026-05-19 | SANITIZE-003 | sanitization | Removed `family boundaries` → `surface boundaries` | `S04_Signature_Pattern_Resolution` | yes |
| 2026-05-19 | SANITIZE-004 | sanitization | Removed `route-family` → `route surface` in service specs | 13 service spec files | yes |
| 2026-05-19 | SANITIZE-005 | sanitization | Removed `contract_family` → `contract surface` | `ROUTE_TO_CONTRACT_MAP`, `ADMIN_APP_SPEC` | yes |
| 2026-05-19 | SANITIZE-006 | sanitization | Removed `family_mismatch` → `surface_mismatch` | `SERVICE_COMMUNICATION_RULES` | yes |
| 2026-05-19 | SANITIZE-007 | sanitization | Removed `source_family` → `source_platform_domain` | `EDGE_API_SPEC`, `INTAKE_SERVICE_SPEC` | yes |
| 2026-05-19 | SANITIZE-008 | sanitization | Removed `cross-domain` → `cross-surface` in validation files | 22 validation files | yes |

## Structural Drift Entries

| Date | Drift ID | Type | Description | Files Affected | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | STRUCT-001 | structural | S08 and S08A merged — S08A is the canonical name | `S08A_Cross_Surface_Reconciliation` | yes |
| 2026-05-19 | STRUCT-002 | structural | Pipeline structure normalized — `pipeline-chain.md` → `02_Pipeline_Chain.md` | `pipeline-chain.md` | yes |
| 2026-05-19 | STRUCT-003 | structural | Consolidated architecture files moved to archive | 3 pre-migration files | yes |
| 2026-05-19 | STRUCT-004 | structural | 14 identity files moved to `99_ARCHIVE/Reference_Only/` | 14 identity files | yes |
| 2026-05-19 | STRUCT-005 | structural | 10 authority files moved to `99_ARCHIVE/Reference_Only/` | 10 authority files | yes |

## Canonical Decision Drift Entries

| Date | Drift ID | Type | Description | Decision | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | DECISION-001 | canonical_decision | S03 = Lane Resolution only | Resolved S03/S04 ownership conflict | yes |
| 2026-05-19 | DECISION-002 | canonical_decision | S04 = Signature & Pattern Resolution only | Resolved S03/S04 ownership conflict | yes |
| 2026-05-19 | DECISION-003 | canonical_decision | S08A = Cross-Surface Reconciliation only (not cross-family) | Stage scope normalization | yes |
| 2026-05-19 | DECISION-004 | canonical_decision | S09 = Final claim boundary gate | Stage scope normalization | yes |
| 2026-05-19 | DECISION-005 | canonical_decision | S10 = Output orchestration only (no new diagnosis) | Stage scope normalization | yes |
| 2026-05-19 | DECISION-006 | canonical_decision | Recovery: Lite = 30d Structural Fix only | Tier entitlement normalization | yes |
| 2026-05-19 | DECISION-007 | canonical_decision | Recovery: Pro + Govern = W1/W2/W3 when evidence/readiness pass | Tier entitlement normalization | yes |

## Naming Change Drift Entries

| Date | Drift ID | Type | Description | Files Affected | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | NAMING-001 | naming_change | Version suffix `_v1` removed from all active canonical file names | ~90 migrated files | yes |
| 2026-05-19 | NAMING-002 | naming_change | Numeric prefix `01_`, `02_` added to ordered files | All active files | yes |
| 2026-05-19 | NAMING-003 | naming_change | Stage files renamed from `S*_STAGE_SPECIFICATION.md` to `S*_*.md` | 11 stage files | yes |
| 2026-05-19 | NAMING-004 | naming_change | `SERVICE_*` → `01_Service_*`, `02_Service_*` etc. | 10 service spec files | yes |
| 2026-05-19 | NAMING-005 | naming_change | YAML contract files reorganized under `Contracts/` subfolder | 6 YAML files | yes |

## Vault Root Move Entry

| Date | Drift ID | Type | Description | Files Affected | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | VAULT-001 | structural | `.obsidian/` moved from repo root to `marsci_brain/.obsidian/` — marsci_brain/ is now the sole Obsidian vault root | `.obsidian/` | yes |

## Vault Root Cleanup — PATCH-009 (2026-05-19)

| Date | Drift ID | Type | Description | Files Affected | Validated |
|---|---|---|---|---|---|
| 2026-05-19 | ROOT-001 | structural_cleanup | `_meta/` consolidated into `90_META/` | 5 files | yes |
| 2026-05-19 | ROOT-002 | structural_cleanup | `00_BRAIN/` removed (was empty) | 0 files | yes |
| 2026-05-19 | ROOT-003 | structural_cleanup | `01_IDENTITY/` → `99_ARCHIVE/Reference_Only/IDENTITY/` | 0 files | yes |
| 2026-05-19 | ROOT-004 | structural_cleanup | `02_ARCHITECTURE/` → `99_ARCHIVE/Reference_Only/ARCHITECTURE/` | 1 file | yes |
| 2026-05-19 | ROOT-005 | structural_cleanup | `03_STAGES/` removed (was empty) | 0 files | yes |
| 2026-05-19 | ROOT-006 | structural_cleanup | `04_KNOWLEDGE/` → `99_ARCHIVE/Reference_Only/KNOWLEDGE/` | 8 files | yes |
| 2026-05-19 | ROOT-007 | structural_cleanup | `05_WORKFLOWS/` removed (was empty) | 0 files | yes |
| 2026-05-19 | ROOT-008 | structural_cleanup | `07_GOVERNANCE/` removed (was empty) | 4 files | yes |
| 2026-05-19 | ROOT-009 | structural_cleanup | `08_VALIDATION/` removed (was empty) | 0 files | yes |
| 2026-05-19 | ROOT-010 | structural_cleanup | `08_APPENDIX/` → `99_ARCHIVE/Reference_Only/APPENDIX/` | 0 files | yes |
| 2026-05-19 | ROOT-011 | structural_cleanup | `authority/` → `99_ARCHIVE/Reference_Only/AUTHORITY/` | 0 files | yes |
| 2026-05-19 | ROOT-012 | structural_cleanup | `.git_commit_msg.txt` → `99_ARCHIVE/Deprecated/` | 1 file | yes |
| 2026-05-19 | ROOT-013 | structural_cleanup | `INDEX.base` → `99_ARCHIVE/Deprecated/` | 1 file | yes |
| 2026-05-19 | ROOT-014 | structural_cleanup | `00_HOME/` directory removed (was empty) | 0 files | yes |
| 2026-05-19 | ROOT-015 | structural_cleanup | `brain-vault.canvas` removed (non-authority tooling) | 1 file | yes |

**Result:** Canonical active root folders: `.obsidian/`, `00_AGENT_MANIFEST.yaml`, `00_BOOT.md`, `00_HOME.md`, `00_INDEX.md`, `00_INSTALL.md`, `01_CORE/`, `02_ENGINE/`, `03_DOMAIN/`, `04_GOVERNANCE/`, `05_PLATFORM/`, `06_OUTPUT/`, `07_VALIDATION/`, `90_META/`, `99_ARCHIVE/`, `scripts/`

## Related

- [[00_INDEX]]
- [[90_META/01_Source_Mapping]]
- [[90_META/02_Rename_Manifest]]
- [[90_META/03_Link_Audit]]
