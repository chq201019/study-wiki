# 第 22 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-022.json --result _ops/rounds/round-022.result.json`
- 输出：`record: 更新 11 页，台账 736 页`，退出码 0。
- 页面来源：`_ops/rounds/round-022.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（368/300/340/342/286/291/291/61/362/391/91）。
- claims 口径：round-022.json 的 V 任务没有内嵌 verify 块，数字从 `round-022-verify.md` 顶部汇总表取（51/50/95/64，合计 260）；fixes 取各页「已改正」清单（2/2/5/8）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `245ffab` 的旧版逐 URL 相减，只记新增；三页 V 页只补 1/0/0 条，主要新增来自 Linux 三课与隔离电源三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/architecture/01-layers.mdx` | V | verified | 368 | 51 | 2 | 1 |
| `docs/software/architecture/02-events-state.mdx` | V | verified | 300 | 50 | 2 | 0 |
| `docs/chips/stm32/link-script.mdx` | V | verified | 340 | 95 | 5 | 0 |
| `docs/chips/stm32/pool-allocator.mdx` | V | verified | 342 | 64 | 8 | 0 |
| `docs/hardware/linux/tcp-ip.mdx` | E1 | expanded | 286 | 0 | 3 | 6 |
| `docs/hardware/linux/ebpf.mdx` | E1 | expanded | 291 | 0 | 3 | 6 |
| `docs/hardware/linux/secrets.mdx` | E1 | expanded | 291 | 0 | 3 | 6 |
| `docs/hardware/isolated-power/index.mdx` | E2 | created | 61 | 0 | 0 | 3 |
| `docs/hardware/isolated-power/01-flyback.mdx` | E2 | created | 362 | 0 | 0 | 6 |
| `docs/hardware/isolated-power/02-isolation-safety.mdx` | E2 | created | 391 | 0 | 0 | 6 |
| `docs/hardware/index.mdx` | Q | polished | 91 | 0 | 1 | 0 |

合计：claims 260、fixes 27 条、sources 34 条（只记新增；11 页合计去重后 55 个 URL 全部 200）。

## 回写后的台账

- 736 页：baseline 396 / expanded 34 / verified 75 / polished 185 / created 46；含 TODO/占位页 0。
- 累计 claims 3077（2817 + 260）、fixes 710（683 + 27）、sources 863 条（829 + 34）、141 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「隔离电源与反激」，候选与理由写在 round-022.json 的 selection。
- `rounds[22]` 保留 publish 写的 `deployed: true`、`commit: a560a34`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个隔离电源新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 260 条：51/50/95/64；链接脚本页 95 条、对象池页 64 条是主要改正来源（heap_5 顺序、aligned 属性、FLASH_ACR 边界等）。
- `fixes` 与前十轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- Q 任务按第 14 轮新规并入 E2，本轮 Q-hardware-index 由 E2 一并执行，所以仍是 11 条。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 22 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
