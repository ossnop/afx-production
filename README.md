# AFX — Marketing Science Diagnostic Platform

**Version**: 1.0.0
**Status**: Pre-production (governance-first bootstrap)
**Language**: Python-first runtime

---

## 1. Repo Purpose

AFX is a governance-first SaaS diagnostic platform for Marketing Science. It processes paid media KPI data through a 10-stage analytical pipeline (S01–S10) across five master layers:

- **L1 — Data & Infrastructure**: Intake, normalization, KPI construction, lane resolution, signature detection
- **L2 — Core Diagnostic**: RCA reconciliation, contradiction and ambiguity registers
- **L3 — Advanced Modeling / Prediction**: Frozen target-state projection (not live product runtime by default)
- **L4 — Policy / Governance / Action**: Policy readiness, claim posture, action governance
- **L5 — SaaS Output**: Governed packaging, field suppression, audit, delivery

AFX is built Python-first. All runtime code is Python. Contracts are Pydantic v2 models. There is no TypeScript runtime, Node.js server, or Next.js in this repo.

---

## 2. Python-First Architecture

```
afx/
  contracts/         # Pydantic v2 contract models (source of truth for data shapes)
  services/          # Python service packages (S01–S10 + infrastructure)
  validators/        # Python validation scripts (repo shape, stage IO, rules)
  runtime/           # Shared runtime utilities (config, clock, audit context, errors)
tests/               # pytest test suites
```

- **Contracts**: `pydantic >= 2` models defining every data shape exchanged between stages
- **Services**: Python packages; each service owns its stage contracts and responsibilities
- **Tests**: `pytest`
- **Lint**: `ruff`
- **Type check**: `mypy`
- **Config**: `pyproject.toml` — no npm, Node, TypeScript, Next.js, or package.json

---

## 3. Source-of-Truth Rules

| Priority | File | Authority |
|---|---|---|
| 1 | `AGENTS.md` | Primary execution contract for agents |
| 2 | `.context/02_architecture/architecture/SYSTEM_OVERVIEW.md` | Repo state and bootstrap stop condition |
| 3 | `.context/03_secrecy/00_SECRECY_MODEL.md` | Secrecy classification |
| 4 | `.context/04_contracts/00_CONTRACT_STRATEGY.md` | Contract architecture |
| 5 | `afx/contracts/` | Python Pydantic contract models |

When multiple files conflict, higher priority wins. Lower priority must not silently override higher.

---

## 4. Pydantic Contract Rule

All contracts are Pydantic v2 models. Services must not define local duplicate contract shapes. Every contract package has an owning service or governance owner.

```python
from pydantic import BaseModel, Field
from typing import Literal

class SourceSnapshotContract(BaseModel):
    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    connector_id: str
    extracted_at: str
    snapshot_state: Literal["captured", "captured_with_warning", "partial", "failed", "blocked"]
```

Every contract module must:
- Define models only — no service behavior
- Include `tenant_id` and `workspace_id` where present
- Include `run_id` and `stage_id` where present
- Include `audit_refs` and `evidence_refs` where present
- Use `Literal` for fixed enumerations

---

## 5. Service Ownership Rule

Every service directory contains `README.md` declaring:
- Stage ownership
- Purpose
- Input contracts
- Output contracts
- Forbidden responsibilities
- Fail-closed rules
- Validation requirements

Services may not define local duplicate contract shapes. All services import from `afx.contracts`.

---

## 6. S01 to S10 Pipeline Map

```
S01 (connector-service)      → S02 (normalization-service)
S02 (normalization-service)  → S03 (kpi-service)
S03 (kpi-service)           → S04 (lane-resolution-service)
S04 (lane-resolution-service)→ S05 (signature-pattern-service)
S05 (signature-pattern-svc)  → S06 (rca-reconciliation-service)
S06 (rca-reconciliation-svc)→ S07 (modeling-service)
S07 (modeling-service)       → S08 (policy-readiness-service)
S08 (policy-readiness-svc)   → S09 (action-governance-service)
S09 (action-governance-svc)  → S10 (output-service)
S10 (output-service)         → [governed output]
```

Orchestrator (`afx/services/orchestrator/run_pipeline.py`) preserves stage order and carries forward: `run_id`, `tenant_id`, `workspace_id`, `audit_refs`, `evidence_refs`, `quality_stamp`, `policy_effect`, `boundary_notes`, `fail_closed_state`.

---

## 7. Five Master Layers

| Layer | Stages | Services |
|---|---|---|
| L1 — Data & Infrastructure | S01–S05 | connector, normalization, kpi, lane-resolution, signature-pattern |
| L2 — Core Diagnostic | S06 | rca-reconciliation |
| L3 — Advanced Modeling | S07 | modeling (frozen target-state) |
| L4 — Policy / Governance / Action | S08–S09 | policy-readiness, action-governance |
| L5 — SaaS Output | S10 | output |

---

## 8. Governance and Fail-Closed Rules

**Fail-Closed Rule**: At every stage, if data quality, boundary conditions, or policy gates are not met, the stage must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`. Missing evidence may not be silently filled. Missing audit path blocks audit-ready claim. Missing S08 blocks outward claim. Missing S09 blocks action-bearing output.

**S10 Packaging-Only Rule**: S10 output-service must not diagnose, infer root cause, create pattern identity, upgrade confidence, approve action, hide contradiction, hide boundary notes, or expose internal-only fields.

**No Family Runtime Rule**: Family must not be used as a routing, reconciliation, packaging, or decision dimension in active runtime. Family may appear only as legacy archive, migration note, or historical metadata.

**L3 Frozen Rule**: L3 modeling operates in frozen target-state only. `product_runtime_enabled = False` by default. L3 output may not be exposed as live product capability without explicit governance enablement.

**Public-Safe Rule**: Public-safe output must not expose proprietary scoring internals, thresholds, internal detection formulas, raw audit refs, tenant ids, workspace ids, credentials, or private source paths.

**KPI Canonical Promotion Rule**: Machine may recommend KPI promotion; human governance must approve canonical promotion. Drift may downgrade automatically. No fully automatic canonical KPI promotion.

**Three-Layer Knowledge Authority**:
- **Layer A (External Evidence)**: metadata, ontology, provenance, data quality, governance, auditability
- **Layer B (Platform / Vendor)**: metric semantics, attribution windows, vendor definitions, eligibility thresholds
- **Layer C (MarSci Proprietary)**: lane ontology, diagnostic interpretation, causal mapping, contradiction reasoning, pattern/action logic

Layer A may not replace Layer C. Layer B may not replace Layer A or C. Layer C may not replace Layer B. Governance controls override diagnostic convenience.

---

## 9. What Was Intentionally Excluded from Old Repo

This repo was rebuilt by **canonical allowlist migration**. Archive, draft, deprecated, working-draft, old reports, old ledgers, old Brain bloat, and TypeScript runtime from the previous AFX repo are **intentionally excluded**.

The old repo must not be copied wholesale.

Excluded categories:
- `.context/**/archive/`, `.context/**/archived/`, `cloudflare-archive-cold/`, `legal/archive-drafts/`
- `.context/**/working-drafts/`, `.context/09_examples/`
- Old deprecated stubs (`DOMAIN_INTERACTION_MATRIX.yaml`, `IMPORT_BOUNDARY_RULES.md`, `DEPRECATED_08_STRUCTURED_ERROR_CONTRACTS.md`, `04_L1_TO_L2_HANDOFF_CONTRACT.md`)
- Old Brain bloat (previous MOC files, old concept notes, old consolidation ledgers)
- Old phase reports (Phase 1/2/3 consolidation reports)
- TypeScript runtime (`package.json`, `tsconfig.json`, `.ts`, `.tsx`, `apps/admin-app/`, `apps/app-web/`, `nextjs-dashboard/`)
- Root `.obsidian/` directories

---

## 10. Brain Lookup Instructions

The Brain has exactly 8 files. Navigate via [[Obsidian Links]].

| Brain File | Purpose |
|---|---|
| [[00_BRAIN_INDEX]] | Entry point — what is this repo, where to start |
| [[LOOKUP_MAP]] | Question → canonical file lookup |
| [[MOC_CORE]] | Repo purpose, Python-first architecture, contract rule |
| [[MOC_RUNTIME]] | S01–S10 pipeline, orchestrator, service ownership |
| [[MOC_GOVERNANCE]] | Policy, audit, secrecy, public-safe rules |
| [[MOC_ARCHIVE]] | What was excluded and why |
| [[CONCEPTS]] | All concept headings in one file |
| [[UNRESOLVED_LINKS_AND_GAPS]] | True blockers only |

Do not create individual concept files. All concepts live in [[CONCEPTS]] as headings.

---

## 11. Validation Commands

```bash
# Count checks
echo "TOTAL_FILES" && find . -type f ! -path "./.git/*" | wc -l
echo "CONTEXT_FILES" && find .context -type f | wc -l
echo "BRAIN_FILES" && find .context/brain/obsidian -type f | wc -l
echo "PYTHON_CONTRACT_FILES" && find afx/contracts -type f -name "*.py" | wc -l
echo "SERVICE_DIRS" && find afx/services -mindepth 1 -maxdepth 1 -type d | wc -l

# Forbidden path check — must return empty
find . -type f | grep -E "archive|archived|legacy|deprecated|working-drafts|09_examples|cloudflare-archive-cold|archive-drafts|\.obsidian" || true

# Forbidden TS check — must return empty
find . -type f | grep -E "\.ts$|\.tsx$|package.json|tsconfig.json" || true

# Forbidden old references — must return empty
grep -R "04_L1_TO_L2_HANDOFF_CONTRACT\|01_ACTIVE_PHASE\|DOMAIN_INTERACTION_MATRIX\|IMPORT_BOUNDARY_RULES\|apps/admin-app" .context afx || true

# Python validators
python -m afx.validators.validate_repo_shape
python -m afx.validators.validate_brain
python -m afx.validators.validate_stage_io
python -m afx.validators.validate_no_s10_diagnosis
python -m afx.validators.validate_no_family_runtime
python -m afx.validators.validate_layer3_frozen
python -m afx.validators.validate_public_safe_boundary
python -m afx.validators.validate_contract_ownership

# Code quality
pytest
ruff check .
mypy afx
```

---

## 12. Development Status

**Phase**: Governance-first bootstrap — pre-production
**Product runtime scaffolding**: Not yet active
**AI use**: Development-time assistance only
**Product runtime AI**: Not authorized

Active surfaces:
- `.context/` — canonical governance files
- `afx/` — Python contract and service packages
- `afx/validators/` — Python validation scripts
- `tests/` — pytest test suites

Target surfaces (not yet active): `apps/`, `services/`, `packages/`, `infra/`, `observability/`

---

## 13. Safety Rules

- Do not copy the old AFX repo wholesale
- Do not add TypeScript, Node.js, or Next.js to this repo
- Do not create product runtime AI without explicit authorization
- Do not promote KPI to canonical without human governance approval
- Do not expose L3 modeling as live product capability without governance enablement
- Do not use family as active runtime dimension
- Do not let S10 diagnose, infer root cause, or approve actions
- Do not expose proprietary scoring internals in public-safe output
- Do not commit secrets, credentials, or `.env` files
- Do not skip fail-closed rules to make tests pass

---

## 14. Warning: Do Not Copy Old Repo Wholesale

**This repo was rebuilt by canonical allowlist migration.**

The old AFX repo contained ~300+ context files including archive, draft, deprecated, legacy, working-draft, old Brain bloat, TypeScript runtime, and old consolidation reports. Those were intentionally excluded.

If a file is not in this repo, it was intentionally excluded and is not canonical. Use the [[LOOKUP_MAP]] to find the correct canonical file. Do not restore excluded material without explicit approval and a documented reason.

---

## Canonical File References

| Topic | Canonical File |
|---|---|
| Repo structure | `SYSTEM_OVERVIEW.md` |
| Secrecy model | `03_secrecy/00_SECRECY_MODEL.md` |
| Data classification | `03_secrecy/security/classification/DATA_CLASSIFICATION_MATRIX.yaml` |
| Contract strategy | `04_contracts/00_CONTRACT_STRATEGY.md` |
| S01–S10 stage logic | `00_repo_governance/authority-pack/04_STAGE_LOGIC_MASTER.md` |
| Runtime truth | `00_repo_governance/authority-pack/08_RUNTIME_TRUTH_MAP.md` |
| Glossary | `00_repo_governance/authority-pack/10_GLOSSARY_AND_CONTROLLED_VOCABULARY.md` |
| Reporting/evidence | `00_repo_governance/authority-pack/19_REPORTING_AND_EVIDENCE_PACKAGE_STANDARD.md` |
| Validation strategy | `08_validation/00_VALIDATION_STRATEGY.md` |
| EPRP roadmap | `12_roadmap/Enterprise Production Ready Program/` |
