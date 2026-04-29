"""Validate contract ownership constraints."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
CONTRACTS_DIR = os.path.join(REPO_ROOT, "afx", "contracts")
SERVICES_DIR = os.path.join(REPO_ROOT, "afx", "services")

def main() -> int:
    errors = []
    init_f = os.path.join(CONTRACTS_DIR, "__init__.py")
    if not os.path.isfile(init_f):
        errors.append(f"FAIL: Contracts __init__.py not found: {init_f}")
    found_import = False
    for dirpath, _, filenames in os.walk(SERVICES_DIR):
        for fname in filenames:
            if not fname.endswith(".py") or fname == "__init__.py":
                continue
            with open(os.path.join(dirpath, fname), encoding="utf-8", errors="ignore") as f:
                if "afx.contracts" in f.read():
                    found_import = True
                    break
        if found_import:
            break
    if not found_import:
        errors.append("FAIL: No services import from afx.contracts")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} contract ownership violation(s)")
        return 1
    print("PASS: validate_contract_ownership")
    return 0

if __name__ == "__main__":
    sys.exit(main())
