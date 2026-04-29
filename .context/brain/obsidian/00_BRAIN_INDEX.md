---
uid: brain-00-index
type: brain-index
version: 1.0.0
created: 2026-04-30
author: AFX Repo Context Consolidation Agent
---

# Brain Index

**What is this repo?**

AFX (Analytics Framework) is a governance-first SaaS platform for Marketing Science diagnostic operations. It implements a 10-stage pipeline (S01–S10) that processes paid media data through structured analytical layers: L1 Data Infrastructure, L2 Diagnostic, L3 Frozen Modeling, L4 Policy Governance, and L5 Output.

**Python-First Architecture**

All runtime code is Python. Contracts are Pydantic v2 models. Services are Python packages. Tests are pytest. There is no TypeScript runtime, no Node.js server, and no Next.js in this repo.

**Canonical Source-of-Truth Rules**

| Priority | File | Authority |
|---|---|---|
| 1 | AGENTS.md | Primary execution contract |
| 2 | .context/02_architecture/architecture/SYSTEM_OVERVIEW.md | Repo state |
| 3 | .context/03_secrecy/00_SECRECY_MODEL.md | Data classification |
| 4 | .context/04_contracts/00_CONTRACT_STRATEGY.md | Contract architecture |
| 5 | afx/contracts/ | Python Pydantic contract models |

**Contract / Service Ownership Rule**

Every contract package has an owning service. Services may not define local duplicate contract shapes. All services import from `afx.contracts`.

**Where to Start**

1. Read this Brain Index for orientation
2. Read [[MOC_CORE]] to understand repo purpose and Python-first architecture
3. Read [[MOC_RUNTIME]] to understand the S01–S10 pipeline
4. Read [[LOOKUP_MAP]] to find the right file for your specific need
5. Check [[UNRESOLVED_LINKS_AND_GAPS]] for known blockers

**What Is Intentionally Excluded**

- Old archive, draft, deprecated, and working-draft material from the previous AFX repo
- TypeScript runtime, Node.js, Next.js, package.json, tsconfig.json
- Root `.obsidian/` directories
- Old consolidation reports, ledgers, and Phase 1/2/3 reports
- Cloudflare archive-cold, legal archive-drafts, 09_examples
- The old AFX repo must not be copied wholesale

**Brain Navigation**

- [[MOC_CORE]] — repo purpose, architecture, contract rule
- [[MOC_RUNTIME]] — S01–S10 pipeline, orchestrator, service ownership
- [[MOC_GOVERNANCE]] — policy, audit, public-safe rules
- [[MOC_ARCHIVE]] — what was excluded and why
- [[CONCEPTS]] — all concept headings in one file
- [[LOOKUP_MAP]] — question → canonical file lookup
- [[UNRESOLVED_LINKS_AND_GAPS]] — true blockers only
