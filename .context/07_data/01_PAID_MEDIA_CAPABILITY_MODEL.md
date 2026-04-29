# 01_PAID_MEDIA_CAPABILITY_MODEL.md
Status: authoritative paid media semantic model  
Scope: repository-wide definition of the active runtime family, cross-platform paid media capability classes, lane fit, source-native preservation rules, semantic normalization rules, and the canonical meaning space for all paid media KPIs  
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, reviewers, future agents  
Last updated: 2026-04-15  
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

This repository runs one active runtime family only:

- `paid_media`

But `paid_media` must not be implemented as a Meta-shaped metric list.
It must be implemented as a capability-first, cross-platform semantic model.

The engine must understand paid media through canonical capability classes such as:
- delivery
- click
- landing
- video attention
- message
- app acquisition
- auction share
- auction loss
- visibility
- funnel
- conversion
- revenue
- measurement quality

Source-native platform metrics must map into those capabilities without destroying source meaning.

If a metric cannot be placed into this capability model without distortion, the metric is either:
- not yet modeled correctly
- source-specific and awaiting registry treatment
- or outside current paid-media scope

It must never be forced into the wrong capability just to make the schema look uniform.

---

## 1. Why this file exists

This file exists to prevent the most damaging ontology failures:

- building `paid_media` as “bigger Facebook”
- forcing all sources to look like one platform
- losing search-only meaning such as impression share or lost rank
- losing messaging-only meaning such as message start
- losing app-only meaning such as download or first open
- losing display/video-only meaning such as viewability
- mixing source-native metrics directly into engine logic with no canonical semantic layer
- treating source absence as zero instead of “not supported in source”
- letting KPI lists grow without a governing meaning system
- building formulas before the system agrees on what each metric actually means

This file is the canonical answer to:
- what `paid_media` means in this repo
- what capabilities belong inside paid media
- how the engine should think about source-native metrics
- how lane logic should consume capabilities
- what belongs in paid media versus what belongs in outcome truth or enterprise layers

---

## 2. Scope of this file

This file defines:

1. the active runtime family
2. the paid media semantic model
3. capability classes
4. capability-to-lane relationships
5. source-native preservation rules
6. canonical normalization rules
7. capability boundaries and exclusions
8. required semantic dimensions
9. cross-platform meaning constraints

This file does not define in full:
- source-specific registries
- formula derivation rules
- readiness gates
- KPI status grammar
- Layer 3 finance semantics

Those belong to separate files.

---

## 3. Runtime family lock

Current active runtime family:
- `paid_media`

Other historical or conceptual families are not active runtime families in this phase.

This means:
- the engine runtime is optimized around one family only
- breadth comes from cross-platform capability coverage, not from multiple family namespaces
- all active source onboarding must map into paid media capability space first

This does not mean:
- every source looks the same
- every source supports every lane equally
- every source supports every metric class equally
- the engine should flatten platform differences into fake sameness

---

## 4. Core ontology principle

The canonical ontology has three semantic layers:

### Layer A — source-native metrics
These are the original metrics as they exist in the source.

Examples:
- `meta.link_click`
- `meta.message_start`
- `google_search.impression_share`
- `google_search.search_lost_is_rank`
- `youtube.view_15s`
- `dv360.viewable_impressions`
- `tiktok.video_views_6s`
- `app_campaign.download`
- `shopee_search.orders`
- `lazada_search.gmv`

These must be preserved as source-native truth.

### Layer B — canonical paid media capabilities
These are cross-platform meaning classes.

Examples:
- `click`
- `video_attention`
- `auction_share`
- `message`
- `visibility`

These are the primary semantic layer the engine should reason on.

### Layer C — downstream state and diagnostic interpretation
These are the states produced later by lane logic and diagnosis.

Examples:
- `auction_coverage_state`
- `messaging_entry_quality_state`
- `visibility_gap_state`
- `weak_intent_signal_state`
- `creative_fatigue_state`

This file defines Layer B so that Layer C can be derived correctly.

---

## 5. Non-negotiable modeling rules

## 5.1 capability-first, never platform-first

The engine must not define the world as:
- Meta metrics first, then force other platforms to fit

It must define the world as:
- paid media capability classes first
- source-native metric mapping second
- source profile specifics third

## 5.2 source-native preservation is mandatory

The repository must retain source-native identity for every mapped metric.

This means:
- canonical capability mapping does not erase source-native names
- platform-specific meaning must remain recoverable
- no irreversible flattening

## 5.3 unsupported is not zero

If a source does not support a capability or metric, the system must represent:
- unsupported in source
or
- not observed
or
- blocked by dependency / quality

It must never silently convert unsupported into numeric zero.

## 5.4 one capability may have many source-native variants

Different sources may express the same capability with different native metrics.

Examples:
- click may be `clicks`, `link_clicks`, `outbound_clicks`
- video attention may be `3s`, `6s`, `15s`, quartiles, `thruplay`
- auction loss may be `search_lost_is_rank` or other rank/budget loss forms

Canonical sameness does not mean literal field sameness.

## 5.5 semantic mapping beats label similarity

A metric is mapped by meaning, not by a similar-looking label.

Example:
- `viewability` is not just another impression count
- `message_start` is not just another click
- `download` is not just another conversion unless its role is explicitly defined as app-acquisition conversion in a specific context

## 5.6 capabilities are neutral to product layer

The capability model is used by Layer 1 and Layer 2.
It must not be written as if it belongs only to:
- dashboard UI
- one route
- one source
- one monetization tier

---

## 6. Canonical paid media capability classes

The repository recognizes exactly these canonical paid media capability classes.

### 6.1 delivery

Meaning:
- media delivery volume and reach-level exposure

Core semantic question:
- how much media was delivered and to whom or how often

Typical native metrics:
- impressions
- reach
- frequency
- eligible impressions
- served impressions

Used for:
- delivery scale
- exposure shape
- frequency pressure
- placement mix interpretation
- reach/frequency context

Does not mean:
- visible attention
- click intent
- downstream conversion quality

### 6.2 cost

Meaning:
- media spend and cost-bearing delivery

Core semantic question:
- what did the media delivery cost

Typical native metrics:
- spend
- cost
- media_cost

Used for:
- efficiency ratios
- budget decisioning
- share-of-spend
- cost concentration
- cost pressure interpretation

Does not mean:
- delivery quality by itself
- auction loss by itself
- profit by itself

### 6.3 click

Meaning:
- click-based interaction from media to next step

Core semantic question:
- how often did users take click action from the media unit

Typical native metrics:
- clicks
- link_clicks
- outbound_clicks
- unique_clicks

Used for:
- traffic intent
- click-rate metrics
- funnel entry
- early engagement interpretation

Does not mean:
- landing success
- quality session
- message initiation
- purchase intent by itself

### 6.4 landing

Meaning:
- post-click arrival or site-entry confirmation

Core semantic question:
- how much of click traffic actually reached the destination layer

Typical native metrics:
- landing_page_views
- sessions
- engaged_sessions
- page_views
- site_visits

Used for:
- click-to-land gap
- landing quality
- measurement and friction checks
- funnel entry truth beyond click

Does not mean:
- site engagement depth by itself
- conversion by itself

### 6.5 engagement

Meaning:
- on-platform engagement or content interaction that does not necessarily represent conversion intent

Core semantic question:
- how users interacted with the media/content unit in-platform

Typical native metrics:
- post_engagement
- reactions
- likes
- comments
- shares
- saves
- profile visits

Used for:
- content resonance
- secondary signal quality
- creative response context

Does not mean:
- true commercial intent by default
- landing or conversion success

### 6.6 message

Meaning:
- messaging/conversation initiation and messaging progression

Core semantic question:
- how much message-based intent entry occurred and how qualified it appears

Typical native metrics:
- message_start
- conversation_start
- messaging_reply
- qualified_message_start
- chat_started

Used for:
- messaging objective analysis
- conversation-entry efficiency
- pseudo-funnel for chat-led businesses
- lead-like initiation quality

Does not mean:
- ordinary click
- website landing
- final business closure by default

### 6.7 app_acquisition

Meaning:
- app install or app-entry acquisition behavior

Core semantic question:
- how much app-install or app-onboarding acquisition occurred

Typical native metrics:
- download
- app_install
- first_open
- install
- store_visit
- activate

Used for:
- app acquisition efficiency
- install-to-activation gap
- app-funnel entry analysis

Does not mean:
- ordinary site conversion
- revenue by default

### 6.8 video_attention

Meaning:
- attention depth and progression through video consumption

Core semantic question:
- how much attention did the video actually hold and for how long

Typical native metrics:
- view_3s
- view_6s
- view_15s
- quartile_25
- quartile_50
- quartile_75
- complete_view
- thruplay
- avg_watch_time

Used for:
- hook/hold interpretation
- creative attention quality
- platform-normalized attention analysis

Does not mean:
- delivery exposure
- click by default
- commercial intent by default

### 6.9 auction_share

Meaning:
- share-of-eligible-auction visibility or presence

Core semantic question:
- how much of the available or relevant auction opportunity did we capture

Typical native metrics:
- impression_share
- top_impression_share
- abs_top_impression_share
- visibility share equivalents where source-native semantics match

Used for:
- auction coverage
- search/media opportunity capture
- availability gap interpretation

Does not mean:
- cost by itself
- conversion by itself

### 6.10 auction_loss

Meaning:
- explicit loss of auction opportunity due to rank, budget, or equivalent platform factors

Core semantic question:
- why were eligible auction opportunities lost

Typical native metrics:
- lost_rank
- lost_budget
- search_lost_is_rank
- search_lost_is_budget

Used for:
- budget insufficiency diagnosis
- competitive/rank pressure
- decision basis for scale vs fix-first logic

Does not mean:
- poor creative by itself
- weak funnel by itself

### 6.11 visibility

Meaning:
- whether delivered media had a credible chance to be seen

Core semantic question:
- how much of served delivery was actually viewable/measurable in a visibility sense

Typical native metrics:
- measurable_impressions
- viewable_impressions
- viewability
- active_view_viewable_impressions

Used for:
- visibility distortion analysis
- impression quality interpretation
- display/video quality context

Does not mean:
- click intent
- conversion quality

### 6.12 funnel

Meaning:
- downstream progression through business steps after media entry

Core semantic question:
- how much movement occurred through the business process

Typical native metrics:
- view_content
- add_to_cart
- initiate_checkout
- add_payment_info
- purchase
- lead
- complete_registration
- trial_start
- subscribe

Used for:
- friction diagnosis
- stage-to-stage loss
- conversion chain analysis

Does not mean:
- revenue by itself
- final business value by itself

### 6.13 conversion

Meaning:
- terminal or quasi-terminal success event as defined by the campaign/business context

Core semantic question:
- how much of the intended success action occurred

Typical native metrics:
- purchase
- qualified_lead
- registration
- subscribe
- install where install is the terminal objective
- closed messaging conversion where explicitly modeled

Used for:
- objective success measurement
- cost per result
- conversion efficiency
- decision basis

Does not mean:
- revenue by default
- quality or profitability by default

### 6.14 revenue

Meaning:
- value generated by the conversion or commerce outcome

Core semantic question:
- what economic value was recorded at the media-linked result layer

Typical native metrics:
- purchase_value
- revenue
- GMV
- conversion_value

Used for:
- ROAS-like metrics
- value-per-click/impression
- higher-value decision context
- future Layer 3 inputs

Does not mean:
- reconciled finance truth by itself
- margin/profit by itself

### 6.15 measurement_quality

Meaning:
- quality, integrity, lag, mismatch, or interpretability of the tracking layer

Core semantic question:
- how trustworthy is the observed media/outcome data relationship

Typical native metrics:
- unattributed_conversions
- reporting_delay
- modeled_conversions
- event_match_quality
- platform_to_analytics_gap
- click_to_session_gap
- tracking coverage indicators

Used for:
- measurement risk
- attribution clarity
- trust gating
- downgrade/not_ready logic

Does not mean:
- business performance by itself

---

## 7. Canonical capability groups

For operating simplicity, the above capabilities are grouped into five super-groups.

### 7.1 media delivery group
- delivery
- cost
- visibility

### 7.2 interaction group
- click
- landing
- engagement
- video_attention
- message

### 7.3 acquisition and commerce group
- app_acquisition
- funnel
- conversion
- revenue

### 7.4 market access group
- auction_share
- auction_loss

### 7.5 trust and measurement group
- measurement_quality

These groups are organizational only.
They do not replace the canonical capability classes.

---

## 8. Capability-to-lane map

Capabilities are consumed by lanes.
One capability may inform more than one lane, but each capability has primary and secondary lane fit.

Canonical lanes:
- creative
- signal
- audience
- placement
- auction
- funnel
- measurement

### 8.1 delivery
Primary lanes:
- placement
- audience
Secondary lanes:
- auction
- creative

### 8.2 cost
Primary lanes:
- auction
- audience
Secondary lanes:
- placement
- funnel

### 8.3 click
Primary lanes:
- creative
- signal
Secondary lanes:
- funnel
- audience

### 8.4 landing
Primary lanes:
- funnel
- measurement
Secondary lanes:
- creative
- signal

### 8.5 engagement
Primary lanes:
- creative
- signal
Secondary lanes:
- audience

### 8.6 message
Primary lanes:
- signal
- funnel
Secondary lanes:
- creative

### 8.7 app_acquisition
Primary lanes:
- funnel
- signal
Secondary lanes:
- audience

### 8.8 video_attention
Primary lanes:
- creative
- signal
Secondary lanes:
- placement

### 8.9 auction_share
Primary lanes:
- auction
Secondary lanes:
- audience
- placement

### 8.10 auction_loss
Primary lanes:
- auction
Secondary lanes:
- audience

### 8.11 visibility
Primary lanes:
- placement
- measurement
Secondary lanes:
- creative

### 8.12 funnel
Primary lanes:
- funnel
Secondary lanes:
- signal
- measurement

### 8.13 conversion
Primary lanes:
- funnel
Secondary lanes:
- measurement
- audience

### 8.14 revenue
Primary lanes:
- funnel
Secondary lanes:
- measurement

### 8.15 measurement_quality
Primary lanes:
- measurement
Secondary lanes:
- funnel
- signal

Rule:
This map is semantic guidance, not a claim that every source supports every capability-lane combination equally.
Source support is defined later in source profiles.

---

## 9. Capability boundaries

This file draws boundaries around what belongs inside paid media.

## 9.1 inside paid media scope

Inside scope:
- media delivery and cost
- ad interaction
- platform-side engagement
- landing confirmation
- app install/acquisition
- message initiation
- auction share/loss
- funnel progression
- conversion and media-linked value
- measurement-quality indicators

## 9.2 adjacent but not primary paid media capability

Adjacent but not primary capability:
- CRM lifecycle
- repeat purchase cohorts
- LTV
- margin/profit
- finance reconciliation
- enterprise rollups
- board-proof attribution truth

These may be linked later, but they are not native paid-media capability classes.

## 9.3 outside current paid media capability scope

Outside current scope:
- full finance statement semantics
- enterprise accounting semantics
- true MMM or portfolio allocation semantics
- board narrative semantics
- non-media lifecycle systems as primary ontology

If the engine needs these, that belongs in Layer 3 or later supporting models.

---

## 10. Source-native preservation rules

Every mapped metric must preserve:

- `source_system`
- `source_profile`
- `source_native_metric_name`
- `canonical_capability`
- `source_semantic_note` where needed

This means:
- the engine can reason at canonical capability level
- but can still recover what the metric originally meant in the source

Forbidden:
- one-way flattening that destroys source meaning
- renaming everything to Meta-like names
- discarding source-native differences that affect interpretation

---

## 11. Canonical semantic normalization rules

When mapping source-native metrics into the capability model:

### 11.1 preserve meaning, not labels
Normalize by semantic function, not by superficial naming.

### 11.2 preserve granularity where it matters
If one source provides:
- `view_6s`
and another provides:
- `view_15s`
these may both map to `video_attention`, but their native distinction must remain preserved.

### 11.3 never upcast weak evidence into strong evidence
Example:
- engagement does not automatically become conversion intent
- impression does not automatically become visibility
- click does not automatically become landing

### 11.4 never downcast specialized capability into generic capability
Example:
- message_start must not disappear into generic click
- impression_share must not disappear into generic delivery
- viewability must not disappear into generic impressions

### 11.5 one metric may feed multiple derivative uses, but only one canonical capability
Each source-native metric must have one primary capability mapping.
Secondary diagnostic use may exist later, but primary mapping must be singular.

---

## 12. Canonical capability registry summary

For clarity, the paid media capability registry is:

- delivery
- cost
- click
- landing
- engagement
- message
- app_acquisition
- video_attention
- auction_share
- auction_loss
- visibility
- funnel
- conversion
- revenue
- measurement_quality

No additional capability class may be added casually.
No class may be removed casually.
Any change here is an ontology change and must be governed.

---

## 13. Required semantic dimensions

The capability model must support these semantic dimensions across source mappings where available.

### 13.1 required core dimensions
- date
- source_system
- source_profile
- campaign_id
- adset_or_adgroup_id
- ad_id_or_creative_unit_id
- objective
- optimization_goal
- tenant_id
- workspace_id

### 13.2 strongly preferred media dimensions
- placement
- device
- geo
- audience_segment
- keyword_or_query_class where source supports it
- creative_format
- attribution_window
- inventory_surface

### 13.3 conditionally important context dimensions
- new_vs_returning
- landing_target
- app_store_target
- message_destination
- funnel_step
- hour
- weekday

Rule:
Dimension absence is a source-profile or readiness issue.
It must not corrupt capability identity.

---

## 14. Capability usage by product layer

### 14.1 Layer 1 usage
Layer 1 uses capabilities to diagnose:
- where the change occurred
- which lane is implicated
- what pattern is visible
- how strong the evidence is

### 14.2 Layer 2 usage
Layer 2 uses capabilities to decide:
- what budget action posture is supportable
- whether quantified decisioning is allowed
- which scenario fields are valid
- what risks and invalidation conditions apply

### 14.3 Layer 3 usage
Layer 3 may consume outputs built on these capabilities later,
but this file does not define Layer 3 enterprise logic.

---

## 15. Non-goals of this file

This file does not decide:
- exact formulas
- exact KPI derivation graph
- exact source support per platform
- exact readiness thresholds
- exact route fields
- exact contract schemas
- exact signature states

Those belong to:
- source profile registry
- formula/derivation rules
- readiness gates
- KPI status model
- lane-state/signature input model
- route and contract files

---

## 16. Design consequences

Because this capability model is active:

1. KPI ontology must be built by capability first, not by platform lists first
2. source profile registry must declare source-native metric support against these capability classes
3. formula rules must declare dependencies against these capability classes and source-native mappings
4. readiness gates must use capability coverage and support quality
5. signature/lane logic must consume canonical capabilities, not raw platform labels directly
6. unsupported source metrics must remain explicit, not silently coerced

---

## 17. Examples

### Example A — valid
`google_search.impression_share`
- source-native metric preserved
- canonical capability = `auction_share`

Valid because the semantic meaning is auction opportunity capture, not plain delivery.

### Example B — valid
`meta.message_start`
- source-native metric preserved
- canonical capability = `message`

Valid because messaging entry is its own capability, not generic click.

### Example C — valid
`dv360.viewable_impressions`
- source-native metric preserved
- canonical capability = `visibility`

Valid because visibility is not equivalent to delivered impression count.

### Example D — invalid
`tiktok.video_views_6s`
- canonical capability set to `delivery`

Invalid because the metric is about attention duration, not raw delivery volume.

### Example E — invalid
`search_lost_is_budget`
- canonical capability set to `cost`

Invalid because it is an auction-loss signal, not a spend amount.

---

## 18. Final enforcement rules

These rules are absolute unless explicitly superseded by approved governance:

1. the only active runtime family is `paid_media`
2. paid media must be capability-first, not platform-first
3. source-native metrics must be preserved
4. canonical capability mapping must follow semantic meaning, not label similarity
5. unsupported in source must never be silently converted to zero
6. capability classes are controlled vocabulary
7. lane logic must consume capability meaning, not raw platform labels directly
8. this file defines the semantic meaning layer for paid media across sources
9. this file does not authorize formula shortcuts before source/status/readiness models exist
10. if a metric cannot be placed cleanly in this capability model, it must not be forced into a false class

## 19. Final sentence

The engine will only scale across platforms if it first agrees on what the platforms are actually saying.
This file exists to make that agreement explicit before formulas, routes, or diagnostics start guessing.