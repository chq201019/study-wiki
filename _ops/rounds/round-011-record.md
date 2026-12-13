# 第 11 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-011.json --result _ops/rounds/round-011.result.json`
- 输出：`record: 更新 13 页，台账 703 页`，退出码 0。
- 页面来源：`_ops/rounds/round-011.result.json`（13 条，按 round 文件的 13 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；13 页逐一复核一致（501/654/523/827/284/291/281/281/57/302/328/79/747）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `f91a937` 的旧版逐 URL 相减，只记本轮新增；E1 页旧来源很多，没有把存量重复计入。

## 13 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/boards/esp/wroom-module.mdx` | V | verified | 501 | 27 | 5 | 6 |
| `docs/hardware/boards/mcu/rp2040.mdx` | V | verified | 654 | 21 | 3 | 6 |
| `docs/hardware/boards/linux/raspberry-pi.mdx` | V | verified | 523 | 22 | 7 | 8 |
| `docs/hardware/boards/esp/esp32-c3.mdx` | V | verified | 827 | 25 | 4 | 6 |
| `docs/course/l1-hardware/03-minimum-system.mdx` | E1 | expanded | 284 | 0 | 2 | 4 |
| `docs/chips/stm32/first-project.mdx` | E1 | expanded | 291 | 0 | 2 | 4 |
| `docs/chips/stm32/from-esp32.mdx` | E1 | expanded | 281 | 0 | 2 | 5 |
| `docs/course/l6-system/usb.mdx` | E1 | expanded | 281 | 0 | 2 | 6 |
| `docs/software/rust-embedded/index.mdx` | E2 | created | 57 | 0 | 0 | 0 |
| `docs/software/rust-embedded/01-no-std.mdx` | E2 | created | 302 | 0 | 0 | 11 |
| `docs/software/rust-embedded/02-embassy.mdx` | E2 | created | 328 | 0 | 0 | 12 |
| `docs/software/index.mdx` | Q | polished | 79 | 0 | 1 | 0 |
| `docs/hardware/boards/stm/l4.mdx` | Q | polished | 747 | 0 | 1 | 0 |

合计：claims 95、fixes 29 条、sources 68 条。

## 回写后的台账

- 703 页：baseline 435 / expanded 16 / verified 31 / polished 190 / created 31；含 TODO/占位页 0。
- 累计 claims 576（481 + 95）、fixes 404（375 + 29）、sources 369 条（301 + 68）、70 页有来源。
- backlog 4 → 3：把本轮建成的 `software/rust-embedded` 移出，余 thermal(p4) / bms(p4) / canopen-lin(p5)。
- `rounds[11]` 保留 publish 写的 `deployed: true`、`commit: 1af6360`、`tasks: 13`、`live` 13 条；record 只在缺失时补建条目，没有覆盖。
- 3 个 Rust 新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 13/13 命中。

## 附注

- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口与 description 修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 11 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
