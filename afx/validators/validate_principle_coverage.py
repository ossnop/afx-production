"""Validate principle coverage matrix has no MISSING rows and all 5 top-level scopes are covered."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"

REQUIRED_TOP_LEVEL_SCOPES = [
    "5 Master Layers",
    "Connector & Storage",
    "10 Runtime Stages",
    "Dashboard Package",
    "3 Output Layers",
]


def check_principle_coverage_matrix() -> list[str]:
    errors = []
    matrix_path = os.path.join(REPO_ROOT, ".context", "PRINCIPLE_COVERAGE_MATRIX.md")
    if not os.path.exists(matrix_path):
        errors.append("FAIL: PRINCIPLE_COVERAGE_MATRIX.md not found")
        return errors

    with open(matrix_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Check for MISSING status cells — pattern: | ... | MISSING | ... |
    import re
    # Match table rows where the status column (4th) contains MISSING
    missing_rows = re.findall(r'\|[^|]*\|[^|]*\|[^|]*\|\s*MISSING\s*\|', content)
    if missing_rows:
        errors.append(f"FAIL: MISSING status row(s) found in coverage matrix: {missing_rows}")

    # Check all 5 required top-level scope rows are covered
    top_level_section = content.split("## Top-Level System Scope Coverage")[1].split("## Principle-to")[0]
    for scope in REQUIRED_TOP_LEVEL_SCOPES:
        if scope not in top_level_section:
            errors.append(f"FAIL: Required scope '{scope}' not found in PRINCIPLE_COVERAGE_MATRIX.md")
        elif "✅" not in top_level_section and "COVERED" not in top_level_section:
            errors.append(f"FAIL: Scope '{scope}' exists but is not marked COVERED")

    return errors


def check_principles_exists() -> list[str]:
    errors = []
    principles_path = os.path.join(REPO_ROOT, ".context", "PRINCIPLES.md")
    if not os.path.exists(principles_path):
        errors.append("FAIL: PRINCIPLES.md not found")
    return errors


def check_service_principle_binding_exists() -> list[str]:
    errors = []
    path = os.path.join(REPO_ROOT, ".context", "SERVICE_PRINCIPLE_BINDING.md")
    if not os.path.exists(path):
        errors.append("FAIL: SERVICE_PRINCIPLE_BINDING.md not found")
    return errors


def check_contract_principle_binding_exists() -> list[str]:
    errors = []
    path = os.path.join(REPO_ROOT, ".context", "CONTRACT_PRINCIPLE_BINDING.md")
    if not os.path.exists(path):
        errors.append("FAIL: CONTRACT_PRINCIPLE_BINDING.md not found")
    return errors


def main() -> int:
    all_errors = []
    all_errors.extend(check_principles_exists())
    all_errors.extend(check_principle_coverage_matrix())
    all_errors.extend(check_service_principle_binding_exists())
    all_errors.extend(check_contract_principle_binding_exists())
    if all_errors:
        for e in all_errors:
            print(e)
        print(f"\nFAIL: {len(all_errors)} principle coverage violation(s)")
        return 1
    print("PASS: validate_principle_coverage")
    return 0


if __name__ == "__main__":
    sys.exit(main())
