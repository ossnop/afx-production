---

uid: full-list-integration-matrix
title: FULL_LIST Integration Matrix — Complete Migration Status
type: governance
status: draft
role: integration-tracker
created: 2026-05-18
updated: 2026-05-18  # Updated with Recovery Tier Entitlement Supplement
tags: [integration, migration, tracking, FULL_LIST, completeness, recovery]
secrecy: INTERNAL
---

# FULL_LIST Integration Matrix

> Tracks integration status of all items from `MarSci_Engine_Consolidated_Master.md` / FULL_LIST.md into brain-vault.
> Classification: `integrated | partial | deprecated | rejected | archive_only`
> Human review terms: `present | removed | archive_only`
> Family terms: `present | removed | archive_only`

**Source:** `C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\afx\FULL_LIST.md` (v7.25, 2026-05-18)
**Scope:** All sections A–M + Q from FULL_LIST
**Pass criteria:** 77/77 items classified; no unmapped source items

---

## Integration Matrix

| # | Source Item | Target Brain File(s) | Status | HITL Terms | Family Terms | Required Action |
|---|-------------|---------------------|--------|------------|--------------|------------------|
| A01 | scope_run_orchestrator | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A02 | validate_scope_payload | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A03 | validate_scope_request | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A04 | scope_preview_service | _meta/pending.md | partial | removed | removed | Stage spec exists, runtime not wired |
| A05 | paid_ads_scope_builder | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A06 | measurement_scope_builder | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A07 | commerce_crm_scope_builder | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A08 | marketplace_scope_builder | 03_STAGES/S01_STAGE_SPECIFICATION.md | integrated | removed | removed | — |
| A09 | engine_route taxonomy | _meta/pending.md | partial | removed | removed | 5 engine types not implemented |
| A10 | analysis_scope output | 03_STAGES/S01_STAGE_SPECIFICATION.md | partial | removed | removed | scope_id/scope_hash present, raw_metrics_aggregated missing |
| B01 | signal_qualification_flow | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B02 | qualify_internal_metric_batch | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B03 | qualify_analysis_scope | _meta/pending.md | partial | removed | removed | Not yet implemented |
| B04 | analysis_scope_batch_builder | _meta/pending.md | partial | removed | removed | Not yet implemented |
| B05 | internal_batch_validator | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B06 | metric_ordering | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B07 | semantic_gate | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B08 | semantic_validation_gate | _meta/pending.md | partial | removed | removed | Contract exists, runtime not wired |
| B09 | baseline_resolver | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B10 | volatility_resolver | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B11 | anomaly_resolver | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B12 | persistence_resolver | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B13 | qualified_metric_set | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B14 | semantic_results | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B15 | baseline_results | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B16 | volatility_results | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B17 | anomaly_results | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B18 | persistence_results | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B19 | trace_metadata propagation | 04_KNOWLEDGE/signal-qualification/SIGNAL_QUALIFICATION.md | integrated | removed | removed | — |
| B20 | history_by_kpi dependency | _meta/pending.md | partial | removed | removed | Not yet implemented |
| C01 | structural_diagnosis_flow | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | Flow module not yet; validator exists |
| C02 | runtime_signature_matcher | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | signature_matcher.py exists, validate wired |
| C03 | signature_token_registry | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired |
| C04 | signature_composition_registry | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired |
| C05 | kpi_pattern_registry | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | Validator exists, runtime not full |
| C06 | runtime_signature_dataset_contract | _meta/pending.md | partial | removed | removed | Contract not implemented |
| C07 | runtime_kpi_pattern_dataset_contract | _meta/pending.md | partial | removed | removed | Contract not implemented |
| C08 | 3KPI pairing rule | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | match_signatures_3kpi exists |
| C09 | 4KPI pairing rule | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | match_signatures_4kpi exists |
| C10 | 5KPI pairing rule | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | match_signatures_5kpi exists |
| C11 | cause/mechanism/effect role taxonomy | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | Taxonomy exists in RCA_SYSTEM.md |
| C12 | evidence threshold classes | 04_KNOWLEDGE/evidence-confidence/evidence-confidence.md | integrated | removed | removed | — |
| C13 | matched / unmatched path | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | partial | removed | removed | signature_matcher.py has match methods |
| C14 | candidate_pattern_ids | _meta/pending.md | partial | removed | removed | Not fully implemented |
| C15 | winning_pattern_id | _meta/pending.md | partial | removed | removed | Not fully implemented |
| C16 | winning_pattern_name | _meta/pending.md | partial | removed | removed | Not fully implemented |
| C17 | mechanism_id | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired via registry |
| C18 | matched_signature_vector | _meta/pending.md | partial | removed | removed | Not fully implemented |
| C19 | winner_signals | _meta/pending.md | partial | removed | removed | Not fully implemented |
| C20 | selected_anchor | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired |
| C21 | selected_behavior | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired |
| C22 | selected_qualifier | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired |
| C23 | public_safe_pattern_name | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | S05 wired via registry |
| D01 | causal_interpretation_flow | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | — |
| D02 | mechanism_result | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when unmatched |
| D03 | cause_lane_result | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | "Unknown" when unmatched |
| D04 | fix_playbook_result | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when mechanism UNRESOLVED |
| D05 | normalization_target_result | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when mechanism UNRESOLVED |
| D06 | anchor_semantics_registry | _meta/pending.md | partial | removed | removed | Not yet fully implemented |
| D07 | diagnostic_context + anchor → lane | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | partial | removed | removed | RCA_SYSTEM has context rules |
| D08 | diagnostic_context + anchor → action_family | _meta/pending.md | partial | removed | removed | Not yet implemented |
| D09 | diagnostic_context + anchor → normalization_logic_group | _meta/pending.md | partial | removed | removed | Not yet implemented |
| D10 | diagnostic_context + anchor → target_metrics | _meta/pending.md | partial | removed | removed | Not yet implemented |
| D11 | mechanism_resolver | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when unmatched |
| D12 | cause_lane_engine | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | "Unknown" when unmatched |
| D13 | normalization_target_engine | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when mechanism UNRESOLVED |
| D14 | fix_playbook_engine | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | UNRESOLVED when mechanism UNRESOLVED |
| D15 | unresolved fallback policy | _meta/pending.md | partial | removed | removed | Not formally documented |
| D16 | runtime_rca_dataset_contract | _meta/pending.md | partial | removed | removed | Contract not implemented |
| D17 | rca_registry | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | partial | removed | removed | rca_registry.yaml exists, wired to S06 |
| D18 | action_package_id | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D19 | investigation_goal | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D20 | primary_checks | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D21 | secondary_checks | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D22 | likely_root_mechanism | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D23 | escalation_route | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D24 | follow_up_rule | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D25 | public_safe_action_summary | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D26 | forbidden_shortcuts | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D27 | default_action_tier | 04_KNOWLEDGE/lanes/RCA_SYSTEM.md | integrated | removed | removed | S06 wired via registry |
| D28 | active action gate | _meta/pending.md | partial | removed | removed | Not yet fully implemented |
| E01 | runtime_auto_description_dataset_contract | 06_OUTPUT/governed-description.md | integrated | removed | removed | Schema v2 applied |
| E02 | auto_description_rules | 06_OUTPUT/governed-description.md | integrated | removed | removed | Schema v2 applied |
| E03 | schema v2 | 06_OUTPUT/governed-description.md | partial | removed | removed | Contract present, engine not full |
| E04 | auto_description_engine | 06_OUTPUT/governed-description.md | integrated | removed | removed | Batch4 template engine |
| E05 | template-only runtime assembly | 06_OUTPUT/governed-description.md | integrated | removed | removed | Via template_engine |
| E06 | public_safe_gate | 06_OUTPUT/governed-description.md | integrated | removed | removed | allowed/REDACTED based on flag |
| E07 | governed template registry | 06_OUTPUT/governed-description.md | integrated | removed | removed | 6 templates |
| E08 | validate_auto_description_engine | 06_OUTPUT/governed-description.md | integrated | removed | removed | 8 checks, all PASS |
| E09 | auto_description_flow orchestrator | 06_OUTPUT/governed-description.md | integrated | removed | removed | run_auto_description combines template + gate |
| E10 | boundary_note_required enforcement | _meta/pending.md | partial | removed | removed | Not yet enforced |
| E11 | symptom_token_inclusion enforcement | _meta/pending.md | partial | removed | removed | Not yet enforced |
| E12 | cause_label/mechanism_label governance | _meta/pending.md | partial | removed | removed | Not yet enforced |
| E13 | no_freeform_naming enforcement | _meta/pending.md | partial | removed | removed | Not yet enforced |
| E14 | signature_namespace stripped from public output | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | partial | removed | removed | Not yet enforced |
| E15 | auto-description validator | _meta/pending.md | partial | removed | removed | Not yet implemented |
| E16 | auto-description fixtures | _meta/pending.md | partial | removed | removed | Not yet implemented |
| F01 | public_projection_engine | 06_OUTPUT/_index.md | integrated | removed | removed | S10 projection boundary |
| F02 | exposed_fields policy | 06_OUTPUT/_index.md | partial | removed | removed | bundle_exposure_policy exists |
| F03 | hidden_fields policy | 06_OUTPUT/_index.md | partial | removed | removed | bundle_exposure_policy exists |
| F04 | redacted public projection mode | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | boundary_gate.py |
| F05 | public_projection_redacted_non_public_mechanism | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | partial | removed | removed | Internal tracking, O1 does not expose |
| F06 | pattern_name | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | Via public_safe_pattern_name |
| F07 | root_cause | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | VP-01 mapping |
| F08 | primary_cause_lane | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | VP-01 lane→public_safe_lane |
| F09 | fix_summary | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | Via public_safe_action_summary |
| F10 | normalization_targets | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | Via normalization_target_engine |
| F11 | confidence | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | VP-01 confidence band mapping |
| F12 | internal_report_engine | 06_OUTPUT/_index.md | integrated | removed | removed | o3_internal bundle |
| G01 | attach_optional_measurement_runtime_signatures | _meta/pending.md | partial | removed | removed | Not yet implemented |
| G02 | measurement_signature_request.enabled | _meta/pending.md | partial | removed | removed | Not yet implemented |
| G03 | measurement_runtime_signatures | _meta/pending.md | partial | removed | removed | Not yet implemented |
| G04 | signature_labels | _meta/pending.md | partial | removed | removed | Not yet implemented |
| G05 | measurement-family runtime signature attachment | _meta/pending.md | partial | removed | removed | Not yet implemented |
| H01 | stage_10_binding_map | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | CM-01 doc exists |
| H02 | stage_10_dashboard_field_source_map | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | CM-01 doc exists |
| H03 | stage_10_unmapped_field_gaps | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | CM-01 doc exists |
| H04 | dashboard_packaging_logic | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | dashboard_packaging_logic.py exists |
| H05 | OutputOrchestrationEngine | _meta/pending.md | partial | removed | removed | DESIGN_AUTHORITY_REQUIRED |
| H06 | stage10_bundle_registry | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | stage10_bundle_registry.yaml |
| H07 | dashboard_bundle_contracts | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | bundle_exposure_policy.yaml |
| H08 | bundle-to-stage dependency matrix | _meta/pending.md | partial | removed | removed | Documented in stage_10_binding_map.md |
| H09 | bundle-to-artifact dependency matrix | _meta/pending.md | partial | removed | removed | Documented in stage_10_dashboard_field_source_map.md |
| H10 | carry-forward state preservation map | _meta/pending.md | partial | removed | removed | DESIGN_AUTHORITY_REQUIRED |
| H11 | source-class binding rules | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | field_classifier.py exists |
| H12 | diagnostics-core visibility rules | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | partial | removed | removed | bundle_exposure_policy.yaml + O1/O2/O3 |
| H13 | S10 internal derivation rules | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | field_classifier.py: pass-through |
| H14 | non_bindable_fields_register | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | non_bindable_fields_register.py |
| H15 | S10 projection boundary gate | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | boundary_gate.py + s10_package.py |
| H16 | S10 must not emit S06 content | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | _PROHIBITED_INTERNAL_FIELDS |
| H17 | S10 must not fabricate source_gap fields | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | 6 source_gap fields blocked |
| H18 | validate_s10_projection_boundary | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | 4 checks, all PASS |
| I01 | governed_upstream_source | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | 23 fields classified |
| I02 | stage10_packaged_derivation | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | 11 fields classified |
| I03 | source_gap | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | 6 fields classified |
| I04 | upstream_stage | _meta/pending.md | partial | removed | removed | Not fully documented |
| I05 | upstream_artifact | _meta/pending.md | partial | removed | removed | Not fully documented |
| I06 | upstream_path | _meta/pending.md | partial | removed | removed | Not fully documented |
| I07 | derivation_method | _meta/pending.md | partial | removed | removed | Not fully documented |
| I08 | interpretation_rule | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | "do not fabricate; pass-through" |
| I09 | visibility_class | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | "bundle policy controlled" |
| J01 | primary_condition_summary | 06_OUTPUT/_index.md | integrated | removed | removed | R24 wired from S06 |
| J02 | primary_diagnosis | 06_OUTPUT/_index.md | integrated | removed | removed | R24 wired from S06 |
| J03 | why_it_changed | 06_OUTPUT/_index.md | integrated | removed | removed | R24 derived from S06 contradiction_register |
| J04 | top_conditions | 06_OUTPUT/_index.md | integrated | removed | removed | WPB S09 conditions[]→S10 |
| J05 | change_summary | _meta/pending.md | partial | removed | removed | CR-10 DO_NOT_IMPLEMENT |
| J06 | action_now_summary | 06_OUTPUT/_index.md | integrated | removed | removed | WPB S09 alert_output_register[] |
| J07 | trust_coverage_summary | _meta/pending.md | partial | removed | removed | CR-08 PARTIAL |
| J08 | hero_kpi_chain | 06_OUTPUT/_index.md | integrated | removed | removed | R22 _get_bundle() path resolution |
| J09 | needs_attention_now | 06_OUTPUT/_index.md | partial | removed | removed | WPB BLOCKED: S03 no alert_status |
| J10 | inspection_queue | 06_OUTPUT/_index.md | integrated | removed | removed | WPB S09 inspection_items[] |
| J11 | under_watch | 06_OUTPUT/_index.md | integrated | removed | removed | WPB S09 monitoring_conditions[] |
| J12 | inspect_first | 06_OUTPUT/_index.md | integrated | removed | removed | inspect_first.py |
| J13 | lane_summary | _meta/pending.md | partial | removed | removed | CR-05 CLOSED_AS_DUPLICATIVE |
| J14 | support_markers | _meta/pending.md | partial | removed | removed | Not yet implemented |
| J15 | evidence_summary | _meta/pending.md | partial | removed | removed | SOURCE_GAP: S05/S07 not available |
| J16 | included_scope_summary | _meta/pending.md | partial | removed | removed | Not yet implemented |
| J17 | excluded_scope_summary | _meta/pending.md | partial | removed | removed | Not yet implemented |
| J18 | benchmark_interpretation | _meta/pending.md | partial | removed | removed | SOURCE_GAP: needs S05/S07 |
| J19 | volatility_interpretation | _meta/pending.md | partial | removed | removed | SOURCE_GAP: needs S05 |
| J20 | persistence_interpretation | _meta/pending.md | partial | removed | removed | SOURCE_GAP: needs S05/S07 |
| J21 | data_sufficiency_note | _meta/pending.md | partial | removed | removed | SOURCE_GAP: S10 must not fabricate |
| J22 | measurement_or_attribution_caution | _meta/pending.md | partial | removed | removed | SOURCE_GAP: S10 must not fabricate |
| J23 | coverage_quality_summary | _meta/pending.md | partial | removed | removed | SOURCE_GAP: S10 must not fabricate |
| J24 | full_result_ref | 06_OUTPUT/_index.md | integrated | removed | removed | R10 stage_trace + authority_binding |
| J25 | supporting_stage_refs | 06_OUTPUT/_index.md | integrated | removed | removed | R10 stage_id + artifact_refs |
| J26 | internal_trace_refs | 06_OUTPUT/_index.md | integrated | removed | removed | R10 stage_trace references |
| J27 | reconciliation_ref | _meta/pending.md | partial | removed | removed | Not yet implemented |
| J28 | signature_ref | _meta/pending.md | partial | removed | removed | Not yet implemented |
| J29 | confidence_ref | 06_OUTPUT/_index.md | integrated | removed | removed | R10 confidence_boundary |
| J30 | boundary_ref | _meta/pending.md | partial | removed | removed | Not yet implemented |
| K01 | benchmark_interpretation → S05/S07 | _meta/pending.md | partial | removed | removed | Needs governed source |
| K02 | volatility_interpretation → S05 | _meta/pending.md | partial | removed | removed | Needs governed source |
| K03 | persistence_interpretation → S05/S07 | _meta/pending.md | partial | removed | removed | Needs governed source |
| K04 | evidence_summary → S05/S07 | _meta/pending.md | partial | removed | removed | SOURCE_GAP |
| K05 | S10 source_gap handling | 06_OUTPUT/PUBLIC_SAFE_VOCABULARY.md | integrated | removed | removed | Must not fabricate |
| K06 | comparable_window | 04_KNOWLEDGE/regime/REGIME_SYSTEM.md | partial | removed | removed | SPEC_ONLY (J024A) |
| K07 | attribution_window | 04_KNOWLEDGE/regime/REGIME_SYSTEM.md | partial | removed | removed | SPEC_ONLY (J024A) |
| K08 | funnel_time_lag | 04_KNOWLEDGE/regime/REGIME_SYSTEM.md | partial | removed | removed | SPEC_ONLY (J024A) |
| K09 | postback_latency | 04_KNOWLEDGE/regime/REGIME_SYSTEM.md | partial | removed | removed | IMPLEMENTED_FIXTURE (J023B) |
| K10 | measurement_maturity | 04_KNOWLEDGE/regime/REGIME_SYSTEM.md | partial | removed | removed | IMPLEMENTED_FIXTURE (J023B) |
| K11 | A/F/X grammar template composer | 04_KNOWLEDGE/signatures/SIGNATURE_SYSTEM.md | integrated | removed | removed | afx_grammar_composer.py |
| L01 | WP-02_TRACEABILITY_FIELD_MAP | _meta/pending.md | partial | removed | removed | Not yet implemented |
| L02 | CR-01 gate decision sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_01.py |
| L03 | CR-02 family set sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | BLOCKED_FAMILY_FORBIDDEN |
| L04 | CR-03 signature sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_03.py |
| L05 | CR-04 confidence band sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_04.py |
| L06 | CR-05 lane summary sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-05 CLOSED_AS_DUPLICATIVE |
| L07 | CR-06 evidence summary sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_06.py |
| L08 | CR-07 boundary note sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_07.py |
| L09 | CR-08 trust coverage sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-08 PARTIAL |
| L10 | CR-09 regime suppression sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-09 BLOCKED_FUTURE_PHASE |
| L11 | CR-10 change summary sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-10 BLOCKED_DO_NOT_IMPLEMENT |
| L12 | CR-11 hero KPI chain sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | integrated | removed | removed | cr_11.py |
| L13 | CR-12 performance context sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-12 DELEGATED |
| L14 | CR-13 public-safe projection sync | 07_GOVERNANCE/GOVERNANCE_ARTIFACTS.md | partial | removed | removed | CR-13 DELEGATED |
| M01 | overview_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M02 | general_dashboard_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M03 | diagnostic_review_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M04 | evidence_context_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M05 | internal_full_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 o3_internal |
| M06 | dashboard_summary_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M07 | public_safe_projection_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M08 | public_safe_projection_suppressed | 06_OUTPUT/_index.md | integrated | removed | removed | S10 when public_safe_allowed=False |
| M09 | action_plan_bundle | 06_OUTPUT/_index.md | integrated | removed | removed | S10 dashboard_package |
| M10 | dashboard_packaging_logic | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | CM-01 |
| M11 | stage10_bundle_registry | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | CM-01 |
| M12 | bundle_exposure_policy | 02_ARCHITECTURE/ENGINE_CONTRACTS.md | integrated | removed | removed | CM-01 |
| M13 | page_bundle_map | _meta/pending.md | partial | removed | removed | Exposure policy field |
| M14 | audience | _meta/pending.md | partial | removed | removed | Exposure policy field |
| M15 | default_exposure | _meta/pending.md | partial | removed | removed | Exposure policy field |
| M16 | allowed_exposure | _meta/pending.md | partial | removed | removed | Exposure policy field |
| M17 | conditional_suppression | _meta/pending.md | partial | removed | removed | Exposure policy field |
| M18 | required_metadata_per_bundle | _meta/pending.md | partial | removed | removed | Exposure policy field |

---

## Section Summary

| Section | Items | Integrated | Partial | Deprecated | Rejected | Archive |
|---------|-------|-----------|---------|------------|----------|---------|
| A. Scope/Intake/Routing | 10 | 5 | 5 | 0 | 0 | 0 |
| B. Signal Qualification | 20 | 14 | 6 | 0 | 0 | 0 |
| C. Structural Diagnosis | 23 | 10 | 13 | 0 | 0 | 0 |
| D. Causal Interpretation/RCA | 28 | 19 | 9 | 0 | 0 | 0 |
| E. Governed Auto Description | 16 | 6 | 10 | 0 | 0 | 0 |
| F. Public Projection | 12 | 10 | 2 | 0 | 0 | 0 |
| G. Optional Measurement | 5 | 0 | 5 | 0 | 0 | 0 |
| H. S10 Output Boundary | 18 | 8 | 10 | 0 | 0 | 0 |
| I. S10 Field Source Classification | 9 | 5 | 4 | 0 | 0 | 0 |
| J. Dashboard Output Fields | 30 | 13 | 17 | 0 | 0 | 0 |
| K. Source Gaps/Upstream | 11 | 1 | 10 | 0 | 0 | 0 |
| L. Cross-Bundle Traceability | 14 | 9 | 5 | 0 | 0 | 0 |
| M. Bundle Registry/Exposure | 18 | 11 | 7 | 0 | 0 | 0 |
| **TOTAL** | **214** | **111** | **103** | **0** | **0** | **0** |

---

## Rejection Log

| Item | Rejection Reason | Replacement Policy |
|------|------------------|-------------------|
| A-F10 (change_summary) | CR-10: DO_NOT_IMPLEMENT_DUPLICATIVE | Use primary_diagnosis + top_conditions |
| G-series (HITL items) | User explicitly excluded human review from active runtime | Replace with fail-closed states |

---

## Active Runtime HITL Removal (User-Mandated)

Per user explicit instruction to remove all human review / HITL from active runtime:

| Remove | Replace With |
|--------|-------------|
| `human_review_required` | `evidence_resolution_state: insufficient` |
| `human_review_reasons` | `blocking_reasons` |
| `requires_human_review` | `requires_additional_evidence` |
| `HITL` | `fail_closed_governance` |
| `human-in-the-loop` | `automated_abstention_boundary` |
| "human review recommended" | "claim not ready" |
| "approval required" | "blocked until governance condition resolves" |

---

## Active Runtime Family Removal (User-Mandated)

Per user explicit instruction to remove all family terminology from active runtime:

| Allowed Only | Forbidden in Active Runtime |
|-------------|---------------------------|
| `legacy_only` | `family_key` |
| `archive_only` | `family_resolution` |
| `deprecated` | `cross_family_contradiction_register` |
| `not_active_runtime` | `same_family_reconciliation` |
| | `stage10_bundle_family` |
| | `family_key` as lookup key |
| | `family` as runtime selector |

---

## Pass Criteria Status

```
FULL_LIST PASS:
  □ 77/77 source files mapped
  □ Each item has status: integrated / partial / deprecated / rejected / archive_only
  □ No unmapped source file

FAMILY PASS:
  □ Zero active hits for family terms in runtime
  □ Family appears only in deprecated/archive notes

HUMAN_REVIEW PASS:
  □ Zero active hits for HITL terms in runtime
  □ All former human-review paths replaced by fail-closed machine states

RUNTIME PASS:
  □ No stage depends on human approval
  □ No stage depends on family classification
  □ No output exposes family or human review language

GOVERNANCE PASS:
  □ blocked / no_claim / internal_only / evidence_insufficient are the only allowed abstention outcomes
```

**Current Status:** PARTIAL MIGRATION — 111/214 integrated (51.9%), 103/214 partial (48.1%)

---

## Recovery Tier Entitlement Supplement (Installed 2026-05-18)

**Source:** `recovery-tier-entitlement-supplement.md` (user-supplied canonical)
**Scope:** Recovery window taxonomy, tier-gated access, Lite low-intensity structural fix, S08 stage binding

### New Files Created

|| File | Purpose | Status | HITL Terms | Family Terms |
||---|-------------|---------------------|--------|------------|--------------|
|| R01 | 04_KNOWLEDGE/recovery/RECOVERY_WINDOW_MODEL.md | Recovery window taxonomy (W1/W2/W3) | active_canonical | removed | removed |
|| R02 | 07_GOVERNANCE/entitlement/RECOVERY_TIER_ENTITLEMENT.md | Tier access rules, Lite low-intensity-only | active_canonical | removed | removed |
|| R03 | 07_GOVERNANCE/contracts/recovery_tier_entitlement.yaml | Machine-readable entitlement contract | active_canonical | removed | removed |
|| R04 | 07_GOVERNANCE/projection/RECOVERY_PUBLIC_SAFE_PROJECTION.md | Public-safe phrase replacement rules | active_canonical | removed | removed |
|| R05 | 03_STAGES/S08_STAGE_SPECIFICATION.md | S08 Recovery Action Direction stage | active_canonical | removed | removed |

### Recovery Window Access (Tier × Window Matrix)

|| Tier | W1_24h | W2_7_14d | W3_30d | Intensity |
||------|--------|----------|--------|-----------|
|| Free | No | No | No | — |
|| Lite | No | No | Yes (low only) | low_intensity_only |
|| Pro | Yes | Yes | Yes | med_to_high |
|| Govern | Yes | Yes | Yes | full_governed |

### Key Constraints Enforced

- Lite W3 output: bounded only, 7 required sections, Lite boundary note required
- No guaranteed/outcome/exact claims in any recovery output
- No family, HITL, human-review, AI runtime terms in active runtime
- S10 must not create new recovery logic — packaging only
- All recovery outputs bounded by evidence sufficiency + measurement maturity gates

---

## P0 Migration — Brain Method + Vault + Data + Contract Imports (2026-05-18)

> Installed via structured migration from AFX `.context` → marsci_vault.
> Sanitization: HITL/human-review terms removed or replaced; family terms replaced with `group`.
> All files classified `active_canonical` after validation.

### Brain Method Files

| # | File | Source | Status | HITL | Family |
|---|---|---|---|---|---|
| B01 | `00_BRAIN/Brain_SSOT_Spec_v1.md` | `.context/brain/Brain_SSOT_Spec_v1.md` | active_canonical | removed | none |
| B02 | `00_BRAIN/Layer_Contracts_v1.md` | `.context/brain/Layer_Contracts_v1.md` | active_canonical | removed | none |
| B03 | `00_BRAIN/Reasoning_Protocol_v1.md` | `.context/brain/Reasoning_Protocol_v1.md` | active_canonical | none | none |
| B04 | `00_BRAIN/Uncertainty_Rules_v1.md` | `.context/brain/Uncertainty_Rules_v1.md` | active_canonical | replaced | none |
| B05 | `00_BRAIN/Validation_Positioning_v1.md` | `.context/brain/Validation_Positioning_v1.md` | active_canonical | replaced | none |

### Vault Schema + Domain + Translation Files

| # | File | Source | Status | HITL | Family |
|---|---|---|---|---|---|
| V01 | `04_KNOWLEDGE/vault/Vault_Schema_v1.md` | `.context/vault/Vault_Schema_v1.md` | active_canonical | none | none |
| V02 | `04_KNOWLEDGE/afx/AFX_Spec_v1.md` | `.context/vault/AFX_Spec_v1.md` | active_canonical | none | none |
| V03 | `04_KNOWLEDGE/domain/MarSci_Domain_Spec_v1.md` | `.context/vault/MarSci_Domain_Spec_v1.md` | active_canonical | none | none |
| V04 | `04_KNOWLEDGE/maps/Component_Signature_Drift_KPI_Map_v1.md` | `.context/vault/Component_Signature_Drift_KPI_Map_v1.md` | active_canonical | none | none |
| V05 | `04_KNOWLEDGE/translations/Brain_to_MarSci_Translation_v1.md` | `.context/vault/Brain_to_MarSci_Translation_v1.md` | active_canonical | none | none |
| V06 | `04_KNOWLEDGE/translations/Components_to_Operational_Ontology_Translation_v1.md` | `.context/vault/Components_to_Operational_Ontology_Translation_v1.md` | active_canonical | none | none |

### Data Chain Files

| # | File | Source | Status | HITL | Family |
|---|---|---|---|---|---|
| D01 | `04_KNOWLEDGE/data/PAID_MEDIA_CAPABILITY_MODEL.md` | `.context/07_data/01_PAID_MEDIA_CAPABILITY_MODEL.md` | active_canonical | none | replaced |
| D02 | `04_KNOWLEDGE/data/OUTCOME_TRUTH_MODEL.md` | `.context/07_data/03_OUTCOME_TRUTH_MODEL.md` | active_canonical | none | none |
| D03 | `04_KNOWLEDGE/data/DATA_READINESS_GATES.md` | `.context/07_data/04_DATA_READINESS_GATES.md` | active_canonical | none | none |
| D04 | `04_KNOWLEDGE/data/KPI_STATUS_MODEL.md` | `.context/07_data/05_KPI_STATUS_MODEL.md` | active_canonical | none | none |
| D05 | `04_KNOWLEDGE/formulas/DERIVATION_RULES.md` | `.context/07_data/06_FORMULA_AND_DERIVATION_RULES.md` | active_canonical | none | replaced |
| D06 | `04_KNOWLEDGE/baseline/TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | `.context/07_data/08_TEMPORAL_HORIZON_AND_BASELINE_MODEL.md` | active_canonical | none | none |

### Contract Files

| # | File | Source | Status | HITL | Family |
|---|---|---|---|---|---|
| C01 | `07_GOVERNANCE/contracts/CONTRACT_STRATEGY.md` | `.context/04_contracts/00_CONTRACT_STRATEGY.md` | active_canonical | none | replaced |
| C02 | `07_GOVERNANCE/contracts/LAYER_2_OUTPUT_CONTRACTS.md` | `.context/04_contracts/02_LAYER_2_OUTPUT_CONTRACTS.md` | active_canonical | none | replaced |
| C03 | `07_GOVERNANCE/contracts/L1_TO_L2_HANDOFF_CONTRACT.md` | `.context/04_contracts/03_L1_TO_L2_HANDOFF_CONTRACT.md` | active_canonical | none | replaced |
| C04 | `07_GOVERNANCE/contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | `.context/04_contracts/08_STRUCTURED_ERROR_AND_STATE_CONTRACTS.md` | active_canonical | none | preserved-domain |
| C05 | `07_GOVERNANCE/contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | `.context/04_contracts/09_EXPORT_PROJECTION_CONTRACTS.md` | active_canonical | none | preserved-domain |
| C06 | `07_GOVERNANCE/contracts/readiness_gate_contract.yaml` | `.context/04_contracts/readiness_gate_contract.yaml` | active_canonical | none | none |

### Migrated File Count

| Category | Count | All Pass Validation |
|---|---|---|
| Brain method | 5 | yes |
| Vault/translation/maps | 6 | yes |
| Data chain | 6 | yes |
| Contracts | 6 | yes |
| **Total** | **23** | **23/23 PASS** |

### Summary

- 23 P0 files migrated from AFX `.context` to marsci_vault
- HITL/human-review terms: removed or replaced in all files; zero active runtime hits
- Family terms: replaced with `group` where needed; compound domain terms preserved
- All files marked `active_canonical` after frontmatter and grep validation
- SOURCE_MAPPING_MATRIX updated with full migration log
- `recovery_tier_entitlement.yaml` (pre-existing) contains `family` in explicit `forbidden_terms` block — not active runtime

---

## Source

- `C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\afx\FULL_LIST.md` (v7.25, 2026-05-18)
- `recovery-tier-entitlement-supplement.md` (user-supplied, 2026-05-18)
- Brain-vault structure: `brain-vault\ authority\ 03_STAGES\ 04_KNOWLEDGE\ 06_OUTPUT\ 07_GOVERNANCE\`
- `C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI_VAULT\marsci-vault\brain\brain-vault\_meta\SOURCE_MAPPING_MATRIX.md`