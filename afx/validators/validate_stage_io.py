"""Validate stage IO constraints."""
from __future__ import annotations
import os
import sys

REPO_ROOT = r"C:\Users\My_7o\OneDrive\Projects\Marketing Science Project\MARSCI-DIAGNOSTICS\afx-production"
SERVICES_DIR = os.path.join(REPO_ROOT, "afx", "services")
STAGE_SVCS = {
    "S01": "connector_service", "S02": "normalization_service",
    "S03": "kpi_service", "S04": "lane_resolution_service",
    "S05": "signature_pattern_service", "S06": "rca_reconciliation_service",
    "S07": "modeling_service", "S08": "policy_readiness_service",
    "S09": "action_governance_service", "S10": "output_service",
}

def main() -> int:
    errors = []
    for stage, svc in STAGE_SVCS.items():
        svc_dir = os.path.join(SERVICES_DIR, svc)
        if not os.path.isdir(svc_dir):
            errors.append(f"FAIL: Missing service for {stage}: {svc_dir}")
        readme = os.path.join(svc_dir, "README.md")
        if not os.path.isfile(readme):
            errors.append(f"FAIL: Missing README for {stage}: {readme}")
    orch = os.path.join(SERVICES_DIR, "orchestrator", "run_pipeline.py")
    if not os.path.isfile(orch):
        errors.append(f"FAIL: Missing orchestrator: {orch}")
    if errors:
        for e in errors: print(e)
        print(f"FAIL: {len(errors)} stage IO violation(s)")
        return 1
    print("PASS: validate_stage_io")
    return 0

if __name__ == "__main__":
    sys.exit(main())
