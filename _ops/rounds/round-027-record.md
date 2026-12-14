# 第 27 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-027.json --result _ops/rounds/round-027.result.json`
- 输出：`record: 更新 11 页，台账 751 页`，退出码 0。
- 页面来源：`_ops/rounds/round-027.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（341/294/300/305/408/306/289/65/333/354/94）。
- claims 口径：round-027.json 的 V 任务没有内嵌 verify 块，数字从 `round-027-verify.md` 顶部汇总表取（42/48/50/52，合计 192）；fixes 取各页「已改正」行（7/2/7/11）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `d01701f` 的旧版逐 URL 相减，只记新增；四页 V 页本轮均为原位改写、0 新增来源，新增全部来自 E1 三课与无刷电机三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l4-peripherals/gpio.mdx` | V | verified | 341 | 42 | 7 | 0 |
| `docs/course/l4-peripherals/touch-camera.mdx` | V | verified | 294 | 48 | 2 | 0 |
| `docs/hardware/nfc/01-reader-antenna.mdx` | V | verified | 300 | 50 | 7 | 0 |
| `docs/hardware/nfc/02-cards-ndef.mdx` | V | verified | 305 | 52 | 11 | 0 |
| `docs/course/l2-programming-model/state-machine.mdx` | E1 | expanded | 408 | 0 | 3 | 4 |
| `docs/course/l3-arduino/02-library.mdx` | E1 | expanded | 306 | 0 | 3 | 5 |
| `docs/course/l6-system/storage.mdx` | E1 | expanded | 289 | 0 | 3 | 6 |
| `docs/hardware/bldc-esc/index.mdx` | E2 | created | 65 | 0 | 0 | 4 |
| `docs/hardware/bldc-esc/01-six-step.mdx` | E2 | created | 333 | 0 | 0 | 5 |
| `docs/hardware/bldc-esc/02-esc-hardware.mdx` | E2 | created | 354 | 0 | 0 | 5 |
| `docs/hardware/index.mdx` | Q | polished | 94 | 0 | 1 | 0 |

合计：claims 192、fixes 37 条、sources 29 条（只记新增；11 页合计去重后 44 个 URL 全部 200）。

## 回写后的台账

- 751 页：baseline 389 / expanded 35 / verified 95 / polished 178 / created 54；含 TODO/占位页 0。
- 累计 claims 3990（3798 + 192）、fixes 891（854 + 37）、sources 1050 条（1021 + 29）、170 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「无刷电机与 ESC」，候选与理由写在 round-027.json 的 selection。
- `rounds[27]` 保留 publish 写的 `deployed: true`、`commit: 0087e15`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个无刷电机新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 192 条：42/48/50/52；NFC 两页改正最多（7 + 11），其中 MFRC522 的 Idle 命令码写成 0x0F（实为 SoftReset）是最有价值的一处。
- `fixes` 与前几轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 27 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
