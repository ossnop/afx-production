# ---
# id: archive_09_VALIDATOR_AND_TEST_EXPECTATIONS
# title: Validator and Test Expectations — Required Proof Classes, Negative Paths, and Enterprise-Tier Validation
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
uid: validator-and-test-expectations
title: Validator and Test Expectations — Required Proof Classes, Negative Paths, and Enterprise-Tier Validation
type: authority
status: canonical
layer: L0_VALIDATION
tags: [validation, testing, negative-path, chain-proof, fake-pass, structure, decision, boundary]
source: legacy authority file
source_section: "09_VALIDATOR_AND_TEST_EXPECTATIONS.md"
---

# Validator and Test Expectations

> Required validator behavior, required test behavior, required negative-path coverage, chain-proof expectations, fake-pass prevention expectations, and enterprise-tier validation discipline.

**Authority level:** L0_VALIDATION
**Scope:** required validator behavior, required test behavior, required negative-path coverage, chain-proof expectations, fake-pass prevention expectations, enterprise-tier validation discipline
**Not used for:** repo path claims, stage semantics by itself, branding style, UI design direction

---

## 1. Purpose

This file defines what validators and tests are expected to prove in MarSci.

Its purpose is to prevent fake confidence from:
- code presence alone
- validator presence alone
- happy-path-only tests
- CI presence alone
- structurally neat but semantically wrong outputs
- reports that overstate what was actually proven

This file answers:
- what validators must prove
- what tests must prove
- what kinds of negative paths are mandatory
- how structure proof differs from decision proof
- how runtime binding proof differs from chain proof
- how enterprise-tier validation differs from minimal smoke testing

---

## 2. Validation Philosophy

MarSci validation must prove rights, not just existence.

This means:
- structure validators prove contract shape
- decision validators prove governed semantic behavior
- binding tests prove the real producing path
- chain tests prove cumulative continuity
- public-safe/IP-safe tests prove downgrade integrity
- reports must not claim stronger proof than these surfaces actually provide

The system must not treat "some tests passed" as equivalent to "the right thing was proven".

---

## 3. Validator Classes

The validation system should include distinct validator classes.

Canonical validator classes:
- structure validators
- decision validators
- boundary validators
- formula/dependency validators
- chain validators
- confidence/claim validators
- public-safe/IP-safe validators
- governance/meta validators

Each validator class answers a different question.
No single validator class may be treated as proving all layers of truth.

---

## Source

- `09_VALIDATOR_AND_TEST_EXPECTATIONS.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]