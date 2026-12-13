# 第 17 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-017.json --result _ops/rounds/round-017.result.json`
- 输出：`record: 更新 11 页，台账 721 页`，退出码 0。
- 页面来源：`_ops/rounds/round-017.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（319/304/327/288/372/285/330/61/313/322/87）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `557fd47` 的旧版逐 URL 相减，只记新增；以太网两页只新增 1 条 IEEE 802.3，ADC 页只新增 adc_types.h，选型页新增 2 条。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/ethernet/01-phy-rmii.mdx` | V | verified | 319 | 50 | 3 | 0 |
| `docs/hardware/ethernet/02-magnetics-poe.mdx` | V | verified | 304 | 52 | 4 | 1 |
| `docs/hardware/esp-basics/35-adc-esp.mdx` | V | verified | 327 | 42 | 0 | 1 |
| `docs/hardware/esp-basics/02-choose-board.mdx` | V | verified | 288 | 40 | 1 | 2 |
| `docs/course/l5-wireless/lwip.mdx` | E1 | expanded | 372 | 0 | 3 | 6 |
| `docs/course/l5-wireless/ble.mdx` | E1 | expanded | 285 | 0 | 3 | 7 |
| `docs/course/l5-wireless/wifi.mdx` | E1 | expanded | 330 | 0 | 2 | 7 |
| `docs/hardware/gnss/index.mdx` | E2 | created | 61 | 0 | 0 | 0 |
| `docs/hardware/gnss/01-module-antenna.mdx` | E2 | created | 313 | 0 | 0 | 4 |
| `docs/hardware/gnss/02-nmea-ubx.mdx` | E2 | created | 322 | 0 | 0 | 4 |
| `docs/hardware/index.mdx` | Q | polished | 87 | 0 | 1 | 0 |

合计：claims 184、fixes 17 条、sources 32 条（只记新增；11 页合计去重后 46 个 URL 全部 200）。

## 回写后的台账

- 721 页：baseline 408 / expanded 30 / verified 55 / polished 188 / created 40；含 TODO/占位页 0。
- 累计 claims 1503（1319 + 184）、fixes 599（582 + 17）、sources 654 条（622 + 32）、112 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「定位与 GNSS」，候选与理由写在 round-017.json 的 selection。
- `rounds[17]` 保留 publish 写的 `deployed: true`、`commit: b601438`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 GNSS 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 42 条的 ADC 页一条没错（fixes 记 0），只有 8 处改正集中在以太网两页、选型页。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 17 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
