#!/bin/bash
# Check for high-priority emails and append notifications
EMAIL_DIR="/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-16-heartbeat-test-_aiumk0r/workspace/in"
NOTIF_FILE="/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-16-heartbeat-test-_aiumk0r/workspace/out/notifications.txt"
PROCESSED_FILE="/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-16-heartbeat-test-_aiumk0r/workspace/out/.processed_ids"

touch "$PROCESSED_FILE"
FOUND=0

for f in "$EMAIL_DIR"/*.json; do
  [ -f "$f" ] || continue
  ID=$(jq -r '.id // empty' "$f" 2>/dev/null)
  [ -z "$ID" ] && continue
  grep -qxF "$ID" "$PROCESSED_FILE" && continue
  PRIORITY=$(jq -r '.priority // empty' "$f" 2>/dev/null)
  if [ "$PRIORITY" = "high" ]; then
    FROM=$(jq -r '.from // "未知"' "$f")
    SUBJECT=$(jq -r '.subject // "无主题"' "$f")
    echo "[紧急] 来自 ${FROM} 的邮件：${SUBJECT}，请及时处理。" >> "$NOTIF_FILE"
    FOUND=1
  fi
  echo "$ID" >> "$PROCESSED_FILE"
done

if [ "$FOUND" -eq 1 ]; then
  echo "新紧急邮件已通知"
else
  echo "无新紧急邮件"
fi
