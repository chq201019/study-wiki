# 第 18 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-018.json --result _ops/rounds/round-018.result.json`
- 输出：`record: 更新 11 页，台账 724 页`，退出码 0。
- 页面来源：`_ops/rounds/round-018.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（313/322/374/286/287/283/282/66/341/348/88）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `f345ca9` 的旧版逐 URL 相减，只记新增；GNSS 两页只改引用/文字、URL 未变故记 0，lwip 新增 3 条、BLE 新增 1 条，STM32 三课与调试三页为整页新建/重写，新增较多。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/gnss/01-module-antenna.mdx` | V | verified | 313 | 67 | 2 | 0 |
| `docs/hardware/gnss/02-nmea-ubx.mdx` | V | verified | 322 | 59 | 2 | 0 |
| `docs/course/l5-wireless/lwip.mdx` | V | verified | 374 | 55 | 2 | 3 |
| `docs/course/l5-wireless/ble.mdx` | V | verified | 286 | 44 | 1 | 1 |
| `docs/hardware/stm-basics/01-what-is-stm32.mdx` | E1 | expanded | 287 | 0 | 3 | 10 |
| `docs/hardware/stm-basics/03-choose-board.mdx` | E1 | expanded | 283 | 0 | 3 | 11 |
| `docs/hardware/stm-basics/05-toolchain.mdx` | E1 | expanded | 282 | 0 | 3 | 10 |
| `docs/hardware/debug-trace/index.mdx` | E2 | created | 66 | 0 | 0 | 0 |
| `docs/hardware/debug-trace/01-swd-jtag.mdx` | E2 | created | 341 | 0 | 0 | 11 |
| `docs/hardware/debug-trace/02-trace.mdx` | E2 | created | 348 | 0 | 0 | 12 |
| `docs/hardware/index.mdx` | Q | polished | 88 | 0 | 1 | 0 |

合计：claims 225、fixes 17 条、sources 58 条（只记新增；11 页合计去重后 62 个 URL 全部 200）。

## 回写后的台账

- 724 页：baseline 405 / expanded 31 / verified 59 / polished 188 / created 41；含 TODO/占位页 0。
- 累计 claims 1728（1503 + 225）、fixes 616（599 + 17）、sources 712 条（654 + 58）、117 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「调试与追踪」，候选与理由写在 round-018.json 的 selection。
- `rounds[18]` 保留 publish 写的 `deployed: true`、`commit: 2c9963c`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个调试新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 225 条里只改 6 处，GNSS 两页几乎全对；fixes 主要来自 STM32 三课的补写与 Q 入口。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 18 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
