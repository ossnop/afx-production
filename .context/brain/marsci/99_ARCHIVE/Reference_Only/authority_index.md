---
uid: authority-index
title: Authority Index
type: authority_index
status: active
scope: MARSCI-DIAGNOSTICS/marsci_vault
intent: top-level discovery surface for paid_media authority pack
authority_refs:
  - ADR-001_BRAIN_FIRST_PAID_MEDIA_AUTHORITY.md
  - ADR-002_PAID_MEDIA_AUTHORITY_PACK_REQUIREMENTS.md
  - PM-L0-005_PAID_MEDIA_TRUTH_HIERARCHY_AND_AUTHORITY_ORDER.md
  ---

# Authority Index

> Entry point for authority artifacts — claim governance and authoritative control surfaces.

## Structure

```
authority/
├── master_control/         # L0 — vault governance
├── paid_media/             # L1-L9 — paid_media authority pack
│   ├── semantics/         # D3 — KPI, lane, root-variable ontology
│   ├── causal/            # D4 — causal map, assumptions
│   ├── signatures/        # D5 — signature registry, evidence rules
│   ├── rca/               # D6 — RCA policy, no-claim policy
│   ├── confidence/        # D6 — confidence policy
│   ├── interventions/     # D7 — intervention library
│   ├── output/            # D8 — output rules, packaging policy
│   └── runtime_binding/   # D9 — engine binding, stage contracts
├── system/                 # L0 — Project Authority Pack
└── specs/                  # L1 — authoritative specifications
```

## Master Control

| File | Purpose |
|------|---------|
| [[../authority/master_control/PM-L0-002_CANONICAL_MASTER_INDEX|CANONICAL MASTER INDEX]] | Vault discovery surface |
| [[../authority/master_control/PM-L0-003_ARTIFACT_OWNERSHIP_MAP|ARTIFACT OWNERSHIP MAP]] | Ownership registry |
| [[../authority/master_control/PM-L0-004_DEPENDENCY_MAP|DEPENDENCY MAP]] | Dependency ordering |
| [[../authority/master_control/PM-L0-005_PAID_MEDIA_TRUTH_HIERARCHY_AND_AUTHORITY_ORDER|TRUTH HIERARCHY]] | paid_media truth precedence |

## paid_media Authority Pack (D3-D9)

### D3 — Semantic Authority
- [[../authority/paid_media/semantics/PAID_MEDIA_KPI_SEMANTIC_ONTOLOGY|KPI SEMANTIC ONTOLOGY]]
- [[../authority/paid_media/semantics/PAID_MEDIA_LANE_ONTOLOGY|LANE ONTOLOGY]]
- [[../authority/paid_media/semantics/PAID_MEDIA_ROOT_VARIABLE_ONTOLOGY|ROOT VARIABLE ONTOLOGY]]

### D4 — Causal Authority
- [[../authority/paid_media/causal/PAID_MEDIA_CAUSAL_MAP|CAUSAL MAP]]
- [[../authority/paid_media/causal/PAID_MEDIA_ASSUMPTIONS_REGISTER|ASSUMPTIONS REGISTER]]

### D5 — Signature Authority
- [[../authority/paid_media/signatures/PAID_MEDIA_SIGNATURE_REGISTRY|SIGNATURE REGISTRY]]
- [[../authority/paid_media/signatures/PAID_MEDIA_SIGNATURE_EVIDENCE_RULES|EVIDENCE RULES]]

### D6 — RCA / Confidence Authority
- [[../authority/paid_media/rca/PAID_MEDIA_RCA_POLICY|RCA POLICY]]
- [[../authority/paid_media/rca/PAID_MEDIA_CONFIDENCE_POLICY|CONFIDENCE POLICY]]
- [[../authority/paid_media/rca/PAID_MEDIA_NO_CLAIM_POLICY|NO-CLAIM POLICY]]

### D7 — Intervention Authority
- [[../authority/paid_media/interventions/PAID_MEDIA_INTERVENTION_LIBRARY|INTERVENTION LIBRARY]]
- [[../authority/paid_media/interventions/PAID_MEDIA_TRADEOFF_MAP|TRADEOFF MAP]]

### D8 — Output Governance
- [[../authority/paid_media/output/PAID_MEDIA_OUTPUT_RULES|OUTPUT RULES]]
- [[../authority/paid_media/output/PAID_MEDIA_PUBLIC_SAFE_PROJECTION_MAP|PUBLIC-SAFE PROJECTION MAP]]

### D9 — Runtime Binding
- [[../authority/paid_media/runtime_binding/PAID_MEDIA_ENGINE_BINDING_MANIFEST|ENGINE BINDING MANIFEST]]
- [[../authority/paid_media/runtime_binding/PAID_MEDIA_STAGE_CONTRACTS|STAGE CONTRACTS]]

## System Authority (L0)

| File | Purpose |
|------|---------|
| [[../authority/01_SYSTEM_THEORY|SYSTEM THEORY]] | Core system definitions |
| [[../authority/02_SYSTEM_METHOD|SYSTEM METHOD]] | Methodology |
| [[../authority/03_SYSTEM_PROCESS|SYSTEM PROCESS]] | Process definitions |
| [[../authority/04_STAGE_LOGIC_MASTER|STAGE LOGIC MASTER]] | Stage reasoning logic |
| [[../authority/05_CHAIN_LOGIC_AND_HANDOFFS|CHAIN LOGIC]] | Chain handoffs |
| [[../authority/06_BOUNDARY_AND_GUARDRAILS|GUARDRAILS]] | Boundary rules |
| [[../authority/07_POLICY_GOVERNANCE_AND_ACCEPTANCE|POLICY GOVERNANCE]] | Acceptance criteria |
| [[../authority/12_VOCAB_GRAMMAR_AND_SIGNATURE_FORMULA|VOCAB GRAMMAR]] | Signature formula system |

## Specs (L1)

| File | Purpose |
|------|---------|
| [[../authority/specs/SIGNATURE_COMPOSITION_SPEC|SIGNATURE COMPOSITION SPEC]] | Signature grammar |
| [[../authority/specs/LANE_FIRST_AUTHORITY|LANE FIRST AUTHORITY]] | Lane priority rules |
| [[../authority/specs/CONFIDENCE_SEVERITY_URGENCY_SCORING|CSU SCORING]] | Confidence/severity/urgency |

## Authority State (paid_media)

- **Authority scope:** paid_media only
- **Truth hierarchy:** governed by PM-L0-005
- **Runtime guardrail:** PM-L8-003 remains binding

## Navigation

- [[../_CANVAS/brain-navigation|BRAIN NAVIGATION CANVAS]] — Canvas map of brain structure (support surface only)
- [[HOME|HOME]] — Brain home

## Related

- [[_meta/_index|_meta Index]] — Governance and tracking
- [[10_Governance/_index|10 · Governance]] — Knowledge surface for governance
- [[CONSOLIDATED_SYSTEM_ARCHITECTURE|System Architecture]] — Architecture reference