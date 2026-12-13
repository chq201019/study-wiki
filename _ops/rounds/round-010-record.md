# 第 10 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-010.json --result _ops/rounds/round-010.result.json`
- 输出：`record: 更新 11 页，台账 700 页`，退出码 0。
- 页面来源：`_ops/rounds/round-010.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/power-levels.mdx` | V | verified | 454 | 31 | 7 | 7 |
| `docs/hardware/boards/stm/f4.mdx` | V | verified | 898 | 25 | 5 | 6 |
| `docs/hardware/boards/stm/g4.mdx` | V | verified | 791 | 20 | 5 | 6 |
| `docs/hardware/boards/esp/esp32-s3.mdx` | V | verified | 1119 | 19 | 6 | 11 |
| `docs/course/l1-hardware/02-power.mdx` | E1 | expanded | 294 | 0 | 3 | 8 |
| `docs/course/l1-hardware/04-pcb-basics.mdx` | E1 | expanded | 280 | 0 | 2 | 6 |
| `docs/course/l1-hardware/05-soldering.mdx` | E1 | expanded | 288 | 0 | 2 | 6 |
| `docs/hardware/measurement/index.mdx` | E2 | created | 55 | 0 | 0 | 0 |
| `docs/hardware/measurement/01-oscilloscope.mdx` | E2 | created | 299 | 0 | 0 | 6 |
| `docs/hardware/measurement/02-current-logic.mdx` | E2 | created | 289 | 0 | 0 | 5 |
| `docs/hardware/index.mdx` | Q | polished | 82 | 0 | 1 | 0 |

合计：claims 95、fixes 31 条、sources 结果列 61 条（按页去重后实际新增 58 条）。

## 回写后的台账

- 700 页：baseline 439 / expanded 15 / verified 28 / polished 190 / created 28；含 TODO/占位页 0。
- 累计 claims 481（386 + 95）、fixes 375（344 + 31）、sources 301 条、63 页有来源。
- backlog 5 → 4：把本轮用掉的 `hardware/measurement` 移出；余 rust-embedded(p3) / thermal(p4) / bms(p4) / canopen-lin(p5)。
- `rounds[10]` 保留 publish 写的 `deployed: true`、`commit: 13a5745`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- `round-010.result.json` 的 `lines` 用 frontmatter 后非空行；`sources` 从各页 `## 参考资料` 小节按条目解析（标题取文档名，URL 去尾部标点），没有手抄 URL。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round 文件与 result 文件按既有流水线做法 `git add -f` 入库（与前九轮一致）。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 10 轮 publish 的版本，不需要重新部署。
