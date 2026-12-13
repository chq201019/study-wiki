# 第 14 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-014.json --result _ops/rounds/round-014.result.json`
- 输出：`record: 更新 11 页，台账 712 页`，退出码 0。
- 页面来源：`_ops/rounds/round-014.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（295/303/307/343/340/340/340/50/320/303/85）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `5bdbbeb` 的旧版逐 URL 相减，只记本轮新增；02-power、两页 BMS 只改引用/文字、URL 未变故记 0；arduino-uno 用表格型参考资料，按「来源」列逐行取标题。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l1-hardware/02-power.mdx` | V | verified | 295 | 38 | 4 | 0 |
| `docs/hardware/bms/01-protection.mdx` | V | verified | 303 | 39 | 7 | 0 |
| `docs/hardware/bms/02-fuel-gauge-balancing.mdx` | V | verified | 307 | 37 | 8 | 0 |
| `docs/hardware/boards/mcu/arduino-uno.mdx` | V | verified | 343 | 35 | 7 | 10 |
| `docs/course/l5-wireless/esp-mesh-now.mdx` | E1 | expanded | 340 | 0 | 3 | 6 |
| `docs/course/l6-system/gui-lvgl.mdx` | E1 | expanded | 340 | 0 | 3 | 7 |
| `docs/hardware/linux/sockets.mdx` | E1 | expanded | 340 | 0 | 3 | 7 |
| `docs/hardware/canopen-lin/index.mdx` | E2 | created | 50 | 0 | 0 | 0 |
| `docs/hardware/canopen-lin/01-canopen.mdx` | E2 | created | 320 | 0 | 0 | 9 |
| `docs/hardware/canopen-lin/02-lin.mdx` | E2 | created | 303 | 0 | 0 | 7 |
| `docs/hardware/index.mdx` | Q | polished | 85 | 0 | 1 | 0 |

合计：claims 149、fixes 36 条、sources 46 条（只记新增；11 页合计去重后 64 个 URL 全部 200）。

## 回写后的台账

- 712 页：baseline 422 / expanded 24 / verified 43 / polished 189 / created 34；含 TODO/占位页 0。
- 累计 claims 993（844 + 149）、fixes 505（469 + 36）、sources 489 条（443 + 46）、90 页有来源。
- backlog 1 → **0**：把本轮建成的 `hardware/canopen-lin` 移出，队列已空。
- `rounds[14]` 保留 publish 写的 `deployed: true`、`commit: 8c642e9`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 CAN 上层协议新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 14 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
- **backlog 已空**：下一轮「选页建轮」必须先按站点真实缺口提出候选主题（写清缺什么、权威资料在哪），不能交「队列已空」——361 个非 index 页仍在 30～240 行、438 页无 mermaid，存量仍有大量可做。
