---
uid: moc-archive
type: MOC
version: 1.0.0
created: 2026-04-30
---

# MOC — Archive

**What was intentionally excluded from the old AFX repo and why.**

## Exclusion Rule

The old AFX repo was used as a READ-ONLY SOURCE. Only canonical, active, necessary files were migrated. Everything else was intentionally excluded.

## Categories Excluded

### Old Archive Material
- `.context/**/archive/`
- `.context/**/archived/`
- `cloudflare-archive-cold/`
- `legal/archive-drafts/`

### Old Draft Material
- `.context/**/working-drafts/`
- `.context/09_examples/`
- Legal draft files (v2-* drafts)
- Old consolidation drafts

### Old Deprecated Material
- Deprecated stubs that only redirect to canonical files
- Files marked DELETE_CANDIDATE in the consolidation ledger
- `DOMAIN_INTERACTION_MATRIX.yaml` (merged and deleted)
- `IMPORT_BOUNDARY_RULES.md` (merged and deleted)
- `DEPRECATED_08_STRUCTURED_ERROR_CONTRACTS.md` (deleted)
- `04_L1_TO_L2_HANDOFF_CONTRACT.md` (blocked as deprecated stub)

### Old Brain Bloat
- Old MOC files (not the 8 new minimal Brain files)
- Old concept notes that duplicated MOC content
- Old `AFX_REPO_CONSOLIDATION_LEDGER.md` (previous cleanup history)
- Old `active_file_consumer_census.md` (previous audit)

### Old Phase Reports
- Phase 1 / Phase 2 / Phase 3 consolidation reports
- Any file whose only purpose was to document old repo cleanup

### Old TypeScript / Node Runtime
- `package.json` (not migrated — Python-first)
- `tsconfig.json`
- `.ts` / `.tsx` runtime files
- `apps/admin-app/`
- `apps/app-web/`
- `nextjs-dashboard/`
- `marsci-design-system/`

### Root `.obsidian/`
- No root `.obsidian/` directory exists in this repo
- Brain navigation is minimal — only 8 files

## Why These Were Excluded

- Archive/draft/deprecated material is not active canonical governance
- Old Brain bloat duplicated MOC content and added navigation complexity
- TypeScript/Node runtime was replaced by Python-first architecture
- Old phase reports are history, not active truth

## What This Means for Agents

The old AFX repo must not be copied wholesale. If a file is not in this repo, it was intentionally excluded and is not canonical. Go to [[LOOKUP_MAP]] to find the correct canonical file.

## Archive vs. Active

- **Active**: Files in this repo — canonical, current, enforced
- **Archived**: Files only in the old AFX repo — not current, not enforced, read-only source

See [[MOC_CORE]] for what was migrated.
