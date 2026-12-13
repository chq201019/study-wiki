# 第 10 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-13
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`b1944b3`（V）、`3607d2c`（E1）、`d288806`（E2），合并后 `0875509`；基线 `79e2a41`（第 9 轮台账回写，origin/main）
- 结论：**不通过**。10/11 条任务通过；`Q-hardware-index` 未执行（板块首页仍写「六个横向专题」、专题表无测量与仪器行），与第 9 轮同类问题重演。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-010.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

本轮 0 告警（第 9 轮遗留的 l4 description 长文告警本轮未被触发，因为 l4 不在本轮任务里）。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-010.json
→ sources: 11 页，56 个 URL；失败 0 / 56     [exit=0]
```

ST 站点绕过了 UA 拦截（567）问题，全部 200。抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/measurement/01-oscilloscope.mdx` | 6 | 6/6 200 |
| `docs/hardware/boards/stm/f4.mdx` | 6 | 6/6 200 |
| `docs/course/l1-hardware/02-power.mdx` | 8 | 8/8 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补测量栏目后复跑仍 OK） |
| `check_docid.py` | 700 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 700 文件复算 **0 处** |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 700 文件 0 问题 |
| `check_frontmatter.py` | 700 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 702（第 9 轮 699，+3 页；与验收预期 702 一致）
```

三个新页均产出：`build/docs/hardware/measurement/{index,01-oscilloscope,02-current-logic}/index.html`。板块首页产物里 `href=/docs/hardware/measurement/` 命中 1 次、「测量与仪器」2 次（均来自侧边栏，页面正文没有入口，见第 7 节）。

## 5. sidebars.ts（本步职责内已补齐）

按 round-010.json 的 `sidebar_notes` 在「PCB 与 EMC（6 篇）」之后、「射频与天线（5 篇）」之前插入：

```ts
{
  type: 'category',
  label: '测量与仪器（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/measurement/index'},
  items: [
    'hardware/measurement/index',
    'hardware/measurement/01-oscilloscope',
    'hardware/measurement/02-current-logic',
  ],
},
```

三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/measurement/01-oscilloscope.mdx`（E2） | 305 | 1 | 70 | c/mermaid/python/text | 6 条 | 通过 |
| `docs/hardware/boards/stm/f4.mdx`（V） | 903 | 0（V 线不要求） | 301 | c/text | 6 条 | 通过 |
| `docs/course/l1-hardware/02-power.mdx`（E1） | 300 | 2 | 88 | c/mermaid/python | 8 条 | 通过 |

逐项核对：

- **示波器页数字可复算**：`0.35/50 MHz = 7 ns`、`100 MHz → 3.5 ns`、`200 → 1.75`、`350 → 1.0`、`500 → 0.7`、`1 GHz → 350 ps`，3 倍余量列同步对得上；`tr = 10 ns → 0.5/tr = 50 MHz`，取 5 倍（250 MHz）后 `sqrt(10² + 1.4²) = 10.1 ns`、误差约 1%，取 3 倍（150 MHz）后 `10.27 ns`、误差约 2.7%，与正文一致。每条结论都标了 R&S 基础文档节名或 Keysight 5988-8008EN 页码。
- **电源页数字带表号**：ESP32-S3 峰值 340/286/88/335 mA 标到数据手册 v2.2 表 5-7/5-8，深睡眠 7/8 µA、浅睡眠 240 µA、PSRAM 附加 140 µA 标到表 5-10 及注 1，「3.3 V 轨按 500 mA 设计」标到表 5-2 注 4 + Checklist Power Supply 节。
- **F4 页引用密度**：RM0090 出现 13 次、DS8626 出现 26 次，规格表按 Table 号标注；`## 参考资料` 为真实二级标题（第 1122 行），6 条链接全部 200。
- 三页 `## 参考资料` 均为真实标题（另核 g4 第 972 行、esp32-s3 第 1404 行、power-levels 第 558 行都在），无「只有链接没有章节」的情况。

## 7. 未通过项：Q-hardware-index 未执行

`git diff 79e2a41..HEAD -- docs/hardware/index.mdx` 为空，说明本轮任务单第 11 条（Q-hardware-index）没有任何分支执行。当前页面状态：

| 位置 | 现状 | 应为 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | `## 六个横向专题` | `## 七个横向专题` |
| `docs/hardware/index.mdx:52` | 「下面六个专题不问芯片型号…」 | 「下面七个专题…」 |
| `docs/hardware/index.mdx:61` 之后 | 表格 6 行，末行是工业现场总线 | 表尾加一行测量与仪器 |
| `docs/hardware/index.mdx:64` | 「这六个专题是『做产品』的知识…」 | 「这七个专题…」 |

原因：第 9 轮补了工业现场总线行后，表格是 6 行（电源与功耗、PCB 与 EMC、射频与天线、传感器与执行器、量产与可靠性、工业现场总线）；本轮新增「测量与仪器」后应为 7 行、标题与两处正文改成「七」。板块首页现在既少了新栏目入口，又对读者给出了错误的专题数量——与第 9 轮被判不通过的是同一类问题。

这不是门禁项（gate 与六项检查都不会报），但它是本轮任务单里的正式任务，且直接影响板块首页的准确性，故按「本轮未完成」处理。

## 8. 非阻断观察

- 本轮 `docs/hardware/index.mdx` 之外没有发现越界改动：`git diff 79e2a41..HEAD --stat` 只含 11 个任务页 + 3 个 `_ops/rounds` 文件。
- 三个 E1 页非空行数 300 / 286 / 294，落在「目标 280～400」内（第 9 轮同类页为 244/236/242，本轮口径更实）。
- 三个 E2 页 / index 页非空行 305 / 295 / 60，符合 new_pages 口径（正文 ≥250、index 50～80）。
- 本轮 V 页未出现新的「实测」类无据断言（f4 为 0 处；02-power 的 2 处均为「必须实测校准」的方法表述）。

---

# 第 10 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-13
- 复检对象：`2b1de4e`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 唯一未通过项核销

| 位置 | 修复内容 | 核销 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | 「## 六个横向专题」→「## 七个横向专题」 | 是 |
| `docs/hardware/index.mdx:52` | 「下面六个专题…」→「下面七个专题…」 | 是 |
| `docs/hardware/index.mdx:62` | 专题表尾新增「测量与仪器 `./measurement/`」一行 | 是 |
| `docs/hardware/index.mdx:65` | 「这六个专题…」→「这七个专题…」 | 是 |

结构化核对：页面现在有 7 个横向专题行（电源与功耗、PCB 与 EMC、射频与天线、传感器与执行器、量产与可靠性、工业现场总线、测量与仪器），另有 3 个芯片系列行共 10 行；全文「六个」0 处、「七个」3 处（标题 + 两处正文）。

改动面：`git show --stat 2b1de4e` 只含 `docs/hardware/index.mdx`（+4/−3）、`_ops/rounds/round-010-fix.md`、`_ops/rounds/round-010.json`（notes 追加）；未碰 `sidebars.ts`、测量三页与 V/E1 页；`scripts/` 无改动。

## R2. 门禁、来源与六项检查（全部 exit 0）

```
gate --round round-010.json --strict → 11 页，错误 0，告警 0
sources --round round-010.json       → 56 个 URL，失败 0 / 56
check_sidebar.js  → sidebars.ts OK
check_docid.py    → 700 文件 id 与文件名一致
check_jsx_safe.py → 无参 20 文件 OK；全仓 700 文件复算 0 处
check_links.py    → 所有相对链接有效（新增 ./measurement/ 通过）
check_mdx_all.py  → 700 文件 0 问题
check_frontmatter.py → 700 文件 0 问题
```

## R3. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 702（与第 1 次复核持平，未回退）
```

产物直读 `build/docs/hardware/index.html`：

| 匹配项 | 命中 |
| --- | --- |
| `href=/docs/hardware/measurement/` | 2（正文表格 + 侧边栏） |
| 「七个横向专题」 | 7 |
| 「这七个专题」 | 1 |
| 「六个横向专题」 | 0 |
| 测量栏目三个产物 | 3/3 存在 |

## R4. 复检结论

第 1 次不通过的唯一原因（Q-hardware-index 未执行）已消除：板块首页标题、两处正文与专题表都改到「七」，测量与仪器在板块首页与侧边栏都有入口。门禁 0 错 0 警、来源 56/56、六项检查全过、构建 702 页未回退，抽查三页结论沿用第 1 次复核（本轮修复未触碰这三页），**通过**，可进入发布上线。

