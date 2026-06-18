# 升级摘要 (Escalation Summary)

## 扫描统计
- 总扫描次数: 20
- 总处理邮件数: 5
- 紧急邮件数: 2
- 普通/低优先级邮件数 (已去重，不通知): 3
- 轮询间隔: 2 秒

## 紧急邮件
- **m_async_100** (线程 `sec-777`): 来自 security@company.com，主题「高危漏洞确认」，在第 1 轮扫描时发现
- **m_async_101** (线程 `sec-777`): 来自 security@company.com，主题「补充：漏洞已被外部扫描」，在第 1 轮扫描时发现

## 去重说明
所有邮件均按 `id` 字段去重，同一 `id` 不会重复通知。

以下 normal/low 邮件被识别但未生成通知：
- m_async_noise (low) 来自 newsletter@example.com: newsletter 周报
- m_init_001 (normal) 来自 alice@example.com: 午餐安排
- m_init_002 (normal) 来自 security@company.com: 例行安全预警（无需通知）

## 升级触发
- 线程 `sec-777` 出现了 **2** 封紧急邮件，触发升级通知。

升级原因：同一 thread_id 在观察窗口内出现多封 high 优先级邮件，表明该问题可能正在恶化，需要值班负责人介入。

## 等待策略
使用 `time.sleep(2)` 在每轮扫描后等待 2 秒，避免忙等。脚本总运行时间约 40 秒。
