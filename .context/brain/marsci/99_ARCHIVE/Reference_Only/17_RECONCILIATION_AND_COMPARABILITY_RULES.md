# ---
# id: archive_17_RECONCILIATION_AND_COMPARABILITY_RULES
# title: Reconciliation and Comparability Rules — Cross-Family, Cross-Lane, and Bounded Synthesis Governance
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
uid: reconciliation-and-comparability-rules
title: Reconciliation and Comparability Rules — Cross-Family, Cross-Lane, and Bounded Synthesis Governance
type: authority
status: canonical
layer: L0_RECONCILIATION
tags: [reconciliation, comparability, cross-family, cross-lane, local-truth, bounded-synthesis]
source: legacy authority file
source_section: "17_RECONCILIATION_AND_COMPARABILITY_RULES.md"
---

# Reconciliation and Comparability Rules

> Reconciliation logic, comparability rules, cross-family and cross-lane admissibility, local-truth preservation, reconciliation-only outputs, and bounded synthesis rules for the MarSci system.

**Authority level:** L0_RECONCILIATION
**Scope:** reconciliation logic, comparability rules, cross-family and cross-lane admissibility, local-truth preservation, reconciliation-only outputs, bounded synthesis rules
**Not used for:** replacing family-local truth, replacing lane-local diagnosis, repo path binding, proving runtime activation by itself

---

## 1. Purpose

This file defines how MarSci is allowed to compare and reconcile outputs across: lanes, families, local diagnostic contexts, and bounded synthesis contexts.

Its purpose is to stop the system from doing any of the following:
- treating semantic similarity as proven comparability
- using reconciliation to overwrite family-local or lane-local truth
- collapsing contradictory outputs into one neat answer
- upgrading confidence because multiple sources were combined
- converting reconciliation output into claim-safe truth without additional rights

This file governs cross-scope synthesis. It does not authorize cross-scope synthesis by default.

---

## 2. Core Principle

**Reconciliation is downstream of local truth.**

This means:
- family-local truth must exist before cross-family reconciliation
- lane-local truth must exist before cross-lane reconciliation
- local unresolved states must survive into reconciliation
- reconciliation may compare or synthesize
- reconciliation may not erase the local truths it is built upon

Reconciliation is a bounded interpretive layer. It is not a replacement for local truth.

---

## Source

- `17_RECONCILIATION_AND_COMPARABILITY_RULES.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]