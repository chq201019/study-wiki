# 第 16 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`a9b91ff`（E1）、`7d73778`（E2）、`a372be9`（V），合并后 `8266231`；基线 `63a5cee`（第 15 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成，无阻断项。

## 0. 合并冲突处理

Kettu 合入 `kettu/session-c92b70-verify-8` 时，`_ops/rounds/round-016.json` 冲突（与第 13 轮同一形态）：HEAD 侧是 E2 追加的 `e2_result` 块，入站侧是 V 追加的「第 16 轮 V 线完成」note。两边内容都保留：

- `notes` 保留 E2 侧的「发布提醒」，再接 V 侧「第 16 轮 V 线完成：4 页 174 条断言（43/46/41/44），正确 136、已改正 22、降级 16」；
- 保留 E2 的 `e2_result` 对象（3 页的 lines/mermaid/tables/refs 统计 + 12 条来源 + verification 块）。

解析后 `json.loads` 通过：round 16、11 条任务、9 条 notes、`e2_result.pages = 3`，无冲突标记。合并提交 `8266231`（parents `0b1d8d9` + `a372be9`），工作区干净。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-016.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-016.json
→ sources: 11 页，72 个 URL；失败 0 / 72     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/audio-i2s.mdx` | 5 | 5/5 200 |
| `docs/course/l7-engineering/profiling.mdx` | 10 | 10/10 200（含 GitHub 与 sourceware，本机网络可达） |
| `docs/hardware/ethernet/01-phy-rmii.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补以太网栏目后复跑仍 OK） |
| `check_docid.py` | 718 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 718 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 718 文件 0 问题 |
| `check_frontmatter.py` | 718 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 720（第 15 轮 717，+3；验收预期 ≥720）
docs 下 .mdx = 718（715 → 718）
```

三个新页均产出：`build/docs/hardware/ethernet/{index,01-phy-rmii,02-magnetics-poe}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「CAN 上层协议（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「以太网硬件（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/audio-i2s.mdx`（V） | 284 | 0（V 线不要求） | 67 | bash/cpp/text | 5 条 | 通过 |
| `docs/course/l7-engineering/profiling.mdx`（E1） | 318 | 1 | 55 | bash/c/mermaid/text | 10 条 | 通过 |
| `docs/hardware/ethernet/01-phy-rmii.mdx`（E2） | 325 | 3 | 95 | bash/c/mermaid | 6 条 | 通过 |

逐项核对：

- **PoE 功率预算可复算**（在 02 页，抽查同栏目）：正文用 12.5 Ω 环路、50 V PSE、0.600 A 解方程——`V_pd = 50 − 0.6×12.5 = 42.5 V`、线损 `I²R = 0.36×12.5 = 4.5 W`、PSE 输出 `50×0.6 = 30.0 W`、PD 输入 `42.5×0.6 = 25.5 W`，四个数互相对得上，也与 TPS2378 Table 2（30 W / 42.5～57 V）一致；正文明确写了「本机复算」并给了可重跑的 Python 代码块。
- **PHY/RMII 页**：3 张 mermaid、95 行表格（RMII 引脚、strap、变压器、PoE 分级），6 条来源含 TI DP83848C/DP83867IR、SNLA079、ESP-IDF esp_eth、IEEE 802.3 入口页与 ESP32 数据手册，全部 200；正文指出 ESP32-S3 无 EMAC、经典 ESP32 需外挂 PHY（17 根 MII 或 9 根 RMII），与数据手册一致。
- **性能剖析页**：10 条来源（gprof 官方文档、strace man page、FlameGraph、CMSIS core_cm4.h、esp_cpu.h、ESP-IDF real_time_stats 示例）全部 200，行的「采样 vs 插桩」取舍清楚。
- E1 三页非空行 318 / 321 / 289，落在「目标 280～340」内；E2 三页 66 / 325 / 308，符合 new_pages 口径。

## 7. Q 任务：继续由 E2 执行

`docs/hardware/index.mdx` 在本轮 E2 提交 `7d73778` 里一并修改（+4/−3）：标题「十一个横向专题」、两处正文「十一个」、专题表尾加「以太网硬件 `./ethernet/`」一行。产物 `build/docs/hardware/index.html` 里 `href=/docs/hardware/ethernet/` 2 处（正文表格 + 侧边栏）、「十一个横向专题」7 处、「以太网硬件」3 处。

第 14 轮写进 `_ops/PIPELINE.md` 的规则连续第二轮生效，本轮写作阶段就完成了 Q，没有再多一个「复核 → 不通过 → 修复」的来回。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
