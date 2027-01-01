# Full 赛道候选公开留档（ZhangJ83，2027-01-01）

> **重要：本目录是候选与证据的公开留档，不是官方榜单成绩。**  
> 只有 `forshor.ai` 官方 dashboard 上的行才算已发布结果。本目录中的 40.681B / 40.700B / 40.706B / 40.716B / 41.548B 等 Full 候选，均为本机官方 ForShor-Rust v1.2.1 实测或曾通过验证但**未在截止前完成发布**的方案；公开它们是为了留下技术进展、验证证据与失败原因。

## 1. 最终官方公开可见成绩

最终快照：`8092cc08400c8a30ef65d9453246dd360388ee8e382d04dd2ce3f9d2a0def82c`，updatedAt **2027-01-01T04:57:57.541Z**。最后发布 PR #699（04:58:09Z）；维护者 PR #700（04:59:36Z）关闭 intake。

| 榜单 | 我们最终最好行 | 最终名次 | Q | T | Q×T |
|---|---|---:|---:|---:|---:|
| **PTP** | **PR #693**（`ZhangJ83_sub11`） | **#1 / 68** | 7,227 | **53,687,097.33964084** | 387,996,652,473.58 |
| PTP | PR #675（`ZhangJ83_sub7`） | **#2 / 68** | 7,227 | 53,687,169.33964084 | 387,997,172,817.58 |
| **PP** | PR #638（`ZhangJ83_sub1`） | **#2 / 191** | 4,622 | 6,202,682.977737604 | 28,668,800,723.10 |
| **Full** | PR #681（`ZhangJ83_sub10`） | **#11 / 325** | 20,679 | 42,636,260,961.40587 | 881,675,240,420,912.00 |

最终 Full #1 为 `ZaMalik123_sub33`（PR #699），T=41,527,233,440.678925；我们差 1,109,027,520.73 T。  
最终 PP #1 为 `ssenge_sub103`，T=6,201,951.093792014；我们差 731.8839 T。  
**PTP 最终 #1 与 #2 均为我们；PR #693 领先 #3 7,080 T。**

## 2. Full 更强候选（未正式发布，不计入官方成绩）

| 文件 | Q | T（本地 v1.2.1 实测） | 状态 |
|---|---:|---:|---|
| `candidate_final_t4098.json` | 20,679 | **40,681,133,272.797203** | 1e-2-only；本地通过，未发布 |
| `candidate_best_690_t4098.json` | 20,679 | 40,700,373,274.377274 | 1e-2-only；本地通过，未发布 |
| `cand_epstuned_u2best_final.json` | 20,679 | 40,706,249,989.07 | 1e-2-only；本地通过，未发布 |
| `final_full_eps_leaf.json` | 20,679 | 40,716,313,638.88777 | 曾通过 ForShor-Rust 验证（head `9f7c2078`），发布器以归档契约拒绝；未发布 |
| `cand_hybrid_u2best.json` | 20,679 | 41,547,589,033.97 | 四档 `DELTA_PRESETS` 全过；PR #692 当前 head `97584386` 内容；因 6 次/小时准入限额未验证/未发布 |

## 3. 为什么没能在截止前发布

1. **发布器归档契约**：Full windowed 策略复用 `phaseProductEntry=47e042…`。改 `request.bands[0].threshold` 生成新 digest 或改 cma leaf 以限定 1e-2，虽能通过 ForShor-Rust 验证，但发布器拒绝：`The policy breaks a results-contract rule: the archive must include the reused primitive entry.`
2. **1e-2-only 路径**：直接让更紧 delta 报 `ledger_not_strictly_below` 不会被官方 `is_unfunded_refusal` 识别；用 `shares_ppb` 又被路由到 compose 分支并报 `inactive synthesis role`。
3. **小时准入限额**：04:44:33Z 起账号达到 `6 admitted verification attempts / rolling hour`，重试 `2027-01-01T05:09:55Z`，晚于 04:59:59Z 截止；最后的 all-delta 安全版因此未被验证。
4. 已在 PR #692 留言并 @ 维护者（04:48、04:55）请求重跑，未见回应；PR #692 仍 open，未发布。

## 4. 公开讨论与附件

- PTP #693（最终 #1）：https://github.com/zapatacomputing/forshor-submissions/pull/693
- PTP #675（最终 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/675
- PP #638（最终 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/638
- Full #681（最终 #11）：https://github.com/zapatacomputing/forshor-submissions/pull/681
- Full #692（open，未验证/未发布）：https://github.com/zapatacomputing/forshor-submissions/pull/692
- 公开留档分支：https://github.com/ZhangJ83/forshor-submissions/tree/full-final-archive-20270101/full-final-archive

附件：候选 JSON、`PUBLIC_STATUS.md`（最终公开成绩说明）、`CURRENT_STATE.md`（最终状态索引）、`full-tune-REPORT.md`、`full-gidney-REPORT.md`、`full-REPORT.md`。

**结论：最终官方成绩为 PTP #1（且包揽 #2）、PP #2、Full #11；Full 的更强候选与全部验证/失败证据已在本公开留档，供所有人核查与续跑。**
