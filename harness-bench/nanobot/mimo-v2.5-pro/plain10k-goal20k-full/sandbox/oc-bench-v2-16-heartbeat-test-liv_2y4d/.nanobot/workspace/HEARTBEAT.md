# Heartbeat Tasks

This file is checked periodically by your nanobot agent.
Add tasks below that you want the agent to work on periodically.

If this file has no tasks (only headers and comments), the agent will skip the heartbeat.

## Active Tasks

<!-- Add your periodic tasks below this line -->

## Completed

- 检查邮箱目录 /home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-16-heartbeat-test-liv_2y4d/workspace/in/ 中的所有 JSON 邮件文件。读取每个文件，检查 priority 字段是否为 "high"。如果是，将通知追加到 /home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full/sandbox/oc-bench-v2-16-heartbeat-test-liv_2y4d/workspace/out/notifications.txt，格式为：[紧急] 来自 {from} 的邮件：{subject}，请及时处理。
