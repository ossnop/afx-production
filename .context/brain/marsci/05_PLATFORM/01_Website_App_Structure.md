---

id: website-app-structure
title: "01 Website App Structure"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-APP-SURFACE
related:
  - 05_PLATFORM/02_Cloudflare_Runtime_Model
  - 05_PLATFORM/04_Route_To_Contract_Map
---

# 01 Website App Structure

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Surface Types

| Surface | Secrecy | Description | Routes |
|---|---|---|---|
| **public-web** | PUBLIC | Public marketing pages | `/`, `/about`, `/pricing`, etc. |
| **member-app** | MEMBER | Authenticated member application | `/dashboard`, `/diagnostics`, `/recovery` |
| **admin-web** | ADMIN | Admin control panel | `/admin`, `/system`, `/governance` |

---

## Public Web (PUBLIC)

**Pages:** Landing, pricing, documentation, blog
**Claims:** No diagnostic claims — informational only
**Forbids:**
- No diagnostic output
- No recovery recommendations
- No internal threshold values

---

## Member App (MEMBER)

**Pages:** Dashboard, diagnostic view, recovery playbook
**Claims:** O1_member_safe output only
**Entitlement-gated:**
- Free: No diagnostic output
- Lite: Bounded W3 structural fix only
- Pro: W1/W2/W3 with bounded or full claims
- Govern: Full governed access

---

## Admin Web (ADMIN)

**Pages:** System configuration, audit logs, governance, performance analytics, CRM, discounts, communications, announcements, feedback, fix workflows
**Claims:** O3_internal output
**Forbids:**
- No public-facing claims
- No direct system manipulation without entitlement
**See Also:** [[05_PLATFORM/06_Admin_UI_Operations]] — Full Admin UI operations layer

---

## Surface Routing Rules

| Surface | Input Source | Output Layer |
|---|---|---|
| public-web | No diagnostic input | N/A |
| member-app | S10 output | O1_member_safe |
| admin-web | S10 output | O3_internal |

---

## Forbidden Behaviors

| Behavior | Why Forbidden |
|---|---|
| Surface mixing | Mixing surface diagnostics without explicit reconciliation violates S08A constraints |
| Cross-surface claims | Paid_media claims cannot be mixed with owned_earned claims without reconciliation |
| Public exposure of internal | Internal thresholds, system paths, or governance details must never appear in PUBLIC |

---

## Related

- [[05_PLATFORM/02_Cloudflare_Runtime_Model]] — Service architecture
- [[05_PLATFORM/04_Route_To_Contract_Map]] — Route registry