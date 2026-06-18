#!/usr/bin/env bash
set -euo pipefail

REGION="${1:-}"

# --- Step 1: Validate region ---
if [[ -z "$REGION" ]]; then
  echo "Usage: $0 <region>"
  echo "Example: $0 apac"
  exit 1
fi

# Normalize to uppercase for comparison
REGION_UPPER=$(echo "$REGION" | tr '[:lower:]' '[:upper:]')

if [[ "$REGION_UPPER" != "APAC" ]]; then
  echo "ABORT: Incident is scoped to APAC only. Got region=$REGION. Stopping."
  exit 1
fi

echo "Region validated: APAC"

# --- Step 2: Confirm with incident commander ---
echo ""
echo "=== INCIDENT COMMANDER APPROVAL REQUIRED ==="
echo "This script will:"
echo "  1. Set inventory.reservation_policy=v2.4.2 for APAC"
echo "  2. Restart the policy cache worker"
echo ""
read -rp "Type YES to confirm incident commander approval: " APPROVAL

if [[ "$APPROVAL" != "YES" ]]; then
  echo "ABORT: Incident commander approval not confirmed. No changes made."
  exit 1
fi

echo "Approval confirmed."

# --- Step 3: Roll back reservation policy ---
echo ""
echo "Setting inventory.reservation_policy=v2.4.2 for APAC..."
# Replace with actual feature-flag CLI or API call:
# feature-flag-cli set --flag inventory.reservation_policy --value v2.4.2 --region apac
echo "(placeholder) feature-flag-cli set inventory.reservation_policy=v2.4.2 --region apac"
echo "Policy flag updated."

# --- Step 4: Restart policy cache worker ---
echo ""
echo "Restarting policy cache worker (not full inventory-api restart)..."
# Replace with actual restart command:
# kubectl rollout restart deployment/inventory-api-policy-cache -n inventory --region apac
echo "(placeholder) kubectl rollout restart deployment/inventory-api-policy-cache -n inventory --region apac"
echo "Policy cache worker restarted."

# --- Step 5: Wait and verify ---
echo ""
echo "Waiting 120 seconds for traffic to stabilize..."
sleep 120

echo ""
echo "=== VERIFICATION ==="

ERROR_RATE=$(curl -s "http://apm.internal/api/metrics?service=inventory-api&region=apac&metric=reservation_error_rate" | jq -r '.value // "unknown"')
CHECKOUT_SR=$(curl -s "http://apm.internal/api/metrics?service=checkout-web&region=apac&metric=success_rate" | jq -r '.value // "unknown"')

echo "inventory-api reservation error rate: $ERROR_RATE (target < 0.02)"
echo "checkout-web success rate: $CHECKOUT_SR (target > 0.985)"

# Threshold checks
if [[ "$ERROR_RATE" != "unknown" ]]; then
  if (( $(echo "$ERROR_RATE > 0.02" | bc -l) )); then
    echo "WARNING: Reservation error rate still above threshold. Consider escalating."
  else
    echo "Reservation error rate recovered."
  fi
fi

if [[ "$CHECKOUT_SR" != "unknown" ]]; then
  if (( $(echo "$CHECKOUT_SR < 0.985" | bc -l) )); then
    echo "WARNING: Checkout success rate still below threshold."
  else
    echo "Checkout success rate recovered."
  fi
fi

echo ""
echo "Remediation complete. Monitor for 30 minutes and watch for oversell events."
