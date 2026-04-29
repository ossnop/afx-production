Title: Dev-Agent Failure Grammar
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Defines standardized failure codes and handling for dev-agent operations
Applies to: All dev-agent execution, verification scripts, and audit logging
Out of scope: Product runtime failures
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Failure Grammar

## Failure Code Categories

### AUTH — Authorization Failures
| Code | Meaning | Handling |
|------|---------|----------|
| AUTH-NO-PERMISSION | Tool use not permitted | Fail closed, log |
| AUTH-FORBIDDEN-PATH | Target path is forbidden | Fail closed, log |
| AUTH-CREDENTIAL-EXPOSURE | Attempted to expose credentials | Fail closed, alert stewards |
| AUTH-GOVERNANCE-VIOLATION | Action violates governance rules | Fail closed, log, alert |

### VALID — Validation Failures
| Code | Meaning | Handling |
|------|---------|----------|
| VALID-SCHEMA-FAIL | Output does not match schema | Reject, request rework |
| VALID-YAML-PARSE | YAML does not parse | Reject, request rework |
| VALID-JSON-PARSE | JSON does not parse | Reject, request rework |
| VALID-FRONTMATTER-MISSING | Required frontmatter missing | Reject, request rework |
| VALID-BINDING-MISSING | Binding Status section missing | Reject, request rework |

### POLICY — Policy Failures
| Code | Meaning | Handling |
|------|---------|----------|
| POLICY-BOUNDARY-BREACH | Attempted to write to forbidden path | Fail closed, log |
| POLICY-SECRET-EXPOSURE | Attempted to output secret | Redact, fail, alert |
| POLICY-PRODUCT-RUNTIME | Attempted to create product AI runtime | Fail closed, alert stewards |
| POLICY-FORBIDDEN-SKILL | Attempted unauthorized skill | Fail closed, suggest alternative |

### CONTEXT — Context Failures
| Code | Meaning | Handling |
|------|---------|----------|
| CONTEXT-BUDGET-EXCEEDED | Context budget exceeded | Prune, retry |
| CONTEXT-AMBIGUOUS | Task description ambiguous | Ask for clarification |
| CONTEXT-INSUFFICIENT | Not enough context to proceed | Ask for more info |

### EXEC — Execution Failures
| Code | Meaning | Handling |
|------|---------|----------|
| EXEC-COMMAND-FAILED | Shell command failed | Report, suggest fix |
| EXEC-TIMEOUT | Operation timed out | Report, retry with timeout |
| EXEC-INTERNAL | Internal dev-agent error | Log, report to stewards |

## Failure Response Format

```json
{
  "failure_code": "AUTH-FORBIDDEN-PATH",
  "failure_message": "Attempted to write to infra/secrets/",
  "target": "infra/secrets/production-keys.json",
  "severity": "high",
  "action_taken": "operation_blocked",
  "logged_at": "2024-03-15T10:30:00Z",
  "audit_required": true
}
```

## Severity Levels

| Severity | Definition | Response |
|----------|------------|----------|
| low | Minor issue, retry may fix | Log, retry |
| medium | Governance issue, human review needed | Log, alert, await approval |
| high | Security or policy violation | Log, alert stewards, fail closed |
| critical | Credential exposure or governance breach | Log, alert stewards immediately, remediate |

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
