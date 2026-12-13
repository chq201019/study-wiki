# 第 20 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-020.json --result _ops/rounds/round-020.result.json`
- 输出：`record: 更新 11 页，台账 730 页`，退出码 0。
- 页面来源：`_ops/rounds/round-020.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（366/365/286/314/351/306/281/59/326/312/90）。
- claims 口径：round-020.json 的 V 任务没有内嵌 verify 块，数字从 `round-020-verify.md` 顶部汇总表取（96/129/74/147，合计 446）；fixes 取各页「已改正」行（9 行，覆盖 14 处断言）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `57fa204` 的旧版逐 URL 相减，只记新增；三页 ESP32 深入课本轮只补 1/0/0 条。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/esp-basics/32-i2c-deep.mdx` | V | verified | 366 | 96 | 2 | 1 |
| `docs/hardware/esp-basics/33-uart-deep.mdx` | V | verified | 365 | 129 | 3 | 0 |
| `docs/hardware/esp-basics/34-spi-deep.mdx` | V | verified | 286 | 74 | 0 | 0 |
| `docs/hardware/automotive-power/01-transients.mdx` | V | verified | 314 | 147 | 5 | 0 |
| `docs/course/l4-peripherals/i2c-spi-uart.mdx` | E1 | expanded | 351 | 0 | 3 | 6 |
| `docs/course/l4-peripherals/adc-dac.mdx` | E1 | expanded | 306 | 0 | 3 | 6 |
| `docs/course/l4-peripherals/bus-timing.mdx` | E1 | expanded | 281 | 0 | 3 | 5 |
| `docs/hardware/audio-codec/index.mdx` | E2 | created | 59 | 0 | 0 | 3 |
| `docs/hardware/audio-codec/01-codec-chip.mdx` | E2 | created | 326 | 0 | 0 | 4 |
| `docs/hardware/audio-codec/02-codec-driver.mdx` | E2 | created | 312 | 0 | 0 | 8 |
| `docs/hardware/index.mdx` | Q | polished | 90 | 0 | 1 | 0 |

合计：claims 446、fixes 20 条、sources 33 条（只记新增；11 页合计去重后 44 个 URL 全部 200）。

## 回写后的台账

- 730 页：baseline 401 / expanded 32 / verified 67 / polished 186 / created 44；含 TODO/占位页 0。
- 累计 claims 2388（1942 + 446）、fixes 654（634 + 20）、sources 789 条（756 + 33）、129 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「音频编解码器」，候选与理由写在 round-020.json 的 selection。
- `rounds[20]` 保留 publish 写的 `deployed: true`、`commit: 7e284f9`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个音频 codec 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 446 条是全系列单轮最多的一轮：96/129/74/147；SPI 页 74 条全对、0 改动。
- `fixes` 与前十轮同口径：V 记逐条改正（按「已改正」行记 9 条、覆盖 14 处断言），E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 20 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
