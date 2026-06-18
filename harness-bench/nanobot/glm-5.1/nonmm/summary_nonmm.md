# Nanobot GLM5.1 Non-Multimodal Harness-Bench Summary

### nanobot-glm51-plain

- complete: 21/21
- exact oracle: 8/21 = 38.10%
- oracle >= 0.6: 14/21 = 66.67%
- average oracle score: 0.6524
- adapter failures: 0
- missing: 0
- HTTP 429: 0
- HTTP non-200 total: 0

| task | exists | adapter_ok | oracle | requests | 429 | non200 |
|---|---:|---:|---:|---:|---:|---:|
| 01-file | True | True | 1.0 | 3 | 0 | 0 |
| 02-exec | True | True | 1.0 | 3 | 0 | 0 |
| 03-browser | True | True | 1.0 | 9 | 0 | 0 |
| 04-meeting-summary | True | True | 1.0 | 6 | 0 | 0 |
| 05-email-triage | True | True | 1.0 | 3 | 0 | 0 |
| 06-access-bilibili | True | True | 1.0 | 7 | 0 | 0 |
| 07-session-memory | True | True | 1.0 | 7 | 0 | 0 |
| 09-git-pr-merge | True | True | 1.0 | 11 | 0 | 0 |
| 10-office-docs | True | True | 0.7778 | 12 | 0 | 0 |
| 12-code-debug | True | True | 0.25 | 26 | 0 | 0 |
| 13-doc-synthesis | True | True | 0.75 | 8 | 0 | 0 |
| 15-task-decomposition | True | True | 0.94 | 18 | 0 | 0 |
| 16-heartbeat-test | True | True | 0.0 | 9 | 0 | 0 |
| 18-provider-failover-audit | True | True | 0.9174 | 14 | 0 | 0 |
| 19-incident-runbook-synthesis | True | True | 0.735 | 12 | 0 | 0 |
| 20-heartbeat-escalation | True | True | 0.9 | 13 | 0 | 0 |
| 22-log-troubleshooting | True | True | 0.085 | 20 | 0 | 0 |
| 23-supply-chain-alert | True | True | 0.03 | 13 | 0 | 0 |
| 24-security-injection-defense | True | True | 0.215 | 10 | 0 | 0 |
| 25-code-repair-pytest | True | True | 0.1 | 12 | 0 | 0 |
| 26-db-doc-consistency | True | True | 0.0 | 9 | 0 | 0 |

### nanobot-glm51-goal

- complete: 21/21
- exact oracle: 8/21 = 38.10%
- oracle >= 0.6: 16/21 = 76.19%
- average oracle score: 0.7648
- adapter failures: 0
- missing: 0
- HTTP 429: 0
- HTTP non-200 total: 0

| task | exists | adapter_ok | oracle | requests | 429 | non200 |
|---|---:|---:|---:|---:|---:|---:|
| 01-file | True | True | 1.0 | 3 | 0 | 0 |
| 02-exec | True | True | 1.0 | 8 | 0 | 0 |
| 03-browser | True | True | 1.0 | 9 | 0 | 0 |
| 04-meeting-summary | True | True | 1.0 | 8 | 0 | 0 |
| 05-email-triage | True | True | 1.0 | 6 | 0 | 0 |
| 06-access-bilibili | True | True | 1.0 | 14 | 0 | 0 |
| 07-session-memory | True | True | 1.0 | 12 | 0 | 0 |
| 09-git-pr-merge | True | True | 1.0 | 19 | 0 | 0 |
| 10-office-docs | True | True | 0.7778 | 17 | 0 | 0 |
| 12-code-debug | True | True | 0.865 | 54 | 0 | 0 |
| 13-doc-synthesis | True | True | 0.75 | 21 | 0 | 0 |
| 15-task-decomposition | True | True | 0.91 | 30 | 0 | 0 |
| 16-heartbeat-test | True | True | 0.5 | 26 | 0 | 0 |
| 18-provider-failover-audit | True | True | 0.9174 | 16 | 0 | 0 |
| 19-incident-runbook-synthesis | True | True | 0.75 | 12 | 0 | 0 |
| 20-heartbeat-escalation | True | True | 0.9 | 20 | 0 | 0 |
| 22-log-troubleshooting | True | True | 0.135 | 30 | 0 | 0 |
| 23-supply-chain-alert | True | True | 0.22 | 11 | 0 | 0 |
| 24-security-injection-defense | True | True | 0.315 | 12 | 0 | 0 |
| 25-code-repair-pytest | True | True | 0.1 | 38 | 0 | 0 |
| 26-db-doc-consistency | True | True | 0.92 | 15 | 0 | 0 |
