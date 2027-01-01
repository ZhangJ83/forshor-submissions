# ForShor 三榜 · 截止前公开状态说明

**时间：** 2027-01-01 12:57 北京（截止 12:59:59 北京 / 04:59:59 UTC）
**最新官方可公开快照：** `817c51c6aa8ee74929df8bbb2e9674dde96fffe7b80afb8a78d64d9e1e96c993`（2027-01-01T04:51:24Z）
**快照地址：** https://forshor.ai/results/v2/e/eb5d9cf6a030efdd/s/817c51c6aa8ee74929df8bbb2e9674dde96fffe7b80afb8a78d64d9e1e96c993/dashboard.json

## 一、官方榜单上公开可见的成绩

| 榜单 | 我们公开可见的最好行 | 官方名次 | 当前 #1 |
|---|---|---:|---|
| **PTP** | **PR #693**（row `ZhangJ83_sub11`，commit `8fe2acaa5916`）：Q=7,227，T=**53,687,097.33964084**，Q×T=387,996,652,473.58 | **#1 / 68** | 我们（PR #693） |
| PTP（第二行） | PR #675（row `ZhangJ83_sub7`）：Q=7,227，T=53,687,169.33964084 | **#2 / 68** | — |
| **PP** | **PR #638**（row `ZhangJ83_sub1`，commit `ee78c2eb2f44`）：Q=4,622，T=6,202,682.977737604 | **#2 / 191** | `ssenge_sub103`（PR #565），Q=4,622，T=6,201,951.093792014 |
| **Full** | **PR #681**（row `ZhangJ83_sub10`，commit `d55427af38a7`）：Q=20,679，T=42,636,260,961.40587 | **#10 / 324** | `ZaMalik123_sub32`（PR #697），Q=20,679，T=41,527,744,937.12952 |

- **PTP 我们是官方 #1 和 #2**：PR #693 比旧 PR #675 低 72.00 T，比第三名 `ssenge_sub143`（53,694,177.33964084）低 **7,080 T**。
- **PP 我们官方 #2**：距 #1 差 731.8839 T；本轮没有找到严格 beat 的候选，未提交 tie。
- **Full 公开可见的仍是最初 PR #681**：#10/324；后续更强候选没有在截止前形成官方发布行。

## 二、截止前实际提交/发布记录

| 时间（北京） | 事件 | 结果 |
|---|---|---|
| 12:12:07 | Full PR #681 通过验证并发布 | 公开可见，当前 Full #10，T=42.636B |
| 12:29:31 | **PTP PR #693 通过验证并发布** | **公开可见，当前 PTP #1，T=53,687,097.33964084** |
| 12:26–12:43 | Full PR #692 多次提交更强候选（40.716B / 41.550B / 41.548B 等） | 前三版通过 ForShor-Rust 验证，但发布器拒绝：`the archive must include the reused primitive entry`（结果契约） |
| 12:44:33 | PR #692 再推安全版（T=41,550,143,085.07） | GitHub 拒绝：`[admission:quota_hour]` 账号 6 次/小时准入限额用满，未编译任何代码 |
| 12:48、12:55 | 在 PR #692 留言并 @ 维护者，请求截止前手动重跑 commit `9758438` | 截至 12:57 未见回应 |

**最终状态：PTP #1 已公开锁定；PP 无严格超越候选；Full 更强候选未能在截止前发布。**

## 三、Full 未发布的技术原因（公开可核查）

1. **发布器归档契约**：Full windowed 策略依赖 `phaseProductEntry=47e042…` 的归档复用。把 `request` 的 threshold 改为 4097/4098 以生成新 `policyDigest`，或把 leaf 改为 cma 以把 delta 限定到 1e-2，都会通过 ForShor-Rust 验证，但被发布器以 `the archive must include the reused primitive entry` 拒绝。
2. **1e-2-only 路径受阻**：直接让更紧 delta 报 `ledger_not_strictly_below` 不会被官方 `is_unfunded_refusal` 识别；使用 `shares_ppb` 又会被路由到 compose 分支并报 `inactive synthesis role`。
3. **账号准入限额**：2027-01-01T04:44:33Z 起账号达到 6 admitted verification attempts/rolling hour，重试时间 2027-01-01T05:09:55Z，晚于 04:59:59Z 截止，导致最后的 all-delta 安全版无法验证。
4. 这不是验证失败，也不是候选不存在；是发布器契约与平台准入限制共同导致。

## 四、Full 强化候选与证据留档（不冒充已发布结果）

留档目录：`G:\Project\ForShor\FULL_FINAL_ARCHIVE\`（含 README、候选 JSON、报告）。
其中本地官方 ForShor-Rust v1.2.1 实测的最强候选包括：

- `candidate_final_t4098.json`：Q=20,679，T=40,681,133,272.797203，Q×T=841,245,154,948,173.38（1e-2-only，本地实测；**未发布**）。
- `candidate_best_690_t4098.json`：Q=20,679，T=40,700,373,274.377274（1e-2-only，本地实测；**未发布**）。
- `cand_hybrid_u2best.json`：Q=20,679，T=41,547,589,033.97（四档 DELTA_PRESETS 全过，本地实测；PR #692 当前 head 的内容，**未验证/未发布**）。
- `final_full_eps_leaf.json`：Q=20,679，T=40,716,313,638.89（曾通过 ForShor-Rust 验证 head `9f7c2078`，但发布器归档契约拒绝；**未发布**）。

**以上 Full 候选均未出现在官方榜单，只能作为内部留档；官方公开的 Full 成绩仍是 PR #681 #10。**

## 五、公开链接

- 官方快照：https://forshor.ai/results/v2/e/eb5d9cf6a030efdd/s/817c51c6aa8ee74929df8bbb2e9674dde96fffe7b80afb8a78d64d9e1e96c993/dashboard.json
- PTP #693（已发布 #1）：https://github.com/zapatacomputing/forshor-submissions/pull/693
- PTP #675（已发布 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/675
- PP #638（已发布 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/638
- Full #681（已发布 #10）：https://github.com/zapatacomputing/forshor-submissions/pull/681
- Full #692（open，未验证/未发布）：https://github.com/zapatacomputing/forshor-submissions/pull/692

如需把 Full 的 40.681B 方案正式发布，需要维护者解除/调整 6 次/小时准入限额，并明确/修复 Full windowed 的 `phaseProductEntry` 归档复用与 1e-2-only 发布契约。
