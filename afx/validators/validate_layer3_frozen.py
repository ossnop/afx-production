"""Validate L3 modeling is frozen by default."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
MODELING_DIR = os.path.join(REPO_ROOT, "afx", "services", "modeling_service")
L3_DIR = os.path.join(REPO_ROOT, "afx", "contracts", "l3_modeling")

def main() -> int:
    errors = []
    frozen = os.path.join(MODELING_DIR, "frozen_boundary.py")
    if not os.path.isfile(frozen):
        errors.append("FAIL: frozen_boundary.py missing in modeling_service")
    if not os.path.isdir(L3_DIR):
        errors.append(f"FAIL: L3 contracts dir missing: {L3_DIR}")
    else:
        for fname in os.listdir(L3_DIR):
            if not fname.endswith(".py"):
                continue
            with open(os.path.join(L3_DIR, fname), encoding="utf-8", errors="ignore") as f:
                content = f.read()
            if "product_runtime_enabled: bool = True" in content:
                errors.append(f"FAIL: {fname} has product_runtime_enabled=True default")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} L3 frozen violation(s)")
        return 1
    print("PASS: validate_layer3_frozen")
    return 0

if __name__ == "__main__":
    sys.exit(main())
