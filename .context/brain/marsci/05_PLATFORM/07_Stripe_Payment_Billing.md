---
id: stripe-payment-billing
title: "07 Stripe Payment Billing"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---

# 07 Stripe Payment Billing

> Status: **active_supporting** | Secrecy: INTERNAL | Domain: Platform / Billing

---

## Scope

This file governs Stripe payment and billing integration for the AFX diagnostic platform. All payment operations must go through Stripe's hosted surfaces; no raw Stripe API calls are made from the application layer.

---

## Checkout Session

```yaml
checkout_session:
  trigger: user selects paid tier or add-on
  flow:
    - Create Stripe Checkout Session (mode: subscription | payment)
    - Pass client_reference_id = user_id + session_id for correlation
    - Pass metadata: { user_id, tier_target, campaign_context }
  success_redirect: /billing/success?session_id={CHECKOUT_SESSION_ID}
  cancel_redirect: /billing/cancelled
  forbidden:
    - activate entitlement from success URL  # must use webhook
    - write to entitlement system from client-side redirect
    - pass pricing tier as URL parameter (use metadata)
  required_webhook_events:
    - checkout.session.completed
    - customer.subscription.updated
    - customer.subscription.deleted
    - invoice.payment_succeeded
    - invoice.payment_failed
    - promotion_code.created (if used)
```

---

## Customer Mapping

```yaml
customer_mapping:
  rule: one Stripe Customer per user_id
  creation_trigger: first checkout or manual admin action
  linkage:
    - user_id → Stripe Customer ID stored in user record
    - Stripe Customer ID → user_id via metadata
  update_policy:
    - email changes: via webhook (customer.updated)
    - default payment method: via Stripe dashboard, reflected on next billing cycle
  forbidden:
    - create customer without user_id linkage
    - store Stripe Customer ID in multiple places
    - use test mode Customer IDs in production
```

---

## Subscription Lifecycle

```yaml
subscription_lifecycle:
  states:
    trialing:
      entry: trial_end > now
      exit: trial_end reached → status: active|paused|cancelled
    active:
      entry: checkout completed | trial ended | payment succeeded
      exit: cancelled | past_due | paused
    paused:
      entry: admin action | payment failure (3 retry attempts)
      exit: resume (admin) | cancellation
    cancelled:
      entry: user cancellation | admin cancellation | fraud detection
      exit: none (terminal state, retains read access for 30 days)
    past_due:
      entry: payment failure after 3 retries
      exit: payment succeeded → active | cancellation after 7 days

  webhook_handling:
    - subscription created: create entitlement record, set initial_tier
    - subscription updated: evaluate tier change, update entitlement
    - subscription deleted: mark entitlement as expired, audit log
    - trial_will_end: 3-day advance notification (no auto-charge without explicit opt-in)
```

---

## Invoice and Payment Status

```yaml
invoice_payment_status:
  outcomes:
    paid:
      action: no-op; entitlement remains active
    open:
      action: notify user via email (dunning sequence)
    void:
      action: log and audit; no entitlement change
    uncollectible:
      action: mark entitlement as suspended; admin alert

  payment_retry:
    retry_count: 3
    retry_intervals: 1 day, 3 days, 7 days
    after_3 failures:
      subscription status → past_due
      user notification → "payment failed, update payment method"
      admin notification → subscription_at_risk

  forbidden:
    - mark entitlement as active without confirmed payment
    - change user tier before payment clears
    - provide paid features during failed payment window
```

---

## Promotion Code and Coupon Redemption

```yaml
promotion_codes:
  types:
    percent_discount:
      max_discount: 100%
      duration: once | repeating | forever
    fixed_amount:
      currency: USD
      min_purchase: none (Stripe applies to invoice)
  application_point: after subtotal, before tax
  stacking_rule: only one promotion per subscription
  redemption_flow:
    - user enters code at checkout (Stripe Checkout)
    - Stripe validates code eligibility against customer
    - if valid: discount applied inline by Stripe
    - if invalid: checkout error returned by Stripe
  webhook_events:
    promotion_code.created: log code creation with constraints
    promotion_code.updated: audit log change
    promotion_code.deleted: archive code (do not delete Stripe record)
  forbidden:
    - create redemption records outside Stripe
    - apply discount after invoice is finalized
    - stack multiple promotions on one subscription
    - validate codes client-side (always use Stripe API)
```

---

## Webhook Security

```yaml
webhook_security:
  verification:
    - Verify Stripe webhook signature for every event
    - Reject events with missing or invalid signature
    - Use Stripe SDK (e.g., stripe.webhooks.constructEvent)
    - Never parse raw request body for event data
  event_processing:
    - Idempotency: check event ID before processing (avoid double-processing)
    - Type checking: verify event.type before branching
    - Data extraction: use object ID from event.data.object (not top-level ID)
  endpoint:
    - Path: /api/webhooks/stripe
    - Method: POST
    - Timeout: 30s
    - Retry: Stripe retries up to 24h with exponential backoff
  forbidden:
    - process webhook in read-only mode
    - trust event.type from request body without signature verification
    - log full payment amount or card details (PCI violation)
```

---

## Reconciliation and Failure States

```yaml
reconciliation:
  daily_reconciliation_job:
    - Query Stripe for events in last 24h
    - Compare against local entitlement records
    - Flag discrepancies: entitlement active but no successful charge
    - Flag discrepancies: subscription cancelled in Stripe but entitlement active in system
  monthly_reconciliation:
    - Match invoice line items to entitlement periods
    - Verify no overbilling or underbilling
    - Confirm proration adjustments are correct

  failure_states:
    card_declined:
      user_action: update payment method via Stripe Customer Portal
      system_action: suspend entitlement after 3 failed retries
      notification: email + in-app banner
    bank_rejected:
      same as card_declined
    insufficient_funds:
      same as card_declined
    disputed:
      user_action: contact support
      system_action: pause entitlement pending resolution
      admin_action: flag account, review dispute evidence

  forbidden:
    - grant entitlement before payment clears
    - restore entitlement without confirmed payment
    - reverse charges without Stripe dispute resolution
    - store raw card numbers or CVV (Stripe handles all PCI)
```

---

## Related

- [[05_PLATFORM/09_Backend_Engine_Service]] — Engine truth ownership
- [[05_PLATFORM/03_Service_Ownership]] — Service boundaries
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin billing operations