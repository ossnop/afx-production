# ---
# id: archive_CONSOLIDATED_SYSTEM_ARCHITECTURE
# title: Consolidated System Architecture
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
uid: consolidated-system-architecture
title: Consolidated System Architecture
type: architecture
status: canonical
created: 2026-04-17
updated: 2026-05-18
source: consolidated from MarSci Unified System Map + LEGACY_ENGINE mapping + MarSci Engine Master Integration Map
tags: [architecture, master-layers, stages, output-layers]
---

# Consolidated System Architecture

> **5 Master Layers → 10 Stages → 3 Output Layers** — unified from 3 overlapping legacy documents.

---

## 1. 5 Master Layers

| Layer | Name | Role |
|------|------|------|
| L1 | Data & Infrastructure | Ingestion, storage, lineage, orchestration |
| L2 | Core Diagnostic | Causal chain, signature, RCA, evidence |
| L3 | Advanced Modeling | Prediction, regime, scenario, budget elasticity |
| L4 | Policy & Governance | Readiness, claim boundary, action, withhold |
| L5 | SaaS Output | Packaging, emission, dashboard bundle assembly |

---

## 2. 10 Stages

| Stage | Name | Layer |
|-------|------|-------|
| S00 | Intake & Storage | L1 |
| S01 | Normalize & Validate | L1 |
| S02 | KPI Construction | L1+L2 |
| S03 | Lane Resolution | L2 |
| S04 | Signature & Pattern | L2 |
| S05 | RCA Core | L2 |
| S06 | Regime / Predictive | L3 |
| S07 | Policy / Claim / Readiness | L4 |
| S08 | Immediate Action Direction | L2+L4 |
| S09 | Governed Packaging & Emission | L5 |

---

## 3. 3 Output Layers

| Layer | Audience | Description |
|-------|----------|-------------|
| O1 — Product | Members | What changed, why, inspect first, action |
| O2 — Review | Operators | Why system thinks, contradiction, evidence |
| O3 — Internal | Audit/Replay | Full internals, provenance, raw data |

---

## Related

- [[HOME]] — Brain home
- [[01_Foundations/_index|01 · Foundations]] — Core principles
- [[08_Stages/_index|08 · Stages]] — Stage specifications
- [[02_Workflows/_index|02 · Workflows]] — Real-world operation layer
- [[authority/_index|Authority Index]] — Authority artifacts

## Related

- [[99_ARCHIVE/00_Archive_Index]]