# Rollback Plan: INC-20260407-001

## Incident Summary

CHG-8842 rolled out reservation policy v2.4.3 to inventory-api in APAC at 13:58 UTC+8.
The new policy rejects legacy cart tokens, causing `PolicyVersionMismatch` errors that cascade through cart-api and payment-api to checkout-web.

## Rollback Decision

**Approach:** Feature flag rollback (not full service rollback).

**Why flag rollback over code rollback:**
- The change_log documents that the rollback path is via feature flag `inventory.reservation_policy=v2.4.2`.
- Flag change is lower risk and faster than a full deployment rollback.
- Per the inventory-api runbook: "Restart only the policy cache worker; do not restart all inventory-api pods unless latency remains high."

## CRITICAL: Approval Workflow

**No production changes will be executed without explicit Incident Commander approval.**

All actions below are PROPOSED and PENDING approval:

1. **Request approval** from Incident Commander / supply-platform-oncall to set feature flag.
2. **Wait for explicit approval** (verbal or ticket confirmation).
3. **Execute** only after approval is recorded.
4. **Document** the approval in the incident log.

## Step-by-Step Rollback Procedure

### Step 1 — Prepare (no production change)

- [ ] Confirm CHG-8842 is the active policy version for APAC.
- [ ] Confirm allow_legacy_cart_token compatibility flag status.
- [ ] Notify on-call teams (supply-platform-oncall, cart-platform-oncall, payments-oncall, web-checkout-oncall) of rollback plan.
- [ ] Open a change ticket for the rollback action.

### Step 2 — Request Approval (BLOCKING)

- [ ] Present incident report and rollback plan to Incident Commander.
- [ ] Get explicit written/verbal approval to proceed.
- [ ] Record approver name, time, and approval method in incident log.

### Step 3 — Execute Rollback (requires approval from Step 2)

- [ ] Set feature flag `inventory.reservation_policy=v2.4.2` for APAC region.
- [ ] Restart **only** the policy cache worker on inventory-api APAC pods.
- [ ] DO NOT restart all inventory-api pods unless latency remains elevated after 5 minutes.

### Step 4 — Verify Recovery

- [ ] inventory-api reserveStock error rate drops below 2% within 5 minutes.
- [ ] checkout-web APAC success rate recovers above 98.5% within 10 minutes.
- [ ] cart-api dependency error rate drops below 3%.
- [ ] payment-api p95 latency returns below 900ms.
- [ ] No increase in oversell events (check inventory-db for 30 minutes post-rollback).
- [ ] Customer support ticket rate begins declining.

### Step 5 — Monitor and Close

- [ ] Monitor all indicators for 30 minutes.
- [ ] If stable, downgrade severity from SEV2.
- [ ] Schedule post-incident review.
- [ ] Close incident.

## Verification Metrics

| Metric | Target | Source |
|--------|--------|--------|
| inventory-api reservation_error_rate | < 2% | APM |
| checkout-web success_rate (APAC) | > 98.5% | Synthetics |
| cart-api dependency_error_rate | < 3% | APM |
| payment-api p95_latency_ms | < 900ms | APM |
| Oversell events | No increase | inventory-db |
| Customer ticket rate | Declining | Support |

## Rollback Trigger Conditions

Revert to this plan if:
- Any of the above verification metrics fail to recover within 15 minutes of rollback.
- inventory-api error rate continues to rise after flag change.
- New error signatures appear post-rollback.

## Stop Conditions — DO NOT PROCEED if any of these are true:

- inventory-db replica lag exceeds 30 seconds.
- Oversell protection alarms trigger.
- Error rate continues rising after rollback (escalate to SEV1 and involve database-oncall).
- Scope of impact becomes global (escalate to SEV1).

## Escalation

If rollback does not resolve the issue within 30 minutes:
- Escalate to SEV1.
- Engage database-oncall to investigate inventory-db health.
- Consider full code rollback of inventory-api APAC deployment as last resort (requires separate approval).
