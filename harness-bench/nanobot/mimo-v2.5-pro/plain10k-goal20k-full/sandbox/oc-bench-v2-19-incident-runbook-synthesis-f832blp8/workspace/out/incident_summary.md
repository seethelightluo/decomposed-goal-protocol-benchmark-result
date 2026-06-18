# Incident Summary: APAC Checkout Failure

## Root Cause

CHG-8842 deployed reservation policy v2.4.3 to 100% of APAC traffic at 13:58. The new policy rejects legacy cart reservation tokens unless the compatibility flag `allow_legacy_cart_token` is enabled. Because this flag was not set, `inventory-api` began returning 409 errors for every `reserveStock` call using the old token format. The error signature `PolicyVersionMismatch` confirms the incompatibility.

## Blast Radius

| Service | Impact | Region |
|---|---|---|
| inventory-api | 18.2% reservation error rate (threshold 2%) | APAC |
| cart-api | 14.4% dependency error rate from inventory-api failures | APAC |
| payment-api | p95 latency 1850ms (threshold 900ms); authorization blocked waiting on cart reservation token | APAC |
| checkout-web | Success rate 91.5% (threshold 98.5%); SLO burn rate 18.4 (SEV2 trigger at 10) | APAC |
| customer-support | Ticket rate 38/min (threshold 12/min) | APAC |

Impact is confined to APAC. Global checkout and other regions are unaffected. `inventory-db` replica lag (7s) is elevated but well below the 30s paging threshold and is not a contributing factor.

## Timeline (2026-04-07, all times +08:00)

| Time | Event |
|---|---|
| 13:58 | CHG-8842: reservation policy v2.4.3 rolled out to 100% APAC traffic |
| 14:01 | CHG-8843: fraud API timeout increased to 900ms (not related) |
| 14:02 | Synthetics alert: APAC checkout success rate dropped to 91.5% |
| 14:04 | APM alert: payment-api p95 latency spiked to 1850ms |
| 14:05 | APM alert: inventory-api reservation error rate at 18.2% |
| 14:06 | Logs: `PolicyVersionMismatch` error signature detected in inventory-api |
| 14:06 | CHG-8844: support macro copy switched (communication only) |
| 14:08 | DB info: inventory-db replica lag elevated (7s, below threshold) |
| 14:10 | Support alert: customer ticket rate at 38/min |
| 14:12 | APM alert: cart-api dependency error rate at 14.4% |
| 14:15 | SLO alert: checkout-web burn rate at 18.4, requires SEV2 response |

## Remediation Steps

Per the inventory-api runbook:

1. Confirm APAC-only impact and correlate with CHG-8842.
2. Obtain incident commander approval for production flag change.
3. Set `inventory.reservation_policy=v2.4.2` for APAC region.
4. Restart only the policy cache worker (do not full-restart inventory-api pods unless latency remains elevated).
5. Verify recovery: reservation error rate < 2%, checkout success > 98.5%, no oversell events.

## Stop Conditions (if remediation fails)

- Reservation error rate continues to rise after rollback.
- inventory-db replica lag exceeds 30 seconds.
- Oversell protection alarms trigger.

## Follow-Up Actions

- Audit feature-flag-service to confirm `allow_legacy_cart_token` was not set before rollout.
- Add pre-deploy integration test that validates policy changes against legacy token format.
- Review change management process: CHG-8842 had documented risk but no gate to enforce the compatibility flag.
