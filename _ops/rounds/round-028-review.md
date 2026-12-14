# 第 28 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`0e58c6a`（V）、`df09ca2`（E1）、`a66e0d2`（E2），合并后 `e5464ac`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三支写作分支已全部合入，无合并冲突。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-028.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-028.json
→ sources: 11 页，49 个 URL；失败 0 / 49     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/bldc-esc/01-six-step.mdx` | 5 | 5/5 200（Microchip AN1160B、TI SPRABQ7A、DRV8308） |
| `docs/course/l0-basics/c-lang-06-pointer.mdx` | 7 | 7/7 200（cppreference 的 string_literal/strncpy、GCC Warning-Options） |
| `docs/hardware/stepper/01-driver-microstep.mdx` | 5 | 5/5 200（ADI AN-001、TMC2209 数据手册、DRV8825） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补步进电机栏目后复跑仍 OK） |
| `check_docid.py` | 754 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 754 文件 0 问题 |
| `check_frontmatter.py` | 754 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 756（第 27 轮 753，+3；验收预期 ≥756）
docs 下 .mdx = 754（751 → 754）
```

三个新页均产出：`build/docs/hardware/stepper/{index,01-driver-microstep,02-motion-stall}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「无刷电机（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「步进电机（3 篇）」。锚点唯一，落位无歧义。doc id 按 note 原文并核对 frontmatter（`01-driver-microstep` / `02-motion-stall`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/bldc-esc/01-six-step.mdx`（V） | 341 | 3 | 56 | c/mermaid/text | 5 条 | 通过 |
| `docs/course/l0-basics/c-lang-06-pointer.mdx`（E1） | 419 | 1 | 61 | c/mermaid/text | 7 条 | 通过 |
| `docs/hardware/stepper/01-driver-microstep.mdx`（E2） | 334 | 3 | 106 | c/mermaid/text | 5 条 | 通过 |

- **步进驱动的电流公式对得上手册**：TMC2209 一栏写 `I_RMS = (IRUN + 1)/32 × V_FS/(RS + 0.02 Ω) × 1/√2`，并注明 V_FS 默认 0.325 V、随 VREF 按比例缩放——与 TMC2209 数据手册的电流设定一致（含 +20 mΩ 采样电阻补偿）。
- **「峰值 vs 有效值」这个最容易出事的点讲清了**：A4988/DRV8825 的公式给的是斩波峰值，电机铭牌通常是每相有效值；正弦细分下 RMS ≈ 峰值/√2，DRV8825 手册的经验值是 IOUT(RMS) ≈ 0.7 × 满量程。正文明确写「混用轻则没力，重则过热丢步」，并给了可运行的 C 片段。
- **C 指针课**：419 行、7 条来源（cppreference 的 string_literal/strncpy、GCC Warning-Options），把「字符串字面量不可改」与 `strncpy` 不保证终止这两个经典坑落在标准原文上。
- E1 三页非空 419 / 367 / 296（前两页超目标 340，在硬上限 450 内）；E2 三页 61 / 334 / 307，符合口径。

## 7. Q 任务：连续第十一轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 提交 `a66e0d2` 里一并改好：标题「二十个横向专题」、两处正文、专题表尾加「步进电机 `./stepper/`」。产物里 `href=/docs/hardware/stepper/` 2 处、「二十个横向专题」7 处、「步进电机」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
