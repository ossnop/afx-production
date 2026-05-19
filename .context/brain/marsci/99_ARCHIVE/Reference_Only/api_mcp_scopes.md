# ---
# id: archive_api_mcp_scopes
# title: API & MCP Scopes — Authorization Law
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
uid: api-mcp-scopes
title: API & MCP Scopes — Authorization Law
type: knowledge
status: canonical
tags: [API, MCP, scopes, authorization, plan-boundaries]
source: MarSci_Engine_Consolidated_Master.md
source_section: Section 21, MCP Plan Access Rules
---

# API & MCP Scopes — Authorization Law

> Defines MCP scope permissions, authorization hierarchy, and plan boundaries.

---

## MCP Plan Access Matrix

| Plan | MCP Access |
|------|------------|
| Free | NO authenticated MCP access |
| Lite | Personal MCP (read:signature_card, read:diagnosis_summary, read:structured_evidence, read:result_detail, run:diagnosis) |
| Pro | Team MCP (Lite scopes + read:history, read:watched_items, write:watched_items, read:watchlist, write:watchlist, read:issue_tracking, write:issue_tracking) |
| Enterprise Self-Serve | Governed MCP (Pro scopes + read:queue, write:queue, read:executive_report, read:governance_record, write:governance_review) |
| Enterprise Custom | Custom MCP per contract |

---

## Authorization Law

1. **No scope escalation** — A request may not acquire higher privileges than the authenticated plan permits
2. **Tenant isolation** — All queries must be scoped to the authenticated tenant
3. **Audit trail required** — All MCP calls logged with tenant_id, user_id, scope_used, timestamp
4. **Token-bound scopes** — Scopes are bound to access tokens and may not be transferred
5. **No privilege elevation** — MCP may not call scopes outside the plan's permitted set

---

## Source

- Section 21 — MCP Plan Access Rules (Consolidated Master)
- AFX_REPOSITORY_STRUCTURE_INDEX.md — Repo secrecy classification

## Related

- [[99_ARCHIVE/00_Archive_Index]]