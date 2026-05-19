---
id: wrangler-cloudflare-deploy
title: "08 Wrangler Cloudflare Deploy"
type: platform
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
---

# 08 Wrangler Cloudflare Deploy

> Status: **active_supporting** | Secrecy: INTERNAL | Domain: Platform / Infrastructure

---

## Scope

This file defines the Cloudflare Workers deployment model using Wrangler. All deployments are driven through `wrangler.toml` equivalents in the application repository with environment-specific configuration managed via environment variables and secrets.

---

## wrangler.toml Configuration

```yaml
name: afx-diagnostic-engine
main: src/index.ts
compatibility_date: 2024-01-01

environments:
  local:
    workers_dev: true
    vars:
      ENVIRONMENT: local
      LOG_LEVEL: debug
    secrets:
      # Loaded from .dev.vars (gitignored)
      STRIPE_SECRET_KEY: sk_test_...
      DATABASE_URL: ...
      SECRET_ENCRYPTION_KEY: ...

  preview:
    workers_dev: true
    vars:
      ENVIRONMENT: preview
      LOG_LEVEL: info
    secrets:
      STRIPE_SECRET_KEY: sk_test_...
      DATABASE_URL: ...
      SECRET_ENCRYPTION_KEY: ...

  production:
    workers_dev: false
    routes:
      - pattern: afx-diagnostic.yourdomain.com
        zone_name: yourdomain.com
    vars:
      ENVIRONMENT: production
      LOG_LEVEL: warn
    secrets:
      # Loaded from CI secrets at deploy time
      STRIPE_SECRET_KEY: sk_live_...
      DATABASE_URL: ...
      SECRET_ENCRYPTION_KEY: ...
```

---

## Environment Split

| Environment | Endpoint | Use Case |
|---|---|---|
| local | http://localhost:8787 | Development, feature testing |
| preview | https://preview.afxd.yourdomain.com | Pre-production verification |
| production | https://afx-diagnostic.yourdomain.com | Live traffic |

No sharing of secrets across environments. Stripe test keys for local/preview; live keys for production only.

---

## D1 / R2 / KV / Queues Bindings

```yaml
bindings:
  d1_databases:
    - binding: DIAGNOSTICS_DB
      database_name: afx_diagnostics
      migrations_dir: migrations/
    - binding: AUDIT_DB
      database_name: afx_audit
      migrations_dir: migrations/

  r2_buckets:
    - binding: DIAGNOSTICS_BUCKET
      bucket_name: afx-diagnostics
      preview_bucket_name: afx-diagnostics-preview

  kv_namespaces:
    - binding: CACHE_NAMESPACE
      id: <preview-id>  # separate preview and production IDs
    - binding: AUDIT_KV
      id: <audit-preview-id>

  queues:
    - binding: DIAGNOSTIC_QUEUE
      queue_name: afx-diagnostic-processing
    - binding: NOTIFICATION_QUEUE
      queue_name: afx-notifications

  secret_binding:
    # Secrets are injected via --vars or CI secrets, not in wrangler.toml
```

---

## Secrets Binding

```yaml
secrets:
  # All secrets injected via: wrangler secret put <NAME>
  # Or via CI environment variables during deployment

  # Required secrets per environment:
  STRIPE_SECRET_KEY: Stripe API key
  DATABASE_URL: Cloudflare D1 connection string
  SECRET_ENCRYPTION_KEY: AES-256-GCM encryption key for PII

  # Optional per feature:
  OPENAI_API_KEY: for LLM-based features (not used in diagnostic core)
  SENDGRID_API_KEY: for email notifications
```

---

## Migration Order

```yaml
migration_sequence:
  pre_deploy:
    - Run: wrangler d1 migrations apply DIAGNOSTICS_DB --env preview
    - Run: wrangler d1 migrations apply DIAGNOSTICS_DB --env production
    - Verify: wrangler d1 execute DIAGNOSTICS_DB --command "SELECT 1" --env production

  deploy:
    - Run: wrangler deploy --env preview
    - Smoke test: curl https://preview.afxd.yourdomain.com/health
    - Run: wrangler deploy --env production
    - Verify: curl https://afx-diagnostic.yourdomain.com/health

  post_deploy:
    - Monitor: wrangler tail --env production --format pretty
    - Verify: check logs for startup errors
```

---

## Deploy Proof Boundary

```yaml
deploy_proof:
  requirements:
    - Health check endpoint responds 200 on all environments
    - wrangler versions match in .dev.vars (optional)
    - D1 migrations applied before deploy
    - No TypeScript compilation errors
    - No forbidden terms in production worker bundle (see 04_GOVERNANCE/04_Forbidden_Drift.md)

  verification_commands:
    - wrangler deploy --dry-run --env preview  # dry run first
    - wrangler deploy --env preview  # preview deploy
    - curl -f https://preview.afxd.yourdomain.com/health  # smoke test
    - wrangler deploy --env production  # production deploy

  forbidden:
    - deploy without migration
    - skip health check verification
    - use production secrets in preview/local
    - bundle forbidden terms in production worker
```

---

## Rollback Policy

```yaml
rollback:
  trigger: health check fails post-deploy OR error rate spike > 5% in 5 minutes

  procedure:
    1. Identify last known good version via: wrangler deployments list --env production
    2. Rollback via: wrangler rollback --env production [deployment_id]
    3. Verify: curl -f https://afx-diagnostic.yourdomain.com/health
    4. Notify: alert on-call engineer if rollback triggered

  rollback_window: 24h post-deploy
  after_rollback:
    - Investigate failure before re-deploying
    - Do not re-deploy the same version that failed
    - Document incident in audit log

  forbidden:
    - rollback without health verification
    - re-deploy immediately after rollback without investigation
    - rollback to arbitrary version (must use known-good version)
```

---

## Related

- [[05_PLATFORM/02_Cloudflare_Runtime_Model]] — Runtime model and Workers architecture
- [[05_PLATFORM/09_Backend_Engine_Service]] — Engine service ownership
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin deployment operations