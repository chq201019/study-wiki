# 第 14 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`add097b`（V）、`75f0dd9`（E1）、`dd9117b`（E2），合并后 `78d73a4`；基线 `5bdbbeb`（第 13 轮台账回写，origin/main）
- 结论：**不通过**。10/11 条任务通过；`Q-hardware-index` 未执行——连续第六轮。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-014.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

连续第四轮 0 告警。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-014.json
→ sources: 11 页，64 个 URL；失败 0 / 64     [exit=0]
```

CiA 301 的深层链接 404 已按任务单改为只引 `can-cia.org/can-knowledge/*` 入口。抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/course/l1-hardware/02-power.mdx` | 8 | 8/8 200 |
| `docs/course/l5-wireless/esp-mesh-now.mdx` | 6 | 6/6 200 |
| `docs/hardware/canopen-lin/01-canopen.mdx` | 9 | 9/9 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 CAN 栏目后复跑仍 OK） |
| `check_docid.py` | 712 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 712 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 712 文件 0 问题 |
| `check_frontmatter.py` | 712 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 714（第 13 轮 711，+3；验收预期 ≥714）
docs 下 .mdx = 712（709 → 712）
```

三个新页均产出：`build/docs/hardware/canopen-lin/{index,01-canopen,02-lin}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「工业现场总线（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「CAN 上层协议（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l1-hardware/02-power.mdx`（V） | 301 | 2 | 88 | c/mermaid/python | 8 条 | 通过 |
| `docs/course/l5-wireless/esp-mesh-now.mdx`（E1） | 346 | 3 | 91 | c/mermaid | 6 条 | 通过 |
| `docs/hardware/canopen-lin/01-canopen.mdx`（E2） | 326 | 1 | 144 | bash/c/mermaid/python/text | 18 条 | 通过 |

逐项核对：

- **CANopen 页**：NMT 25 次、SDO 31 次、PDO 60 次、CiA 301 4 次、CiA 401 3 次，144 行表格（对象字典索引、COB-ID 分配、NMT 状态机命令字），18 条来源含 can-cia.org 的 pdo/sdo/network-management/error-control 与 ST RM0008、TI SN65HVD230，全部 200；`## 参考资料` 为真实二级标题。
- **ESP-NOW/MESH 页**：3 张 mermaid（拓扑与配网流程）、91 行表格、6 条来源全是 Espressif 官方（ESP-IDF esp_now / esp-wifi-mesh、ESP-FAQ、ESP-MDF mupgrade、Techpedia 对比），全部 200。
- **02-power（本轮 V 复核页）**：301 行，2 mermaid、88 行表格、8 条来源（ESP32-S3 数据手册、ESP-IDF、TI LM1117/TPS5430/SPRA953C、USB 2.0 规范）全 200。
- E1 三页非空行 346 / 346 / 346，略高于「目标 280～340」但在硬上限 450 内；E2 三页 55 / 326 / 309，符合 new_pages 口径。

## 7. 未通过项：Q-hardware-index 未执行（连续第六轮）

`git diff 5bdbbeb..HEAD -- docs/hardware/index.mdx` 为空，本轮无提交触碰该页。当前状态：

| 位置 | 现状 | 应为 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | `## 九个横向专题` | `## 十个横向专题` |
| `docs/hardware/index.mdx:52` | 「下面九个专题…」 | 「下面十个专题…」 |
| `docs/hardware/index.mdx:64`（BMS 行之后） | 无 CAN 行 | 表尾加一行「CAN 上层协议 `./canopen-lin/`」 |
| `docs/hardware/index.mdx:67` | 「这九个专题…」 | 「这十个专题…」 |

影响：板块首页写着 9 个专题（实际 10 个），CAN 上层协议栏目在板块首页没有入口，只能从侧边栏找到。

**这已经是第 6 次**（第 9～14 轮每轮一次）。根因不在写作质量，而在流程结构：工作流没有 Q 执行步骤，三条写作分支都不含 `docs/hardware/index.mdx`，E2 又在 `e2_result.notes` 里明确把它留给「Q 线」。

**建议（比上一轮更进一步）**：让集中修复步骤在补完本轮页面的同时，把这条规则写进 `_ops/PIPELINE.md` 的阶段 2 或选页说明——「`Q-*` 任务的 path 由 E2 分支执行」或「E2 验收包含板块首页对应行」。`_ops/` 归本地、不发布，改它不影响站点，但能一次性止住这个每轮一次的往返。

## 8. 非阻断观察

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- E1 三页 346 行略超目标上限 340，但未触硬上限 450，不阻断。

---

# 第 14 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-14
- 复检对象：`02a4449`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 页面修复核销

| 位置 | 修复内容 | 核销 |
| --- | --- | --- |
| `docs/hardware/index.mdx:50` | 「## 九个横向专题」→「## 十个横向专题」 | 是 |
| `docs/hardware/index.mdx:52` | 「下面九个专题…」→「下面十个专题…」 | 是 |
| `docs/hardware/index.mdx:65` | 专题表尾新增「CAN 上层协议 `./canopen-lin/`」一行 | 是 |
| `docs/hardware/index.mdx:68` | 「这九个专题…」→「这十个专题…」 | 是 |

结构化核对：横向专题行 10 个（电源与功耗、PCB 与 EMC、射频与天线、传感器与执行器、量产与可靠性、工业现场总线、测量与仪器、热设计与散热、电池管理与 BMS、CAN 上层协议），加 3 个芯片系列行共 13 行；全文「九个」0 处、「十个」3 处。

## R2. 流程修复核销（本步上轮的建议已落地）

`_ops/PIPELINE.md` 两处，正是上轮第 7 节建议的写法：

1. **阶段 0 · 选页优先级**新增第 5 条：`Q-*` 不单独派出写作分支，把 `path` 写进 E2 任务（`lane` 仍标 Q），E2 验收「板块首页对应栏目行 + 三处计数」，并注明「三条写作分支都不含 `docs/hardware/index.mdx`，只登记不分配就必然每轮漏一次（第 9～14 轮已连续六次）」。
2. **阶段 2 · 写作/修订**新增一条：`Q-*` 若并入 E2，E2 必须同时改板块首页的标题计数与专题表行并在交付说明里逐条对应，不要留给「Q 线」。

四段关键文字均已在文件中命中。这是本地约定文档（`_ops/` 不进站点产物），不放松任何门禁，也不改变线上内容。

## R3. 台账与门禁

```
_ops/rounds/round-014.json → json.loads 通过：round 14 / tasks 11 / notes 9 / e2_result.pages 3
gate --round round-014.json --strict → 11 页，错误 0，告警 0
```

notes 由 8 增至 9，`e2_result` 与任务条目均未受影响。

## R4. 六项检查与构建（全部 exit 0）

```
check_sidebar.js → sidebars.ts OK
check_docid.py   → 712 文件 id 与文件名一致
check_jsx_safe.py → 无参 20 文件 OK
check_links.py   → 所有相对链接有效（新增 ./canopen-lin/ 通过）
check_mdx_all.py → 712 文件 0 问题
check_frontmatter.py → 712 文件 0 问题

npm run build → [SUCCESS]，build/**/index.html = 714（与第 1 次复核持平，未回退）
```

产物直读 `build/docs/hardware/index.html`：`href=/docs/hardware/canopen-lin/` 2 处（正文表格 + 侧边栏）、「十个横向专题」7 处、「这十个专题」1 处、「九个横向专题」0 处、「CAN 上层协议」3 处；CAN 三页产物 3/3 存在。

## R5. 复检结论

第 1 次不通过的唯一原因（Q-hardware-index 未执行）已消除：板块首页标题、两处正文与专题表都改到「十」，CAN 上层协议在板块首页与侧边栏都有入口。同时把「Q 并入 E2」写进了 `_ops/PIPELINE.md`，从下一轮起选页不会再产生无人认领的 Q 任务。门禁 0 错 0 警、来源 64/64、六项检查全过、构建 714 页未回退，抽查三页结论沿用第 1 次复核（本轮修复未触碰这三页），**通过**，可进入发布上线。

