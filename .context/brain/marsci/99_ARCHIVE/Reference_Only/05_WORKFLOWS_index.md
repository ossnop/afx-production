# ---
# id: archive_05_WORKFLOWS_index
# title: Workflows — Real-World Operation Layer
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
uid: workflows-index
title: Workflows — Real-World Operation Layer
type: moc
status: canonical
tags: [moc, workflows, UX, operation, UX-layer]
---

# 02 · Workflows

> Real-world operational systems that translate MarSci's causal reasoning engine into user-facing workflows. These workflows automate triage, diagnosis, and action recommendation to reduce analyst burden.

## Purpose

The MarSci brain reasoning engine (S00–S10) produces causal diagnoses. The Workflow layer translates these into automated UX patterns that guide users through diagnosis without requiring them to understand the full causal chain.

## Sub-Systems (5)

| Sub-system | What It Does | File |
|---|---|---|
| [[01_noise_filtering_triage|Automated Noise Filtering & Triage]] | Auto-normalize raw data, separate noise from signal | [[../02_Workflows/01_noise_filtering_triage|source]] |
| [[02_layer_localization|Layer Localization]] | Walk 6 causal layers, pinpoint bottleneck | [[../02_Workflows/02_layer_localization|source]] |
| [[03_afx_code_translation|AFX Code Translation]] | Convert graph patterns to actionable codes | [[../02_Workflows/03_afx_code_translation|source]] |
| [[04_recovery_playbooks|Dynamic Recovery Playbooks]] | Generate time-bounded action plans | [[../02_Workflows/04_recovery_playbooks|source]] |
| [[05_cookieless_measurement|Cookieless Measurement]] | CausalMMM forecasting without cookies | [[../02_Workflows/05_cookieless_measurement|source]] |

## Relationship to Stage Engine

| Workflow | Maps To Stage | Integration |
|---|---|---|
| Noise Filtering & Triage | S01 (Intake) + S04 (Truth Compilation) | Automated input validation and signal extraction |
| Layer Localization | S06 (Lane Diagnosis) + S08B (Signature) | Automated lane pinpointing and pattern naming |
| AFX Code Translation | S08B (Signature) + S09 (Claim) | Automated pattern-to-code translation |
| Recovery Playbooks | S09 (Readiness) + S10 (Output) | Actionable output generation |
| Cookieless Measurement | S05 (Evidence) + S06 (Diagnosis) | Third-party measurement augmentation |

## Workflow Chain

```
Raw Data In
  ↓
[[01_noise_filtering_triage|Noise Filtering & Triage]] — Clean, normalize, separate signal from noise
  ↓
Is this a real shift or daily fluctuation?
├── Daily Fluctuation → Suppress alert, log pattern
└── Real Shift Detected → Continue chain
  ↓
[[02_layer_localization|Layer Localization]] — Walk 6 causal layers, find bottleneck
  ↓
Pinpoint: Platform / Audience / Creative / Signal / Cost / Funnel
  ↓
[[03_afx_code_translation|AFX Code Translation]] — Convert to actionable code (e.g., B3q)
  ↓
[[04_recovery_playbooks|Dynamic Recovery Playbooks]] — Generate time-bounded action plan
  ↓
24hr / 7-14 days / 30 days+ action sequence
  ↓
[[05_cookieless_measurement|Cookieless Measurement]] — CausalMMM augmentation for forecasting
  ↓
Output: Actionable diagnosis + evidence + recommendation
```

## USPs vs Competition

See: [[usps_differentiation|USPs — How MarSci Differs from BI, Black-box AI, MMM, Legacy Agency]]

## Related

- [[../08_Stages/_index|08 · Stages]] — Underlying stage engine (S00–S10)
- [[../01_Foundations/causal-chain-reasoning|Causal Chain Reasoning]] — 6-layer causal spine
- [[../09_Signatures/_index|09 · Signatures]] — Pattern naming system
- [[../10_Governance/_index|10 · Governance]] — Evidence boundaries and claim rights

## Related

- [[99_ARCHIVE/00_Archive_Index]]