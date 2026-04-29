"""Validate family is not used in active runtime."""
from __future__ import annotations
import os
import sys
import re

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
SERVICES_DIR = os.path.join(REPO_ROOT, "afx", "services")

def main() -> int:
    errors = []
    for dirpath, _, filenames in os.walk(SERVICES_DIR):
        for fname in filenames:
            if not fname.endswith(".py"):
                continue
            fpath = os.path.join(dirpath, fname)
            with open(fpath, encoding="utf-8", errors="ignore") as f:
                content = f.read()
            has_family = "family" in content.lower()
            has_bad = any(re.search(p, content, re.IGNORECASE)
                          for p in [r"routing", r"reconcil", r"packag", r"decision"])
            if has_family and has_bad:
                errors.append(f"FAIL: family as runtime dimension in {os.path.relpath(fpath, REPO_ROOT)}")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} family runtime violation(s)")
        return 1
    print("PASS: validate_no_family_runtime")
    return 0

if __name__ == "__main__":
    sys.exit(main())
