# 第 28 轮回写台账记录

- 命令：`node _ops/pipeline.mjs record --round _ops/rounds/round-028.json --result _ops/rounds/round-028.result.json`
- 输出：`record: 更新 11 页，台账 754 页`，退出码 0。
- 页面来源：`_ops/rounds/round-028.result.json`（11 条，按 round 文件的 11 个任务逐条给 status / lines / claims_checked / fixes / summary / sources）。
- 行数口径：frontmatter 之后非空行，与 `gate` 的 `stats.lines` 一致；11 页逐一复核一致（408/311/290/335/413/361/290/56/328/301/95）。
- claims 口径：round-028.json 的 V 任务没有内嵌 verify 块，数字从 `round-028-verify.md` 顶部汇总表取（45/48/52/50，合计 195）；fixes 取各页「已改正」行（3/4/6/5）。
- sources 口径：从各页 `## 参考资料` 实取，并与基线 `9ddf0e9` 的旧版逐 URL 相减，只记新增；arduino 与 storage 各补 1 条，其余新增来自 C 语言三课与步进电机三页。

## 11 页回写明细

| 页面 | 线 | status | lines | claims | fixes | sources |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l2-programming-model/state-machine.mdx` | V | verified | 408 | 45 | 3 | 0 |
| `docs/course/l3-arduino/02-library.mdx` | V | verified | 311 | 48 | 4 | 1 |
| `docs/course/l6-system/storage.mdx` | V | verified | 290 | 52 | 6 | 1 |
| `docs/hardware/bldc-esc/01-six-step.mdx` | V | verified | 335 | 50 | 5 | 0 |
| `docs/course/l0-basics/c-lang-06-pointer.mdx` | E1 | expanded | 413 | 0 | 3 | 7 |
| `docs/course/l0-basics/c-lang-07-struct.mdx` | E1 | expanded | 361 | 0 | 3 | 9 |
| `docs/course/l0-basics/c-lang-08-bit.mdx` | E1 | expanded | 290 | 0 | 3 | 7 |
| `docs/hardware/stepper/index.mdx` | E2 | created | 56 | 0 | 0 | 4 |
| `docs/hardware/stepper/01-driver-microstep.mdx` | E2 | created | 328 | 0 | 0 | 5 |
| `docs/hardware/stepper/02-motion-stall.mdx` | E2 | created | 301 | 0 | 0 | 4 |
| `docs/hardware/index.mdx` | Q | polished | 95 | 0 | 1 | 0 |

合计：claims 195、fixes 28 条、sources 38 条（只记新增；11 页合计去重后 49 个 URL 全部 200）。

## 回写后的台账

- 754 页：baseline 387 / expanded 35 / verified 99 / polished 177 / created 56；含 TODO/占位页 0。
- 累计 claims 4185（3990 + 195）、fixes 919（891 + 28）、sources 1088 条（1050 + 38）、176 页有来源。
- backlog 保持 **0**：本轮 E2 仍是按真实缺口新提的「步进电机」，候选与理由写在 round-028.json 的 selection。
- `rounds[28]` 保留 publish 写的 `deployed: true`、`commit: 7e88535`、`tasks: 11`、`live` 11 条；record 只在缺失时补建条目，没有覆盖。
- 3 个步进电机新页在 publish 步已 `seed`，因此 record 的 `if (!p) continue` 不会静默跳过；本轮 11/11 命中。

## 附注

- 本轮 V 线 195 条：45/48/52/50；存储页改正 6 处（SPIFFS/FAT 掉电表述、默认分区偏移、max_files、速度措辞、WL 扇区默认值）为主要来源。
- `fixes` 与前几轮同口径：V 记逐条改正，E1 记实际新增的节/表，Q 记入口修改；E2 新页记 0。
- 本步没有改 `docs/`、`sidebars.ts`、`scripts/`；线上内容仍是第 28 轮 publish 的版本，不需要重新部署。
- `_ops/` 仍在 `.gitignore` 中；`wiki_state.json`、round / result / record 文件按既有流水线做法 `git add -f` 入库。
