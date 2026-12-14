# 第 21 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`309e909`+`c0cfb53`+`1f3d820`（E2）、`243e9ad`（V）、`05babc9`（E1），合并后 `4832d10` + `feceba3`；基线 `0d0da98`（第 18 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成。

## 0. 合并冲突处理（这次是结构性冲突）

`_ops/rounds/round-021.json` 的冲突和以往不同，不是「同一条 note 两边各写一遍」，而是两边各自把文件改成了不同结构：

- HEAD 侧（E2）：在 `notes` 之后接了完整的 `e2_result`（3 页统计、15 条来源、`q`、`sidebar_notes`、`verification`、`notes`），但 `e2_result.notes` 数组没有收尾就被冲突截断；
- 入站侧（V）：`notes` 里多了「V 线完成」一条，并新增了一个 `verify` 对象（429 条断言、19 条 fixes、1 条 downgrades）。

若按常规「保留两边 note」处理，会把 `e2_result` 与 `verify` 之一丢掉。实际做法是重建成一个合法结构：

```
notes: [ 7 条选页 note, 教训 note, V 完成 note ]
e2_result: { ... E2 的完整对象 ... }
verify:    { ... V 的完整对象 ... }
```

逐项核对：`json.loads` 通过；`round=21`、`tasks=11`、`notes=9`、`e2_result.pages=3`、`verify.assertions=429`、`verify.fixes=19`、`verify.downgrades=1` 全部在位，两边没有内容丢失。

过程里我先写的重建脚本多补了一个 `}`，`json.loads` 报 `Extra data: line 342`；把多余那行删掉后通过校验才提交，没有把坏 JSON 带进合并提交。

## 0.1 第四次补合 E1 分支

Kettu 仍只合了 `expand-new-13` 与 `verify-13`；E1 分支 `kettu/session-c92b70-expand-existing-13`（提交 `05babc9`，08:01:04 完成，本步 08:02:37 开始，差 1 分 33 秒）没合入。该分支只改 3 个 `chips/stm32` 页（+1000/−339，不动 round 与 sidebars.ts），补做 `git merge --no-ff` 提交 `feceba3`，无冲突；补合后 gate 恢复 0 错 0 警。

第 17、18、19、21 四轮都出现了这个问题（第 20 轮正常）。建议仍按之前提的，把「复核前确认三条写作分支已进 HEAD」写进 `_ops/PIPELINE.md` 阶段 3。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-021.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-021.json
→ sources: 11 页，56 个 URL；失败 0 / 56     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/course/l4-peripherals/i2c-spi-uart.mdx` | 6 | 6/6 200 |
| `docs/chips/stm32/link-script.mdx` | 9 | 9/9 200（含 sourceware binutils 的 ld 文档） |
| `docs/software/architecture/01-layers.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补架构栏目后复跑仍 OK） |
| `check_docid.py` | 733 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 733 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 733 文件 0 问题 |
| `check_frontmatter.py` | 733 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 735（第 20 轮 732，+3；验收预期 ≥735）
docs 下 .mdx = 733（730 → 733）
```

三个新页均产出：`build/docs/software/architecture/{index,01-layers,02-events-state}/index.html`。

## 5. sidebars.ts（本步职责内已补齐，附一处锚点说明）

按 `sidebar_notes` 插入「嵌入式软件架构（3 篇）」。**但 note 的锚点与现状不符**：note 写「在『嵌入式 DSP（3 篇）』之后、『嵌入式 Rust（3 篇）』之前」，而 `softwareSidebar` 当前顺序是「嵌入式 Rust」在前、「嵌入式 DSP」在后（第 11 轮加 Rust、第 15 轮把 DSP 加在它后面）。「在 DSP 之后、Rust 之前」在这份顺序里无法同时满足。

处理：以 note 的主锚点「嵌入式 DSP 之后」为准，把新分类放在 DSP 之后、`softwareSidebar` 的 `],` 之前（即软件板块侧边栏末尾）。三块嵌入式专题（Rust → DSP → 软件架构）仍然相邻，不影响可读性。doc id 按 note 原文并在提交前核对了 frontmatter（`01-layers` / `02-events-state`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l4-peripherals/i2c-spi-uart.mdx`（V） | 358 | 3 | 101 | c/mermaid | 6 条 | 通过 |
| `docs/chips/stm32/link-script.mdx`（E1） | 346 | 2 | 48 | asm/bash/c/ld/mermaid/text | 18 条 | 通过 |
| `docs/software/architecture/01-layers.mdx`（E2） | 373 | 1 | 47 | c/cmake/kconfig/mermaid/yaml | 12 条 | 通过 |

逐项核对：

- **本轮 V 的改正都能落到原文**：UART 数据位由「5～9」改为「5～8」（ESP32 UART 只支持 5～8，正文同段给了「8N1 = 10 位」的推导）；SPI 能力拆成「SPI2 支持 1/2/4/8 线（8 线 SDR 80 MHz、DDR 40 MHz），SPI3 只到 1/2/4 线，两者从机上限 60 MHz」，并标到数据手册 §4.2.1.5——旧写法把 SPI2/SPI3 的 8 线能力混在一起，是会让读者选错外设的错。
- **link-script 页**：18 条来源（GNU ld 的 MEMORY / LMA / Output Section Type 文档、RM0008、F405 参考手册、DS5319）全部 200，`ld` 与 `asm` 代码块齐全，MEMORY 区与 LMA 的用法都有可复制的片段。
- **架构分层页**：12 条来源（ESP-IDF build-system / hardware-abstraction / host-apps、Zephyr modules、QP/C exa、Unity）全部 200；373 行、47 行表格，给了分层边界与测试替身的落点。
- E1 三页非空 346 / 346 / 289（前两页略超目标 340，在硬上限 450 内）；E2 三页 66 / 373 / 306，符合口径。

## 7. Q 任务：本轮改到软件首页，由 E2 执行

`docs/software/index.mdx` 里新增 `:::tip[嵌入式软件架构专线]` 与「下一步」入口，正文 `./architecture/` 链接 2 处；产物 `build/docs/software/index.html` 里 `href=/docs/software/architecture/` 3 处（tip + 下一步 + 侧边栏）、「嵌入式软件架构」5 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
