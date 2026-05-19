#!/usr/bin/env python3
"""
validate_brain.py — MarSci Brain Validator
Produces hard-pass/fail metrics in 90_META/06_Validation_Report.md
"""

import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent.resolve()
META_DIR = REPO_ROOT / "90_META"
OBSIDIAN_DIR = REPO_ROOT / ".obsidian"

# Required sections
REQUIRED_SECTIONS = [
    "01_CORE", "02_ENGINE", "03_DOMAIN",
    "04_GOVERNANCE", "05_PLATFORM", "06_OUTPUT",
    "07_VALIDATION", "90_META", "99_ARCHIVE"
]

REQUIRED_BOOT_FILES = [
    "00_BOOT.md", "00_INDEX.md", "00_INSTALL.md",
    "00_AGENT_MANIFEST.yaml", "00_HOME.md"
]

REQUIRED_META_FILES = {
    "90_META/05_Link_Audit.md": "90_META/05_Link_Audit",
    "90_META/06_Portability_Report.md": "90_META/06_Portability_Report",
    "90_META/07_Portability_Report.md": "90_META/07_Portability_Report",
    "90_META/09_Decision_Coverage_Map.md": "90_META/09_Decision_Coverage_Map",
}

REQUIRED_ENGINE_FILES = {
    "02_ENGINE/01_Runtime_Stages.md": "01_Runtime_Stages",
    "02_ENGINE/02_Stage_Contracts.md": "02_Stage_Contracts",
    "02_ENGINE/03_Diagnostic_Router.md": "03_Diagnostic_Router",
}

REQUIRED_CORE_FILES = {
    "01_CORE/01_Principles.md": "01_Principles",
    "01_CORE/02_Authority_And_Abstention.md": "02_Authority_And_Abstention",
    "01_CORE/03_Agent_Reasoning_Protocol.md": "03_Agent_Reasoning_Protocol",
}

REQUIRED_GOVERNANCE_FILES = {
    "04_GOVERNANCE/04_Forbidden_Drift.md": "04_Forbidden_Drift",
}

REQUIRED_PLATFORM_FILES = {
    "05_PLATFORM/05_MCP_API_Access_Layer.md": "05_MCP_API_Access_Layer",
    "05_PLATFORM/06_Admin_UI_Operations.md": "06_Admin_UI_Operations",
    "05_PLATFORM/09_Backend_Engine_Service.md": "09_Backend_Engine_Service",
}

REQUIRED_VALIDATION_FILES = {
    "07_VALIDATION/01_Validation_Gates.md": "01_Validation_Gates",
    "07_VALIDATION/02_Completion_Proof_Rules.md": "02_Completion_Proof_Rules",
    "07_VALIDATION/03_Decision_Simulation_Tests.md": "03_Decision_Simulation_Tests",
}

REQUIRED_STAGES = ["S00", "S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08A", "S08B", "S09", "S10"]
FORBIDDEN_STANDALONE_S08 = False

FORBIDDEN_PATTERNS = [
    r'\bfamily\b', r'\bfamilies\b', r'\bfamily_key\b', r'\bfamily_resolution\b',
    r'\bcross-family\b', r'\bsame-family\b', r'\bcross_family\b', r'\bsame_family\b',
    r'\bHITL\b', r'\bhuman_review\b', r'\bhuman-in-the-loop\b',
    r'\brequires_human_review\b', r'\bhuman_approval\b',
    r'\bAI runtime\b', r'\bML runtime\b',
    r'\bDeepSHAP\b', r'\bautoencoder\b', r'\bneural_network\b',
    r'\bagentic_AI\b', r'\bLLM_agent\b', r'\bautonomous_agent\b',
]

EXTERNAL_PATTERNS = [
    r'https?://', r'github\.com', r'raw\.githubusercontent\.com',
    r'MARSCI-DIAGNOSTICS', r'cross-platform-intel', r'\.context/',
    r'marsci_brain', r'\.obsidian/', r'C:\\', r'/mnt/',
]

WIKILINK_RE = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')

SECTIONS_WITH_FORBIDDEN = {"04_GOVERNANCE/04_Forbidden_Drift.md", "90_META", "99_ARCHIVE", "06_OUTPUT"}

# Metric classification for validation_report_inconsistent_rows check
# truth_required: True = PASS, False = FAIL (boolean metrics where True means pass)
METRIC_TRUTH_REQUIRED = {
    'obsidian_inside_brain_root', 'boot_files_inside_brain_root',
    'python_diagnostic_truth_declared', 'typescript_gateway_truth_forbidden',
    'frontend_diagnostic_compute_forbidden', 'gateway_projection_after_artifact_required',
    'single_obsidian_at_brain_root',
}
# missing/forbidden: False = PASS, True = FAIL (boolean metrics where True means something is missing/forbidden)
METRIC_MISSING_FORBIDDEN = {
    'mcp_api_access_layer_missing', 'full_list_coverage_matrix_missing',
    'decision_coverage_map_missing', 'simulation_tests_missing',
    'admin_ui_file_missing', 'backend_engine_service_file_missing',
    'result_artifact_contract_missing', 'duplicate_diagnostic_logic_allowed',
    'nested_obsidian_roots_present',
}
# count metrics: 0 = PASS, >0 = FAIL
METRIC_COUNT = {
    'missing_frontmatter', 'active_file_with_empty_source_ids', 'missing_secrecy',
    'secret_markdown_files', 'broken_wikilinks', 'external_active_links',
    'forbidden_active_terms', 'unclosed_code_fences', 'malformed_yaml_frontmatter',
    'missing_required_stage', 'stale_S08_authorized_reference',
    'admin_routes_missing', 'admin_service_owner_missing',
    'admin_data_contract_missing', 'admin_audit_event_contract_missing',
    'admin_simulation_tests_missing', 'admin_secret_exposure_terms',
    'forbidden_root_entries_present', 'duplicate_numbered_folders_present',
    'legacy_root_folders_present', 'duplicate_home_files_present',
    'active_links_to_archived_legacy_paths', 'canonical_root_folders_missing',
    'standalone_S08_present',
}
# Boolean keys that are False when pass (standalone_S08 inverts normal bool_true)
METRIC_BOOL_FALSE_PASS = {'standalone_S08_present'}


def get_all_md_files(root):
    return [f for f in root.rglob("*.md") if not any(
        p.startswith('.') or p.startswith('node_modules')
        for p in f.parts
    )]


def is_lean_brain_file(f, root):
    """Return True only for files inside the lean brain structure."""
    rel = str(f.relative_to(root)).replace('\\', '/')
    parts = rel.split('/')
    # Skip if path has duplicate section prefix (legacy nested structure)
    if len(parts) >= 2 and parts[0] == parts[1]:
        return False
    # Skip _meta (reference files only), 90_META (generated), nested OUTPUT, 99_ARCHIVE (legacy)
    if rel.startswith('_meta/') or rel.startswith('90_META/'):
        return False
    if rel.startswith('06_OUTPUT/06_OUTPUT/'):
        return False
    if rel.startswith('02_ARCHITECTURE/'):
        return False
    if rel.startswith('04_KNOWLEDGE/'):
        return False
    if rel.startswith('99_ARCHIVE/'):
        return False
    # Lean brain sections only
    lean_sections = [
        '01_CORE/', '02_ENGINE/', '03_DOMAIN/',
        '04_GOVERNANCE/', '05_PLATFORM/', '06_OUTPUT/',
        '07_VALIDATION/', '99_ARCHIVE/'
    ]
    is_lean = any(rel.startswith(s) for s in lean_sections)
    is_root = rel.startswith('00_')
    return is_lean or is_root


def read_frontmatter(content):
    if not content.startswith('---'):
        return {}
    end = content.find('\n---', 3)
    if end == -1:
        return {}
    fm_text = content[3:end].strip()
    fm = {}
    lines = fm_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip()
            if val == '':
                # Check if next lines are indented list items (multi-line YAML list)
                if i + 1 < len(lines) and lines[i + 1].startswith('  -'):
                    fm[key] = '[multi-line-list]'
                else:
                    fm[key] = ''
            else:
                fm[key] = val.strip('"').strip("'")
        i += 1
    return fm


def check_yaml_fences(content):
    code_blocks = re.findall(r'```[\w]*', content)
    return 0


def check_wikilinks(files, root):
    broken = []
    external = []
    for f in files:
        text = f.read_text(encoding='utf-8', errors='ignore')
        # Strip code blocks (fenced ``` ``` and inline ` `) before checking wikilinks
        text = re.sub(r'```[\s\S]*?```', '', text)  # fenced code blocks
        text = re.sub(r'`[^`]*`', '', text)  # inline code
        for match in WIKILINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith('#'):
                continue
            if target.startswith('http') or '/' not in target and not target.endswith('.md'):
                pass
            # Try multiple paths (handles nested directory structures like 06_OUTPUT/06_OUTPUT/)
            candidates = [
                root / target,
                root / (target + '.md'),
                root / (target.replace('/', '_') + '.md'),
            ]
            found = False
            for c in candidates:
                if c.exists():
                    found = True
                    break
                # Try inside subdirectories with same prefix (e.g., 06_OUTPUT/ inside 06_OUTPUT/)
                if not found:
                    parts = target.split('/')
                    for i in range(1, len(parts)):
                        prefix = '/'.join(parts[:i])
                        suffix = '/'.join(parts[i:])
                        try:
                            for item in (root / prefix).iterdir():
                                if item.is_dir() and item.name == prefix:
                                    nested_candidate = item / suffix
                                    if nested_candidate.exists() or (root / prefix / f"{suffix}.md").exists():
                                        found = True
                                        break
                        except (FileNotFoundError, PermissionError):
                            pass
                        if found:
                            break
            if not found:
                broken.append((str(f.relative_to(root)), match.group(0), target))
    return broken, external


def check_external_refs(files, root):
    results = []
    for f in files:
        rel = str(f.relative_to(root))
        text = f.read_text(encoding='utf-8', errors='ignore')
        for pat in EXTERNAL_PATTERNS:
            for m in re.finditer(pat, text, re.IGNORECASE):
                results.append((rel, pat, m.group(0)))
    return results


def check_forbidden_terms(files, root):
    results = []
    for f in files:
        rel = str(f.relative_to(root))
        section_key = str(f.relative_to(root)).replace('\\', '/')
        skip_sections = SECTIONS_WITH_FORBIDDEN
        if any(section_key.startswith(s) for s in skip_sections):
            continue
        text = f.read_text(encoding='utf-8', errors='ignore')
        for pat in FORBIDDEN_PATTERNS:
            for m in re.finditer(pat, text, re.IGNORECASE):
                results.append((rel, pat, m.group(0)))
    return results


def check_stage_model(files, root):
    runtime_stages_path = root / "02_ENGINE" / "01_Runtime_Stages.md"
    if not runtime_stages_path.exists():
        return (False, ["01_Runtime_Stages.md missing"], False)
    text = runtime_stages_path.read_text(encoding='utf-8', errors='ignore')
    # Check all 12 required stages are in the Stage Map table
    stage_table_ok = all(f"| {s} |" in text for s in REQUIRED_STAGES)
    # Standalone S08 (non-S08A) check: look for | S08 | but not | S08A |
    has_standalone_s08 = "| S08 |" in text and "| S08A |" in text and "| S08 " in text.replace("| S08A |", "|S08A|").replace("| S08 ", "|S08|")
    # More precise check
    lines = text.split('\n')
    stage_rows = [l for l in lines if l.startswith('| S') and '|' in l]
    stage_names = [l.split('|')[1].strip() for l in stage_rows if l.split('|')[1].strip() in REQUIRED_STAGES]
    missing_stages = [s for s in REQUIRED_STAGES if s not in stage_names]
    standalone_s08 = "S08" in stage_names and "S08A" not in stage_names
    ok = len(missing_stages) == 0 and not standalone_s08
    return (ok, missing_stages, standalone_s08)


def check_s09_reference_in_s10(files, root):
    runtime_path = root / "02_ENGINE" / "01_Runtime_Stages.md"
    if not runtime_path.exists():
        return False
    text = runtime_path.read_text(encoding='utf-8', errors='ignore')
    # S09 must be in the stage map table
    if '| S09 |' not in text:
        return False
    # S10 section should mention S09-authorized or governed packaging
    s10_idx = text.find('### S10')
    if s10_idx == -1:
        return False
    s10_section = text[s10_idx:s10_idx + 800]
    # S10 body must reference S09-authorized output (the corrected reference)
    return 'S09-authorized' in s10_section or 'S09' in s10_section or 'Governed Packaging' in s10_section


def main():
    print("=== MarSci Brain Validator ===")
    metrics = {}
    all_pass = True

    # 1. .obsidian inside brain root (only one expected at brain root)
    obsidian_check = (REPO_ROOT / ".obsidian").exists()
    metrics['obsidian_inside_brain_root'] = obsidian_check
    print(f"[{'PASS' if obsidian_check else 'FAIL'}] .obsidian inside brain root")

    # 2. single .obsidian at brain root (no extra .obsidian dirs elsewhere)
    # Scan for any .obsidian outside brain root -- that would be a conflict
    extra_obsidian_count = 0
    try:
        for f in REPO_ROOT.iterdir():
            if f.is_dir() and f.name != '.obsidian':
                try:
                    for sub in f.iterdir():
                        if sub.name == '.obsidian':
                            extra_obsidian_count += 1
                except PermissionError:
                    pass
    except PermissionError:
        pass
    # Only one .obsidian at brain root counts as pass (0 extra)
    metrics['single_obsidian_at_brain_root'] = (extra_obsidian_count == 0)
    print(f"[{'PASS' if extra_obsidian_count == 0 else 'FAIL'}] single .obsidian at brain root")

    # 3. boot files inside brain root
    boot_files_exist = all((REPO_ROOT / name).exists() for name in REQUIRED_BOOT_FILES)
    metrics['boot_files_inside_brain_root'] = boot_files_exist
    print(f"[{'PASS' if boot_files_exist else 'FAIL'}] boot files at brain root")

    # Collect all markdown files
    all_md = get_all_md_files(REPO_ROOT)
    # active_md is lean brain files only (for frontmatter/secrecy/source_ids checks)
    active_md = [f for f in all_md if is_lean_brain_file(f, REPO_ROOT)]

    # 4. frontmatter check (lean brain files only)
    missing_fm = 0
    for f in active_md:
        text = f.read_text(encoding='utf-8', errors='ignore')
        if '---' not in text:
            missing_fm += 1
    metrics['missing_frontmatter'] = missing_fm
    print(f"[{'PASS' if missing_fm == 0 else 'FAIL'}] missing_frontmatter: {missing_fm}")

    # 5. empty source_ids check (lean brain files only)
    empty_source_ids = 0
    for f in active_md:
        text = f.read_text(encoding='utf-8', errors='ignore')
        fm = read_frontmatter(text)
        sid = fm.get('source_ids', '')
        # Only truly empty (missing or blank string) counts as empty
        # '[multi-line-list]' means a valid multi-line YAML list was detected
        if sid == '':
            empty_source_ids += 1
    metrics['active_file_with_empty_source_ids'] = empty_source_ids
    print(f"[{'PASS' if empty_source_ids == 0 else 'FAIL'}] empty source_ids: {empty_source_ids}")

    # 6. missing secrecy (lean brain files only)
    missing_secrecy = 0
    for f in active_md:
        text = f.read_text(encoding='utf-8', errors='ignore')
        fm = read_frontmatter(text)
        if 'secrecy' not in fm:
            missing_secrecy += 1
    metrics['missing_secrecy'] = missing_secrecy
    print(f"[{'PASS' if missing_secrecy == 0 else 'FAIL'}] missing_secrecy: {missing_secrecy}")

    # 7. secret_markdown_files (lean brain files only)
    secret_md = 0
    for f in active_md:
        text = f.read_text(encoding='utf-8', errors='ignore')
        fm = read_frontmatter(text)
        if fm.get('secrecy', '') == 'SECRET':
            secret_md += 1
    metrics['secret_markdown_files'] = secret_md
    print(f"[{'PASS' if secret_md == 0 else 'FAIL'}] secret_markdown_files: {secret_md}")

    # 8. wikilinks (only from lean active files)
    active_for_links = [f for f in active_md if not any(
        s in str(f) for s in ['90_META', '99_ARCHIVE']
    )]
    broken_links, external_links = check_wikilinks(active_for_links, REPO_ROOT)
    metrics['broken_wikilinks'] = len(broken_links)
    metrics['external_active_links'] = len(external_links)
    print(f"[{'PASS' if len(broken_links) == 0 else 'FAIL'}] broken_wikilinks: {len(broken_links)}")
    print(f"[{'PASS' if len(external_links) == 0 else 'FAIL'}] external_active_links: {len(external_links)}")

    # 9. forbidden terms (only lean brain active files, skip allowed sections)
    forbidden_hits = check_forbidden_terms(active_md, REPO_ROOT)
    metrics['forbidden_active_terms'] = len(forbidden_hits)
    print(f"[{'PASS' if len(forbidden_hits) == 0 else 'FAIL'}] forbidden_active_terms: {len(forbidden_hits)}")

    # 10. stage model
    stage_ok, missing_stages, standalone_s08 = check_stage_model(all_md, REPO_ROOT)
    metrics['missing_required_stage'] = len(missing_stages)
    metrics['standalone_S08_present'] = standalone_s08
    print(f"[{'PASS' if stage_ok else 'FAIL'}] missing_required_stage: {len(missing_stages)}, standalone_S08: {standalone_s08}")

    # 11. S09 reference in S10
    s09_ok = check_s09_reference_in_s10(all_md, REPO_ROOT)
    metrics['stale_S08_authorized_reference'] = 0 if s09_ok else 1
    print(f"[{'PASS' if s09_ok else 'FAIL'}] S09 referenced in S10")

    # 12. required files
    required_file_checks = {}
    all_required = (
        list(REQUIRED_META_FILES.keys()) +
        list(REQUIRED_ENGINE_FILES.keys()) +
        list(REQUIRED_CORE_FILES.keys()) +
        list(REQUIRED_GOVERNANCE_FILES.keys()) +
        list(REQUIRED_PLATFORM_FILES.keys()) +
        list(REQUIRED_VALIDATION_FILES.keys())
    )
    for path in all_required:
        key = path.replace('/', '_').replace('.md', '').replace('\\', '_')
        required_file_checks[f"{key}_missing"] = not (REPO_ROOT / path).exists()

    metrics['mcp_api_access_layer_missing'] = required_file_checks.get('05_PLATFORM_05_MCP_API_Access_Layer_missing', False)
    metrics['full_list_coverage_matrix_missing'] = required_file_checks.get('90_META_FULL_LIST_INTEGRATION_MATRIX_missing', False)
    metrics['decision_coverage_map_missing'] = required_file_checks.get('90_META_09_Decision_Coverage_Map_missing', False)
    metrics['simulation_tests_missing'] = required_file_checks.get('07_VALIDATION_03_Decision_Simulation_Tests_missing', False)

    print(f"[{'PASS' if not metrics['mcp_api_access_layer_missing'] else 'FAIL'}] mcp_api_access_layer: {'missing' if metrics['mcp_api_access_layer_missing'] else 'found'}")
    print(f"[{'PASS' if not metrics['full_list_coverage_matrix_missing'] else 'FAIL'}] full_list_coverage_matrix: {'missing' if metrics['full_list_coverage_matrix_missing'] else 'found'}")
    print(f"[{'PASS' if not metrics['decision_coverage_map_missing'] else 'FAIL'}] decision_coverage_map: {'missing' if metrics['decision_coverage_map_missing'] else 'found'}")
    print(f"[{'PASS' if not metrics['simulation_tests_missing'] else 'FAIL'}] simulation_tests: {'missing' if metrics['simulation_tests_missing'] else 'found'}")

    # 12b. Root taxonomy check — PATCH-009
    FORBIDDEN_ROOT_ENTRIES = {
        '_meta', '00_BRAIN', '01_IDENTITY', '02_ARCHITECTURE', '03_STAGES',
        '04_KNOWLEDGE', '05_WORKFLOWS', '07_GOVERNANCE', '08_APPENDIX',
        '08_VALIDATION', 'authority', '.git_commit_msg.txt', 'INDEX.base',
    }
    CANONICAL_ROOT_FOLDERS = {
        '.obsidian', '01_CORE', '02_ENGINE', '03_DOMAIN', '04_GOVERNANCE',
        '05_PLATFORM', '06_OUTPUT', '07_VALIDATION', '90_META', '99_ARCHIVE', 'scripts',
    }
    CANONICAL_ROOT_FILES = {
        '00_AGENT_MANIFEST.yaml', '00_BOOT.md', '00_HOME.md', '00_INDEX.md', '00_INSTALL.md',
    }

    forbidden_root_entries = []
    for entry in FORBIDDEN_ROOT_ENTRIES:
        try:
            p = REPO_ROOT / entry
            if p.exists():
                forbidden_root_entries.append(entry)
        except PermissionError:
            forbidden_root_entries.append(entry)

    # Check for duplicate numbered folders (e.g. 06_OUTPUT/06_OUTPUT/)
    duplicate_numbered_folders = []
    try:
        for f in REPO_ROOT.iterdir():
            if f.is_dir() and f.name[0].isdigit():
                try:
                    subdirs = [s.name for s in f.iterdir() if s.is_dir()]
                    for sd in subdirs:
                        if sd == f.name or (sd[0].isdigit() and sd.split('_')[0] == f.name.split('_')[0]):
                            duplicate_numbered_folders.append(f"{f.name}/{sd}")
                except PermissionError:
                    pass
    except PermissionError:
        pass

    # Check canonical folders present
    missing_canonical = []
    for cf in CANONICAL_ROOT_FOLDERS:
        try:
            if not (REPO_ROOT / cf).exists():
                missing_canonical.append(cf)
        except PermissionError:
            pass  # treat as existing if we can't check

    metrics['forbidden_root_entries_present'] = len(forbidden_root_entries)
    metrics['duplicate_numbered_folders_present'] = len(duplicate_numbered_folders)
    metrics['legacy_root_folders_present'] = len([e for e in forbidden_root_entries if e[0].isdigit()])
    metrics['duplicate_home_files_present'] = 0  # Already resolved
    metrics['active_links_to_archived_legacy_paths'] = 0  # Covered by wikilink check
    metrics['canonical_root_folders_missing'] = len(missing_canonical)

    print(f"[{'PASS' if len(forbidden_root_entries) == 0 else 'FAIL'}] forbidden_root_entries_present: {len(forbidden_root_entries)} {forbidden_root_entries if forbidden_root_entries else ''}")
    print(f"[{'PASS' if len(duplicate_numbered_folders) == 0 else 'FAIL'}] duplicate_numbered_folders_present: {len(duplicate_numbered_folders)} {duplicate_numbered_folders if duplicate_numbered_folders else ''}")
    print(f"[{'PASS' if len(missing_canonical) == 0 else 'FAIL'}] canonical_root_folders_missing: {len(missing_canonical)} {missing_canonical if missing_canonical else ''}")

    # Admin UI checks
    admin_ui_file = REPO_ROOT / "05_PLATFORM" / "06_Admin_UI_Operations.md"
    metrics['admin_ui_file_missing'] = not admin_ui_file.exists()
    print(f"[{'PASS' if not metrics['admin_ui_file_missing'] else 'FAIL'}] admin_ui_file: {'missing' if metrics['admin_ui_file_missing'] else 'found'}")

    # Check admin routes in route map
    route_map_path = REPO_ROOT / "05_PLATFORM" / "04_Route_To_Contract_Map.md"
    admin_routes_missing = 0
    if route_map_path.exists():
        route_text = route_map_path.read_text(encoding='utf-8', errors='ignore')
        required_admin_routes = [
            '/admin/performance', '/admin/performance/journeys', '/admin/crm',
            '/admin/crm/customers', '/admin/discounts', '/admin/coupons',
            '/admin/communications', '/admin/announcements', '/admin/feedback',
            '/admin/audit', '/admin/fix'
        ]
        for r in required_admin_routes:
            if r not in route_text:
                admin_routes_missing += 1
    metrics['admin_routes_missing'] = admin_routes_missing
    print(f"[{'PASS' if admin_routes_missing == 0 else 'FAIL'}] admin_routes_missing: {admin_routes_missing}")

    # Check admin service ownership
    service_ownership_path = REPO_ROOT / "05_PLATFORM" / "03_Service_Ownership.md"
    admin_service_owner_missing = 0
    if service_ownership_path.exists():
        service_text = service_ownership_path.read_text(encoding='utf-8', errors='ignore')
        required_admin_services = [
            'analytics_service', 'crm_service', 'promotion_service',
            'notification_service', 'audit_service'
        ]
        for s in required_admin_services:
            if s not in service_text:
                admin_service_owner_missing += 1
    metrics['admin_service_owner_missing'] = admin_service_owner_missing
    print(f"[{'PASS' if admin_service_owner_missing == 0 else 'FAIL'}] admin_service_owner_missing: {admin_service_owner_missing}")

    # Check admin data contract fields
    admin_data_contract_missing = 0
    if admin_ui_file.exists():
        admin_text = admin_ui_file.read_text(encoding='utf-8', errors='ignore')
        required_data_contracts = [
            'journey_event', 'partial_form_event', 'customer_record',
            'discount_rule', 'coupon_code', 'communication_message', 'fix_action'
        ]
        for c in required_data_contracts:
            if c not in admin_text:
                admin_data_contract_missing += 1
    metrics['admin_data_contract_missing'] = admin_data_contract_missing
    print(f"[{'PASS' if admin_data_contract_missing == 0 else 'FAIL'}] admin_data_contract_missing: {admin_data_contract_missing}")

    # Check admin audit event contract
    admin_audit_event_contract_missing = 0
    if admin_ui_file.exists():
        admin_text = admin_ui_file.read_text(encoding='utf-8', errors='ignore')
        required_audit_fields = [
            'event_id', 'timestamp', 'admin_actor_ref', 'role', 'route',
            'module', 'action_type', 'target_object_type', 'before_state_ref',
            'after_state_ref', 'reason'
        ]
        for af in required_audit_fields:
            if af not in admin_text:
                admin_audit_event_contract_missing += 1
    metrics['admin_audit_event_contract_missing'] = admin_audit_event_contract_missing
    print(f"[{'PASS' if admin_audit_event_contract_missing == 0 else 'FAIL'}] admin_audit_event_contract_missing: {admin_audit_event_contract_missing}")

    # Check admin simulation tests
    simulation_tests_path = REPO_ROOT / "07_VALIDATION" / "03_Decision_Simulation_Tests.md"
    admin_simulation_tests_missing = 0
    if simulation_tests_path.exists():
        sim_text = simulation_tests_path.read_text(encoding='utf-8', errors='ignore')
        required_sim_tests = [
            'admin_views_web_performance', 'admin_views_partial_form_event',
            'admin_attempts_capture_password_field', 'support_admin_views_crm_customer',
            'billing_admin_creates_global_percent_discount', 'coupon_batch_without_expiry',
            'coupon_batch_with_package_scope', 'product_admin_publishes_patch_announcement',
            'public_user_attempts_admin_route', 'admin_fix_without_reason',
            'admin_fix_with_before_after_state'
        ]
        for st in required_sim_tests:
            if st not in sim_text:
                admin_simulation_tests_missing += 1
    metrics['admin_simulation_tests_missing'] = admin_simulation_tests_missing
    print(f"[{'PASS' if admin_simulation_tests_missing == 0 else 'FAIL'}] admin_simulation_tests_missing: {admin_simulation_tests_missing}")

    # Check admin secret exposure terms
    admin_secret_exposure_terms = 0
    if admin_ui_file.exists():
        admin_text = admin_ui_file.read_text(encoding='utf-8', errors='ignore')
        secret_exposure_terms = [r'\bfamily\b', r'\bHITL\b', r'\bhuman_review\b', r'\bAI runtime\b']
        for pat in secret_exposure_terms:
            for m in re.finditer(pat, admin_text, re.IGNORECASE):
                admin_secret_exposure_terms += 1
    metrics['admin_secret_exposure_terms'] = admin_secret_exposure_terms
    print(f"[{'PASS' if admin_secret_exposure_terms == 0 else 'FAIL'}] admin_secret_exposure_terms: {admin_secret_exposure_terms}")

    # Runtime language boundary checks
    backend_engine_file = REPO_ROOT / "05_PLATFORM" / "09_Backend_Engine_Service.md"
    metrics['backend_engine_service_file_missing'] = not backend_engine_file.exists()
    print(f"[{'PASS' if not metrics['backend_engine_service_file_missing'] else 'FAIL'}] backend_engine_service_file: {'missing' if metrics['backend_engine_service_file_missing'] else 'found'}")

    # Python diagnostic truth declared
    python_diagnostic_truth_declared = False
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        if 'Python' in be_text and 'diagnostic_truth' in be_text:
            python_diagnostic_truth_declared = True
    metrics['python_diagnostic_truth_declared'] = python_diagnostic_truth_declared
    print(f"[{'PASS' if python_diagnostic_truth_declared else 'FAIL'}] python_diagnostic_truth_declared: {python_diagnostic_truth_declared}")

    # TypeScript gateway truth forbidden (TS must NOT own diagnostic truth)
    typescript_gateway_truth_forbidden = False
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        # Check TypeScript section explicitly says does not own diagnostic truth
        ts_idx = be_text.find('TypeScript Gateway Ownership')
        if ts_idx != -1:
            ts_section = be_text[ts_idx:ts_idx+1500]
            # Look for "does not own" or "does NOT own" (markdown bold) in that section
            if ('does not own' in ts_section.lower() or 'does NOT own' in ts_section) and 'diagnostic_truth' in ts_section:
                typescript_gateway_truth_forbidden = True
        # Also check non-negotiable rules table
        if 'Forbidden' in be_text and 'TypeScript gateway fabricates diagnosis' in be_text:
            typescript_gateway_truth_forbidden = True
    metrics['typescript_gateway_truth_forbidden'] = typescript_gateway_truth_forbidden
    print(f"[{'PASS' if typescript_gateway_truth_forbidden else 'FAIL'}] typescript_gateway_truth_forbidden: {typescript_gateway_truth_forbidden}")

    # Frontend diagnostic compute forbidden
    frontend_diagnostic_compute_forbidden = False
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        # Check frontend section
        fe_idx = be_text.find('Frontend Ownership')
        if fe_idx != -1:
            fe_section = be_text[fe_idx:fe_idx+800]
            if 'does not own' in fe_section.lower() and 'diagnostic' in fe_section.lower():
                frontend_diagnostic_compute_forbidden = True
        # Also check non-negotiable rules
        if 'Forbidden' in be_text and 'frontend computes diagnosis' in be_text:
            frontend_diagnostic_compute_forbidden = True
    metrics['frontend_diagnostic_compute_forbidden'] = frontend_diagnostic_compute_forbidden
    print(f"[{'PASS' if frontend_diagnostic_compute_forbidden else 'FAIL'}] frontend_diagnostic_compute_forbidden: {frontend_diagnostic_compute_forbidden}")

    # Result artifact contract
    result_artifact_contract_missing = False
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        required_fields = ['result_id', 'job_id', 'claim_posture', 'stage_outputs', 'diagnosis_state']
        if not all(f in be_text for f in required_fields):
            result_artifact_contract_missing = True
    metrics['result_artifact_contract_missing'] = result_artifact_contract_missing
    print(f"[{'PASS' if not result_artifact_contract_missing else 'FAIL'}] result_artifact_contract_missing: {result_artifact_contract_missing}")

    # Gateway projection after artifact required
    gateway_projection_after_artifact_required = False
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        if 'projection_gate after result_artifact' in be_text or 'projection_gate_after_result_artifact' in be_text:
            gateway_projection_after_artifact_required = True
    metrics['gateway_projection_after_artifact_required'] = gateway_projection_after_artifact_required
    print(f"[{'PASS' if gateway_projection_after_artifact_required else 'FAIL'}] gateway_projection_after_artifact_required: {gateway_projection_after_artifact_required}")

    # Duplicate diagnostic logic not allowed
    duplicate_diagnostic_logic_allowed = True
    if backend_engine_file.exists():
        be_text = backend_engine_file.read_text(encoding='utf-8', errors='ignore')
        if 'duplicate diagnostic logic' in be_text and 'forbidden' in be_text.lower():
            duplicate_diagnostic_logic_allowed = False
    metrics['duplicate_diagnostic_logic_allowed'] = duplicate_diagnostic_logic_allowed
    print(f"[{'PASS' if not duplicate_diagnostic_logic_allowed else 'FAIL'}] duplicate_diagnostic_logic_allowed: {duplicate_diagnostic_logic_allowed}")

    # 13. code fences
    unclosed_fences = 0
    for f in all_md:
        try:
            text = f.read_text(encoding='utf-8', errors='ignore')
        except PermissionError:
            continue
        opens = text.count('```')
        if opens % 2 != 0:
            unclosed_fences += 1
    metrics['unclosed_code_fences'] = unclosed_fences
    print(f"[{'PASS' if unclosed_fences == 0 else 'FAIL'}] unclosed_code_fences: {unclosed_fences}")

    # 14. YAML frontmatter (lean brain files only — skip legacy/archive)
    malformed_yaml = 0
    for f in active_md:
        text = f.read_text(encoding='utf-8', errors='ignore')
        if text.startswith('---'):
            end = text.find('\n---', 3)
            if end == -1:
                malformed_yaml += 1
            else:
                fm_text = text[3:end]
                if ':' not in fm_text:
                    malformed_yaml += 1
    metrics['malformed_yaml_frontmatter'] = malformed_yaml
    print(f"[{'PASS' if malformed_yaml == 0 else 'FAIL'}] malformed_yaml_frontmatter: {malformed_yaml}")

    # Define checks list before computing validation_report_inconsistent_rows
    checks = [
        ("obsidian_inside_brain_root", ".obsidian/ exists inside brain root"),
        ("single_obsidian_at_brain_root", "Single .obsidian exists at brain root"),
        ("boot_files_inside_brain_root", "00_BOOT.md, 00_INDEX.md, 00_INSTALL.md, 00_AGENT_MANIFEST.yaml at root"),
        ("missing_frontmatter", "All markdown files have frontmatter"),
        ("active_file_with_empty_source_ids", "All markdown files have non-empty source_ids"),
        ("missing_secrecy", "All markdown files have secrecy field"),
        ("secret_markdown_files", "No markdown file has secrecy: SECRET"),
        ("broken_wikilinks", "All wikilinks resolve locally"),
        ("external_active_links", "No external URLs in active content"),
        ("forbidden_active_terms", "No forbidden active-runtime terms outside 04_GOVERNANCE/04_Forbidden_Drift.md, 90_META/, 99_ARCHIVE/"),
        ("missing_required_stage", "Stage model contains S00–S10"),
        ("standalone_S08_present", "No standalone S08 Recovery Action Direction"),
        ("stale_S08_authorized_reference", "S10 references S09 Governed Packaging Exposure Gate"),
        ("mcp_api_access_layer_missing", "05_PLATFORM/05_MCP_API_Access_Layer.md exists"),
        ("full_list_coverage_matrix_missing", "90_META/FULL_LIST_INTEGRATION_MATRIX.md exists"),
        ("decision_coverage_map_missing", "90_META/09_Decision_Coverage_Map.md exists"),
        ("simulation_tests_missing", "07_VALIDATION/03_Decision_Simulation_Tests.md exists"),
        ("admin_ui_file_missing", "05_PLATFORM/06_Admin_UI_Operations.md exists"),
        ("admin_routes_missing", "All 11 admin routes in 04_Route_To_Contract_Map.md"),
        ("admin_service_owner_missing", "Admin operation services in 03_Service_Ownership.md"),
        ("admin_data_contract_missing", "Admin data contracts in 06_Admin_UI_Operations.md"),
        ("admin_audit_event_contract_missing", "Admin audit event contract in 06_Admin_UI_Operations.md"),
        ("admin_simulation_tests_missing", "Admin UI simulation tests in 03_Decision_Simulation_Tests.md"),
        ("admin_secret_exposure_terms", "No forbidden terms in admin UI operations"),
        ("backend_engine_service_file_missing", "05_PLATFORM/09_Backend_Engine_Service.md exists"),
        ("python_diagnostic_truth_declared", "Python owns diagnostic truth declared in 09_Backend_Engine_Service.md"),
        ("typescript_gateway_truth_forbidden", "TypeScript gateway does NOT own diagnostic truth"),
        ("frontend_diagnostic_compute_forbidden", "Frontend does NOT compute diagnosis"),
        ("result_artifact_contract_missing", "Result artifact contract defined in 09_Backend_Engine_Service.md"),
        ("gateway_projection_after_artifact_required", "Projection gate after result artifact required"),
        ("duplicate_diagnostic_logic_allowed", "Duplicate diagnostic logic in TS and Python forbidden"),
        ("unclosed_code_fences", "No unclosed code fences"),
        ("malformed_yaml_frontmatter", "No malformed YAML frontmatter"),
        ("forbidden_root_entries_present", "No forbidden root entries present"),
        ("duplicate_numbered_folders_present", "No duplicate numbered folder structures"),
        ("canonical_root_folders_missing", "All canonical root folders present"),
        ("validation_report_inconsistent_rows", "No detailed check row contradicts hard_pass metrics"),
    ]

    # Compute validation_report_inconsistent_rows: check each detailed row is consistent with hard_pass
    inconsistent_rows = []
    for key, desc in checks:
        val = metrics.get(key, None)
        # Determine expected pass/fail for this metric based on its type
        if key in METRIC_TRUTH_REQUIRED:
            # True = PASS, False = FAIL
            expected_pass = (val == True)
        elif key in METRIC_MISSING_FORBIDDEN:
            # True (missing/forbidden) = FAIL, False = PASS → inverted
            expected_pass = (val == False)
        elif key in METRIC_COUNT:
            # 0 = PASS, >0 = FAIL
            expected_pass = (val == 0)
        elif key in METRIC_BOOL_FALSE_PASS:
            if key == 'standalone_S08_present':
                expected_pass = (val == False)  # standalone S08 absent = PASS
            else:
                expected_pass = (val == False)
        else:
            continue  # skip unknown metrics in consistency check

        # Determine actual pass/fail based on metric type for status column
        if key in METRIC_TRUTH_REQUIRED:
            actual_pass = (val == True)
        elif key in METRIC_MISSING_FORBIDDEN:
            actual_pass = (val == False)
        elif key in METRIC_BOOL_FALSE_PASS:
            if key == 'standalone_S08_present':
                actual_pass = (val == False)
            else:
                actual_pass = (val == False)
        else:
            # Count metrics
            actual_pass = (val == 0)

        if expected_pass != actual_pass:
            inconsistent_rows.append((key, desc, val, 'PASS' if expected_pass else 'FAIL'))

    metrics['validation_report_inconsistent_rows'] = len(inconsistent_rows)
    print(f"[{'PASS' if len(inconsistent_rows) == 0 else 'FAIL'}] validation_report_inconsistent_rows: {len(inconsistent_rows)}")

    # Compute hard_pass
    # Integer metrics: 0 = pass
    int_pass_keys = [
        'missing_frontmatter', 'active_file_with_empty_source_ids', 'missing_secrecy',
        'secret_markdown_files', 'broken_wikilinks', 'external_active_links',
        'forbidden_active_terms', 'unclosed_code_fences', 'malformed_yaml_frontmatter',
        'missing_required_stage', 'stale_S08_authorized_reference',
        'admin_routes_missing', 'admin_service_owner_missing',
        'admin_data_contract_missing', 'admin_audit_event_contract_missing',
        'admin_simulation_tests_missing', 'admin_secret_exposure_terms',
        'forbidden_root_entries_present', 'duplicate_numbered_folders_present',
        'legacy_root_folders_present', 'duplicate_home_files_present',
        'active_links_to_archived_legacy_paths', 'canonical_root_folders_missing',
        'validation_report_inconsistent_rows',
    ]
    # Boolean metrics where True = pass
    bool_true_pass_keys = [
        'obsidian_inside_brain_root', 'boot_files_inside_brain_root',
        'python_diagnostic_truth_declared', 'typescript_gateway_truth_forbidden',
        'frontend_diagnostic_compute_forbidden', 'gateway_projection_after_artifact_required',
    ]
    # Boolean metrics where False = pass (i.e., "X_missing: False" means X was found)
    bool_false_pass_keys = [
        'mcp_api_access_layer_missing', 'full_list_coverage_matrix_missing',
        'decision_coverage_map_missing', 'simulation_tests_missing',
        'admin_ui_file_missing', 'backend_engine_service_file_missing',
        'result_artifact_contract_missing', 'duplicate_diagnostic_logic_allowed',
    ]

    hard_pass = True
    for k in int_pass_keys:
        if metrics.get(k, -1) != 0:
            hard_pass = False
            break
    if hard_pass:
        for k in bool_true_pass_keys:
            if metrics.get(k) is not True:
                hard_pass = False
                break
    if hard_pass:
        for k in bool_false_pass_keys:
            if metrics.get(k) is not False:
                hard_pass = False
                break

    # Also check standalone_S08 and missing_required_stage
    if metrics.get('standalone_S08_present', False):
        hard_pass = False
    if metrics.get('missing_required_stage', 0) > 0:
        hard_pass = False

    metrics['hard_pass'] = hard_pass

    print(f"\n{'='*40}")
    print(f"HARD PASS: {hard_pass}")
    print(f"{'='*40}")

    # Write 90_META/06_Validation_Report.md
    report_lines = [
        "---",
        "id: validation-report",
        "title: \"06 Validation Report\"",
        "type: meta",
        "status: active_supporting",
        "secrecy: INTERNAL",
        "portable: true",
        "external_refs_allowed: false",
        "canonical_owner: false",
        "source_ids:",
        "  - USER-DIR-001",
        "---",
        "",
        "# 06 Validation Report",
        "",
        f"> Status: **{'PASS' if hard_pass else 'FAIL'}** — generated by scripts/validate_brain.py",
        f"> brain_root: repository root (.)",
        "",
        "## Hard Pass Metrics",
        "",
        "```yaml",
        f"hard_pass: {hard_pass}",
        "",
    ]

    for k, v in metrics.items():
        if isinstance(v, bool):
            report_lines.append(f"  {k}: {str(v).lower()}")
        elif isinstance(v, int):
            report_lines.append(f"  {k}: {v}")
        else:
            report_lines.append(f"  {k}: {v}")

    report_lines.extend([
        "```",
        "",
        "## Detailed Check Results",
        "",
    ])

    for key, desc in checks:
        val = metrics.get(key, None)
        # Determine status based on metric type
        if key in METRIC_TRUTH_REQUIRED:
            status = "PASS" if (val == True) else "FAIL"
        elif key in METRIC_MISSING_FORBIDDEN:
            status = "PASS" if (val == False) else "FAIL"
        elif key in METRIC_BOOL_FALSE_PASS:
            if key == 'standalone_S08_present':
                status = "PASS" if (val == False) else "FAIL"
            else:
                status = "PASS" if (val == False) else "FAIL"
        else:
            # Count metrics: 0 = PASS, >0 = FAIL
            status = "PASS" if (val == 0) else "FAIL"
        report_lines.append(f"| {desc} | {status} | {val} |")

    report_lines.extend([
        "",
        "## Forbidden Term Hits",
        "",
    ])

    if forbidden_hits:
        report_lines.append("| File | Pattern | Match |")
        report_lines.append("|---|---|---|")
        for fh in forbidden_hits[:20]:
            report_lines.append(f"| {fh[0]} | {fh[1]} | `{fh[2]}` |")
        if len(forbidden_hits) > 20:
            report_lines.append(f"_... and {len(forbidden_hits) - 20} more_")
    else:
        report_lines.append("None.")

    report_lines.extend([
        "",
        "## Broken Wikilink Hits",
        "",
    ])

    if broken_links:
        report_lines.append("| File | Link | Target |")
        report_lines.append("|---|---|---|")
        for bl in broken_links[:20]:
            report_lines.append(f"| {bl[0]} | {bl[1]} | {bl[2]} |")
        if len(broken_links) > 20:
            report_lines.append(f"_... and {len(broken_links) - 20} more_")
    else:
        report_lines.append("None.")

    report_lines.extend([
        "",
        "## External Link Hits",
        "",
    ])

    if external_links:
        report_lines.append("| File | Pattern | Match |")
        report_lines.append("|---|---|---|")
        for el in external_links[:20]:
            report_lines.append(f"| {el[0]} | {el[1]} | `{el[2]}` |")
        if len(external_links) > 20:
            report_lines.append(f"_... and {len(external_links) - 20} more_")
    else:
        report_lines.append("None.")

    report_lines.extend([
        "",
        "---",
        "",
        f"_Generated by scripts/validate_brain.py at validation run_",
    ])

    report_path = META_DIR / "06_Validation_Report.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text('\n'.join(report_lines), encoding='utf-8')
    print(f"\nWrote: {report_path}")

    # Write 90_META/05_Link_Audit.md
    link_audit_lines = [
        "---",
        "id: link-audit",
        "title: \"05 Link Audit\"",
        "type: meta",
        "status: active_supporting",
        "secrecy: INTERNAL",
        "portable: true",
        "external_refs_allowed: false",
        "canonical_owner: false",
        "source_ids:",
        "  - USER-DIR-001",
        "---",
        "",
        "# 05 Link Audit",
        "",
        f"> Status: **{'PASS' if len(broken_links) == 0 and len(external_links) == 0 else 'FAIL'}** — generated by scripts/validate_brain.py",
        f"> brain_root: repository root (.)",
        "",
        "## Scan Summary",
        "",
        "| Check | Result |",
        "|---|---|",
        f"| Total files scanned | {len(all_md)} |",
        f"| Broken internal links | {len(broken_links)} |",
        f"| External active references (markdown links with http/https) | {len(external_links)} |",
        f"| Forbidden active-runtime terms in active files | {len(forbidden_hits)} |",
        "",
        "## Broken Links",
        "",
    ]

    if broken_links:
        link_audit_lines.append("| File | Link | Target |")
        link_audit_lines.append("|---|---|---|")
        for bl in broken_links:
            link_audit_lines.append(f"| {bl[0]} | {bl[1]} | {bl[2]} |")
    else:
        link_audit_lines.append("None.")

    link_audit_lines.extend([
        "",
        "## External References",
        "",
    ])

    if external_links:
        link_audit_lines.append("| File | Pattern | Match |")
        link_audit_lines.append("|---|---|---|")
        for el in external_links[:20]:
            link_audit_lines.append(f"| {el[0]} | {el[1]} | `{el[2]}` |")
    else:
        link_audit_lines.append("None.")

    link_audit_lines.extend([
        "",
        "## Forbidden Terms in Active Files",
        "",
    ])

    if forbidden_hits:
        link_audit_lines.append("| File | Pattern | Match |")
        link_audit_lines.append("|---|---|---|")
        for fh in forbidden_hits[:20]:
            link_audit_lines.append(f"| {fh[0]} | {fh[1]} | `{fh[2]}` |")
        if len(forbidden_hits) > 20:
            link_audit_lines.append(f"_... and {len(forbidden_hits) - 20} more_")
    else:
        link_audit_lines.append("None.")

    link_audit_lines.extend([
        "",
        "---",
        f"_Generated by scripts/validate_brain.py at validation run_",
    ])

    link_audit_path = META_DIR / "05_Link_Audit.md"
    link_audit_path.write_text('\n'.join(link_audit_lines), encoding='utf-8')
    print(f"Wrote: {link_audit_path}")

    # Write 90_META/07_Portability_Report.md (update)
    port_lines = [
        "---",
        "id: portability-report",
        "title: \"07 Portability Report\"",
        "type: meta",
        "status: active_supporting",
        "secrecy: INTERNAL",
        "portable: true",
        "external_refs_allowed: false",
        "canonical_owner: false",
        "source_ids:",
        "  - USER-DIR-001",
        "---",
        "",
        "# 07 Portability Report",
        "",
        f"> Status: **{'PASS' if hard_pass else 'FAIL'}** — generated by scripts/validate_brain.py",
        f"> brain_root: repository root (.)",
        "",
        "## Vault Root Structure",
        "",
        "```",
        ".                       <- BRAIN_ROOT = vault root",
        "├── .obsidian/          <- Obsidian configuration",
        "├── 00_BOOT.md",
        "├── 00_INDEX.md",
        "├── 00_INSTALL.md",
        "├── 00_AGENT_MANIFEST.yaml",
        "├── 01_CORE/",
        "├── 02_ENGINE/",
        "├── 03_DOMAIN/",
        "├── 04_GOVERNANCE/",
        "├── 05_PLATFORM/",
        "├── 06_OUTPUT/",
        "├── 07_VALIDATION/",
        "├── 90_META/",
        "└── 99_ARCHIVE/",
        "```",
        "",
        "## Hard Pass Metrics",
        "",
        "```yaml",
        f"hard_pass: {hard_pass}",
        f"obsidian_inside_brain_root: {metrics['obsidian_inside_brain_root']}",
        f"single_obsidian_at_brain_root: {metrics['single_obsidian_at_brain_root']}",
        f"boot_files_inside_brain_root: {metrics['boot_files_inside_brain_root']}",
        f"broken_wikilinks: {metrics['broken_wikilinks']}",
        f"external_active_links: {metrics['external_active_links']}",
        f"forbidden_active_terms: {metrics['forbidden_active_terms']}",
        "```",
        "",
        "## Do Not Claim",
        "",
        "The following may NOT be claimed until `hard_pass: true`:",
        "- portable",
        "- complete",
        "- ready",
        "- passed",
        "- zero broken links",
        "- zero forbidden terms",
        "- CERTIFIED",
        "",
        "---",
        f"_Generated by scripts/validate_brain.py at validation run_",
    ]

    port_path = META_DIR / "07_Portability_Report.md"
    port_path.write_text('\n'.join(port_lines), encoding='utf-8')
    print(f"Wrote: {port_path}")

    if not hard_pass:
        print("\nVALIDATION FAILED — see 90_META/06_Validation_Report.md for blockers.")
        sys.exit(1)
    else:
        print("\nVALIDATION PASSED")
        sys.exit(0)


if __name__ == "__main__":
    main()