---

uid: measurement-runtime
title: Measurement Runtime — Optional Measurement Signatures
type: knowledge
status: canonical
tags: [measurement, measurement-runtime, incrementality, causalMMM, MTA]
secrecy: INTERNAL
---

# Measurement Runtime

## What It Is

The Measurement Runtime is an optional extension of the diagnostic engine that attaches measurement-family runtime signatures when the measurement_profile_id indicates measurement data is available. It provides the causal inference backbone for conversion and revenue claims without relying on cookies.

## How It Works

### attach_optional_measurement_runtime_signatures

When `measurement_signature_request.enabled = true`, the engine attaches measurement-family runtime signatures to the diagnostic output.

**Conditions for attachment:**
- measurement_profile_id is present and valid
- measurement data (conversions, revenue) is available in the scope
- source_visibility_state is not blocked
- incrementality testing data is optionally available

### measurement_signature_request Schema

```yaml
measurement_signature_request:
  enabled: boolean              # Set to true to activate measurement runtime
  causalMMM_enabled: boolean    # Enable causalMMM as primary method
  incrementality_testing:        # Incrementality testing integration
    enabled: boolean
    test_type: holdout | ghost | | matched_market
    confidence_threshold: float
  MTA_cross_check:               # Multi-touch attribution cross-check
    enabled: boolean
    attribution_model: linear | time_decay | position_based | data_driven
```

### measurement_runtime_signatures

When enabled, the following signatures are attached:

| Signature Label | Description | Primary Use |
|-----------------|-------------|-------------|
| causalMMM_signature | Causal Marketing Mix Model output | Revenue and conversion attribution |
| incrementality_signature | Holdout-based incrementality measurement | Incrementality testing |
| MTA_cross_check_signature | MTA cross-validation result | Attribution consistency check |

### signature_labels

Each measurement runtime signature carries a `signature_label`:

```
causalMMM_signature: "causalMMM"
incrementality_signature: "incrementality_test"
MTA_cross_check_signature: "MTA_cross_check"
```

### causalMMM as Primary Measurement Method

`causalMMM` is the primary measurement method used when cookies are not available. It provides:

**What it does:**
- Estimates contribution of each channel to conversions/revenue
- Controls for spend levels, seasonality, and competitive activity
- Produces channel-level ROI estimates without individual-level tracking
- Validates against holdout test results when available

**Inputs required:**
- Spend data by channel/platform
- Conversion/revenue data at aggregate level
- Comparable historical period (minimum 90 days)
- External factors (seasonality, competitive spend if available)

**Outputs:**
- Channel contribution percentages
- Marginal ROI by channel
- Budget allocation recommendations
- Confidence intervals

### incrementality_testing_integration

When incrementality testing is enabled:

1. A holdout group is established (random assignment)
2. Incremental lift = (conversions with ads) - (conversions without ads)
3. Statistical significance evaluated against confidence_threshold
4. Results attached as `incrementality_signature`

**Test types supported:**
- Holdout: random subset receives no ads
- Ghost: simulated ads shown to holdout without serving
- Matched market: similar markets compared

### MTA_cross_check_requirements

Multi-touch attribution (MTA) cross-check validates causalMMM results:

**Requirements:**
- MTA attribution data must be available
- Attribution model must be configured
- Cross-check compares MTA channel contribution vs causalMMM output

**Cross-check logic:**
- If MTA and causalMMM agree within tolerance: both confirmed
- If MTA and causalMMM disagree: flag for review, preserve causalMMM
- MTA results never override causalMMM in claim scope determination

## Boundary Rules

- Measurement runtime signatures are attached only when explicitly enabled
- causalMMM without sufficient history (>90 days) produces `explicit_unresolved`
- Incrementality test results with p-value > 0.05 are marked tentative
- MTA cross-check disagreement does not block causalMMM output but triggers review_required

## Related

- [[../../authority/17_RECONCILIATION_AND_COMPARABILITY_RULES|Reconciliation Rules]]
- [[03_STAGES/S08_STAGE_SPECIFICATION|Stage S08 Specification]]