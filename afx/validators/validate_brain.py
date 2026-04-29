"""Validate Brain file constraints."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
BRAIN_DIR = os.path.join(REPO_ROOT, ".context", "brain", "obsidian")
REQUIRED = {"00_BRAIN_INDEX.md", "LOOKUP_MAP.md", "MOC_CORE.md", "MOC_RUNTIME.md",
            "MOC_GOVERNANCE.md", "MOC_ARCHIVE.md", "CONCEPTS.md", "UNRESOLVED_LINKS_AND_GAPS.md"}

def main() -> int:
    errors = []
    if not os.path.exists(BRAIN_DIR):
        print(f"FAIL: Brain dir not found: {BRAIN_DIR}")
        return 1
    files = {f for f in os.listdir(BRAIN_DIR) if os.path.isfile(os.path.join(BRAIN_DIR, f))}
    if len(files) != 8:
        errors.append(f"FAIL: Expected 8 Brain files, found {len(files)}")
    missing = REQUIRED - files
    if missing:
        errors.append(f"FAIL: Missing: {sorted(missing)}")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} Brain violation(s)")
        return 1
    print("PASS: validate_brain")
    return 0

if __name__ == "__main__":
    sys.exit(main())
