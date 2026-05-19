# ---
# id: archive_SCOPE_SYSTEM
# title: Scope System — Intake, Orchestration, and Routing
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
uid: scope-system
title: Scope System — Intake, Orchestration, and Routing
type: knowledge
status: canonical
tags: [scope, intake, routing, domain, builder, engine-route, analysis-scope]
---

# Scope System

## What It Is

The Scope System is the intake and routing layer of the MarSci Engine. It defines what diagnostic question is being asked, what domain it targets, what metrics are in scope, and how the engine routes the request to the correct diagnostic path.

## How It Works

### scope_run_orchestrator

The `scope_run_orchestrator` is the entry-point controller that receives a raw scope request, determines the diagnostic domain, selects the appropriate domain builder, and produces a fully resolved analysis scope artifact.

**Engine route taxonomy:**

| Engine Type | Description | Usage |
|-------------|-------------|-------|
| `primary_diagnostics_engine` | Standard cross-platform diagnostic run | Default for paid media |
| `evidence_engine` | Evidence-only extraction, no diagnosis | When measurement data only |
| `bound_diagnostics_engine` | Bounded diagnosis with reduced claim scope | When data quality is partial |
| `outcome_truth_engine` | Outcome-focused diagnostic without cost analysis | Commerce/outcome-centric runs |
| `marketplace_diagnostics_engine` | Marketplace-specific diagnostic path | Marketplace commerce domain |

### Domain Builders

Four domain builders translate raw intake into domain-specific scope:
- `paid_ads_scope_builder`
- `measurement_scope_builder`
- `commerce_crm_scope_builder`
- `marketplace_scope_builder`

## Related

- [[../../authority/04_STAGE_LOGIC_MASTER|Stage Logic Master]]
- [[03_STAGES/S01_STAGE_SPECIFICATION|Stage S01 Specification]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]