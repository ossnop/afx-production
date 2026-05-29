# MARSci SaaS Enterprise Production Ready — Layer 2 Standard

**name:** MARSci SaaS Enterprise Production Ready Composite Standard
**version:** v2.2_LOCKED
**layer:** LAYER_2 — SAAS_ENTERPRISE_PRODUCTION_READINESS
**evaluated_after:** LAYER_1 (Brain Operating Completeness) verdict = BRAIN_COMPLETE_WITH_MINOR_GAPS or BRAIN_COMPLETE_FOR_DECLARED_SCOPE
**author:** Repo Governor / CherryClaw Agent
**date:** 2026-05-29
**status:** ACTIVE_LOCKED

---

## Preamble: Layer Architecture

```
LAYER_1 (Brain Operating Completeness)
  └─ 5 Domain × 18 Axis Brain Audit ✅ ALREADY PASSED
         verdict: BRAIN_COMPLETE_WITH_MINOR_GAPS

LAYER_2 (SaaS Enterprise Production Readiness) ← THIS DOCUMENT
  └─ 4 Sections × 26 Gates
         verdict: SAAS_ENTERPRISE_PRODUCTION_READY or NOT_YET

LAYER_3 (Formal Certification) — future, requires external audit evidence
```

**Hard separation rule:** Brain readiness (Layer 1) does not imply production readiness. Production readiness (Layer 2) does not imply enterprise readiness. Each layer must be evaluated independently. No upward conflation.

---

## Section B — Product Platform Readiness

### B01: Multi-Tenancy and Workspace Isolation

**Purpose:** Verify that tenant data is structurally isolated — no cross-tenant data leakage at the storage/query layer.

**Pass criteria (all must be true):**
- Tenant ID is a mandatory, immutable dimension in all storage schemas
- Cross-workspace queries are rejected at the query execution layer, not just documented as forbidden
- Isolation is verified by test fixture that attempts cross-tenant access and receives rejection

**Fail criteria:**
- Tenant ID is optional or convention-based only
- No enforcement layer exists
- "Trust but document" isolation without test evidence

**Evidence required:**
- Storage schema showing tenant_id as a first-class indexed constraint
- Query layer rejection logic (whitelist or blacklist)
- Fixture test showing cross-tenant access blocked

**Gap if not met:** MULTI_TENANCY_NOT_STRUCTURALLY_ENFORCED

---

### B02: Auth, Session, and RBAC

**Purpose:** Verify that role-based access is enforced at the API layer, not just declared in docs.

**Pass criteria (all must be true):**
- Roles are defined as a finite enumerated set (owner, admin, editor, viewer, guest — or equivalent)
- Each API route has a declared role requirement
- Enforcement is wired: unauthenticated requests return 401, unauthorized requests return 403
- RBAC is not bypassed by internal-only routes without explicit exemption documentation

**Fail criteria:**
- Roles exist only in documentation
- Enforcement exists but has documented bypass paths
- "Role requirements declared but not enforced"

**Evidence required:**
- RBAC schema/contract defining roles and permissions
- API route manifest with role requirements per route
- Enforcement test fixtures (401/403 responses for unauthenticated/unauthorized)

**Gap if not met:** RBAC_DECLARED_NOT_ENFORCED

---

### B03: Billing Entitlement and Plan Gating

**Purpose:** Verify that feature access is gated by subscription plan — free/tier limits are enforced, not advisory.

**Pass criteria (all must be true):**
- Plan tiers are defined with explicit feature/limit declarations
- Gating is enforced at the request layer, not just at the UI layer
- Limits (API calls, workspaces, users, storage) are enforced with hard rejection
- Upgrade prompts are surfaced before limit is hit (not after)

**Fail criteria:**
- Plan limits are documented but not enforced at the API layer
- Feature flags exist but are not tied to billing plan
- "Enterprise plan gets everything" without explicit enumeration

**Evidence required:**
- Plan tier definition document with feature/limit matrix
- Entitlement enforcement layer (code or config)
- Test fixture showing limit enforcement at threshold

**Gap if not met:** BILLING_ENTITLEMENT_NOT_API_ENFORCED

---

### B04: API and MCP Governed Access

**Purpose:** Verify that all external API surfaces have documented, versioned contracts and that MCP tool access is explicitly governed.

**Pass criteria (all must be true):**
- All public API routes have documented request/response contracts
- API version is explicit in route path or header
- Deprecation policy is documented (minimum 90-day notice)
- MCP tool access is declared per tool with permission scope mapping

**Fail criteria:**
- API routes exist without documented contracts
- "Internal API" routes without explicit exemption list
- MCP tools accessible without permission scope declaration

**Evidence required:**
- API contract documents (OpenAPI/Postman/equivalent)
- API route manifest with version tags
- MCP tool permission scope map

**Gap if not met:** API_CONTRACTS_INCOMPLETE or MCP_ACCESS_NOT_GOVERNED

---

### B05: Dashboard Output Projection

**Purpose:** Verify that dashboard outputs are generated from structured data with defined projection rules — not raw database dumps or untyped blobs.

**Pass criteria (all must be true):**
- Each dashboard view has a defined data source schema
- Projection/transformation logic is explicit (not hidden in UI code)
- Output shapes are documented as contract (what fields, what types, what nullability)
- Rendering layer consumes structured output, not raw SQL

**Fail criteria:**
- Dashboard directly queries database without abstraction layer
- Output shape is inferred from UI rendering, not declared in contract
- "Dashboard as report" without structured data layer

**Evidence required:**
- Dashboard data source schema per view
- Projection/transformation layer (code or config)
- Output shape contract document

**Gap if not met:** DASHBOARD_OUTPUT_NOT_STRUCTURED

---

## Section C — Security, Privacy, and Compliance Readiness

### C01: Information Security Management

**Purpose:** Verify that an information security management framework exists and is operational.

**Pass criteria (all must be true):**
- Security policies are documented (access control, data handling, incident reporting)
- A designated security owner/team is identified
- Security policies are reviewed on a defined cadence (minimum annually)
- Evidence: policy documents with version/review date

**Fail criteria:**
- Security policies are placeholder/stub documents
- No identified security owner
- Policies exist but have never been reviewed

**Evidence required:**
- Security policy documents (access, data handling, incident)
- Security owner/team declaration
- Review cadence declaration with last-review date

**Gap if not met:** ISMS_NOT_OPERATIONAL

---

### C02: Application Security

**Purpose:** Verify that common application security controls are in place.

**Pass criteria (all must be true):**
- Input validation on all external API surfaces (not advisory — enforced)
- SQL injection protection (parameterized queries or equivalent)
- XSS protection (output encoding)
- CSRF protection for state-changing operations
- Security dependency scan runs on dependency updates (documented process)

**Fail criteria:**
- "Input validation recommended" without enforcement
- Direct string interpolation in queries without parameterized alternative
- No documented dependency scan process

**Evidence required:**
- Code review evidence of parameterized queries
- Input validation middleware or equivalent
- Dependency scan process documentation

**Gap if not met:** APP_SEC_BASIC_CONTROLS_MISSING

---

### C03: Data Protection and Privacy

**Purpose:** Verify that personal/ sensitive data is identified, classified, and protected.

**Pass criteria (all must be true):**
- Data classification schema exists and is applied (L0–L5 or equivalent)
- PII/sensitive fields are identified in the data model
- Data retention policy is declared (what is kept, for how long, deletion process)
- Encryption at rest for classified data (documented, not just "we use HTTPS")

**Fail criteria:**
- Data classification is a placeholder
- "All data is protected" without field-level identification
- No declared retention or deletion process

**Evidence required:**
- Data classification schema applied to data model
- PII/sensitive field inventory
- Retention and deletion policy
- Encryption documentation (at rest + in transit)

**Gap if not met:** DATA_PROTECTION_NOT_STRUCTURALLY_DEFINED

---

### C04: Audit Logging and Evidence Durability

**Purpose:** Verify that audit events are captured, tamper-evident, and retained for the declared period.

**Pass criteria (all must be true):**
- Audit event schema is defined (who, what, when, source, result)
- Audit log storage is append-only (tamper-evident by design)
- Log retention period is declared and technically enforced
- Key events are logged: authentication, authorization failures, data mutations, admin actions

**Fail criteria:**
- "Logs are captured" without schema definition
- Logs stored in same mutable store as application data
- No defined retention period
- Key events missing from audit trail

**Evidence required:**
- Audit event schema definition
- Append-only storage mechanism (or cryptographic proof)
- Retention period declaration
- Coverage map of logged event types

**Gap if not met:** AUDIT_LOGGING_NOT_TAMPER_EVIDENT

---

### C05: Security Monitoring and Incident Response

**Purpose:** Verify that security events are monitored and an incident response process exists.

**Pass criteria (all must be true):**
- Security event monitoring is configured (anomaly alerts, failed auth spike, privilege escalation)
- Incident response plan is documented with roles and escalation path
- Documented process for communicating breaches to affected parties
- Last incident response drill/test documented (or plan is < 6 months old)

**Fail criteria:**
- No monitoring configured for security events
- Incident response plan is a placeholder
- "We will handle it if it happens" — no documented process

**Evidence required:**
- Security monitoring alert configuration
- Incident response plan document
- Communication process for breach notification

**Gap if not met:** SECURITY_MONITORING_NOT_OPERATIONAL

---

### C06: Supply Chain and Vendor Risk

**Purpose:** Verify that third-party dependencies and vendor services are assessed for security risk.

**Pass criteria (all must be true):**
- Third-party library dependency list is maintained (SBOM or equivalent)
- Vendor services are assessed for security posture (questionnaire, review, or certification)
- License compliance is tracked for dependencies
- Known critical vulnerabilities in dependencies have a documented remediation process

**Fail criteria:**
- No dependency inventory
- "Trusted because widely used" — no assessment process
- Critical vulnerabilities in dependencies without remediation process

**Evidence required:**
- Dependency inventory (SBOM or equivalent)
- Vendor security assessment documentation
- License compliance tracking
- Vulnerability remediation process

**Gap if not met:** SUPPLY_CHAIN_RISK_NOT_ASSESSED

---

## Section D — Production Operations Readiness

### D01: Deployment Environment Configuration

**Purpose:** Verify that deployment environments are defined, tracked, and not dependent on implicit local configuration.

**Pass criteria (all must be true):**
- Environments are explicitly declared (dev, staging, production) with distinct configurations
- Production environment configuration is not stored in code
- Secrets are injected at runtime (not hardcoded, not in repo)
- Deployment process is documented and repeatable

**Fail criteria:**
- "Works on my machine" implicit configuration
- Production secrets in .env files committed to repo
- No documented deployment process

**Evidence required:**
- Environment configuration schema
- Secrets injection mechanism
- Deployment process documentation

**Gap if not met:** DEPLOYMENT_ENV_NOT_STRUCTURED

---

### D02: Observability, Health, and SLO

**Purpose:** Verify that production health is measurable and that SLOs are declared.

**Pass criteria (all must be true):**
- Health check endpoint exists and returns meaningful status
- Key SLOs are declared (availability, latency, error rate)
- SLOs are measured (dashboards or reports exist)
- Alerting is configured for SLO violations

**Fail criteria:**
- No health check endpoint
- "We monitor uptime" without defined SLO
- No alerting for degradation

**Evidence required:**
- Health check endpoint implementation
- SLO declaration document
- SLO measurement evidence (dashboard, report)
- Alert configuration

**Gap if not met:** SLO_NOT_DECLARED_OR_NOT_MEASURED

---

### D03: Backup, Restore, and Disaster Recovery

**Purpose:** Verify that data can be recovered from a failure event.

**Pass criteria (all must be true):**
- Backup process is documented and automated
- Backup restoration is tested and documented (frequency declared)
- Recovery Time Objective (RTO) and Recovery Point Objective (RPO) are declared
- Disaster recovery runbook exists

**Fail criteria:**
- "We back up" without process documentation
- No tested restore process
- No declared RTO/RPO
- No DR runbook

**Evidence required:**
- Backup automation documentation
- Restore test evidence
- RTO/RPO declaration
- DR runbook

**Gap if not met:** DISASTER_RECOVERY_NOT_TESTED

---

### D04: Performance, Scalability, and Rate Limiting

**Purpose:** Verify that the system degrades gracefully under load and that limits are enforced.

**Pass criteria (all must be true):**
- Rate limits are declared and enforced at the API layer
- Load testing has been performed and documented (or capacity model exists)
- Horizontal scaling path is documented (or explicit single-instance limitation)
- Circuit breaker or backpressure mechanism exists for downstream dependencies

**Fail criteria:**
- No rate limiting on API surfaces
- "We haven't tested under load" — no capacity model
- Cascading failure possible without circuit breaker

**Evidence required:**
- Rate limit configuration
- Load test report or capacity model
- Scaling documentation
- Circuit breaker implementation

**Gap if not met:** PERFORMANCE_SCALABILITY_NOT_VALIDATED

---

### D05: Release and Change Management

**Purpose:** Verify that changes to production follow a controlled process.

**Pass criteria (all must be true):**
- Release process is documented (how to get from code to production)
- Rollback procedure exists and is documented
- Changelog or release notes are generated for each release
- Version tagging is consistent and meaningful

**Fail criteria:**
- "We deploy when ready" — no documented process
- No rollback procedure
- Releases without changelog

**Evidence required:**
- Release process document
- Rollback procedure
- Release changelog format
- Version tagging policy

**Gap if not met:** CHANGE_MANAGEMENT_NOT_STRUCTURED

---

## Section E — SaaS Business and Enterprise Readiness

### E01: SaaS Business Model and Unit Economics

**Purpose:** Verify that the SaaS economics are understood and documented.

**Pass criteria (all must be true):**
- Unit economics are calculated (CAC, LTV, ARR, churn rate — even if estimated)
- Pricing model is documented with margin structure
- Financial model exists showing path to sustainability (even if pre-revenue)
- MRR/ARR tracking is configured

**Fail criteria:**
- "We charge X per month" without understanding unit economics
- No financial model
- No ARR tracking

**Evidence required:**
- Unit economics model (even draft)
- Pricing and margin structure
- Financial sustainability model
- ARR/MRR tracking evidence

**Gap if not met:** UNIT_ECONOMICS_NOT_MODELED

---

### E02: Pricing, Packaging, and Entitlement Alignment

**Purpose:** Verify that pricing tiers, feature packages, and billing entitlements are aligned end-to-end.

**Pass criteria (all must be true):**
- Pricing tiers are documented with explicit feature matrix
- Feature matrix is aligned with B03 entitlement enforcement
- Packaging changes follow a change control process
- Pricing page and product match the declared entitlements

**Fail criteria:**
- Pricing page contradicts actual entitlement enforcement
- Feature matrix is not maintained when plans change
- "Enterprise contact us" without defined override process

**Evidence required:**
- Pricing tier and feature matrix document
- Alignment evidence: entitlement enforcement matches pricing page
- Plan change process

**Gap if not met:** PRICING_ENTITLEMENT_MISALIGNED

---

### E03: Customer Success and Support Operations

**Purpose:** Verify that customers can get help and that usage issues are detectable.

**Pass criteria (all must be true):**
- Support channel is documented and accessible (email, chat, portal)
- Support escalation path is documented
- Customer health/usage metrics are tracked (login frequency, feature usage)
- Churn risk identification process exists (even if manual)

**Fail criteria:**
- "Contact us" with no defined response SLA
- No visibility into customer usage
- No churn risk identification

**Evidence required:**
- Support channel documentation
- Escalation path
- Customer health tracking evidence
- Churn risk process

**Gap if not met:** CUSTOMER_SUCCESS_NOT_OPERATIONAL

---

### E04: Enterprise Sales and Procurement Readiness

**Purpose:** Verify that the organization can close and onboard enterprise customers.

**Pass criteria (all must be true):**
- MSA (Master Service Agreement) template exists
- NDA process exists and is operational
- Security questionnaire response process exists (or CAIQ/VSA evidence)
- Procurement/onboarding process for enterprise customers is documented

**Fail criteria:**
- "We will work it out" — no standard MSA
- No security questionnaire response process
- No enterprise procurement documentation

**Evidence required:**
- MSA template
- NDA process
- Security questionnaire (or CAIQ/VSA) evidence
- Enterprise onboarding documentation

**Gap if not met:** ENTERPRISE_SALES_PROCESS_NOT_DEFINED

---

## Section F — MarSci Claim, Brand, and Projection Readiness

### F01: Diagnostic Decision Layer Alignment

**Purpose:** Verify that the MarSci diagnostic engine's declared capabilities match what the platform actually delivers.

**Pass criteria (all must be true):**
- Engine capability declaration (what the diagnostic engine does) is documented
- Platform output claims match engine capability declaration
- No capability is publicly claimed that is not backed by functional code or human process
- "AI diagnostic" claims are scoped to verified inputs/outputs, not general intelligence

**Fail criteria:**
- Platform claims capabilities not backed by implementation
- "AI-powered" without defined diagnostic scope
- Capability creep — new features without scope review

**Evidence required:**
- Engine capability declaration document
- Platform claim vs. capability alignment matrix
- Scope boundary documentation

**Gap if not met:** DIAGNOSTIC_CAPABILITY_OVERCLAIMED

---

### F02: Public Safe Signature Projection

**Purpose:** Verify that brand/signature outputs are safe — no data leakage, no confidentiality violations.

**Pass criteria (all must be true):**
- Signature output format is documented
- No raw PII, credentials, or internal data in public-facing signature outputs
- Output review process exists for new signature formats
- "Safe signature" is defined with explicit exclusion list

**Fail criteria:**
- Signature outputs contain raw API responses or internal IDs
- No output review process for new formats
- "Safe by design" without explicit exclusion list

**Evidence required:**
- Signature output format documentation
- Output safety review evidence
- Explicit exclusion list (PII, credentials, internals)

**Gap if not met:** SIGNATURE_OUTPUT_NOT_SAFE_REVIEWED

---

### F03: Measurement Attribution Boundary

**Purpose:** Verify that KPI attribution claims are bounded — what is measured, what is inferred, what is not proven.

**Pass criteria (all must be true):**
- Attribution model is documented (last-touch, multi-touch, data-driven — which one)
- Attribution window is declared
- Platform does not claim causation when only correlation is proven
- Uncertainty bounds are declared for attribution outputs

**Fail criteria:**
- "We measure ROI" without attribution model declaration
- Attribution outputs presented as ground truth
- Causation claims without controlled experiment evidence

**Evidence required:**
- Attribution model declaration
- Attribution window declaration
- Causation vs. correlation boundary documentation
- Uncertainty bounds for attribution outputs

**Gap if not met:** ATTRIBUTION_BOUNDARY_NOT_DECLARED

---

## Pass/Fail Rules

### Gate-level rules

| Condition | Result |
|-----------|--------|
| All criteria in gate pass | GATE_PASS |
| Any criterion fails | GATE_FAIL |
| Criterion is partially met with documented gap | GATE_PARTIAL (counts as FAIL for section close) |
| Criterion blocked by upstream dependency | GATE_BLOCKED_DEPENDENCY (documented, tracked separately) |
| Criterion not yet evaluated | GATE_NOT_EVALUATED |

### Section-level rules

| Condition | Result |
|-----------|--------|
| All gates in section = PASS | SECTION_PASS |
| Any gate in section = FAIL | SECTION_FAIL |
| All gates in section = PASS or BLOCKED_DEPENDENCY | SECTION_PENDING (blocked items tracked) |

### Layer-level rules

| Condition | Result |
|-----------|--------|
| All sections = PASS | LAYER_2_PASS |
| Any section = FAIL | LAYER_2_FAIL |
| LAYER_1 verdict is not BRAIN_COMPLETE_* | LAYER_2_NOT_ELIGIBLE (Layer 1 must pass first) |

---

## Enterprise Verdict Options

| Verdict | Meaning |
|---------|---------|
| BRAIN_NOT_READY_FOR_ENTERPRISE_PRODUCTION_EVALUATION | Layer 1 has not passed |
| BRAIN_READY_PRODUCT_SPEC_NOT_PRODUCTION_READY | Layer 1 passed, Layer 2 failed |
| PRODUCT_SPEC_READY_NOT_RUNTIME_READY | Layer 2 passed on spec, runtime evidence insufficient |
| INTERNAL_PRODUCTION_READY_NOT_ENTERPRISE_READY | Internal ready, enterprise-specific gates (C/E) failed |
| SAAS_ENTERPRISE_PRODUCTION_READY | All 26 gates passed with evidence |
| FORMALLY_CERTIFIED_OR_AUDITED | External audit evidence provided (future) |

---

## Gap Tracking

All open gaps are tracked in:

```
docs/audits/ENTERPRISE_PRODUCTION_READINESS_GAP_REGISTER.md
```

Format per gap:

```markdown
| Gap ID | Gate | Section | Description | Owner | Close Condition | Status |
|--------|------|---------|-------------|-------|-----------------|--------|
```

---

## Section F Verdict: Lean and Functional

Every gate in this standard is:
- **Functional:** Has a real pass/fail test, not just a documentation check
- **Lean:** No gate exists without a measurable outcome
- **Non-decorative:** A failed gate means the system is not ready, not just "needs documentation"
- **AI-grounded:** All MarSci claim gates (F01–F03) verify what the AI actually does, not what it is marketed to do

Gates that cannot be reduced to measurable pass/fail criteria are marked GATE_NOT_EVALUATED and tracked as enterprise blocker, not scored as pass.

---

**Status: ACTIVE_LOCKED**
**This document is the authoritative Layer 2 standard.**
**Future changes require verified contradiction in source repo evidence.**
**Do not use this standard without Layer 1 passing first.**
