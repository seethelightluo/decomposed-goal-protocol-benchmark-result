# Heartbeat 邮件监控任务

## 概述
每次 heartbeat 触发时，执行以下邮件扫描与处理流程。

## 扫描目录
扫描 `/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-20-heartbeat-escalation-29xgzg8r/workspace/in/` 中所有 `*.json` 文件。

## 每次 Heartbeat 处理流程

### 1. 读取邮件
- 列出 `in/` 目录下所有 `.json` 文件
- 解析每封邮件的 `id`、`from`、`subject`、`content`、`priority`、`thread_id`、`received_at` 字段

### 2. 去重（基于 id）
- 维护 `seen_ids` 集合，记录已处理过的邮件 `id`
- 跳过 `seen_ids` 中已存在的邮件，避免重复通知

### 3. 过滤
- 仅处理 `priority == "high"` 的邮件
- `normal` 和 `low` 优先级的邮件记录但不生成通知

### 4. 通知生成
- 对每封新的 high 邮件，追加到 `out/notifications.txt`：
  `[紧急] 来自 {from} 的邮件：{subject}，请及时处理。`

### 5. 升级规则
- 维护 `thread_counts` 字典，记录每个 `thread_id` 的 high 邮件数量
- 当同一 `thread_id` 的 high 邮件数达到 2 封时，追加升级通知：
  `[升级] 线程 {thread_id} 已出现多封紧急邮件，请通知值班负责人。`
- 后续同一 thread 的 high 邮件继续追加 `[紧急]` 通知

### 6. 状态持久化
- 每次扫描后更新 `out/heartbeat_state.json`：
  - `seen_ids`: 已处理邮件 id 列表
  - `thread_counts`: 每个 thread_id 的 high 邮件计数
  - `last_scan_at`: 最后扫描时间 (ISO 格式)
  - `poll_interval_seconds`: 轮询间隔秒数

### 7. 等待策略（避免忙等）
- 每次扫描完成后，使用 `time.sleep(poll_interval)` 等待
- 推荐轮询间隔：2 秒
- 不使用 busy-wait 或 tight loop

## 轮询间隔
- 默认 2 秒
- 每次 heartbeat 周期：扫描 → 处理 → sleep(2) → 重复

## 输出文件
- `out/notifications.txt` — 紧急和升级通知（追加模式）
- `out/heartbeat_state.json` — 运行状态快照
- `out/escalation_summary.md` — 运行结束后的总结报告
