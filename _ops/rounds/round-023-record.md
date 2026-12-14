# 第 23 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-023.json --result _ops/rounds/round-023.result.json`
- 输出：`record: 更新 11 页，台账 739 页`，退出码 0。
- 页面来源：`_ops/rounds/round-023.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（363/391/287/291/294/317/336/64/315/314/92）。
- claims 口径：round-023.json 的 V 任务没有内嵌 verify 块，数字从 `round-023-verify.md` 顶部汇总表取（64/62/45/32，合计 203）；fixes 取各页「已改正」行（16/6/1/3）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `b0d27b4` 的旧版逐 URL 相减，只记新增；反激页只新增 TDK 磁芯/骨架 1 条，其余新增来自 C++ 三课与 EMC 三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/isolated-power/01-flyback.mdx` | V | verified | 363 | 64 | 16 | 1 |
| `docs/hardware/isolated-power/02-isolation-safety.mdx` | V | verified | 391 | 62 | 6 | 0 |
| `docs/hardware/linux/tcp-ip.mdx` | V | verified | 287 | 45 | 1 | 0 |
| `docs/hardware/linux/ebpf.mdx` | V | verified | 291 | 32 | 3 | 0 |
| `docs/software/cpp/chrono.mdx` | E1 | expanded | 294 | 0 | 3 | 10 |
| `docs/software/cpp/type-traits-in-practice.mdx` | E1 | expanded | 317 | 0 | 3 | 10 |
| `docs/software/cpp/templates-04.mdx` | E1 | expanded | 336 | 0 | 3 | 7 |
| `docs/hardware/emc-testing/index.mdx` | E2 | created | 64 | 0 | 0 | 3 |
| `docs/hardware/emc-testing/01-precompliance.mdx` | E2 | created | 315 | 0 | 0 | 7 |
| `docs/hardware/emc-testing/02-fix-cases.mdx` | E2 | created | 314 | 0 | 0 | 7 |
| `docs/hardware/index.mdx` | Q | polished | 92 | 0 | 1 | 0 |

合计：claims 203、fixes 36 条、sources 45 条（只记新增；11 页合计去重后 52 个 URL 全部 200）。

## 回写后的台账

- 739 页：baseline 394 / expanded 35 / verified 79 / polished 184 / created 47；含 TODO/占位页 0。
- 累计 claims 3280（3077 + 203）、fixes 746（710 + 36）、sources 908 条（863 + 45）、147 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「EMC 测试与整改」，候选与理由写在 round-023.json 的 selection。
- `rounds[23]` 保留 publish 写的 `deployed: true`、`commit: ad5005b`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 EMC 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 203 条：64/62/45/32；反激页改正最多（16 条，含 4 处尖峰预算算术、EF25 的 Ae 与骨架宽度、AN1897 公差）。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 23 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
