# 第 13 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-013.json --result _ops/rounds/round-013.result.json`
- 输出：`record: 更新 11 页，台账 709 页`，退出码 0。
- 页面来源：`_ops/rounds/round-013.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（289/304/303/806/326/299/306/55/303/300/84）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `56ea1f1` 的旧版逐 URL 相减，只记本轮新增；三页 V 页只改引用/文字、URL 未变，所以记 0；ESP32 经典版新增 7 条，E1/E2 只记新增条目。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/measurement/02-current-logic.mdx` | V | verified | 289 | 30 | 4 | 0 |
| `docs/hardware/thermal/01-junction-temperature.mdx` | V | verified | 304 | 30 | 1 | 0 |
| `docs/hardware/thermal/02-cooling-and-measurement.mdx` | V | verified | 303 | 30 | 0 | 0 |
| `docs/hardware/boards/esp/esp32-classic.mdx` | V | verified | 806 | 45 | 15 | 7 |
| `docs/hardware/esp-basics/35-adc-esp.mdx` | E1 | expanded | 326 | 0 | 3 | 5 |
| `docs/hardware/esp-basics/38-wifi-deep.mdx` | E1 | expanded | 299 | 0 | 3 | 6 |
| `docs/course/l6-system/power.mdx` | E1 | expanded | 306 | 0 | 3 | 4 |
| `docs/hardware/bms/index.mdx` | E2 | created | 55 | 0 | 0 | 0 |
| `docs/hardware/bms/01-protection.mdx` | E2 | created | 303 | 0 | 0 | 6 |
| `docs/hardware/bms/02-fuel-gauge-balancing.mdx` | E2 | created | 300 | 0 | 0 | 5 |
| `docs/hardware/index.mdx` | Q | polished | 84 | 0 | 1 | 0 |

合计：claims 135、fixes 30 条、sources 33 条（只记新增；11 页合计去重后 38 个 URL 全部 200）。

## 回写后的台账

- 709 页：baseline 426 / expanded 22 / verified 39 / polished 189 / created 33；含 TODO/占位页 0。
- 累计 claims 844（709 + 135）、fixes 469（439 + 30）、sources 443 条（410 + 33）、84 页有来源。
- backlog 2 → 1：把本轮建成的 `hardware/bms` 移出，只剩 canopen-lin(p5)。
- `rounds[13]` 保留 publish 写的 `deployed: true`、`commit: 792f69a`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 BMS 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 13 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
