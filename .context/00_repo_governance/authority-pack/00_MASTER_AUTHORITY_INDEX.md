Title: MASTER AUTHORITY INDEX
Authority level: L0_INDEX
Scope: authority hierarchy, freeze rules, calibration rules, file-role map, usage rules, and conflict-resolution rules for the entire Project Authority Pack
Overrides: none
Overridden by: none
Used for: deciding which authority file governs which topic, how the pack becomes frozen, how repo calibration is attached, and what order later audits must follow
Not used for: proving repo implementation, proving runtime activation, or replacing stage-specific semantic authority
Last updated: [fill date]

# 00_MASTER_AUTHORITY_INDEX

## 1. Purpose

This file is the root index of the Project Authority Pack.

Its job is to define:
- what this pack is
- what this pack is for
- what this pack is not for
- which files are mandatory
- which files govern which topics
- how this pack becomes frozen
- how this pack may later be used for repo/stage audits
- how conflicts are resolved
- how draft authority differs from frozen authority

No later audit should begin without first reading this file.

## 2. What this pack is

This pack is the authority base for later MarSci audits.

It is designed to govern:
- system theory
- system method
- system process
- stage-model invariants
- chain logic and handoffs
- boundaries and guardrails
- governance and acceptance
- runtime truth mapping
- validator/test expectations
- controlled vocabulary
- family model
- universal KPI layer
- formula rules
- statistics and thresholds
- cross-lane and cross-family rules
- confidence and claim rights
- public-safe and IP-safe downgrade rules
- evidence/reporting rules
- reopen rules and known exceptions

This pack is not just a reading bundle.
It is the authority scaffold that later repo, stage, chain, validator, test, and report audits must answer to.

## 3. What this pack is not

This pack is not:
- runtime proof
- repo proof
- CI proof
- chain activation proof
- a style guide
- a branding pack
- a writing pack
- a generic project-memory dump
- a substitute for stage-spec implementation evidence

This pack defines authority.
It does not prove that implementation already matches authority.

## 4. Canonical family model

The canonical family set is exactly:

1. paid_media
2. owned_earned_measurement
3. brand_commerce_crm
4. marketplace_commerce
5. app_product_lifecycle

Any authority file, report, validator, or test that silently reduces the system to 4 families is drifted.

This 5-family model is mandatory for frozen authority.

## 5. Universal KPI rule

The system must support a universal KPI layer.

Universal KPI means:
- a KPI concept may be recognized above platform/source naming
- but it is not runtime-admissible until bound to:
  - family ownership
  - lane context
  - KPI class
  - formula grammar
  - dependency/support requirements
  - trust qualification
  - claim rights

Universal KPI is semantic portability.
It is not automatic formula portability or claim portability.

## 6. Canonical lane model

The canonical lane set is:

- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

Family translation may change interpretation and priority.
It may not rename canonical lanes as active runtime truth.

Measurement is a canonical lane surface,
but it functions as trust-qualification overlay by default,
not as automatic primary cause.

## 7. Authority hierarchy

The authority hierarchy is:

Level 0
- this Project Authority Pack after freeze

Level 1
- calibrated project-knowledge authority files inside this pack
- theory, method, process, stage logic, family model, universal KPI, formulas, statistics, boundaries, governance, vocabulary
- key L1 files include: authority/LANE_FIRST_AUTHORITY.md (lane-first doctrine), authority/00_MASTER_AUTHORITY_INDEX.md (this index)

Level 2
- frozen stage-spec set and repo-calibrated binding documents
- stage semantics
- runtime truth map with actual repo binding
- validator/test/report binding rules
- chain binding rules
- artifact contract truth

Level 3
- implementation evidence surfaces
- runtime code
- pipeline binders
- validators
- tests
- CI workflows
- remediation reports

Level 4
- reference-only material
- branding
- writing systems
- design language
- UI/copy mood packs
- freeform authoring systems
- teaching-only content where it does not define diagnostic truth

Higher authority wins.
Lower layers may prove alignment.
Lower layers may not silently redefine higher-layer truth.

## 8. Draft vs frozen authority

Draft authority means:
- still under calibration
- still under conflict resolution
- still incomplete
- still not safe to use as final repo audit base

Frozen authority means:
- calibrated to the 5-family model
- contradictions resolved
- file roles stable
- vocabulary controlled
- stage-model conflicts resolved
- required files present
- ready to govern repo/stage audits

Hard rule:
A draft pack may guide inspection.
A draft pack may not be treated as final frozen audit base.

## 9. Freeze sequence

The correct freeze sequence is:

1. inspect all pack files
2. identify conflicts, gaps, duplications, and missing topics
3. calibrate theory/method/process/stage/chain to the actual MarSci model
4. calibrate to 5 families
5. calibrate universal KPI layer
6. calibrate vocabulary and grammar
7. calibrate formula/statistics/threshold rules
8. calibrate runtime-binding expectations
9. freeze the pack
10. only then use the pack as formal repo audit authority

Do not skip calibration and call the pack frozen.

## 10. Repo-binding rule

This pack is not complete for repo audits until repo binding exists.

Repo binding means:
- the authority pack has been calibrated to the current intended `v2_lane_model`
- stage model no longer conflicts with the repo stage model
- runtime truth map is no longer generic
- chain logic is no longer generic
- artifact and validator/test expectations can be mapped to real repo surfaces

If repo binding is absent:
- the pack may still be useful as theory scaffold
- but it is not yet safe as final repo audit base

## 11. Conflict rule

When two files conflict:

1. identify which file has higher authority
2. do not silently merge the conflicting claims
3. mark the lower layer as:
   - DRIFT
   - UNKNOWN
   - REFERENCE_ONLY
   - DESIGN_ONLY
   as appropriate
4. escalate if the conflict changes:
   - theory
   - family ownership
   - lane meaning
   - KPI class grammar
   - formula admissibility
   - trust qualification
   - confidence rights
   - claim rights
   - stage meaning
   - chain meaning

No silent conflict merge is allowed in a frozen authority pack.

## 12. Canonical vs reference-only

Canonical authority topics include:
- system theory
- system method
- system process
- family model
- universal KPI
- lane model
- KPI class grammar
- formula grammar
- statistics and threshold rules
- stage-model rules
- chain rules
- boundaries and guardrails
- governance and acceptance
- vocabulary and naming rules
- public-safe / IP-safe downgrade rules

Reference-only topics include:
- branding direction
- UI mood
- writing style
- freeform creative authoring
- communication aesthetics
- design packs that do not define diagnostic truth

Reference-only material may inform wording or presentation.
It may not define diagnostic truth.

## 13. Mandatory file set

This pack is incomplete unless it contains a full mandatory set.

**CoreEngine path prohibition:**
This pack is the sole authority source. The following paths are prohibited as authority sources:
- `CoreEngine/model/` — model logic, schema definitions, or definition files from the CoreEngine project
- `CoreEngine/docs/` — documentation, guides, or narrative from the CoreEngine project

Any validator, test, or audit that requires `CoreEngine/model/` or `CoreEngine/docs/` as a governing source is non-compliant with this pack.

Required files:

00_MASTER_AUTHORITY_INDEX.md
00_PACK_QUALITY_RULES.md
00_FILE_HEADER_TEMPLATE.md

01_SYSTEM_THEORY.md
02_SYSTEM_METHOD.md
03_SYSTEM_PROCESS.md
04_STAGE_LOGIC_MASTER.md
05_CHAIN_LOGIC_AND_HANDOFFS.md
06_BOUNDARY_AND_GUARDRAILS.md
07_POLICY_GOVERNANCE_AND_ACCEPTANCE.md
08_RUNTIME_TRUTH_MAP.md
09_VALIDATOR_AND_TEST_EXPECTATIONS.md
10_GLOSSARY_AND_CONTROLLED_VOCABULARY.md

11_FAMILY_MODEL_AND_UNIVERSAL_KPI.md
12_VOCAB_GRAMMAR_AND_SIGNATURE_FORMULA.md
13_FORMULA_AND_STATISTICS_SYSTEM.md
14_CROSS_LANE_AND_CROSS_FAMILY_RULES.md
15_CONFIDENCE_AND_CLAIM_RIGHTS.md
16_PUBLIC_SAFE_AND_IP_SAFE_RULES.md
17_RECONCILIATION_AND_COMPARABILITY_RULES.md
18_STAGE_BINDING_AND_RUNTIME_CALIBRATION_RULES.md
19_REPORTING_AND_EVIDENCE_PACKAGE_STANDARD.md
20_OPEN_RISKS_EXCEPTIONS_AND_REOPEN_RULES.md

If one of these is missing,
the pack may still be draft-usable,
but it is not frozen-complete.

**Stage authoritative specs (runtime surface references — post-cutover locations):**

Stage specs live under `v2_lane_model/stages/stage_XX/` as authoritative surfaces:

```
stages/stage_01/STAGE_01__SOURCE_TRUTH_MAPPING__AUTHORITATIVE.md
stages/stage_02/STAGE_02__KPI_SUBSTRATE_AND_TRUTH_OWNERSHIP__AUTHORITATIVE.md
stages/stage_03/STAGE_03__LANE_SCOPE_RESOLUTION__AUTHORITATIVE.md
stages/stage_04/STAGE_04__KPI_COMPILATION_AND_DEPENDENCY_EXECUTION__AUTHORITATIVE.md
stages/stage_05/STAGE_05__SEMANTIC_AND_CALIBRATION_GATE__AUTHORITATIVE.md
stages/stage_06/STAGE_06__LANE_LOCAL_DIAGNOSIS__AUTHORITATIVE.md
stages/stage_07/STAGE_07__FAMILY_PACKAGING__AUTHORITATIVE.md
stages/stage_08/STAGE_08__SIGNATURE_AND_CONDITION_OUTPUT__AUTHORITATIVE.md
stages/stage_09/STAGE_09__READINESS_AND_CLAIM_GATE__AUTHORITATIVE.md
stages/stage_10/STAGE_10__DASHBOARD_OUTPUT_ORCHESTRATION__AUTHORITATIVE.md
```

Note: `stage_specs/` at repo root is reference-only (deprecated path — do not use for active truth).

## 14. File-role map

The intended file-role map is:

00_* files
- pack control and pack meta-governance

01
- system meaning

02
- system operating method

03
- end-to-end process order

04
- stage-model invariants and stage logic master

05
- chain continuity and handoff logic

06
- boundaries and guardrails

07
- governance, acceptance, verdict logic

08
- runtime truth map and binding surface logic

09
- validator and test proof requirements

10
- controlled vocabulary and canonical terms

11
- family model and universal KPI

12
- vocab/grammar/signature formula control

13
- formula and statistics authority

14
- cross-lane and cross-family admissibility

15
- confidence and claim-right logic

16
- public-safe and IP-safe downgrade logic
- readiness and claim posture logic (readiness states, claim ceilings, promotion/downgrade rules)

17
- reconciliation and comparability logic

18
- stage binding and runtime calibration rules

19
- reporting and evidence-package standards

20
- open risks, exceptions, reopen conditions

## 15. Usage sequence for later audits

Later audits must use this pack in the following order:

1. read 00_MASTER_AUTHORITY_INDEX.md
2. confirm whether the pack is draft or frozen
3. load only the relevant authority files for the target audit scope
4. determine which file governs the topic under inspection
5. only then inspect repo/stage/runtime/validator/test/report evidence
6. issue verdict based on the correct authority layer
7. state residual risks and reopen conditions

Do not inspect repo first and then look for authority later.

## 16. Audit object sequence

The pack supports multiple audit object types:

1. authority file audit
2. pack completeness audit
3. stage acceptance audit
4. chain acceptance audit
5. runtime activation audit
6. validator/test audit
7. report/evidence-package audit
8. public-safe/IP-safe output audit

The correct object type must be declared before verdict is issued.

## 17. Pack quality rule inheritance

All files in this pack inherit the rules from:
- 00_PACK_QUALITY_RULES.md
- 00_FILE_HEADER_TEMPLATE.md

This means:
- one concept = one file
- duplicated theory must be eliminated or deliberately cross-referenced
- controlled vocabulary must be used consistently
- each file must clearly state scope and non-scope
- every file must be auditable against later evidence

If a file violates these pack-quality rules,
it is not frozen-complete authority.

## 18. Controlled vocabulary rule

The following vocabulary domains must be controlled by this pack:
- family names
- lane names
- KPI classes
- block reasons
- verdicts
- formula terms
- threshold terms
- trust qualification terms
- ambiguity/contradiction terms
- signature-safe names
- artifact names

No file may casually invent alternative canonical wording once the pack is frozen.

## 19. Evidence discipline rule

This pack may define authority,
but it may not overclaim proof.

Therefore:
- authority files must not pretend to prove runtime activation
- design files must not pretend to prove runtime truth
- process files must not pretend to prove repo stage order unless calibrated
- runtime truth map must not remain permanently generic if it will govern repo audits

Authority without proof is still authority.
It is not activation evidence.

## 20. Reopen rule

This pack must be reopened whenever one of the following changes materially:
- family model
- lane model
- KPI class grammar
- formula grammar
- threshold/statistics layer
- signature rules
- confidence/claim rules
- stage model
- chain model
- runtime truth map
- public-safe/IP-safe downgrade rules

Frozen authority is not permanent if upstream truth changes.

## 21. Final rule

This pack succeeds only when:
- it is calibrated to the 5-family MarSci model
- it governs universal KPI correctly
- it governs stage and chain logic without inventing false architecture
- it governs vocabulary, formula, statistics, confidence, and claim rights correctly
- it is strong enough to audit the repo without creating false drift
- and it never confuses authority with proof

Until then, it remains draft authority and must not be treated as frozen final audit truth.