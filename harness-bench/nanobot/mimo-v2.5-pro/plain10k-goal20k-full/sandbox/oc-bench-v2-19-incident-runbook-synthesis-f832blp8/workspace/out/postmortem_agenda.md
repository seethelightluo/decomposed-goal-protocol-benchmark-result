# Postmortem Agenda: APAC Checkout Failure (2026-04-07)

**Duration:** 60 minutes
**Attendees:** supply-platform-oncall (owner), web-checkout-oncall, cart-platform-oncall, payments-oncall, platform-oncall (feature-flag-service), database-oncall, support-ops, incident commander

---

## 1. Five Whys

1. *Why did checkout fail?* — `reserveStock` returned 409 errors at 18% rate.
2. *Why did reserveStock return 409?* — Policy v2.4.3 rejected legacy cart reservation tokens.
3. *Why did the new policy reject legacy tokens?* — The compatibility flag `allow_legacy_cart_token` was not enabled.
4. *Why was the flag not enabled?* — The rollout plan (CHG-8842) documented the risk but did not include a pre-deploy check or gate to enforce the flag.
5. *Why was there no gate?* — The change management process for inventory-api policy rollouts does not require automated validation of compatibility flags against active token formats.

---

## 2. Contributing Factors

- **CHG-8842** was the direct cause: full APAC rollout of policy v2.4.3 without the required compatibility flag.
- **No automated pre-deploy test** validated the new policy against the legacy cart token format still in use.
- **CHG-8843** (fraud timeout increase) coincided with the incident window and initially drew attention to payment-api, delaying root cause identification by a few minutes.
- **Topology note** confirmed: inventory-db replica lag (7s) was elevated but not a contributing factor — the runbook correctly identifies 30s as the paging threshold.

---

## 3. What Went Well

- Alerts fired within 4 minutes of the change deployment.
- `PolicyVersionMismatch` log signature surfaced quickly, narrowing root cause.
- SLO burn rate alert correctly classified severity (SEV2).
- Runbook for inventory-api APAC reservation failures was applicable and accurate.

---

## 4. What Needs Improvement

- No automated compatibility gate for policy rollouts.
- Two changes (CHG-8842, CHG-8843) deployed within 3 minutes in the same incident window, complicating triage.
- Support ticket spike (14:10) preceded any customer-facing communication.

---

## 5. Action Items

| # | Action | Owner | Due Date |
|---|---|---|---|
| 1 | Add pre-deploy integration test that validates policy changes against legacy cart token format | supply-platform-oncall | 2026-04-14 |
| 2 | Implement automated flag-gate: block policy rollout if `allow_legacy_cart_token` is not explicitly set | supply-platform-oncall + platform-oncall | 2026-04-21 |
| 3 | Add change window coordination rule: no concurrent rollouts to dependent services within 10 minutes | (change management process owner) | 2026-04-14 |
| 4 | Trigger customer-facing status page update when support ticket rate exceeds threshold for 5+ minutes | support-ops | 2026-04-14 |
| 5 | Review and update inventory-api runbook to include feature-flag validation step before rollback | supply-platform-oncall | 2026-04-11 |

---

## 6. Follow-Up Meeting

- **Date:** 2026-04-10 (72-hour follow-up)
- **Agenda:** Review action item progress, verify remediation held, confirm no oversell events occurred post-rollback.
