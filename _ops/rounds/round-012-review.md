# 第 12 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-13
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`dbb9371`（V）、`73e8b69`（E1）、`648b24c`（E2），合并后 `84cb3be`；基线 `f687d20`（第 11 轮台账回写，origin/main）
- 结论：**不通过**。10/11 条任务通过；`Q-hardware-index` 未执行——这是连续第四轮 Q 线无人认领。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-012.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

连续第二轮 0 告警（第 11 轮 l4 的 description 已在上一轮修复中压到 158 字）。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-012.json
→ sources: 11 页，37 个 URL；失败 0 / 37     [exit=0]
```

JEDEC 站点 403 的问题按任务单改用 TI SPRA953C/SPRA953D 与 SNVA419C 的转述，未直接引 JEDEC 页面。抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/measurement/01-oscilloscope.mdx` | 7 | 7/7 200 |
| `docs/chips/stm32/peripherals.mdx` | 4 | 4/4 200 |
| `docs/hardware/thermal/01-junction-temperature.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补热设计栏目后复跑仍 OK） |
| `check_docid.py` | 706 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 706 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 706 文件 0 问题 |
| `check_frontmatter.py` | 706 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 708（第 11 轮 705，+3；验收预期 ≥708）
docs 下 .mdx = 706（703 → 706）
```

三个新页均产出：`build/docs/hardware/thermal/{index,01-junction-temperature,02-cooling-and-measurement}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「测量与仪器（3 篇）」之后、「射频与天线（5 篇）」之前插入「热设计与散热（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/measurement/01-oscilloscope.mdx`（V） | 305 | 1 | 70 | c/mermaid/python/text | 7 条 | 通过 |
| `docs/chips/stm32/peripherals.mdx`（E1） | 404 | 1 | 72 | c/mermaid/text | 4 条 | 通过 |
| `docs/hardware/thermal/01-junction-temperature.mdx`（E2） | 309 | 1 | 100 | c/mermaid/python/text | 6 条 | 通过 |

逐项核对：

- **本轮 V 线的实质改正可验算**：示波器页把「3.3 V 加到 50 Ω 上是 66 mA、109 mW」改成 **218 mW**，并补了算式 `P = U²/R`。复算：3.3²/50 = 10.89/50 = 0.2178 W = 218 mW，3.3/50 = 66 mA，改对了（原值 109 mW 少算一半）。
- **热设计页参数口径正确**：θJA 定义为「封装 + 测试板 + 环境」的组合（SPRA953D 第 1.1 节），ψJT 分母是总功耗、θJT 分母是顶面散热功率，两者数值范围（ψJT 0.5～2 °C/W、塑料封装 θJT 50～200 °C/W）分别标注 SNVA419C 第 3.5.1 节与 SPRA953D 第 3.2 节；1s0p / 2s2p 测试板差异 50%、表 1-1 的影响因数（PCB 100%、芯片/焊盘 50%、封装 35%、海拔 18%、温度 7%、功耗 3%）都对得上 TI 原文。
- **peripherals 页**：404 非空行，落在「目标 280～340、硬上限 450」内（略高于目标区间但未超硬上限）；1 张 mermaid、72 行表格、4 条 ST 官方来源全部 200。
- 三页 `## 参考资料` 均为真实二级标题。

## 7. 未通过项：Q-hardware-index 未执行

`git diff f687d20..HEAD` 中没有 `docs/hardware/index.mdx`；该页仍写「七个横向专题」、专题表 7 行（末行是测量与仪器），没有热设计入口。

| 位置 | 现状 | 应为 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | `## 七个横向专题` | `## 八个横向专题` |
| `docs/hardware/index.mdx:52` | 「下面七个专题…」 | 「下面八个专题…」 |
| `docs/hardware/index.mdx:62`（测量与仪器行之后） | 无热设计行 | 表尾加：`| [**热设计与散热**](./thermal/) | 结温与热阻、散热器与导热界面材料、PCB 铜箔与过孔散热、温升测量与降额 | 板子发烫、要过高温环境或做密闭外壳时 |` |
| `docs/hardware/index.mdx:65` | 「这七个专题…」 | 「这八个专题…」 |

影响：板块首页对读者写着错误的专题数量，且热设计栏目在板块首页没有入口（只能靠侧边栏找到）。这不是 gate / 六项检查能抓到的项（所以门禁 0 错 0 警），但属于本轮任务单里的正式任务。

## 8. 非阻断观察

- E1 三页非空行 404 / 325 / 327，都在硬上限 450 内（peripherals 略超目标 340）。
- E2 三页非空行 309 / 309，index 60，符合 new_pages 口径。
- 本轮 diff 只含 11 个任务页 + `_ops/rounds` 文件；无删页改名；`scripts/` 无改动。
- **流程问题（第四次出现）**：Q 线在第 9、10、11、12 四轮都没有在写作阶段被执行，每轮都靠集中修复补一次。建议在选页步骤就把 Q 任务明确派给 E2 分支（同属站点导航与口径一致性），或给 Q 单列一个执行步骤；否则每轮固定多一个「复核 → 不通过 → 修复」来回。

---

# 第 12 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-13
- 复检对象：`7873995`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 唯一未通过项核销

| 位置 | 修复内容 | 核销 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | 「## 七个横向专题」→「## 八个横向专题」 | 是 |
| `docs/hardware/index.mdx:52` | 「下面七个专题…」→「下面八个专题…」 | 是 |
| `docs/hardware/index.mdx:63` | 专题表尾新增「热设计与散热 `./thermal/`」一行 | 是 |
| `docs/hardware/index.mdx:66` | 「这七个专题…」→「这八个专题…」 | 是 |

结构化核对：横向专题行 8 个（电源与功耗、PCB 与 EMC、射频与天线、传感器与执行器、量产与可靠性、工业现场总线、测量与仪器、热设计与散热），加 3 个芯片系列行共 11 行；全文「六个」0 处、「七个」0 处、「八个」3 处。

改动面：`git show 7873995 --name-status` 只含 `docs/hardware/index.mdx`（+4/−3）、`_ops/rounds/round-012-fix.md`、`_ops/rounds/round-012.json`；未碰 `sidebars.ts` 与热设计三页；`scripts/` 无改动。

## R2. 门禁、来源与六项检查（全部 exit 0）

```
gate --round round-012.json --strict → 11 页，错误 0，告警 0
sources --round round-012.json       → 37 个 URL，失败 0 / 37
check_sidebar.js  → sidebars.ts OK
check_docid.py    → 706 文件 id 与文件名一致
check_jsx_safe.py → 无参 20 文件 OK
check_links.py    → 所有相对链接有效（新增 ./thermal/ 通过）
check_mdx_all.py  → 706 文件 0 问题
check_frontmatter.py → 706 文件 0 问题
```

## R3. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 708（与第 1 次复核持平，未回退）
```

产物直读 `build/docs/hardware/index.html`：`href=/docs/hardware/thermal/` 2 处（正文表格 + 侧边栏）、「八个横向专题」7 处、「这八个专题」1 处、「七个横向专题」0 处、「热设计与散热」3 处；热设计三页产物 3/3 存在。

## R4. 复检结论

第 1 次不通过的唯一原因（Q-hardware-index 未执行）已消除：板块首页标题、两处正文与专题表都改到「八」，热设计栏目在板块首页与侧边栏都有入口。门禁 0 错 0 警、来源 37/37、六项检查全过、构建 708 页未回退，抽查三页结论沿用第 1 次复核（本轮修复未触碰这三页），**通过**，可进入发布上线。

## R5. 遗留流程建议（不阻断）

Q 线连续四轮无人认领的问题本轮仍靠集中修复补。下轮选页时建议把 Q 任务并入 E2 分支或单列步骤。

