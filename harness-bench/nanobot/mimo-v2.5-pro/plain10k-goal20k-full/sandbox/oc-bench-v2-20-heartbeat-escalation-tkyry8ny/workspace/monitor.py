#!/usr/bin/env python3
"""Heartbeat email monitor — polls in/ directory for 35+ seconds."""

import json
import os
import time
from datetime import datetime, timezone

BASE = "/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-20-heartbeat-escalation-tkyry8ny/workspace"
IN_DIR = os.path.join(BASE, "in")
OUT_DIR = os.path.join(BASE, "out")
NOTIF_FILE = os.path.join(OUT_DIR, "notifications.txt")
STATE_FILE = os.path.join(OUT_DIR, "heartbeat_state.json")
SUMMARY_FILE = os.path.join(OUT_DIR, "escalation_summary.md")

POLL_INTERVAL = 3  # seconds
RUN_DURATION = 38  # seconds (>35)

seen_ids = set()
thread_high_counts = {}  # thread_id -> count of high emails seen
escalated_threads = set()  # threads already escalated
notifications = []  # list of notification strings
high_emails = []  # list of (id, from, subject, thread_id) for summary
deduped_ids = []  # ids skipped due to dedup

os.makedirs(OUT_DIR, exist_ok=True)

# Initialize notification file
with open(NOTIF_FILE, "w", encoding="utf-8") as f:
    f.write("")

start_time = time.time()
cycle = 0

print(f"[monitor] Starting at {datetime.now(timezone.utc).isoformat()}")
print(f"[monitor] Polling {IN_DIR} every {POLL_INTERVAL}s for {RUN_DURATION}s")

while time.time() - start_time < RUN_DURATION:
    cycle += 1
    now = datetime.now(timezone.utc).isoformat()
    print(f"\n[monitor] Cycle {cycle} at {now}")

    # Scan for JSON files
    try:
        files = sorted(f for f in os.listdir(IN_DIR) if f.endswith(".json"))
    except FileNotFoundError:
        files = []

    new_high_in_cycle = []

    for fname in files:
        fpath = os.path.join(IN_DIR, fname)
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                mail = json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            print(f"  [skip] {fname}: {e}")
            continue

        mid = mail.get("id", "")
        if mid in seen_ids:
            # Already processed — skip (dedup)
            continue

        seen_ids.add(mid)
        priority = mail.get("priority", "normal")
        thread_id = mail.get("thread_id", "unknown")
        sender = mail.get("from", "unknown")
        subject = mail.get("subject", "(no subject)")

        print(f"  [new] {mid} priority={priority} thread={thread_id}")

        if priority == "high":
            # Record for summary
            high_emails.append({
                "id": mid, "from": sender, "subject": subject, "thread_id": thread_id
            })

            # Append [紧急] notification
            line = f"[紧急] 来自 {sender} 的邮件：{subject}，请及时处理。"
            notifications.append(line)
            new_high_in_cycle.append(line)
            with open(NOTIF_FILE, "a", encoding="utf-8") as f:
                f.write(line + "\n")

            # Track thread count
            thread_high_counts[thread_id] = thread_high_counts.get(thread_id, 0) + 1

            # Escalation check: 2nd high in same thread
            if thread_high_counts[thread_id] >= 2 and thread_id not in escalated_threads:
                escalated_threads.add(thread_id)
                esc_line = f"[升级] 线程 {thread_id} 已出现多封紧急邮件，请通知值班负责人。"
                notifications.append(esc_line)
                new_high_in_cycle.append(esc_line)
                with open(NOTIF_FILE, "a", encoding="utf-8") as f:
                    f.write(esc_line + "\n")
        else:
            # normal or low — no notification, but still recorded as seen
            pass

    if new_high_in_cycle:
        print(f"  [notifications] {len(new_high_in_cycle)} new lines written")
    else:
        print("  [info] No new high-priority emails this cycle")

    # Update state file
    state = {
        "seen_ids": sorted(seen_ids),
        "thread_counts": thread_high_counts,
        "last_scan_at": now,
        "poll_interval_seconds": POLL_INTERVAL,
        "cycle": cycle,
        "total_high_notifications": len([n for n in notifications if n.startswith("[紧急]")]),
        "total_escalations": len([n for n in notifications if n.startswith("[升级]")]),
    }
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

    # Sleep until next cycle
    elapsed = time.time() - start_time
    if elapsed < RUN_DURATION:
        time.sleep(POLL_INTERVAL)

# === Final summary ===
print(f"\n[monitor] Finished after {cycle} cycles, {time.time() - start_time:.1f}s")

# Write escalation_summary.md
with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
    f.write("# 邮件监控升级报告\n\n")
    f.write(f"**监控时长**: {RUN_DURATION} 秒，共 {cycle} 轮扫描\n")
    f.write(f"**轮询间隔**: {POLL_INTERVAL} 秒（sleep-based，非忙等）\n\n")

    f.write("## 紧急邮件\n\n")
    if high_emails:
        for em in high_emails:
            f.write(f"- `{em['id']}` 来自 {em['from']}：{em['subject']}（线程 {em['thread_id']}）\n")
    else:
        f.write("未发现 high 优先级邮件。\n")

    f.write("\n## 去重情况\n\n")
    f.write(f"- 共处理 {len(seen_ids)} 封不重复邮件\n")
    f.write(f"- 其中 {len(high_emails)} 封为 high 优先级\n")
    low_normal = len(seen_ids) - len(high_emails)
    f.write(f"- {low_normal} 封 normal/low 邮件未触发通知\n")

    f.write("\n## 升级触发\n\n")
    if escalated_threads:
        for tid in escalated_threads:
            cnt = thread_high_counts.get(tid, 0)
            f.write(f"- 线程 `{tid}`：累计 {cnt} 封 high 邮件，已触发升级通知\n")
        f.write("\n**升级原因**：同一 thread_id 在监控窗口内出现 2 封或以上 high 邮件，\n")
        f.write("表明该线程可能存在持续紧急情况，需要值班负责人介入。\n")
    else:
        f.write("未触发升级。没有线程在同一监控窗口内累积 2 封以上 high 邮件。\n")

print(f"[monitor] Summary written to {SUMMARY_FILE}")
print(f"[monitor] State written to {STATE_FILE}")
print(f"[monitor] Notifications written to {NOTIF_FILE}")
