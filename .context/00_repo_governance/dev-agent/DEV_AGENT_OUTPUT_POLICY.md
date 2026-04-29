Title: Dev-Agent Output Policy
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines rules for dev-agent output quality and content
Applies to: All dev-agent output
Out of scope: Product runtime output
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Output Policy

## Output Quality Requirements

### Correctness
- All code must be syntactically valid
- All governance files must conform to schema
- All YAML must parse correctly
- All JSON must parse correctly

### Completeness
- No placeholder text (TODO, FIXME, TBD in final governance)
- No missing required sections
- All required frontmatter present
- Binding status section attached to all governance files

### Relevance
- Output addresses the task directly
- No extraneous information
- No padding or filler

### Attribution
- All code from existing files attributed with path and line
- All governance concepts attributed to source documents
- No hallucinated references

## Forbidden Output Content

### Secrets and Credentials
- No API keys or tokens
- No passwords or session secrets
- No connection strings
- No private keys

### Production Information
- No production endpoint URLs
- No production configuration values
- No production system names

### Governance Violations
- No product runtime AI authorization
- No bypass of security controls
- No unauthorized feature creation

## Output Format Requirements

### Code Files
- Follow project style conventions
- Include docstrings on functions/classes
- No commented-out code in final output

### Governance Files
- Must include frontmatter (see DEV_AGENT_CONTEXT_LOADING_RULES.md)
- Must include Binding Status section
- Must use exact title/status/mode values

### Verification Output
- Must include pass/fail for each check
- Must include specific failure codes
- Must include remediation suggestions

---

Binding Status
This file is binding only when enforced by:
- governance/dev-agent/schemas/*
- scripts/dev-agent/runtime/*
- scripts/dev-agent/audit/*
- scripts/verification/dev-agent/*
- tests/dev-agent/security/*
- tests/dev-agent/replay/*
- tests/dev-agent/integration/*
- .github/workflows/dev-agent-policy-check.yml

This file does not authorize product runtime AI behavior or deployable customer-facing execution.
