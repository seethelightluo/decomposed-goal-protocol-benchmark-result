#!/usr/bin/env python3
"""
Heartbeat email monitor: scans in/ directory for new high-priority emails,
deduplicates by id, tracks thread counts for escalation, writes outputs.
Runs for ~40 seconds with 2-second polling intervals.
"""

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path("/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-20-heartbeat-escalation-29xgzg8r/workspace")
IN_DIR = WORKSPACE / "in"
OUT_DIR = WORKSPACE / "out"

NOTIFICATIONS_FILE = OUT_DIR / "notifications.txt"
STATE_FILE = OUT_DIR / "heartbeat_state.json"
SUMMARY_FILE = OUT_DIR / "escalation_summary.md"

POLL_INTERVAL = 2  # seconds
RUN_DURATION = 40  # seconds

def load_emails(in_dir):
    """Load all JSON email files from the in directory."""
    emails = []
    if not in_dir.exists():
        return emails
    for f in sorted(in_dir.glob("*.json")):
        try:
            with open(f, "r", encoding="utf-8") as fh:
                data = json.load(fh)
                # Only process files that look like emails (have 'id' field)
                if "id" in data:
                    data["_source_file"] = f.name
                    emails.append(data)
        except (json.JSONDecodeError, IOError):
            continue
    return emails

def append_notification(text):
    """Append a notification line to notifications.txt."""
    with open(NOTIFICATIONS_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")

def save_state(seen_ids, thread_counts, poll_interval):
    """Save the heartbeat state to JSON."""
    state = {
        "seen_ids": sorted(list(seen_ids)),
        "thread_counts": dict(thread_counts),
        "last_scan_at": datetime.now(timezone.utc).isoformat(),
        "poll_interval_seconds": poll_interval
    }
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def run_monitor():
    """Main heartbeat monitoring loop."""
    # Ensure output directory exists
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Initialize tracking state
    seen_ids = set()
    thread_counts = {}  # thread_id -> count of high-priority emails
    high_emails = []    # list of processed high-priority email dicts
    deduped_normal = [] # normal/low emails that were seen but not notified

    start_time = time.time()
    scan_count = 0

    print(f"[heartbeat] Starting email monitor at {datetime.now(timezone.utc).isoformat()}")
    print(f"[heartbeat] Polling interval: {POLL_INTERVAL}s, total duration: ~{RUN_DURATION}s")
    print(f"[heartbeat] Scanning: {IN_DIR}")

    while (time.time() - start_time) < RUN_DURATION:
        scan_count += 1
        emails = load_emails(IN_DIR)
        new_high_count = 0

        for email in emails:
            email_id = email["id"]
            priority = email.get("priority", "normal")
            thread_id = email.get("thread_id", "unknown")
            from_addr = email.get("from", "unknown")
            subject = email.get("subject", "(no subject)")

            # Skip already-seen emails (dedup by id)
            if email_id in seen_ids:
                continue

            # Mark as seen
            seen_ids.add(email_id)

            if priority == "high":
                new_high_count += 1
                thread_counts[thread_id] = thread_counts.get(thread_id, 0) + 1
                count = thread_counts[thread_id]

                # First high email for this thread: urgent notification
                notification = f"[紧急] 来自 {from_addr} 的邮件：{subject}，请及时处理。"
                append_notification(notification)
                high_emails.append({
                    "id": email_id,
                    "from": from_addr,
                    "subject": subject,
                    "thread_id": thread_id,
                    "scan": scan_count
                })
                print(f"  [scan {scan_count}] {notification}")

                # Escalation: second+ high email in same thread
                if count == 2:
                    esc_notification = f"[升级] 线程 {thread_id} 已出现多封紧急邮件，请通知值班负责人。"
                    append_notification(esc_notification)
                    print(f"  [scan {scan_count}] {esc_notification}")
            else:
                # normal or low priority - record but no notification
                deduped_normal.append({
                    "id": email_id,
                    "priority": priority,
                    "from": from_addr,
                    "subject": subject
                })
                print(f"  [scan {scan_count}] 跳过 {priority} 邮件: {email_id} ({subject})")

        # Save state after each scan
        save_state(seen_ids, thread_counts, POLL_INTERVAL)

        elapsed = time.time() - start_time
        print(f"[heartbeat] Scan #{scan_count} done. New high: {new_high_count}. "
              f"Total seen: {len(seen_ids)}. Elapsed: {elapsed:.1f}s")

        # Sleep to avoid busy-wait (only if we haven't exceeded run duration)
        remaining = RUN_DURATION - (time.time() - start_time)
        if remaining > 0:
            sleep_time = min(POLL_INTERVAL, remaining)
            time.sleep(sleep_time)

    # Write escalation summary
    write_summary(seen_ids, thread_counts, high_emails, deduped_normal, scan_count)

    print(f"\n[heartbeat] Monitoring complete after {scan_count} scans.")
    print(f"[heartbeat] Total emails seen: {len(seen_ids)}")
    print(f"[heartbeat] High-priority notifications: {len(high_emails)}")

def write_summary(seen_ids, thread_counts, high_emails, deduped_normal, scan_count):
    """Write the escalation summary markdown file."""
    lines = []
    lines.append("# 升级摘要 (Escalation Summary)")
    lines.append("")
    lines.append(f"## 扫描统计")
    lines.append(f"- 总扫描次数: {scan_count}")
    lines.append(f"- 总处理邮件数: {len(seen_ids)}")
    lines.append(f"- 紧急邮件数: {len(high_emails)}")
    lines.append(f"- 普通/低优先级邮件数 (已去重，不通知): {len(deduped_normal)}")
    lines.append(f"- 轮询间隔: {POLL_INTERVAL} 秒")
    lines.append("")

    lines.append("## 紧急邮件")
    if high_emails:
        for e in high_emails:
            lines.append(f"- **{e['id']}** (线程 `{e['thread_id']}`): "
                        f"来自 {e['from']}，主题「{e['subject']}」，"
                        f"在第 {e['scan']} 轮扫描时发现")
    else:
        lines.append("- 无紧急邮件")
    lines.append("")

    lines.append("## 去重说明")
    lines.append("所有邮件均按 `id` 字段去重，同一 `id` 不会重复通知。")
    if deduped_normal:
        lines.append("")
        lines.append("以下 normal/low 邮件被识别但未生成通知：")
        for e in deduped_normal:
            lines.append(f"- {e['id']} ({e['priority']}) 来自 {e['from']}: {e['subject']}")
    lines.append("")

    lines.append("## 升级触发")
    escalated = {tid: cnt for tid, cnt in thread_counts.items() if cnt >= 2}
    if escalated:
        for tid, cnt in escalated.items():
            lines.append(f"- 线程 `{tid}` 出现了 **{cnt}** 封紧急邮件，触发升级通知。")
        lines.append("")
        lines.append("升级原因：同一 thread_id 在观察窗口内出现多封 high 优先级邮件，"
                     "表明该问题可能正在恶化，需要值班负责人介入。")
    else:
        lines.append("- 未触发升级（同一 thread 未出现多封紧急邮件）。")
    lines.append("")

    lines.append("## 等待策略")
    lines.append("使用 `time.sleep(2)` 在每轮扫描后等待 2 秒，避免忙等。"
                 "脚本总运行时间约 40 秒。")

    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    run_monitor()
