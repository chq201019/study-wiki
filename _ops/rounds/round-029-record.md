# 第 29 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-029.json --result _ops/rounds/round-029.result.json`
- 输出：`record: 更新 11 页，台账 757 页`，退出码 0。
- 页面来源：`_ops/rounds/round-029.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（415/362/290/328/358/415/431/54/338/300/96）。
- claims 口径：round-029.json 的 V 任务没有内嵌 verify 块，数字从 `round-029-verify.md` 顶部汇总表取（48/50/50/53，合计 201）；fixes 取各页「已改正」行（5/4/3/5）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `7aaafb8` 的旧版逐 URL 相减，只记新增；指针页补 clang 诊断与 ESP-IDF Wi-Fi 2 条，其余新增来自 STM32 三课与模拟前端三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l0-basics/c-lang-06-pointer.mdx` | V | verified | 415 | 48 | 5 | 2 |
| `docs/course/l0-basics/c-lang-07-struct.mdx` | V | verified | 362 | 50 | 4 | 0 |
| `docs/course/l0-basics/c-lang-08-bit.mdx` | V | verified | 290 | 50 | 3 | 0 |
| `docs/hardware/stepper/01-driver-microstep.mdx` | V | verified | 328 | 53 | 5 | 0 |
| `docs/chips/stm32/usb-cdc.mdx` | E1 | expanded | 358 | 0 | 3 | 4 |
| `docs/chips/stm32/flash-eeprom.mdx` | E1 | expanded | 415 | 0 | 3 | 4 |
| `docs/chips/stm32/can.mdx` | E1 | expanded | 431 | 0 | 3 | 3 |
| `docs/hardware/analog-frontend/index.mdx` | E2 | created | 54 | 0 | 0 | 4 |
| `docs/hardware/analog-frontend/01-bridge-rtd-tc.mdx` | E2 | created | 338 | 0 | 0 | 6 |
| `docs/hardware/analog-frontend/02-4-20ma-isolation.mdx` | E2 | created | 300 | 0 | 0 | 7 |
| `docs/hardware/index.mdx` | Q | polished | 96 | 0 | 1 | 0 |

合计：claims 201、fixes 27 条、sources 30 条（只记新增；11 页合计去重后 48 个 URL 全部 200）。

## 回写后的台账

- 757 页：baseline 387 / expanded 35 / verified 103 / polished 174 / created 58；含 TODO/占位页 0。
- 累计 claims 4386（4185 + 201）、fixes 946（919 + 27）、sources 1118 条（1088 + 30）、182 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「模拟前端」，候选与理由写在 round-029.json 的 selection。
- `rounds[29]` 保留 publish 写的 `deployed: true`、`commit: fc42279`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个模拟前端新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 201 条：48/50/50/53；C 指针页 5 处、步进驱动页 5 处为主要改正来源。
- 复核时第一次 `sources --round` 报「失败 1 / 48」但无 ✗ 行（抓取层抖动），紧接着重跑即 0/48；判断与第 23 轮同类，不是内容缺陷。
- `fixes` 与前几轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 29 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
