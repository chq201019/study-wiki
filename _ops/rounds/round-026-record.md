# 第 26 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-026.json --result _ops/rounds/round-026.result.json`
- 输出：`record: 更新 10 页，台账 748 页`，退出码 0。
- 页面来源：`_ops/rounds/round-026.result.json`（10 条，按 round 文件的 10 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；10 页逐一复核一致（339/300/302/408/341/294/54/300/305/93）。
- claims 口径：round-026.json 的 V 任务没有内嵌 verify 块，数字从 `round-026-verify.md` 顶部汇总表取（40/46/48/46，合计 180）；fixes 取各页「已改正」行（7/7/11/6）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `9f0f968` 的旧版逐 URL 相减，只记新增；四页 V 页只补 0/2/1/0 条，主要新增来自 GPIO/触摸摄像头两课与 NFC 三页。

## 10 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l2-programming-model/component-cmake.mdx` | V | verified | 339 | 40 | 7 | 0 |
| `docs/course/l2-programming-model/logging-backtrace.mdx` | V | verified | 300 | 46 | 7 | 2 |
| `docs/course/l2-programming-model/partition-ota.mdx` | V | verified | 302 | 48 | 11 | 1 |
| `docs/software/ble-mesh/01-provisioning.mdx` | V | verified | 408 | 46 | 6 | 0 |
| `docs/course/l4-peripherals/gpio.mdx` | E1 | expanded | 341 | 0 | 3 | 5 |
| `docs/course/l4-peripherals/touch-camera.mdx` | E1 | expanded | 294 | 0 | 3 | 4 |
| `docs/hardware/nfc/index.mdx` | E2 | created | 54 | 0 | 0 | 3 |
| `docs/hardware/nfc/01-reader-antenna.mdx` | E2 | created | 300 | 0 | 0 | 6 |
| `docs/hardware/nfc/02-cards-ndef.mdx` | E2 | created | 305 | 0 | 0 | 10 |
| `docs/hardware/index.mdx` | Q | polished | 93 | 0 | 1 | 0 |

合计：claims 180、fixes 38 条、sources 31 条（只记新增；10 页合计去重后 47 个 URL 全部 200）。

## 回写后的台账

- 748 页：baseline 390 / expanded 34 / verified 91 / polished 180 / created 53；含 TODO/占位页 0。
- 累计 claims 3798（3618 + 180）、fixes 854（816 + 38）、sources 1021 条（990 + 31）、164 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「NFC 与 RFID」，候选与理由写在 round-026.json 的 selection。
- `rounds[26]` 保留 publish 写的 `deployed: true`、`commit: 9121c9e`、`tasks: 10`、`live` 10 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 NFC 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 10/10 命中。

## 附注

- 本轮是 10 条任务（V4 + E1 2 + E2 3 + Q 1），比前几轮少一条 E1：选页步按短页存量只抽了 2 页。
- 本轮 V 线 180 条：40/46/48/46；分区与 OTA 页改正 11 处（含 2 处降级），是主要来源。
- `fixes` 与前几轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 26 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
