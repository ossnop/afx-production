---
status: active
type: audit-standard
canonical: true
domain: brain-audit
owner_area: governance
created: 2026-05-29
task_ref: PATCH_BRAIN_18_AXIS_STANDARD_WITH_GRAPH_DUO_001
tags:
  - brain-audit
  - 18-axis
  - graph-duo
  - vault-brain
  - ssot
  - 5-domain
secrecy: INTERNAL
---

# Brain 5-Domain 18-Axis Operating Completeness Standard

## Spec Role

Defines the standard for evaluating whether the vault brain functions as a complete, self-consistent AI knowledge system across **5 diagnostic domains** and **18 audit axes**. Graph Duo validation is embedded as a reinforcement layer inside specific axes — it does **not** replace any axis, reduce the audit scope, or collapse content/semantic/calibration audits into graph-only audits.

## Phase Boundary

**Knowledge audit is Phase 0.0. Runtime implementation is Phase 1.** No brain knowledge claim may be used to infer runtime implementation is complete. No runtime stubs constitute implementation evidence. A complete brain does not imply a running engine.

---

## Five Diagnostic Domains

| Domain | Label | Scope |
|--------|-------|-------|
| D1 | Knowledge & Scope | KPI ontology, formula grammar, signature patterns, RCA logic, cross-platform/lane/timeframe reasoning |
| D2 | Semantic & Structural | Ontology integrity, taxonomy, vocabulary control, semantic edges, graph reachability |
| D3 | Cross-Domain Logic | Cross-domain reasoning validity, calibration alignment, contradiction detection |
| D4 | Evidence & Provenance | Source traceability, bounded references, claim boundaries, evidence strength |
| D5 | Retrieval & Operating | Answerability, precision/recall, change drift, validation shape, AI operating usability |

---

## The 18 Axes

### AXIS_01 — KNOWLEDGE_SCOPE_COVERAGE
**Domain: D1**
Does the brain cover the full MarSci diagnostic domain — KPI ontology, signature patterns, RCA logic, cross-platform/lane/timeframe reasoning — with every major subsystem having a canonical owner file and no domain silently absent?

**Pass threshold:** Every required subsystem has a canonical owner file; no domain silently absent from the index.

**Graph Duo applies:** No. This is a content-coverage axis. The dev doc index and obsidian graph confirm edge existence but cannot determine whether the content is substantively covered.

---

### AXIS_02 — CONTENT_SUBSTANCE_DEPTH
**Domain: D1**
Does each KB entry contain enough articulation to guide AI diagnostic reasoning — not just labels, not just headers, but sufficient description to distinguish correct from incorrect behavior?

**Pass threshold:** Every entry has sufficient description to guide AI reasoning; no file is a pure stub.

**Graph Duo applies:** No. Content audit requires reading file content. Graph structure shows which files exist and link to each other — it cannot measure whether the content is substantive.

---

### AXIS_03 — ONTOLOGY_CONCEPT_MODEL_INTEGRITY
**Domain: D2**
Do diagnostic concepts form a non-contradicting hierarchy with consistent parent-child relationships? Do the same concepts mean the same thing across all files?

**Pass threshold:** No two files assign conflicting parent-child relationships or contradictory definitions to the same concept. Canonical concept definitions are stable across files.

**Graph Duo applies:** No. Ontology integrity requires comparing concept definitions across files — not just edge existence.

---

### AXIS_04 — TAXONOMY_TAG_VOCABULARY_CONTROL
**Domain: D2**
Is vocabulary controlled and consistent? Do tags, metric IDs, subsystem names, and controlled terms appear consistently across the brain without synonyms introducing ambiguity?

**Pass threshold:** Tag taxonomy is documented and consistently applied; no ambiguous synonyms accepted without explicit alias mapping.

**Graph Duo applies:** No. Vocabulary control requires scanning file content for term usage — not just link/graph structure.

---

### AXIS_05 — SEMANTIC_EDGE_COMPLETENESS *(Graph Duo applies)*
**Domain: D2**
Do all required semantic relationships between concepts exist as graph edges, and does each edge have supporting source/target content?

**Pass threshold:** Every required cross-file semantic relationship has an edge in the dev doc index AND in the obsidian graph. Edge cannot pass from CSV row alone. Edge cannot pass from wikilink alone.

**Dev Doc Index check:**
- The dev doc index must contain the edge (cross-file link recorded in index)
- The source file must contain the concept that generates the edge
- The target file must contain the concept that receives the edge

**Obsidian Graph check:**
- The obsidian note must expose the edge via wikilink or MOC reference
- The source and target content must support the edge semantically
- An edge in obsidian without supporting content is invalid

**Duo Convergence:**
- An edge is COMPLETE only when BOTH dev doc index and obsidian graph independently confirm it with supporting content
- CSV-row-only edges: FAIL — content must back them
- Wikilink-only edges: FAIL — dev doc index must confirm the link

---

### AXIS_06 — GRAPH_REACHABILITY *(Graph Duo applies)*
**Domain: D2**
Can any active file be reached by crawling from the dev doc index AND from the obsidian MOC/tag/link graph? Do both routes converge to the same canonical node?

**Pass threshold:** Every active file is reachable through both routes. Both routes converge to the same canonical node. A file reachable only by keyword search does not pass.

**Dev Doc Index Route:**
- Start from dev doc index root
- Follow all recorded cross-file links
- Every active file must be visited

**Obsidian Graph Route:**
- Start from obsidian MOC (brain index or domain MOC)
- Follow wikilinks and tag-based links
- Every active file must be visited

**Duo Convergence:**
- Both routes must visit the same set of active files
- If a file is reachable in dev doc index but not in obsidian graph: FAIL
- If a file is reachable in obsidian graph but not in dev doc index: FAIL
- Orphan/dead-end files in either graph: documented as GAP with owner

---

### AXIS_07 — CROSS_DOMAIN_LOGIC
**Domain: D3**
Is cross-domain diagnostic reasoning logically valid? Do the 5 domains (KPI ontology, signature/RCA, calibration/context, evidence/claims, retrieval/operating) maintain logical consistency when reasoning spans multiple domains?

**Pass threshold:** Cross-domain reasoning chains produce consistent conclusions; no cross-domain question yields contradictory answers across domain files.

**Graph Duo applies:** No. Cross-domain logic requires semantic content analysis across multiple files — graph structure alone cannot validate reasoning chains.

---

### AXIS_08 — CROSS_KNOWLEDGE_VALIDATION
**Domain: D3**
Do files support or contradict each other? Does the knowledge base contain internal contradictions, and are they documented in the contradiction register?

**Pass threshold:** Cross-knowledge validation tests cover all major cross-file claim pairs; every detected contradiction has a resolution status (resolved / open / deprecated); no active contradiction is silently present.

**Graph Duo applies:** No. Contradiction detection requires comparing semantic content across files — not just edge existence.

---

### AXIS_09 — CALIBRATION_CONTEXT_ALIGNMENT
**Domain: D3**
Does every entry carry clear epistemic status (assumed / governed / validated / contested / deprecated), and does that status align across context, claims, boundaries, source_refs, status frontmatter, and graph node type?

**Pass threshold:** Every canonical file has correct frontmatter status; calibration vocabulary is applied consistently; no entry treats an assumption as a validated fact.

**Graph Duo applies:** No. Calibration context requires inspecting file frontmatter, FORBIDDEN CLAIMS sections, and content — not graph structure.

---

### AXIS_10 — CONTRADICTION_DETECTION
**Domain: D3**
Is there an active contradiction register? Are new contradictions found during audit logged with resolution status?

**Pass threshold:** Semantic Contradiction Register exists and is up to date; all documented contradictions have resolution status; no contradiction is labeled "resolved" without a documented resolution.

**Graph Duo applies:** No. Contradiction detection requires semantic content comparison — not graph traversal.

---

### AXIS_11 — PROVENANCE_SOURCE_TRACEABILITY
**Domain: D4**
Can every claim trace back to a named source file, version, and authority? Is the provenance chain documented for every canonical artifact?

**Pass threshold:** Every canonical file has source_refs or provenance frontmatter; authority hierarchy is documented and followed; no claim exists without a traceable source.

**Graph Duo applies:** No. Provenance requires inspecting frontmatter source_refs and comparing against the authoritative source — not graph structure.

---

### AXIS_12 — EVIDENCE_STRENGTH_CLAIM_BOUNDARY
**Domain: D4**
What can be claimed and what cannot? Are forbidden-claims boundaries explicit in every file, and are they respected?

**Pass threshold:** Every canonical file has explicit FORBIDDEN CLAIMS or Do Not Claim sections; no file claims runtime implementation, universal cross-platform comparability, or validated correctness without evidence.

**Graph Duo applies:** No. Claim boundary audit requires reading file content — not graph structure.

---

### AXIS_13 — BOUNDED_REFERENCE_EXTRACTION
**Domain: D4**
When referencing external specs, thresholds, or registries, does the reference include version/date boundaries? Are archive/reject/supersede/extract decisions documented?

**Pass threshold:** Every external reference specifies version or date; no unbounded "any version" reference without explicit qualification; archive/reject/supersede decisions are logged.

**Graph Duo applies:** No. Bounded reference audit requires reading reference strings in file content — not graph edges.

---

### AXIS_14 — ANSWERABILITY_COVERAGE
**Domain: D5**
Can the brain answer expected diagnostic questions? Is there a question coverage matrix showing which questions are answerable from vault content alone?

**Pass threshold:** At least 20 cross-domain answerability tests executed with results recorded; each test identifies the file(s) consulted, whether the answer was verifiable, and whether competing interpretations exist.

**Graph Duo applies:** No. Answerability requires formulating questions, consulting files, and evaluating answers — not graph traversal.

---

### AXIS_15 — RETRIEVAL_PRECISION_RECALL *(Graph Duo applies)*
**Domain: D5**
When an AI or agent retrieves information, does it get the right answer (precision) and all relevant answers (recall)? Does the dev doc index crawl validate recall? Does the obsidian tag/link graph validate navigation precision?

**Pass threshold:** Both routes return the same canonical file for each query. Deprecated/alias names route to canonical nodes. Wrong-domain authority retrieval is a fail.

**Dev Doc Index Route (Recall validation):**
- Start from dev doc index
- Crawl all cross-file links
- Record every file visited
- Recall = files found / files that should have been found

**Obsidian Graph Route (Precision validation):**
- Start from obsidian MOC
- Navigate via wikilinks and tag links
- Precision = relevant files returned / total files returned

**Duo Convergence:**
- Both routes must return the same canonical file for the same question
- If dev doc index finds a file that obsidian graph misses: FAIL
- If obsidian graph finds a file that dev doc index misses: FAIL
- Deprecated/alias names must route to canonical node in both systems

---

### AXIS_16 — CHANGE_VERSION_DRIFT_CONTROL
**Domain: D5**
When files are edited, does the change cause drift in related files? Is there a drift detection mechanism?

**Pass threshold:** Change log or version frontmatter tracks edits; related-file drift is detected and documented; no silent drift in authoritative definitions.

**Graph Duo applies:** No. Drift control requires tracking file versions and comparing content — not graph structure.

---

### AXIS_17 — VALIDATION_SHAPE_CONSTRAINT_COVERAGE *(Graph Duo applies)*
**Domain: D5**
Does the brain contain the required validation shapes — the correct file types, frontmatter schemas, required fields, and structural constraints — for each subsystem and stage?

**Pass threshold:** All required validation shapes exist and are correctly structured. Seven validators are required:

**Validators required:**
1. `dev_doc_index_crawl_validator` — crawls dev doc index, confirms all active files are reachable
2. `obsidian_moc_reachability_validator` — starts from MOC, confirms all active files are reachable via wikilinks
3. `obsidian_tag_taxonomy_validator` — confirms tag taxonomy is consistently applied
4. `wikilink_target_validator` — confirms every wikilink target exists
5. `graph_edge_type_validator` — confirms edge types match expected semantic relationship types
6. `duo_convergence_validator` — confirms dev doc index and obsidian graph visit the same active files
7. `orphan_dead_end_validator` — confirms no active file is unreachable from either graph root
8. `stale_duplicate_node_validator` — confirms no file is duplicated under different names without alias routing

---

### AXIS_18 — AI_OPERATING_USABILITY *(Graph Duo applies)*
**Domain: D5**
Can a human or AI agent start from the dev doc index or obsidian MOC and reach the correct answer without relying on keyword search? Do both routes converge to the same answer path?

**Pass threshold:** AI can start from either entry point. Both routes reach the same canonical file. Cross-domain answers cite source file + target file + boundary file. Keyword-search-only retrieval is insufficient.

**Dev Doc Index Entry:**
- AI starts from dev doc index root
- Follows cross-file links
- Must reach the correct canonical file without keyword search

**Obsidian MOC Entry:**
- AI starts from obsidian MOC (brain index)
- Follows wikilinks and tag navigation
- Must reach the correct canonical file without keyword search

**Duo Convergence for AI Operating:**
- Both entry routes must converge to the same canonical node
- Cross-domain answer requires citing: source file + target file + boundary file (all three)
- Keyword search alone does not satisfy the pass condition

---

## Required Output Documents

| # | Document | Format | Required |
|---|----------|--------|----------|
| 1 | BRAIN_5_DOMAIN_18_AXIS_STANDARD.md | This document | Yes |
| 2 | BRAIN_5_DOMAIN_18_AXIS_SCORECARD.csv | CSV | Yes |
| 3 | BRAIN_DEV_DOC_INDEX_CRAWL_MATRIX.csv | Supporting matrix | Yes |
| 4 | BRAIN_OBSIDIAN_TAG_LINK_MATRIX.csv | Supporting matrix | Yes |
| 5 | BRAIN_GRAPH_DUO_CONVERGENCE_MATRIX.csv | Supporting matrix | Yes |
| 6 | BRAIN_FINAL_OPERATING_VERDICT.md | Markdown | Yes |

---

## Axis Ratings

| Rating | Definition |
|--------|------------|
| COMPLETE | Evidence verified; no gap; pass threshold met |
| PARTIAL | Evidence exists but incomplete or TBD; gap acknowledged |
| FAIL | Evidence absent or actively contradictory; cannot pass |
| BLOCKED | Required upstream authority missing; cannot be assessed |

## Scorecard Columns

For all 18 axes: `axis_id, axis_name, domain, rating, confidence, evidence_refs, gap_description`

For axes 05, 06, 15, 17, 18 only (Graph Duo applies):
- `dev_doc_index_checked` — YES / NO / PARTIAL
- `obsidian_graph_checked` — YES / NO / PARTIAL
- `duo_convergence_checked` — YES / NO / PARTIAL

For axes 01–04, 07–14, 16: value is `not_applicable`

---

## Pass Criteria for Brain Completeness

**Overall PASS when:**
- ≥14 axes rated COMPLETE or PARTIAL (with explicit close_condition)
- ≤4 axes rated FAIL with defined remediation owner and close_condition
- 0 axes rated BLOCKED without a clear path to unblock
- Axes 05, 06, 15, 17, 18: Graph Duo duo_convergence = YES or PARTIAL with documented gap
- Axes 01–04, 07–14, 16: Standard content/semantic/calibration audit complete

**Overall FAIL when:**
- Any axis rated BLOCKED without a clear unblock path
- Any of axes 05, 06, 15, 17, 18: Graph Duo duo_convergence = FAIL in both routes
- Cross-domain test PASS rate < 60%
- Active semantic contradictions exist without resolution
- Phase-state invariant is violated

---

## Forbidden

- Removing any of the 18 axes
- Replacing content audit with graph audit
- Replacing semantic consistency audit with graph audit
- Replacing calibration audit with graph audit
- Replacing claim boundary audit with graph audit
- Marking brain complete because graph routes pass alone
- Marking graph complete if only dev doc index passes
- Marking graph complete if only obsidian wikilinks pass

---

## Related

- [[vault/brain/01_diagnostic_engine/runtime/RUNTIME_MANIFEST.md]]
- [[vault/brain/01_diagnostic_engine/runtime/SUBSYSTEM_STAGE_RUNTIME_COVERAGE_AUDIT.md]]
- [[vault/brain/00_control_plane/27_BRAIN_GAP_REGISTER.md]]
- [[.context/brain/obsidian/00_BRAIN_INDEX.md]]
