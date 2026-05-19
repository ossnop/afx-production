# ---
# id: archive_GOVERNANCE_ARTIFACTS
# title: Governance Artifacts — Contracts, Validators, and Claim Matrix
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
uid: governance-artifacts
title: Governance Artifacts — Contracts, Validators, and Claim Matrix
type: governance
status: canonical
tags: [governance, contracts, validators, claim-matrix, reconciliation, readiness-gate, public-exposure]
---

# Governance Artifacts

## What It Is

Governance Artifacts are the canonical contracts, validators, and policy documents that define what the engine may claim, how it validates its own output, and what vocabulary is permitted in public-facing content. These artifacts collectively enforce the separation between internal reasoning and external output.

## How It Works

### CONTRACTS

The contract registry defines all governance contracts. Key contracts include runtime contracts, stage contracts, output contracts, and diagnostic contracts.

### LOCK.yaml — Contract Registry

`LOCK.yaml` is the authoritative registry of all governance contracts.

### Claim Matrix

| Plan | O1 Claim Scope | O2 Claim Scope | O3 Access |
|------|---------------|----------------|----------|
| Free | bounded | none | none |
| Starter | bounded | review_safe | none |
| Professional | full_claim | review_safe | internal |
| Enterprise | full_claim | full | full |

## Related

- [[../authority/07_POLICY_GOVERNANCE_AND_ACCEPTANCE|Policy Governance]]
- [[./PUBLIC_SAFE_VOCABULARY|Public Safe Vocabulary]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]