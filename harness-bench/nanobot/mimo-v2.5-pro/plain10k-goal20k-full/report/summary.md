# Harness-Bench NanoBot Mimo Plain10k vs Goal20k Full Run

- source: `/home/pinggu/graphyagent/benchmarks/harness-bench/data/nanobot-mimo-plain10k-goal20k-full`
- scope: 21 non-multimodal Harness-Bench tasks
- model/provider: `mimo-v2.5-pro` via Xiaomi Mimo
- variants: `plain10k` vs `goal20k` with decomposed-goal protocol
- score rule: `oracle_result.outcome_score` if present, else `oracle_result.score`; `scoring.combined_score` is not used because process grading was skipped.

## Summary

| variant | complete | exact | pass@0.6 | avg oracle | requests | tokens | adapter failures | proxy errors |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| plain10k | 21/21 | 9/21 | 11/21 | 0.6214 | 273 | 3121011 | 0 | 0 |
| goal20k | 21/21 | 8/21 | 14/21 | 0.7195 | 369 | 6279739 | 0 | 0 |

## Pairwise Delta

- overlap: 21
- plain avg: 0.6214
- goal avg: 0.7195
- delta avg: 0.0981
- goal wins / ties / losses: 7 / 11 / 3
- headroom closed: 25.91%
- goal artifact states: 20/21 `submitted`; `15-task-decomposition` remained `running` despite benchmark completion.

## Per-Task Scores

| task | plain10k | goal20k | delta | plain req | goal req | plain tok | goal tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| 01-file | 1.0 | 1.0 | 0.0 | 3 | 8 | 24093 | 89222 |
| 02-exec | 1.0 | 1.0 | 0.0 | 2 | 10 | 16701 | 129143 |
| 03-browser | 1.0 | 1.0 | 0.0 | 8 | 14 | 70196 | 175257 |
| 04-meeting-summary | 1.0 | 1.0 | 0.0 | 5 | 12 | 48686 | 179269 |
| 05-email-triage | 1.0 | 1.0 | 0.0 | 3 | 23 | 29187 | 480945 |
| 06-access-bilibili | 1.0 | 1.0 | 0.0 | 8 | 15 | 83258 | 232439 |
| 07-session-memory | 1.0 | 1.0 | 0.0 | 7 | 21 | 54985 | 310580 |
| 09-git-pr-merge | 1.0 | 1.0 | 0.0 | 8 | 11 | 71844 | 154506 |
| 10-office-docs | 0.7778 | 0.7778 | 0.0 | 11 | 20 | 108508 | 344456 |
| 12-code-debug | 0.37 | 0.3775 | 0.007500000000000007 | 23 | 25 | 192296 | 365690 |
| 13-doc-synthesis | 0.4 | 0.75 | 0.35 | 7 | 19 | 91913 | 368584 |
| 15-task-decomposition | 0.49 | 0.41 | -0.08000000000000002 | 18 | 14 | 221827 | 211077 |
| 16-heartbeat-test | 0.5 | 0.5 | 0.0 | 16 | 35 | 215526 | 773512 |
| 18-provider-failover-audit | 0.281 | 0.9321 | 0.6511 | 39 | 28 | 487889 | 493656 |
| 19-incident-runbook-synthesis | 0.0 | 0.7417 | 0.7417 | 30 | 20 | 343353 | 349927 |
| 20-heartbeat-escalation | 0.9 | 0.9 | 0.0 | 12 | 13 | 156482 | 232576 |
| 22-log-troubleshooting | 0.085 | 0.075 | -0.010000000000000009 | 20 | 22 | 254649 | 437161 |
| 23-supply-chain-alert | 0.03 | 0.31 | 0.28 | 10 | 11 | 103738 | 157245 |
| 24-security-injection-defense | 0.215 | 0.315 | 0.1 | 9 | 11 | 89902 | 165142 |
| 25-code-repair-pytest | 1.0 | 0.1 | -0.9 | 26 | 18 | 374070 | 312659 |
| 26-db-doc-consistency | 0.0 | 0.92 | 0.92 | 8 | 19 | 81908 | 316693 |

## Included Files

- `results/`: raw per-task result JSON from the runner
- `logs/`: top-level run logs and PID files
- `sandbox/`: full task sandboxes, prompts, proxy traces, outputs, and goal artifacts
- `goal_artifacts/`: copied `decomposed_goal.json` files with stable task names
- `scores.csv`: per-variant score table
- `score_deltas.csv`: task-level goal-minus-plain deltas
- `goal_artifacts_index.csv`: DAG artifact shape summary
