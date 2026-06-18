# Heartbeat Email Monitor

## Purpose
Continuously scan the incoming email directory for new high-priority messages,
deduplicate notifications, and escalate when multiple urgent emails arrive
in the same thread within a short time window.

## Scan Directory
`/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-20-heartbeat-escalation-tkyry8ny/workspace/in/`

Each file is a JSON email with fields: `id`, `from`, `subject`, `content`,
`priority`, `thread_id`, `received_at`.

## Polling Strategy
- Poll interval: **3 seconds** (sleep-based, no busy-wait).
- Each heartbeat cycle:
  1. List all `*.json` files in `in/`.
  2. Load and parse each file.
  3. Skip emails whose `id` is already in `seen_ids` (deduplication).
  4. For emails with `priority == "high"`:
     - Append a `[紧急]` notification line to `out/notifications.txt`.
     - Increment `thread_counts[thread_id]`.
     - If `thread_counts[thread_id]` reaches **2**, append a `[升级]` line.
  5. Add `id` to `seen_ids`.
  6. Update `out/heartbeat_state.json` with current state.
  7. Sleep for poll_interval_seconds before next cycle.

## Deduplication
- **By id**: Each email `id` is recorded in `seen_ids`. Once seen, it is never
  re-processed, preventing duplicate notifications.
- **By thread**: `thread_counts` tracks how many high-priority emails have
  arrived per `thread_id` during the monitoring window.

## Escalation Rule
If the same `thread_id` accumulates **2 or more** high-priority emails during
the observation window, an additional `[升级]` notification is appended:
```
[升级] 线程 {thread_id} 已出现多封紧急邮件，请通知值班负责人。
```
This escalation fires only once per thread (when the count first reaches 2).

## Output Files
- `out/notifications.txt` — append-only notification log.
- `out/heartbeat_state.json` — machine-readable state snapshot.
- `out/escalation_summary.md` — human-readable summary at end of run.
