# 第 15 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-015.json --result _ops/rounds/round-015.result.json`
- 输出：`record: 更新 11 页，台账 715 页`，退出码 0。
- 页面来源：`_ops/rounds/round-015.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（256/416/356/442/290/286/317/58/315/323/83）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `63a5cee` 的旧版逐 URL 相减，只记本轮新增；rpi-4-5 本轮把「外部资料来源」整表换成带 URL 的参考资料，新增 16 条。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/power/01-topology.mdx` | V | verified | 256 | 38 | 4 | 3 |
| `docs/hardware/boards/linux/rpi-4-5.mdx` | V | verified | 416 | 42 | 7 | 16 |
| `docs/hardware/motor-driver.mdx` | V | verified | 356 | 40 | 10 | 5 |
| `docs/hardware/boards/stm/blue-pill.mdx` | V | verified | 442 | 32 | 6 | 4 |
| `docs/hardware/esp-basics/01-what-is-esp32.mdx` | E1 | expanded | 290 | 0 | 3 | 5 |
| `docs/hardware/esp-basics/02-choose-board.mdx` | E1 | expanded | 286 | 0 | 3 | 12 |
| `docs/chips/stm32/ecosystem.mdx` | E1 | expanded | 317 | 0 | 3 | 9 |
| `docs/software/mcu-dsp/index.mdx` | E2 | created | 58 | 0 | 0 | 3 |
| `docs/software/mcu-dsp/01-filters.mdx` | E2 | created | 315 | 0 | 0 | 6 |
| `docs/software/mcu-dsp/02-fft.mdx` | E2 | created | 323 | 0 | 0 | 8 |
| `docs/software/index.mdx` | Q | polished | 83 | 0 | 1 | 0 |

合计：claims 152、fixes 37 条、sources 71 条（只记新增；11 页合计去重后 65 个 URL 全部 200）。

## 回写后的台账

- 715 页：baseline 415 / expanded 27 / verified 47 / polished 189 / created 37；含 TODO/占位页 0。
- 累计 claims 1145（993 + 152）、fixes 542（505 + 37）、sources 560 条（489 + 71）、100 页有来源。
- backlog 保持 **0**：本轮 E2 是上一轮按真实缺口新提的「MCU 上的数字信号处理」，没有从 backlog 取。
- `rounds[15]` 保留 publish 写的 `deployed: true`、`commit: 13ecdc5`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 DSP 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 从第 14 轮起 Q 任务并入 E2 规则（复核步写入 `_ops/PIPELINE.md`），本轮 Q-software-index 由 E2 一并执行，所以仍然是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 15 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
