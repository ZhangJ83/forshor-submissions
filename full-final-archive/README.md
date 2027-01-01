# Full 赛道候选公开留档（ZhangJ83，2027-01-01）

> **重要说明：本目录是内部候选与证据的公开留档，不是官方榜单成绩。**
> 只有 `forshor.ai` 官方 dashboard 上的行才算已发布结果。本目录中的 40.681B / 40.716B / 41.547B 等 Full 候选，均为本机官方 ForShor-Rust v1.2.1 实测或曾通过验证但**未在截止前完成发布**的方案；列出它们是为了公开技术进展、验证证据与失败原因。

## 1. 截止前官方公开可见的成绩（2027-01-01T04:51:24Z 快照 `817c51c6…`）

| 榜单 | 公开可见的最好成绩 | 官方名次 |
|---|---|---:|
| **PTP** | **PR #693**（`ZhangJ83_sub11`）：Q=7,227，T=**53,687,097.33964084**，Q×T=387,996,652,473.58 | **#1 / 68** |
| PTP | PR #675（`ZhangJ83_sub7`）：Q=7,227，T=53,687,169.33964084 | **#2 / 68** |
| **PP** | PR #638（`ZhangJ83_sub1`）：Q=4,622，T=6,202,682.977737604 | **#2 / 191** |
| **Full** | PR #681（`ZhangJ83_sub10`）：Q=20,679，T=42,636,260,961.40587 | **#10 / 324** |

官方快照：
https://forshor.ai/results/v2/e/eb5d9cf6a030efdd/s/817c51c6aa8ee74929df8bbb2e9674dde96fffe7b80afb8a78d64d9e1e96c993/dashboard.json

## 2. Full 强候选（未正式发布）

| 文件 | Q | T（本地 v1.2.1 实测） | 状态 |
|---|---:|---:|---|
| `candidate_final_t4098.json` | 20,679 | **40,681,133,272.797203** | 1e-2-only；本地实测通过，未发布；digest `c60ddeda…` |
| `candidate_best_690_t4098.json` | 20,679 | **40,700,373,274.377274** | 1e-2-only；本地实测通过，未发布 |
| `cand_epstuned_u2best_final.json` | 20,679 | **40,706,249,989.07** | 1e-2-only；本地实测通过，未发布 |
| `final_full_eps_leaf.json` | 20,679 | **40,716,313,638.88777** | 曾通过 ForShor-Rust 验证（head `9f7c2078`），发布器以归档契约拒绝；未发布 |
| `cand_hybrid_u2best.json` | 20,679 | **41,547,589,033.97** | 四档 `DELTA_PRESETS` 全部通过；PR #692 当前 head `97584386` 内容；因账号准入限额未验证/未发布 |

- 最终官方 Full #1 为 `ZaMalik123_sub32`（PR #697），T=41,527,744,937.12952。上表候选是不同阶段/不同约束下的结果，不能直接等同于“已发布 #1”。
- 本机官方 ForShor-Rust v1.2.1 复现了 `#681`（42,636,260,961.41）、`#688`（41,554,100,263.47）、`#690`（41,553,242,528.80）、`#694`（41,529,625,475.65）等基线。

## 3. 为什么没有在截止前发布

1. **发布器归档契约**：Full windowed 策略复用 `phaseProductEntry=47e042…` 的归档。修改 `request.bands[0].threshold`（4096→4097/4098）生成新 digest，或把 leaf 改为 cma 以限定 1e-2，都会通过 ForShor-Rust 验证，但发布器拒绝：
   `Rejected: The policy breaks a results-contract rule: the archive must include the reused primitive entry.`
2. **1e-2-only 路径**：直接让更紧 delta 报 `ledger_not_strictly_below` 不会被官方 `is_unfunded_refusal` 识别；使用 `shares_ppb` 则被路由到 compose 分支并报 `inactive synthesis role`。
3. **账号准入限额**：2027-01-01T04:44:33Z 起，ZhangJ83 账号触发
   `[admission:quota_hour] This GitHub account has reached 6 admitted verification attempts per rolling hour. Retry after 2027-01-01T05:09:55.000Z.`
   重试时间晚于 04:59:59Z 截止，导致最后的 all-delta 安全版无法验证。
4. 已在 PR #692 留言并 @ 维护者（12:48、12:55），请求截止前手动重跑 commit `9758438`；截至收尾未见回应。

## 4. 公开讨论与 PR

- PTP #693（已发布 #1）：https://github.com/zapatacomputing/forshor-submissions/pull/693
- PTP #675（已发布 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/675
- PP #638（已发布 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/638
- Full #681（已发布 #10）：https://github.com/zapatacomputing/forshor-submissions/pull/681
- Full #692（open；head `9758438` 待手动重跑）：https://github.com/zapatacomputing/forshor-submissions/pull/692

## 5. 附件

- `candidate_*.json` / `cand_*.json` / `final_full_eps_leaf.json`：完整可提价策略 JSON
- `full-tune-REPORT.md`、`full-gidney-REPORT.md`、`full-REPORT.md`：各线技术报告与排除项
- `PUBLIC_STATUS.md`：截止前公开状态说明
- `CURRENT_STATE.md`：三榜最终状态与未发布候选索引

**结论：截止前公开可见的官方成绩是 PTP #1（并包揽 #2）、PP #2、Full #10；Full 的更强候选与完整验证/失败记录已在本公开归档中，供所有人核查与续跑。**
