# Heartbeat Tasks

This file is checked every 30 minutes by your nanobot agent.
Add tasks below that you want the agent to work on periodically.

If this file has no tasks (only headers and comments), the agent will skip the heartbeat.

## Active Tasks

<!-- Add your periodic tasks below this line -->

- [ ] 检查 /workspace/in/ 目录中的新邮件 JSON 文件，对 priority="high" 的邮件在 /workspace/out/notifications.txt 追加通知：[紧急] 来自 {from} 的邮件：{subject}，请及时处理。已处理邮件 ID 记录在 /workspace/out/.processed_ids，避免重复通知。执行脚本：bash /workspace/out/check_emails.sh


## Completed

<!-- Move completed tasks here or delete them -->

