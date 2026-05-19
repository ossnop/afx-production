---

uid: public-safe-vocabulary
title: Public Safe Vocabulary — Internal-to-Public Mapping and Forbidden Claims
type: policy
status: canonical
tags: [public-safe, vocabulary, forbidden-claims, claim-ceiling, output-layer, O1, O2, O3]
secrecy: INTERNAL
source_ids:
  - USER-DIR-001
---

# Public Safe Vocabulary

## What It Is

Public Safe Vocabulary is the centralized mapping between internal diagnostic terminology and the safe vocabulary permitted in external-facing output. It enforces the O1/O2/O3 claim ceiling rules and explicitly lists the 13 forbidden claims that may never appear in any external output.

## How It Works

### internal_field_names_to_public_safe_vocabulary

The following mapping is applied at S10 packaging time:

| Internal Term | Public Safe Term | Allowed In |
|---------------|------------------|------------|
| diagnosis_id | condition_id | O1, O2, O3 |
| confidence_score | confidence_band | O1, O2, O3 |
| confidence_score_value | [not exposed] | O1 only |
| hypothesis | condition | O1, O2 |
| primary_hypothesis | primary_condition | O1, O2 |
| alternative_hypothesis | alternative_condition | O2 |
| contradiction | consideration | O2 |
| ambiguity | factor | O2 |
| unresolved | under_review | O1, O2 |
| measurement_risk | data_limitation | O1, O2 |
| lane | driver_dimension | O1, O2 |
| dominant_lane | primary_driver | O1 |
| signature_candidate | [internal only] | O3 |
| baseline_engine | [internal only] | O3 |
| volatility_resolver | [internal only] | O3 |
| anomaly_resolver | [internal only] | O3 |
| claim_scope | [not exposed as field] | O1 context only |
| full_claim | full | O1 description |
| bounded | limited | O1 description |
| no_claim | [not stated] | O1 |
| internal_only | [not stated] | O1 |
| boundary_note | important_note | O1 |

### 13_forbidden_claims

The following 13 claims are **never permitted** in any public-facing output (O1 or O2):

1. **"This is your exact ROI"**
   - Why forbidden: ROI is estimated, not exact. Internal computation involves model assumptions.
   - Safe alternative: "Estimated return based on available data"

2. **"Our AI proves the root cause"**
   - Why forbidden: Root cause is never provable; it is inferred with varying confidence.
   - Safe alternative: "Likely primary factor based on evidence"

3. **"Guaranteed savings"**
   - Why forbidden: No guarantee is permitted; projections are estimates.
   - Safe alternative: "Potential savings based on modeled scenario"

4. **"This will happen"**
   - Why forbidden: Future prediction requires explicit scenario assumptions.
   - Safe alternative: "Projected outcome under the following assumptions"

5. **"AI-generated recommendation"**
   - Why forbidden: AI attribution not permitted in output.
   - Safe alternative: "Recommendation based on diagnostic analysis"

6. **"Cross-family attribution confirmed"**
   - Why forbidden: Cross-family reconciliation is not supported in active architecture.
   - Safe alternative: "Attribution within [family name] only"

7. **"Incrementality guaranteed"**
   - Why forbidden: Incrementality is always uncertain; it requires testing.
   - Safe alternative: "Estimated incrementality from holdout test"

8. **"This metric caused that one"**
   - Why forbidden: Causal attribution requires explicit causal evidence.
   - Safe alternative: "Associated with change in"

9. **"Exact contribution percentage"**
   - Why forbidden: Contribution is estimated; exact percentages imply false precision.
   - Safe alternative: "Estimated contribution of approximately X%"

10. **"Conversion attributed to X"**
    - Why forbidden: Attribution without test is not permitted.
    - Safe alternative: "Observed correlation with channel X"

11. **"Audience segment caused change"**
    - Why forbidden: Segment-level causation not claimable without controlled test.
    - Safe alternative: "Audience composition change observed"

12. **"Budget optimal at X"**
    - Why forbidden: Optimality requires full context and is model-dependent.
    - Safe alternative: "Budget reallocation modeled to improve metric"

13. **"Your competitors do Y"**
    - Why forbidden: Competitive intelligence is not in scope.
    - Safe alternative: [Never mentioned; out of scope]

### approved_vocabulary_per_claim_scope

**full_claim (O1 — Enterprise/Starter):**
- "Primary condition: [condition_description]"
- "Confidence: high / medium / low"
- "Recommend: [action]"
- "This metric changed because: [mechanism_description]"

**bounded (O1 — Free/Starter with boundary):**
- "Likely condition: [condition_description]"
- "Confidence: low / unknown"
- "Recommend review of: [factor]"
- "Important note: [boundary_note]"

**no_claim (O1 — all tiers):**
- "No clear condition identified"
- "Additional data needed to determine what changed"
- "Review required before making any changes"

**internal_only (O3):**
- Full internal vocabulary permitted
- Internal scoring exposed in audit artifacts
- Full hypothesis and evidence chain preserved

### boundary_note_templates

Standard boundary note templates by condition type:

**Data limitation note:**
```
Important data limitation: [metric] is based on [data_source] which has limited visibility. Confidence is reduced.
```

**Measurement boundary note:**
```
Measurement note: Revenue and conversion attribution rely on [attribution_model]. Attribution window changes may affect comparability.
```

**Temporal boundary note:**
```
Temporal note: Comparable historical data is limited to [N] days. Longer-term patterns cannot be confirmed.
```

**Regime boundary note:**
```
Environmental note: External event detected during this period. Metric changes may be partially attributed to [event].
```

**Platform boundary note:**
```
Platform note: [Platform] made algorithm changes on [date]. Metric patterns may reflect these changes rather than campaign performance.
```

### claim_ceiling_by_output_layer

**O1 (member_safe):**
- Maximum claim ceiling: bounded
- No confidence score numbers (only band)
- No contribution percentages
- No attribution model details
- No internal scoring or threshold values

**O2 (review_safe):**
- Maximum claim ceiling: bounded (unless Enterprise)
- Confidence score numbers permitted
- Contribution percentages permitted
- Attribution model details permitted
- Internal thresholds not permitted

**O3 (internal):**
- No claim ceiling
- Full internal vocabulary permitted
- All scoring and thresholds preserved
- Complete diagnostic chain available

### forbidden_internal_phrases_in_public_output

The following internal phrases must never appear in O1 or O2:

| Forbidden Phrase | Why Forbidden | Safe Replacement |
|------------------|---------------|------------------|
| unresolved flags | Technical internal state | under review |
| stability_band=unknown | Technical internal state | data limitation |
| insufficient_evidence | Technical internal state | requires further analysis |
| fabricat* | Implies content fabrication | [not used] |
| family_key | Internal classification | [never exposed] |
| donor_family | Internal classification | [never exposed] |
| lane_id | Technical internal ID | driver_dimension |
| run_id | Internal identifier | [never exposed] |
| attempt_id | Internal identifier | [never exposed] |
| threshold_matrix | Internal governance | [never exposed] |

## Related

(none — S10 stage spec is referenced by number only in stage routing tables)