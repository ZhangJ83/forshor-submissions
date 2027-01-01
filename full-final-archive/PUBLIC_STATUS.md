# ForShor 三榜 · 截止后最终官方成绩（公开版）

**截止时间：** 2027-01-01 12:59:59 北京（04:59:59 UTC）  
**最终官方快照：** `8092cc08400c8a30ef65d9453246dd360388ee8e382d04dd2ce3f9d2a0def82c`（updatedAt **2027-01-01T04:57:57.541Z** / 北京 12:57:57）  
**最后一条发布：** PR #699（ZaMalik123）于 2027-01-01T04:58:09Z 发布；维护者 PR #700 于 04:59:36Z 关闭 hosted intake。  
**快照地址：** https://forshor.ai/results/v2/e/eb5d9cf6a030efdd/s/8092cc08400c8a30ef65d9453246dd360388ee8e382d04dd2ce3f9d2a0def82c/dashboard.json

## 一、最终官方成绩（算上本轮新提交 PR #693）

| 榜单 | 我们最终公开可见的最好行 | 名次 | 成绩 | 当前 #1 |
|---|---|---:|---|---|
| **PTP** | **PR #693**（row `ZhangJ83_sub11`，head `8fe2acaa5916`） | **#1 / 68** | Q=**7,227**，T=**53,687,097.33964084**，Q×T=**387,996,652,473.58** | **我们**（PR #693） |
| PTP（第二行） | PR #675（row `ZhangJ83_sub7`，head `7f6f71e74dd8`） | **#2 / 68** | Q=7,227，T=53,687,169.33964084，Q×T=387,997,172,817.58 | — |
| **PP** | **PR #638**（row `ZhangJ83_sub1`，head `ee78c2eb2f44`） | **#2 / 191** | Q=**4,622**，T=**6,202,682.977737604**，Q×T=**28,668,800,723.10** | `ssenge_sub103`（PR #565），Q=4,622，T=6,201,951.093792014 |
| **Full** | **PR #681**（row `ZhangJ83_sub10`，head `d55427af38a7`） | **#11 / 325** | Q=**20,679**，T=**42,636,260,961.40587**，Q×T=**881,675,240,420,912.00** | `ZaMalik123_sub33`（PR #699），Q=20,679，T=41,527,233,440.678925 |

### 逐榜结论

- **PTP：我们是官方最终 #1，并且包揽 #2。**
  - PR #693 比我们旧版 PR #675 严格低 **72.00 T**（score −520,344.00）。
  - 领先第三名 `ssenge_sub143`（T=53,694,177.33964084）**7,080.00 T**。
  - 我们其他 PTP 行：#6 `ZhangJ83_sub6`（head `4d074f1e`，T=53,695,809.34）、#10 `ZhangJ83_sub5`（head `4002f506`，T=53,873,018.71）、#11 `ZhangJ83_sub4`（head `5bf073b1`，T=53,897,424.16）、#12 `ZhangJ83_sub2`（head `7874641c`，T=53,905,512.16）。
- **PP：官方最终 #2。**
  - 与 #1 的差距为 **731.8839 T**（Q 同为 4,622）。
  - 本轮所有 PP 路线均未找到 strict beat；没有提交 tie。
- **Full：官方最终 #11。**
  - 与最终 #1 的差距为 **1,109,027,520.73 T**（约 2.67%），Q 同为 20,679。
  - 我们其他 Full 行：#15 `ZhangJ83_sub9`（PR #680，T=42,728,877.350B）、#16 `ZhangJ83_sub8`（PR #678，T=42,752,008.644B）、#37 `ZhangJ83_sub3`（Q=5,044，T=433.330B）、#256 `ZhangJ83_sub1`（Q=17,289，T=2,531.127B）。
- **PR #692（Full 更强候选）不计入官方成绩**：PR 仍 open，head `97584386`；因账号 `[admission:quota_hour]`（6 次/小时，重试 05:09:55Z）未被验证，更未发布。其本地实测 T=41,550,143,085.07（四档全过），但**不是官方榜单行**。

## 二、本轮实际新增并已发布的 PR

| PR | 榜单 | 提交/发布时间 | 结果 |
|---|---|---|---|
| **#693** | PTP | 提交 12:26；验证通过 12:27；发布 **12:29:31** | **PTP #1**，Q=7,227，T=53,687,097.33964084 |
| #681 | Full | 发布 12:12:07 | Full #11（初发 #4，随对手新行降至 #11），Q=20,679，T=42,636,260,961.40587 |
| #692 | Full | 12:26–12:59 多次提交；未验证 | 不计入成绩（quota 阻止） |

## 三、Full 未发布候选的公开留档（非官方成绩）

公开留档（fork 分支，所有人可读）：
https://github.com/ZhangJ83/forshor-submissions/tree/full-final-archive-20270101/full-final-archive

- `candidate_final_t4098.json`：Q=20,679，T=**40,681,133,272.80**（1e-2-only，本地实测；未发布）
- `candidate_best_690_t4098.json`：Q=20,679，T=40,700,373,274.38（本地实测；未发布）
- `cand_epstuned_u2best_final.json`：Q=20,679，T=40,706,249,989.07（本地实测；未发布）
- `final_full_eps_leaf.json`：Q=20,679，T=40,716,313,638.89（曾通过验证 head `9f7c2078`，发布器以 `the archive must include the reused primitive entry` 拒绝；未发布）
- `cand_hybrid_u2best.json`：Q=20,679，T=41,547,589,033.97（四档全过；PR #692 当前 head 内容；未验证/未发布）

**再次明确：以上 Full 候选未出现在官方榜单，不能当作已发布结果；官方公开的 Full 成绩只有 `ZhangJ83_sub10`（PR #681）#11。**

## 四、公开链接

- 最终官方快照：https://forshor.ai/results/v2/e/eb5d9cf6a030efdd/s/8092cc08400c8a30ef65d9453246dd360388ee8e382d04dd2ce3f9d2a0def82c/dashboard.json
- PTP #693（最终 #1）：https://github.com/zapatacomputing/forshor-submissions/pull/693
- PTP #675（最终 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/675
- PP #638（最终 #2）：https://github.com/zapatacomputing/forshor-submissions/pull/638
- Full #681（最终 #11）：https://github.com/zapatacomputing/forshor-submissions/pull/681
- Full #692（open，未验证/未发布）：https://github.com/zapatacomputing/forshor-submissions/pull/692
- 公开留档：https://github.com/ZhangJ83/forshor-submissions/tree/full-final-archive-20270101/full-final-archive
