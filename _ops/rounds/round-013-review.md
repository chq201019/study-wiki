# 第 13 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`2041d8c`（E1）、`168fe44`（E2）、`0a96a3e`（V），合并后 `d42e0c8`；基线 `f687d20`（第 11 轮台账回写，origin/main）
- 结论：**不通过**。10/11 条任务通过；`Q-hardware-index` 未执行——连续第五轮。

## 0. 合并冲突处理

Kettu 把 `kettu/session-c92b70-verify-5` 合入本分支时，`_ops/rounds/round-013.json` 冲突（HEAD 侧是 E2 分支追加的 `e2_result` 块，入站侧是 V 分支追加的「校验线 V 完成」note）。两边内容都保留：

- `notes` 数组保留 E2 侧已有的「发布提醒」一条，再接 V 侧的「校验线 V 完成」一条；
- 保留 E2 侧的 `e2_result` 对象（含 3 页的 lines/mermaid/tables/refs 统计与 10 条来源）；
- 解析后 `json.loads` 通过：round 13、11 条任务、9 条 notes、`e2_result` 存在；无冲突标记残留。

合并提交 `d42e0c8`（parents：`504d525` E2 合并 + `0a96a3e` V），工作区干净。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-013.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

连续第三轮 0 告警。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-013.json
→ sources: 11 页，38 个 URL；失败 0 / 38     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/measurement/02-current-logic.mdx` | 5 | 5/5 200 |
| `docs/hardware/esp-basics/35-adc-esp.mdx` | 5 | 5/5 200 |
| `docs/hardware/bms/01-protection.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 BMS 栏目后复跑仍 OK） |
| `check_docid.py` | 709 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 709 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 709 文件 0 问题 |
| `check_frontmatter.py` | 709 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 711（第 12 轮 708，+3；验收预期 ≥711）
docs 下 .mdx = 709（706 → 709）
```

三个新页均产出：`build/docs/hardware/bms/{index,01-protection,02-fuel-gauge-balancing}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「热设计与散热（3 篇）」之后、「射频与天线（5 篇）」之前插入「电池管理与 BMS（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/measurement/02-current-logic.mdx`（V） | 295 | 1 | 87 | c/mermaid/python/text | 5 条 | 通过 |
| `docs/hardware/esp-basics/35-adc-esp.mdx`（E1） | 332 | 1 | 84 | c/mermaid/python/text | 5 条 | 通过 |
| `docs/hardware/bms/01-protection.mdx`（E2） | 309 | 2 | 78 | c/mermaid/python/text | 6 条 | 通过 |

逐项核对：

- **V 线的改正有据可查**（抽查 esp32-classic 的 diff）：DAC「经典型号独有」改为「仅经典 ESP32 与 S2 有，S3/C3/C6 无」；PSRAM 由「WROVER 常见 2 MB」改为「WROVER-E 常见 8 MB，EOL 的 R2 才是 2 MB」；片内霍尔由「有」改为「v4.8 按 PCN20221202 移除、数据手册 v5.3 Features 未列」；LEDC 补「芯片硬件 16 个 PWM 发生器（8 高 + 8 低）与 8 个定时器（4.8.8 节），ESP-IDF 口径 8 通道」。这四处都是会直接误导读者的口径问题，改动方向正确。
- **E1 三页**：35-adc 332 行、38-wifi 305 行、l6 power 312 行，全部落在「目标 280～340」内；各 1～2 张 mermaid、75～88 行表格，来源为 ESP-IDF 官方文档与 ESP32/S3 数据手册。
- **E2 三页**：index 60 行、01-protection 309 行、02-fuel 306 行，符合 new_pages 口径；01-protection 有 2 张 mermaid、6 条来源（TI BQ2970/BQ76952/BQ25895、IEC 32662、DW01x 数据手册、UMW 器件页）全部 200。
- 三页 `## 参考资料` 均为真实二级标题。

## 7. 未通过项：Q-hardware-index 未执行（连续第五轮）

`git log -- docs/hardware/index.mdx` 显示最后改动仍是第 12 轮的 `7873995`，本轮无任何提交触碰它。当前页面状态：

| 位置 | 现状 | 应为 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | `## 八个横向专题` | `## 九个横向专题` |
| `docs/hardware/index.mdx:52` | 「下面八个专题…」 | 「下面九个专题…」 |
| `docs/hardware/index.mdx:63`（热设计行之后） | 无 BMS 行 | 表尾加：`| [**电池管理与 BMS**](./bms/) | 保护板与 MOS、电量计与 SOC 误差、被动/主动均衡、多节串联的安全边界 | 做电池供电产品、要算续航或做多节电池包时 |` |
| `docs/hardware/index.mdx:66` | 「这八个专题…」 | 「这九个专题…」 |

**为什么这条总被漏掉（供流程参考）**：E2 分支在 `round-013.json` 的 `e2_result.notes` 里明确写「Q-hardware-index 的九专题与专题表行由 Q 线处理，本步未改 hardware/index.mdx」——但工作流里没有 Q 执行步骤，三条写作分支也都不含这个文件。于是 E2 建了新栏目、Q 的入口却没人补，板块首页仍然写着 8 个专题、BMS 栏目只能从侧边栏找到。这在第 9、10、11、12 轮已经各发生一次。

**建议**：下轮选页时把 `Q-*` 任务直接并入 E2 的 `tasks`（`lane` 仍标 Q，但 `path` 交给 E2 分支执行），或干脆让 E2 的验收包含「板块首页那一行」；否则第 14 轮还会重演。

## 8. 非阻断观察

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 合并后 `_ops/rounds/round-013.json` 的 `e2_result` 与 V 的 note 都在，两边信息没有丢。

---

# 第 13 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-14
- 复检对象：`dc22f74`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 唯一未通过项核销

| 位置 | 修复内容 | 核销 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | 「## 八个横向专题」→「## 九个横向专题」 | 是 |
| `docs/hardware/index.mdx:52` | 「下面八个专题…」→「下面九个专题…」 | 是 |
| `docs/hardware/index.mdx:64` | 专题表尾新增「电池管理与 BMS `./bms/`」一行 | 是 |
| `docs/hardware/index.mdx:67` | 「这八个专题…」→「这九个专题…」 | 是 |

结构化核对：横向专题行 9 个（电源与功耗、PCB 与 EMC、射频与天线、传感器与执行器、量产与可靠性、工业现场总线、测量与仪器、热设计与散热、电池管理与 BMS），加 3 个芯片系列行共 12 行；全文「八个」0 处、「九个」3 处。

台账核对：`_ops/rounds/round-013.json` 用文本插入方式只加了一条 note（9→10），`json.loads` 通过，`round=13`、`tasks=11`、`e2_result.pages=3` 均未受影响，第 1 次合并进来的 E2 结果没有丢。

## R2. 门禁、来源与六项检查（全部 exit 0）

```
gate --round round-013.json --strict → 11 页，错误 0，告警 0
sources --round round-013.json       → 38 个 URL，失败 0 / 38
check_sidebar.js  → sidebars.ts OK
check_docid.py    → 709 文件 id 与文件名一致
check_jsx_safe.py → 无参 20 文件 OK；全仓 709 文件复算 0 处
check_links.py    → 所有相对链接有效（新增 ./bms/ 通过）
check_mdx_all.py  → 709 文件 0 问题
check_frontmatter.py → 709 文件 0 问题
```

## R3. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 711（与第 1 次复核持平，未回退）
```

产物直读 `build/docs/hardware/index.html`：`href=/docs/hardware/bms/` 2 处（正文表格 + 侧边栏）、「九个横向专题」7 处、「这九个专题」1 处、「八个横向专题」0 处、「电池管理与 BMS」3 处；BMS 三页产物 3/3 存在。

## R4. 复检结论

第 1 次不通过的唯一原因（Q-hardware-index 未执行）已消除：板块首页标题、两处正文与专题表都改到「九」，BMS 栏目在板块首页与侧边栏都有入口。门禁 0 错 0 警、来源 38/38、六项检查全过、构建 711 页未回退，抽查三页结论沿用第 1 次复核（本轮修复未触碰这三页），**通过**，可进入发布上线。

## R5. 遗留流程建议（不阻断）

Q 线连续五轮（9～13）无人认领的根因已确认：工作流没有 Q 执行步骤，三条写作分支都不含 `docs/hardware/index.mdx`，E2 在 `e2_result.notes` 里把它留给「Q 线」。下一轮选页时请把 `Q-*` 的 path 并入 E2 分支，或让 E2 验收包含板块首页那一行。

