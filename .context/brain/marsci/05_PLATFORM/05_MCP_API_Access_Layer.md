---

id: mcp-api-access-layer
title: "05 MCP API Access Layer"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-MCP-API-OVERLAY
related:
  - 05_PLATFORM/04_Route_To_Contract_Map
  - 05_PLATFORM/02_Cloudflare_Runtime_Model
---

# 05 MCP API Access Layer

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## MCP/API Definition — CRITICAL

**MCP/API is a SAFE PROJECTION ACCESS LAYER, NOT a deterministic runtime.**

| Property | Definition |
|---|---|
| **What it is** | Safe projection access layer for retrieving and displaying diagnostic output |
| **What it is NOT** | non-deterministic inference layer, diagnostic truth owner, RCA engine |
| **Authority source** | Brain (01_CORE, 03_DOMAIN) — not MCP/API |
| **Diagnostic truth owner** | decision_worker (S04/S05/S07/S08/S08A) — not MCP/API |

---

## MCP/API Ownership Model

| Entity | Ownership |
|---|---|
| **tool registry** | Platform (05_PLATFORM) — defines available tools |
| **route registry** | Platform (05_PLATFORM) — defines routes and contracts |
| **diagnostic authority** | Brain (01_CORE, 03_DOMAIN) — not MCP/API |
| **claim validation** | Brain (04_GOVERNANCE) — not MCP/API |
| **output projection** | decision_worker + result_service — not MCP/API |

---

## Tier Access Matrix

| Tier | MCP Access | Diagnostic Access | Recovery Access |
|---|---|---|---|
| Free | Read-only status | None | None |
| Lite | Read + bounded output | Bounded W3 only | W3 low-intensity only |
| Pro | Read + full output | Full when evidence supports | W1/W2/W3 |
| Govern | Full read/write | Full governed | W1/W2/W3 full |

---

## Authorization Chain

```
MCP Request → Auth Service → Tier Verification → Entitlement Check → Tool/Route Dispatch → Audit Event
```

---

## Error States

| State | Meaning | Response |
|---|---|---|
| `unauthorized` | Token invalid or expired | 401 + reconnect guidance |
| `tier_blocked` | Tier does not permit access | 403 + tier upgrade guidance |
| `tool_not_found` | Tool not in registry | 404 + available tools list |
| `route_not_found` | Route not in registry | 404 + available routes |
| `diagnostic_not_ready` | Stage not complete | 503 + retry after |

---

## Audit Event Contract

Every MCP/API interaction must emit an audit event:

```yaml
audit_event:
  timestamp: ISO-8601
  actor: member_id or system
  action: tool_name or route
  tier: Free|Lite|Pro|Govern
  result: success|failure
  diagnostic_ref: run_id or null
```

---

## Manifest Generation Rules

| Rule | Description |
|---|---|
| Tool registry required | All available tools must be documented |
| Route registry required | All routes must be documented with contracts |
| Tier access documented | Every tool/route must have tier access matrix |
| Error states enumerated | All error states must be documented |
| Audit contract required | Every interaction must have audit event |

---

## Forbidden (MCP/API Runtime)

| Forbidden | Why |
|---|---|
| MCP/API claiming diagnostic authority | MCP/API is access layer only; diagnostic authority is Brain |
| MCP/API as RCA engine | RCA is owned by decision_worker; MCP/API has no diagnostic logic |
| MCP/API claiming measurement truth | Measurement truth is domain (03_DOMAIN); MCP/API is projection only |
| Storing secrets in MCP config | Secrets must be in secret_manager_only |

---

## Related

- [[05_PLATFORM/04_Route_To_Contract_Map]] — Route registry
- [[05_PLATFORM/02_Cloudflare_Runtime_Model]] — Runtime model