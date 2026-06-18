# Communication Templates

## Status Page Update (Initial)

**Title:** Checkout issues affecting APAC region

**Body:**
We are investigating reports of checkout failures and delays for customers in the Asia-Pacific region. Users may experience errors when completing purchases. Our engineering team has identified the issue and is working on a fix. We will provide the next update within 15 minutes.

---

## Customer Message (T+15 minutes)

**Subject:** Update on checkout issues in your region

**Body:**
A subset of users in APAC may see checkout failures or delays.
Engineering is mitigating the dependency issue and will provide the next update by 2026-04-07 14:45 +08:00.
We apologize for the inconvenience and are working to restore normal service as quickly as possible.

---

## Internal Slack Summary

**Channel:** #incident-apac-checkout

**Message:**

*SEV2 — APAC Checkout Failure*

*Root cause:* CHG-8842 deployed reservation policy v2.4.3 to APAC at 13:58. New policy rejects legacy cart tokens (PolicyVersionMismatch). Compatibility flag was not enabled.

*Affected services:* inventory-api (18% error rate), cart-api (14% downstream errors), payment-api (p95 latency 1850ms), checkout-web (91.5% success rate, SLO burn 18.4x).

*Scope:* APAC only. Global and other regions unaffected.

*Remediation:*
1. Rolling back inventory.reservation_policy to v2.4.2 for APAC (requires IC approval).
2. Restarting policy cache worker only.
3. Verifying error rate < 2% and checkout success > 98.5%.

*Owner:* supply-platform-oncall
*IC:* (name)
*Next update:* 14:45
