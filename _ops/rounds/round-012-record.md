# 第 12 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-012.json --result _ops/rounds/round-012.result.json`
- 输出：`record: 更新 11 页，台账 706 页`，退出码 0。
- 页面来源：`_ops/rounds/round-012.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（518/690/725/299/399/320/321/55/303/303/83）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `f687d20` 的旧版逐 URL 相减，只记本轮新增；oscilloscope 只新增 Yokogawa 规格书与产品页两条，E1 页只记新增条目。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/boards/mcu/stc8051.mdx` | V | verified | 518 | 30 | 7 | 3 |
| `docs/hardware/boards/stm/h7.mdx` | V | verified | 690 | 40 | 6 | 5 |
| `docs/hardware/boards/esp/esp32-c6.mdx` | V | verified | 725 | 38 | 7 | 4 |
| `docs/hardware/measurement/01-oscilloscope.mdx` | V | verified | 299 | 25 | 5 | 2 |
| `docs/chips/stm32/peripherals.mdx` | E1 | expanded | 399 | 0 | 3 | 4 |
| `docs/chips/stm32/rtos-dma-power.mdx` | E1 | expanded | 320 | 0 | 3 | 5 |
| `docs/course/l5-wireless/ota.mdx` | E1 | expanded | 321 | 0 | 3 | 5 |
| `docs/hardware/thermal/index.mdx` | E2 | created | 55 | 0 | 0 | 0 |
| `docs/hardware/thermal/01-junction-temperature.mdx` | E2 | created | 303 | 0 | 0 | 6 |
| `docs/hardware/thermal/02-cooling-and-measurement.mdx` | E2 | created | 303 | 0 | 0 | 7 |
| `docs/hardware/index.mdx` | Q | polished | 83 | 0 | 1 | 0 |

合计：claims 133、fixes 35 条、sources 41 条（整轮去重后 37 个 URL）。

## 回写后的台账

- 706 页：baseline 430 / expanded 19 / verified 35 / polished 189 / created 33；含 TODO/占位页 0。
- 累计 claims 709（576 + 133）、fixes 439（404 + 35）、sources 410 条（369 + 41）、78 页有来源。
- backlog 3 → 2：把本轮建成的 `hardware/thermal` 移出，余 bms(p4) / canopen-lin(p5)。
- `rounds[12]` 保留 publish 写的 `deployed: true`、`commit: 6808275`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个热设计新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 12 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
