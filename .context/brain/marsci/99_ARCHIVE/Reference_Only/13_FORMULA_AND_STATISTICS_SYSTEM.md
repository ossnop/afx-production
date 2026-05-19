# ---
# id: archive_13_FORMULA_AND_STATISTICS_SYSTEM
# title: Formula and Statistics System — Grammar, Admissibility, Dependency Rules, and Interpretation Limits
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
uid: formula-and-statistics-system
title: Formula and Statistics System — Grammar, Admissibility, Dependency Rules, and Interpretation Limits
type: authority
status: canonical
layer: L0_FORMULA_STATS
tags: [formula, statistics, dependency, support, denominator, threshold, anomaly, baseline, persistence]
source: legacy authority file
source_section: "13_FORMULA_AND_STATISTICS_SYSTEM.md"
---

# Formula and Statistics System

> Formula grammar, formula admissibility, dependency/support rules, denominator rules, statistical calculation rules, threshold basis rules, anomaly/baseline/persistence rules, and interpretation limits for formula and statistics across the 5-family MarSci system.

**Authority level:** L0_FORMULA_STATS
**Scope:** formula grammar, formula admissibility, dependency/support rules, denominator rules, statistical calculation rules, threshold basis rules, anomaly/baseline/persistence rules, interpretation limits
**Not used for:** repo path binding, stage path claims, proving runtime activation by itself

---

## 1. Purpose

This file defines the authority system for:
- formulas
- dependency/support rules
- denominator handling
- statistics
- thresholds
- anomaly and persistence logic
- interpretation limits attached to all of the above

Its purpose is to prevent the system from doing any of the following:
- treating formula existence as runtime truth
- treating arithmetic completion as diagnosis
- treating threshold breach as final certainty
- treating statistics as root cause by themselves
- silently borrowing dependencies across wrong families or lanes
- using family-free formulas for family-bound outputs

This file governs admissibility. It does not prove that any formula or statistic is already active in runtime.

---

## 2. Formula Philosophy

A formula is not truth. A formula is a governed transformation rule.

A formula may exist: on paper, in a registry, in a pack, in a spec — without being runtime-admissible.

Runtime admissibility requires all relevant rights to be satisfied.

Therefore:
- formula existence is design truth
- formula admissibility is method truth
- formula activation is runtime truth

These are different layers.

---

## Source

- `13_FORMULA_AND_STATISTICS_SYSTEM.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]