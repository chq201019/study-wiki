# 第 27 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`9063610`（V）、`d20eacc`（E1）、`b545997`（E2），合并后 `71ece8f`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三支写作分支已全部合入，无合并冲突。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-027.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-027.json
→ sources: 11 页，44 个 URL；失败 0 / 44     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/nfc/02-cards-ndef.mdx` | 10 | 10/10 200（NXP MF1S70YYX/NTAG213-216、TI SLOA227B） |
| `docs/course/l2-programming-model/state-machine.mdx` | 4 | 4/4 200（Zephyr SMF、FreeRTOS、QP/C） |
| `docs/hardware/bldc-esc/01-six-step.mdx` | 5 | 5/5 200（Microchip AN1160B、TI SPRABQ7A、DRV8308） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补无刷电机栏目后复跑仍 OK） |
| `check_docid.py` | 751 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 751 文件 0 问题 |
| `check_frontmatter.py` | 751 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 753（第 26 轮 750，+3；验收预期 ≥753）
docs 下 .mdx = 751（748 → 751）
```

三个新页均产出：`build/docs/hardware/bldc-esc/{index,01-six-step,02-esc-hardware}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「NFC 与 RFID（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「无刷电机（3 篇）」。锚点同样唯一（两个相邻分类都在 `hardwareSidebar` 里），落位没有歧义。doc id 按 note 原文并核对 frontmatter（`01-six-step` / `02-esc-hardware`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/nfc/02-cards-ndef.mdx`（V） | 311 | 2 | 100 | c/java/kotlin/mermaid/python/text | 10 条 | 通过 |
| `docs/course/l2-programming-model/state-machine.mdx`（E1） | 414 | 3 | 71 | c/cpp/mermaid | 4 条 | 通过 |
| `docs/hardware/bldc-esc/01-six-step.mdx`（E2） | 339 | 3 | 56 | c/mermaid/text | 5 条 | 通过 |

- **六步换相的「为什么是 120°/60°」讲清了**：AN1160 指出每扇区两相励磁、一相悬空，悬空相正是无感反电势的观测窗口——这句话把「导通角」和「无感启动可行性」连起来了，不是单纯给表。过零点的 30° 电角度也标了出处（AN1160：过零出现在上次换相后 30°、下次换相前 30°），并解释了「过零只是半程标记，换相还要再等半个扇区」。
- **换相表结构完整**：步 / 霍尔 ABC / 上桥 / 下桥 / 悬空相 / 悬空相反电势方向六列，且提醒「反转不是把占空比取反，而是按相反顺序走六步」——这是初学者最容易踩的坑。
- **state-machine 课**：414 行、3 张 mermaid，来源为 Zephyr SMF、FreeRTOS、QP/C，把三层实现（表驱动/HQP/框架）放在一起对照。
- **02-cards-ndef**：100 行表格覆盖 NDEF 记录、MIFARE 与 NTAG 的容量/页结构，来源含 NXP 两份数据手册。
- E1 三页非空 414 / 312 / 295，E2 三页 70 / 339 / 360，均符合口径。

## 7. Q 任务：连续第十轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 提交 `b545997` 里一并改好：标题「十九个横向专题」、两处正文、专题表尾加「无刷电机 `./bldc-esc/`」。产物里 `href=/docs/hardware/bldc-esc/` 2 处、「十九个横向专题」7 处、「无刷电机」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
