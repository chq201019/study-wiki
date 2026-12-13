# 第 16 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-016.json --result _ops/rounds/round-016.result.json`
- 输出：`record: 更新 11 页，台账 718 页`，退出码 0。
- 页面来源：`_ops/rounds/round-016.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（409/279/349/305/312/315/284/61/319/302/86）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `0554857` 的旧版逐 URL 相减，只记新增；devkitc-1 把外部来源表整表换成 8 条带 URL 的参考资料，其余页只记新增条目。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/boards/esp/devkitc-1.mdx` | V | verified | 409 | 43 | 8 | 8 |
| `docs/hardware/audio-i2s.mdx` | V | verified | 279 | 46 | 12 | 5 |
| `docs/hardware/i2c-addresses.mdx` | V | verified | 349 | 41 | 4 | 6 |
| `docs/hardware/canopen-lin/02-lin.mdx` | V | verified | 305 | 44 | 6 | 2 |
| `docs/course/l7-engineering/profiling.mdx` | E1 | expanded | 312 | 0 | 3 | 10 |
| `docs/course/l7-engineering/project-template.mdx` | E1 | expanded | 315 | 0 | 3 | 8 |
| `docs/reference/porting.mdx` | E1 | expanded | 284 | 0 | 3 | 11 |
| `docs/hardware/ethernet/index.mdx` | E2 | created | 61 | 0 | 0 | 0 |
| `docs/hardware/ethernet/01-phy-rmii.mdx` | E2 | created | 319 | 0 | 0 | 6 |
| `docs/hardware/ethernet/02-magnetics-poe.mdx` | E2 | created | 302 | 0 | 0 | 6 |
| `docs/hardware/index.mdx` | Q | polished | 86 | 0 | 1 | 0 |

合计：claims 174、fixes 40 条、sources 62 条（只记新增；11 页合计去重后 72 个 URL 全部 200）。

## 回写后的台账

- 718 页：baseline 410 / expanded 29 / verified 51 / polished 189 / created 39；含 TODO/占位页 0。
- 累计 claims 1319（1145 + 174）、fixes 582（542 + 40）、sources 622 条（560 + 62）、107 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「以太网硬件」，候选与理由写在 round-016.json 的 selection。
- `rounds[16]` 保留 publish 写的 `deployed: true`、`commit: a39d436`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个以太网新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 16 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
