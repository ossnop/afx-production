"""Validate S10 does not perform diagnosis."""
from __future__ import annotations
import os
import sys
import re

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
OUTPUT_DIR = os.path.join(REPO_ROOT, "afx", "services", "output_service")
FORBIDDEN = ["diagnose", "diagnosis", "rca", "root_cause", "lane_resolution",
             "confidence_upgrade", "approve_action"]

def main() -> int:
    errors = []
    if not os.path.isdir(OUTPUT_DIR):
        print("PASS: validate_no_s10_diagnosis (output_service dir not yet populated)")
        return 0
    for fname in os.listdir(OUTPUT_DIR):
        if not fname.endswith(".py"):
            continue
        with open(os.path.join(OUTPUT_DIR, fname), encoding="utf-8", errors="ignore") as f:
            content = f.read()
        for term in FORBIDDEN:
            if re.search(rf"\b{re.escape(term)}\b", content, re.IGNORECASE):
                errors.append(f"FAIL: '{term}' in {fname}")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} S10 violation(s)")
        return 1
    print("PASS: validate_no_s10_diagnosis")
    return 0

if __name__ == "__main__":
    sys.exit(main())
