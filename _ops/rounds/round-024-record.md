# 第 24 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-024.json --result _ops/rounds/round-024.result.json`
- 输出：`record: 更新 11 页，台账 742 页`，退出码 0。
- 页面来源：`_ops/rounds/round-024.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（298/321/337/315/326/317/322/67/356/327/91）。
- claims 口径：round-024.json 的 V 任务没有内嵌 verify 块，数字从 `round-024-verify.md` 顶部汇总表取（62/33/25/72，合计 192）；fixes 取三个明细文件的「已改正」项（9/6/4/6）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `522fb30` 的旧版逐 URL 相减，只记新增；chrono 只补 POSIX/man7 两条，其余新增来自 C++ 三课与 Matter/Thread 三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/cpp/chrono.mdx` | V | verified | 298 | 62 | 9 | 2 |
| `docs/software/cpp/type-traits-in-practice.mdx` | V | verified | 321 | 33 | 6 | 0 |
| `docs/software/cpp/templates-04.mdx` | V | verified | 337 | 25 | 4 | 0 |
| `docs/hardware/emc-testing/01-precompliance.mdx` | V | verified | 315 | 72 | 6 | 0 |
| `docs/software/cpp/build-03.mdx` | E1 | expanded | 326 | 0 | 3 | 9 |
| `docs/software/cpp/advanced-01.mdx` | E1 | expanded | 317 | 0 | 3 | 5 |
| `docs/software/cpp/advanced-03.mdx` | E1 | expanded | 322 | 0 | 3 | 5 |
| `docs/software/matter-thread/index.mdx` | E2 | created | 67 | 0 | 0 | 4 |
| `docs/software/matter-thread/01-thread.mdx` | E2 | created | 356 | 0 | 0 | 12 |
| `docs/software/matter-thread/02-matter.mdx` | E2 | created | 327 | 0 | 0 | 9 |
| `docs/software/index.mdx` | Q | polished | 91 | 0 | 1 | 0 |

合计：claims 192、fixes 35 条、sources 46 条（只记新增；11 页合计去重后 70 个 URL 全部 200）。

## 回写后的台账

- 742 页：baseline 394 / expanded 35 / verified 83 / polished 181 / created 49；含 TODO/占位页 0。
- 累计 claims 3472（3280 + 192）、fixes 781（746 + 35）、sources 954 条（908 + 46）、153 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「Matter 与 Thread」，候选与理由写在 round-024.json 的 selection。
- `rounds[24]` 保留 publish 写的 `deployed: true`、`commit: c6f5de4`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 Matter/Thread 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 192 条：62/33/25/72；chrono 9 条与 EMC 预兼容 6 条是主要改正来源，另 5 条无原文依据的表述已降级。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-software-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 24 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
