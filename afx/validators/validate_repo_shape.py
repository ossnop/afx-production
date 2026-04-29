"""Validate repository shape constraints."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"


def check_no_root_obsidian() -> list[str]:
    errors = []
    if os.path.exists(os.path.join(REPO_ROOT, ".obsidian")):
        errors.append("FAIL: Root .obsidian found")
    return errors


def check_no_typescript() -> list[str]:
    errors = []
    for dirpath, _, filenames in os.walk(REPO_ROOT):
        for fname in filenames:
            if fname.endswith((".ts", ".tsx")):
                errors.append(f"FAIL: TypeScript file: {os.path.join(dirpath, fname)}")
    return errors


def check_no_package_json() -> list[str]:
    errors = []
    for dirpath, _, filenames in os.walk(REPO_ROOT):
        for fname in filenames:
            if fname == "package.json":
                errors.append(f"FAIL: package.json: {dirpath}")
    return errors


def check_no_tsconfig() -> list[str]:
    errors = []
    for dirpath, _, filenames in os.walk(REPO_ROOT):
        for fname in filenames:
            if fname == "tsconfig.json":
                errors.append(f"FAIL: tsconfig.json: {dirpath}")
    return errors


def check_required_context_files() -> list[str]:
    errors = []
    required = [
        "PRINCIPLES.md",
        "PRINCIPLE_COVERAGE_MATRIX.md",
        "SERVICE_PRINCIPLE_BINDING.md",
        "CONTRACT_PRINCIPLE_BINDING.md",
    ]
    ctx_dir = os.path.join(REPO_ROOT, ".context")
    for fname in required:
        path = os.path.join(ctx_dir, fname)
        if not os.path.exists(path):
            errors.append(f"FAIL: Required context file missing: {fname}")
    return errors


def check_context_file_count() -> list[str]:
    errors = []
    ctx_dir = os.path.join(REPO_ROOT, ".context")
    if os.path.exists(ctx_dir):
        count = sum(1 for _, _, files in os.walk(ctx_dir) for _ in files)
        if count >= 120:
            errors.append(f"FAIL: .context file count {count} >= 120")
    return errors


def check_no_forbidden_folders() -> list[str]:
    errors = []
    forbidden = ["archive", "archived", "legacy", "deprecated", "working-drafts",
                 "cloudflare-archive-cold", "archive-drafts", "09_examples"]
    for dirpath, _, _ in os.walk(REPO_ROOT):
        for f in forbidden:
            if os.path.basename(dirpath) == f:
                errors.append(f"FAIL: Forbidden folder: {dirpath}")
    return errors


def main() -> int:
    all_errors = []
    all_errors.extend(check_no_root_obsidian())
    all_errors.extend(check_no_typescript())
    all_errors.extend(check_no_package_json())
    all_errors.extend(check_no_tsconfig())
    all_errors.extend(check_required_context_files())
    all_errors.extend(check_context_file_count())
    all_errors.extend(check_no_forbidden_folders())
    if all_errors:
        for e in all_errors[:20]:
            print(e)
        if len(all_errors) > 20:
            print(f"... and {len(all_errors) - 20} more")
        print(f"\nFAIL: {len(all_errors)} repo shape violation(s)")
        return 1
    print("PASS: validate_repo_shape")
    return 0


if __name__ == "__main__":
    sys.exit(main())
