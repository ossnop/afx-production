---

id: master-index
title: "00 INDEX — Master Navigation"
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
  - 00_BOOT
  - 00_INSTALL
  - 90_META/00_Source_Inventory
---

# 00 INDEX — MarSci Brain Master Navigation

> Master index for the lean portable MarSci Agent Brain SSOT.

---

## Brain Sections

| Section | Folder | Purpose |
|---|---|---|
| [[00_BOOT]] | / | Brain load protocol, forbidden behaviors, integrity rules |
| [[00_INSTALL]] | / | Portability and installation notes |
| [[00_AGENT_MANIFEST.yaml]] | / | Machine-readable agent manifest |
| [[01_CORE]] | 01_CORE/ | Principles, authority hierarchy, diagnostic reasoning protocol |
| [[02_ENGINE]] | 02_ENGINE/ | Stage model, stage contracts, diagnostic router |
| [[03_DOMAIN]] | 03_DOMAIN/ | Lanes/KPI/AFX, evidence/uncertainty, data/outcome truth |
| [[04_GOVERNANCE]] | 04_GOVERNANCE/ | Claim exposure, entitlement/recovery, secrecy, forbidden drift |
| [[05_PLATFORM]] | 05_PLATFORM/ | Website/app structure, Cloudflare runtime, service ownership, routes, MCP, Admin UI, Backend Engine |
| [[06_OUTPUT]] | 06_OUTPUT/ | Output projection layers, public-safe vocabulary |
| [[07_VALIDATION]] | 07_VALIDATION/ | Validation gates, completion proof rules, decision simulation tests |
| [[90_META]] | 90_META/ | Source inventory, install checklist, portability report, unresolved items, decision map |
| [[99_ARCHIVE]] | 99_ARCHIVE/ | Archive index (DO NOT OVERWRITE) |

---

## Core Principle Summary

1. MarSci is a **diagnostic decision layer**, not a reporting layer
2. KPI is **downstream observation**, never root cause
3. Claims are **bounded by evidence sufficiency and measurement maturity**
4. Recovery is **entitlement-gated** by member tier
5. Reasoning follows **stage-gated pipeline** (S00–S10)
6. Validation is **L5** — downstream of reasoning, governs durable learning
7. The brain is **portable** — no external references, no guessing

---

## Key Constraints

- Max ~250 lines per file
- Tables/YAML preferred over prose
- Local Obsidian wikilinks only
- All active files require non-empty `source_ids`
- Forbidden terms ONLY in `04_GOVERNANCE/04_Forbidden_Drift.md`, `90_META/`, or `99_ARCHIVE/`
- No secrets in any active file

---

## Related

- [[90_META/00_Source_Inventory]] — Source registry for all brain content
- [[90_META/08_Unresolved_Items]] — Missing/unresolved items tracker
- [[90_META/09_Decision_Coverage_Map]] — Decision questions mapped to canonical owners
- [[05_PLATFORM/09_Backend_Engine_Service]] — Backend engine service (Python diagnostic truth)