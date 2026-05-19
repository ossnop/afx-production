# ---
# id: archive_02_ARCHITECTURE_index
# title: Architecture — Knowledge Surface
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
uid: architecture-index
title: Architecture — Knowledge Surface
type: moc
status: canonical
tags: [moc, architecture, layers, pipeline]
---

# 02 · Architecture

> 5 Master Layers + Pipeline Chain + Stage Index

## Contents

| File | Purpose |
|------|---------|
| [[CONSOLIDATED_SYSTEM_ARCHITECTURE|system-architecture]] | Full system architecture with 5 layers |
| [[pipeline-chain|pipeline-chain]] | S00-S10 stage chain diagram |
| [[stage-index|stage-index]] | Master stage specs index |

## 5 Master Layers

| Layer | Name | Role | Stages |
|-------|------|------|--------|
| L1 | Data & Infrastructure | Ingestion, storage, lineage, orchestration | S00–S02 |
| L2 | Core Diagnostic | Causal chain, signature, RCA, evidence | S03–S06 |
| L3 | Advanced Modeling | Prediction, regime, scenario (frozen) | S06 |
| L4 | Policy & Governance | Readiness, claim boundary, action | S07–S08B |
| L5 | SaaS Output | Packaging, emission, dashboard bundle | S09–S10 |

## Related

- [[03_STAGES/_index|03 · Stages]] — 11 diagnostic stages
- [[07_GOVERNANCE/_index|07 · Governance]] — Policy and claim rights

## Related

- [[99_ARCHIVE/00_Archive_Index]]