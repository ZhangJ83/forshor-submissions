# ForShor 三榜 · 最终状态（截止前快照）

**最后更新：2027-01-01 12:52 北京**
**权威快照：** `817c51c6aa8ee74929df8bbb2e9674dde96fffe7b80afb8a78d64d9e1e96c993`（2027-01-01T04:51:24Z；含 PTP PR #693、Full PR #697/#698）
**截止：** 2027-01-01 12:59:59 北京（UTC 04:59:59）

## 1. 最终官方排名

| 榜单 | 我们当前 | 当前 #1 | 说明 |
|---|---:|---|---|
| **PTP** | **#1 / 68**（PR #693，row `ZhangJ83_sub11`，head `8fe2acaa…`），Q=7227，T=**53,687,097.33964084**，Q×T=387,996,652,473.58 | 我们 | 领先 #2 我们旧 PR #675（T=53,687,169.34）**72 T**；领先 ssenge_sub143（53,694,177.34）**7,080 T** |
| **Full** | **#10 / 324**（PR #681，Q=20679，T=42,636,260,961.40587） | `ZaMalik123_sub32`（PR #697），Q=20679，T=**41,527,744,937.12952** | 我们已发布的最好行仍是 PR #681；更强候选均被发布器/准入限额拦住 |
| **PP** | **#2 / 191**（PR #638，Q=4622，T=6,202,682.977737604） | `ssenge_sub103`（PR #565），Q=4622，T=6,201,951.093792014 | 差 731.8839 T；本轮所有路线未找到 strict beat，不提交 tie |

## 2. 本轮实际完成的提交

1. **PTP 严格提升并登顶**：PR #693（https://github.com/zapatacomputing/forshor-submissions/pull/693）
   - 验证通过并发布：**Q=7227，T=53,687,097.33964084，Q×T=387,996,652,473.58**。
   - 相对我们已发布的 PR #675：Q 不变，T −72.00，score −520,344.00；领先 #2 扩大至 7,080 T。
   - 改动：`request.bands[2]`（w=256）与 `request.bands[8]`（w=271）换成 A-family k5 表并重优化 DAG，52 adds / 131 ops / sumsh=322；其余 band/tree/leaf 不变。
   - 新 digest：`0e9b5d0e15bbedd0f13caf767d86b426d55ba63b3c46fd636376febb71c1d851`（PR #675 为 `94ec4d0f…`）。

2. **Full PR #681**：已在 12:12 发布，当前仍是我们最好的已发布 Full 行（#8，T=42.636B）。

## 3. 为什么 Full 更强行没能发布（关键阻塞）

- **PR #692**（https://github.com/zapatacomputing/forshor-submissions/pull/692，open）多次迭代：
  - 1e-2 eps-tuned 激进版（Q=20679，T=40,716,313,638.89，验证通过）→ 发布器拒绝：`The policy breaks a results-contract rule: the archive must include the reused primitive entry.`
  - 安全 all-delta 版（T=41,550,143,085.07，验证通过）→ 同样被发布器拒绝。
  - 把 `request.bands[0].threshold` 改回 4096、保留 signed_product leaf、恢复原 digest `78426809…` 后，准备提交 T=41,547,589,033.97 的安全版（严格优于 PR #681），但 GitHub 账号触发 **滚动小时准入限额**：
    - `[admission:quota_hour] This GitHub account has reached 6 admitted verification attempts per rolling hour. Retry after 2027-01-01T05:09:55.000Z.`
    - 北京重试时间 **13:09:55**，晚于 **12:59:59** 截止 → 截止前无法再完成任何新验证/发布。
- 结果契约结论：Full windowed 策略必须保留原 `request` 与 `phaseProductEntry` 归档复用关系；改动 threshold/cma leaf 虽能改变 digest 或限定 1e-2，但会被发布器拒绝。同 digest 可被不同参与者重复发布（ZaMalik #691/#694 与我们 #681 均为 `78426809…`）。截止前最后快照中 Full #1 已变为 `ZaMalik123_sub32`（PR #697，T=41.527744937B），#2 为 ssenge PR #698（41.529103B），#3 为 ZaMalik PR #694（41.529625B）。

## 4. PP 最终结论（无 strict beat）

- 当前 #1：`ssenge_sub103`，Q=4622，T=6,201,951.093792014；我们 PR #638 #2，差 731.8839 T。
- 本轮已排除：k≥7 新 root（全部更差）、Q=4621 需 104 adds（现有 105-add a2 超 737.9 T）、Q=4620/4619 被 2-adic 与合成器证明不可行、old band 的 shift/add 已 slack=0、全部 leaf/option 扫描更差、替换 k3 8→7 无解、b11/b19/b23/b1 合成均超时无解。
- 唯一未穷尽的“全新 root k8 body/点集 alt13”在截止前未产出有效候选。未提交任何 tie；保持 PR #638 #2。

## 5. 最后阶段产物（供复盘/续跑）

- PTP 候选与报告：`sprint11/ptp-table/cand_beat72_final.json`、`sprint11/ptp-table/REPORT.md`
- Full 强候选：
  - `sprint11/full-tune/candidate_final_t4098.json`（T=40,681,133,272.80，1e-2-only，需解决发布器契约与准入限额）
  - `sprint11/full-tune/candidate_best_690_t4098.json`（T=40,700,373,274.38）
  - `sprint11/full-gidney/cand_hybrid_u2best.json`（T=41,547,589,033.97，四档全过）
  - `sprint11/full-gidney/cand_epstuned_u2best_final.json`（T=40,706,249,989.07，1e-2-only）
- PP 报告：`sprint11/pp/FINAL_REPORT.md`、`sprint11/pp-body/REPORT.md`、`sprint11/pp-minsh/FINAL_REPORT.md`
- PR 与快照：
  - PTP #693：https://github.com/zapatacomputing/forshor-submissions/pull/693
  - Full #692（open，未验证）：https://github.com/zapatacomputing/forshor-submissions/pull/692
  - PTP #675、Full #681、Full #680、Full #678 均为已发布历史行。

## 6. 截止前最后 8 分钟可做的动作

- PTP：#1 已锁定，保持 PR #693；无需动作。
- Full：PR #692 当前 head `97584386` 为四档全过的安全候选（T=41,550,143,085.07），但因小时准入限额无法验证；重试 13:09:55，晚于截止。已在 PR #692 留言请求维护者在截止前手动重跑。
- PP：无 strict beat，保持 PR #638 #2，不提交 tie。
