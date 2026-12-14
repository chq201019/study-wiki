# 第 21 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-021.json --result _ops/rounds/round-021.result.json`
- 输出：`record: 更新 11 页，台账 733 页`，退出码 0。
- 页面来源：`_ops/rounds/round-021.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（352/308/326/316/340/340/283/61/367/300/87）。
- claims 口径：round-021.json 的 V 任务没有内嵌 verify 块，数字从 `round-021-verify.md` 顶部汇总表取（98/99/128/104，合计 429）；fixes 取各页「已改正」清单（7/2/8/2）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `a1f21b1` 的旧版逐 URL 相减，只记新增；三页扩充课本轮只补 0/1/1 条 V 页来源。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l4-peripherals/i2c-spi-uart.mdx` | V | verified | 352 | 98 | 7 | 0 |
| `docs/course/l4-peripherals/adc-dac.mdx` | V | verified | 308 | 99 | 2 | 1 |
| `docs/hardware/audio-codec/01-codec-chip.mdx` | V | verified | 326 | 128 | 8 | 0 |
| `docs/hardware/audio-codec/02-codec-driver.mdx` | V | verified | 316 | 104 | 2 | 1 |
| `docs/chips/stm32/link-script.mdx` | E1 | expanded | 340 | 0 | 3 | 9 |
| `docs/chips/stm32/pool-allocator.mdx` | E1 | expanded | 340 | 0 | 3 | 7 |
| `docs/chips/stm32/profiling-embedded.mdx` | E1 | expanded | 283 | 0 | 3 | 5 |
| `docs/software/architecture/index.mdx` | E2 | created | 61 | 0 | 0 | 4 |
| `docs/software/architecture/01-layers.mdx` | E2 | created | 367 | 0 | 0 | 6 |
| `docs/software/architecture/02-events-state.mdx` | E2 | created | 300 | 0 | 0 | 7 |
| `docs/software/index.mdx` | Q | polished | 87 | 0 | 1 | 0 |

合计：claims 429、fixes 29 条、sources 40 条（只记新增；11 页合计去重后 56 个 URL 全部 200）。

## 回写后的台账

- 733 页：baseline 399 / expanded 33 / verified 71 / polished 185 / created 45；含 TODO/占位页 0。
- 累计 claims 2817（2388 + 429）、fixes 683（654 + 29）、sources 829 条（789 + 40）、135 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「嵌入式软件架构」，候选与理由写在 round-021.json 的 selection。
- `rounds[21]` 保留 publish 写的 `deployed: true`、`commit: 2577047`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个架构新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 429 条：98/99/128/104；codec 芯片页改正最多（8 条，含 4 处寄存器位号/字段名）。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-software-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 21 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
