# 第 25 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-025.json --result _ops/rounds/round-025.result.json`
- 输出：`record: 更新 11 页，台账 745 页`，退出码 0。
- 页面来源：`_ops/rounds/round-025.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（326/319/322/357/339/294/301/72/402/370/92）。
- claims 口径：round-025.json 的 V 任务没有内嵌 verify 块，数字从 `round-025-verify.md` 顶部汇总表取（32/31/33/50，合计 146）；fixes 取该文件第五节「25 处改动」清单（6/4/6/9）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `ca6b837` 的旧版逐 URL 相减，只记新增；三页 C++/Thread 只补 0/0/0/1 条，主要新增来自 L2 三课与 BLE Mesh 三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/cpp/build-03.mdx` | V | verified | 326 | 32 | 6 | 0 |
| `docs/software/cpp/advanced-01.mdx` | V | verified | 319 | 31 | 4 | 0 |
| `docs/software/cpp/advanced-03.mdx` | V | verified | 322 | 33 | 6 | 0 |
| `docs/software/matter-thread/01-thread.mdx` | V | verified | 357 | 50 | 9 | 1 |
| `docs/course/l2-programming-model/component-cmake.mdx` | E1 | expanded | 339 | 0 | 3 | 6 |
| `docs/course/l2-programming-model/logging-backtrace.mdx` | E1 | expanded | 294 | 0 | 3 | 5 |
| `docs/course/l2-programming-model/partition-ota.mdx` | E1 | expanded | 301 | 0 | 3 | 5 |
| `docs/software/ble-mesh/index.mdx` | E2 | created | 72 | 0 | 0 | 4 |
| `docs/software/ble-mesh/01-provisioning.mdx` | E2 | created | 402 | 0 | 0 | 8 |
| `docs/software/ble-mesh/02-models.mdx` | E2 | created | 370 | 0 | 0 | 7 |
| `docs/software/index.mdx` | Q | polished | 92 | 0 | 1 | 0 |

合计：claims 146、fixes 35 条、sources 36 条（只记新增；11 页合计去重后 57 个 URL 全部 200）。

## 回写后的台账

- 745 页：baseline 391 / expanded 35 / verified 87 / polished 181 / created 51；含 TODO/占位页 0。
- 累计 claims 3618（3472 + 146）、fixes 816（781 + 35）、sources 990 条（954 + 36）、159 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「BLE Mesh」，候选与理由写在 round-025.json 的 selection。
- `rounds[25]` 保留 publish 写的 `deployed: true`、`commit: beb87d4`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 BLE Mesh 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 146 条：32/31/33/50；Thread 页 50 条、9 处改动是主要来源，另有 3 处无原文依据的表述降级（物理层 2 MHz/83.5 MHz、自愈「等几秒」、EBO/offsetof 的一处）。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-software-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 25 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
