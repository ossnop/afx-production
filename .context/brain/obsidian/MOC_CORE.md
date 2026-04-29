---
uid: moc-core
type: MOC
version: 1.0.0
created: 2026-04-30
---

# MOC — Core

**Repo purpose, architecture principles, and contract rules.**

## What Is This Repo?

AFX is a governance-first SaaS diagnostic platform for Marketing Science. It processes paid media KPI data through a 10-stage analytical pipeline.

## Python-First Architecture

- **Runtime**: Python packages only
- **Contracts**: Pydantic v2 models in `afx/contracts/`
- **Services**: Python packages in `afx/services/`
- **Tests**: pytest
- **Lint**: ruff
- **Type check**: mypy
- **Config**: `pyproject.toml` — no npm, Node, TypeScript, Next.js, or package.json

## Contract-First Rule

All contracts are Pydantic v2 models. Services must not define local duplicate contract shapes. Every contract package has an owning service or governance owner.

```
afx/contracts/
  common/
  l1_data_infrastructure/
  l2_diagnostic/
  l3_modeling/
  l4_policy_governance/
  l5_output/
  enterprise/
```

## Service Owner Rule

Every service directory contains `README.md` with:
- stage ownership
- purpose
- input contracts
- output contracts
- forbidden responsibilities
- fail-closed rules

## Stage Ownership

| Stage | Service | Layer |
|---|---|---|
| S01 | connector-service | L1 |
| S02 | normalization-service | L1 |
| S03 | kpi-service | L1 |
| S04 | lane-resolution-service | L1 |
| S05 | signature-pattern-service | L1 |
| S06 | rca-reconciliation-service | L2 |
| S07 | modeling-service | L3 |
| S08 | policy-readiness-service | L4 |
| S09 | action-governance-service | L4 |
| S10 | output-service | L5 |

See [[MOC_RUNTIME]] for full pipeline details.
