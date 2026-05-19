---

id: boot
title: "00 BOOT"
type: core
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 00_INDEX
  - 00_INSTALL
  - 00_AGENT_MANIFEST
  - 01_CORE/01_Principles
  - 02_ENGINE/01_Runtime_Stages
  - 04_GOVERNANCE/04_Forbidden_Drift
---

# 00 BOOT — MarSci Brain Load Protocol

> Status: **active_core** | Secrecy: INTERNAL | Not for public exposure

## What Is This Brain

The MarSci Brain is the single-source-of-truth authority for the Marketing Science diagnostic system.

It defines:
- **What the system is** — diagnostic decision layer over KPI data
- **What it can and cannot claim** — bounded by evidence, measurement maturity, and entitlement
- **How reasoning flows** — stage-gated pipeline (S00–S10)
- **What is forbidden** — see `[[04_GOVERNANCE/04_Forbidden_Drift]]`

## How to Load This Brain

Load order (from `[[00_AGENT_MANIFEST]]`):

1. `[[00_INDEX]]` — master navigation
2. `[[01_CORE/01_Principles]]` — 7 governing principles
3. `[[01_CORE/03_Agent_Reasoning_Protocol]]` — diagnostic reasoning order
4. `[[02_ENGINE/01_Runtime_Stages]]` — stage model
5. `[[04_GOVERNANCE/]]` files — claim exposure, entitlement, secrecy, forbidden drift

## Brain Integrity Rules

| Rule | Enforcement |
|---|---|
| No Guessing | Missing sources → `[[90_META/08_Unresolved_Items]]` |
| Max File Length | ~250 lines per active file |
| Local Links Only | `[[path]]` means wikilink; examples use `filename` and `alias` placeholders |
| source_ids Required | Non-empty, maps to `[[90_META/00_Source_Inventory]]` |
| No Secrets | No credentials or keys in any active file |
| Forbidden Drift Isolation | Terms only in `[[04_GOVERNANCE/04_Forbidden_Drift]]`, `90_META/`, `99_ARCHIVE/` |

## What This Brain Is NOT

- NOT an implementation spec (see `[[05_PLATFORM/]]` for architecture)
- NOT a code repository (see AFX project for code)
- NOT public-facing marketing material
- NOT a runtime deployment guarantee

## Related

- [[00_INDEX]] — Master navigation index
- [[00_INSTALL]] — Installation and portability notes
- [[00_AGENT_MANIFEST.yaml]] — Machine-readable agent manifest
- [[01_CORE/01_Principles]] — 7 core principles
- [[01_CORE/02_Authority_And_Abstention]] — Authority hierarchy
- [[04_GOVERNANCE/04_Forbidden_Drift]] — Forbidden active-runtime terms and replacements