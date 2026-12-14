# 第 29 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`cc4638f`（V）、`eff262f`（E1）、`5f7525b`（E2），合并后 `8bb339f`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三支写作分支已全部合入，无合并冲突。

## 0. 来源校验的一次瞬时失败

第一次 `sources --round` 报「失败 1 / 48」，但过滤输出里没有出现 `✗` 行（说明失败发生在抓取层、不是某个 URL 返回 4xx/5xx）；紧接着重跑一次就是 **失败 0 / 48**。判断为与第 23 轮同类的本机出网抖动，不是内容缺陷。发布前如再遇单条 `ERR`，先重试一次再判断。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-029.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验（复跑后）

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-029.json
→ sources: 11 页，48 个 URL；失败 0 / 48     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/course/l0-basics/c-lang-06-pointer.mdx` | 9 | 9/9 200 |
| `docs/chips/stm32/can.mdx` | 3 | 3/3 200（RM0008、TI SLOA101B、SN65HVD230） |
| `docs/hardware/analog-frontend/01-bridge-rtd-tc.mdx` | 6 | 6/6 200（TI SBAA275A、ADS124S08、INA333） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补模拟前端栏目后复跑仍 OK） |
| `check_docid.py` | 757 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 757 文件 0 问题 |
| `check_frontmatter.py` | 757 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 759（第 28 轮 756，+3；验收预期 ≥759）
docs 下 .mdx = 757（754 → 757）
```

三个新页均产出：`build/docs/hardware/analog-frontend/{index,01-bridge-rtd-tc,02-4-20ma-isolation}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「步进电机（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「模拟前端（3 篇）」。锚点唯一，落位无歧义；插完复查了相邻结构（步进电机只出现一次、新分类紧跟其后），`check_sidebar.js` OK。doc id 按 note 原文并核对 frontmatter（`01-bridge-rtd-tc` / `02-4-20ma-isolation`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l0-basics/c-lang-06-pointer.mdx`（V） | 421 | 1 | 61 | c/mermaid/text | 9 条 | 通过 |
| `docs/chips/stm32/can.mdx`（E1） | 437 | 1 | 102 | c/mermaid/text | 3 条 | 通过 |
| `docs/hardware/analog-frontend/01-bridge-rtd-tc.mdx`（E2） | 344 | 2 | 111 | c/mermaid/python/text | 6 条 | 通过 |

- **模拟前端页的算例全部可复算**：2 mV/V 传感器 + 5 V 激励 → 满量程 10 mV（2 mV/V × 5 V）；12 位 ADC、3.3 V 时 1 LSB = 3.3/4096 ≈ 0.8 mV；Pt100 在 0 ℃ 附近 100 × 3.9083e-3 ≈ 0.39 Ω/℃；K 型热电偶约 39.5 µV/℃。
- **CVD 方程系数是 IEC 60751 的标准值**：A = 3.9083×10⁻³、B = −5.775×10⁻⁷、C = −4.183×10⁻¹²，标到 SBAA275A 第 2 页；用 A、B 算 Pt100 在 400 ℃ 得 100 × (1 + 1.56332 − 0.0924) ≈ 247.1 Ω，与正文的 247 Ω 一致。
- **CAN 课**：437 行、102 行表格（位定时、过滤器、验收码），来源为 RM0008 与 TI 收发器手册。
- E1 三页非空 364 / 421 / 437（都超目标 340，但在硬上限 450 内）；E2 三页 59 / 344 / 306，符合口径。

## 7. Q 任务：连续第十二轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 提交 `5f7525b` 里一并改好：标题「二十一个横向专题」、两处正文、专题表尾加「模拟前端 `./analog-frontend/`」。产物里 `href=/docs/hardware/analog-frontend/` 2 处、「二十一个横向专题」7 处、「模拟前端」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
