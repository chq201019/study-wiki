# 第 18 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`b252d4c`（E2）、`2041db1`（V）、`c65f6c7`（E1），合并后 `0174f5e` + `02a20ff`；基线 `f345ca9`（第 17 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成。

## 0. 合并冲突处理

`_ops/rounds/round-018.json` 冲突，形态与前几轮相同：HEAD 侧是 E2 追加的 `e2_result`（调试与追踪三页统计 + 7 条来源 + verification），入站侧是 V 追加的「第 18 轮 V 完成」note。两边内容都保留：

- `notes` 保留 E2 的「发布提醒」，再接 V 的完成说明（4 页 225 条断言、6 处改正、1 处降级）；
- 保留 `e2_result` 对象。

解析后 `json.loads` 通过：round 18、11 条任务、10 条 notes、`e2_result` 存在，无冲突标记。合并提交 `0174f5e`（parents `e9fb02e` + `2041db1`）。

## 0.1 再次补合 E1 分支

与第 17 轮同样的情形：Kettu 只合了 `expand-new-10` 与 `verify-10`，**E1 分支 `kettu/session-c92b70-expand-existing-10`（提交 `c65f6c7`，05:39:57 完成，本步 05:40:28 开始）没有合入**。该分支相对 HEAD 只差这一个提交、只改 3 个 `stm-basics` 页面（+901/−349，不动 round 文件与 sidebars.ts），因此补做 `git merge --no-ff`（提交 `02a20ff`，无冲突）。

补合前若直接跑 gate，会因这 3 页仍是 129/126/161 行而报错——本轮 E2 的 `verification.gate` 里也记了同一现象（「整轮 gate 因 V/E1 分支尚未合入，仅 3 个 E1 页报 8 个错」）。补合后 gate 恢复 0 错 0 警。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-018.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-018.json
→ sources: 11 页，62 个 URL；失败 0 / 62     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/gnss/01-module-antenna.mdx` | 4 | 4/4 200 |
| `docs/hardware/stm-basics/01-what-is-stm32.mdx` | 10 | 10/10 200 |
| `docs/hardware/debug-trace/02-trace.mdx` | 12 | 12/12 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（修正 doc id 后复跑） |
| `check_docid.py` | 724 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 724 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 724 文件 0 问题 |
| `check_frontmatter.py` | 724 文件 0 问题 |

## 4. 构建（含一次由本步引入的失败，已修）

第一次 `npm run build` **失败**：我在 sidebars.ts 里把第二篇正文的 doc id 写成了 `hardware/debug-trace/02-coresight-trace`，而实际文件名与 id 是 `02-trace`（`round-018.json` 的 `sidebar_notes` 里写的就是 `02-trace`，是我照标题猜错了）。Docusaurus 报「文档不存在」并中断。

修正为 `hardware/debug-trace/02-trace` 后复跑：

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 726（第 17 轮 723，+3；验收预期 ≥726）
docs 下 .mdx = 724（721 → 724）
```

三个新页均产出：`build/docs/hardware/debug-trace/{index,01-swd-jtag,02-trace}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「定位与 GNSS（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「调试与追踪（3 篇）」分类，三个 doc id 均对应真实文件。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/gnss/01-module-antenna.mdx`（V） | 319 | 3 | 107 | c/mermaid/python/text | 4 条 | 通过 |
| `docs/hardware/stm-basics/01-what-is-stm32.mdx`（E1） | 293 | 2 | 117 | c/mermaid/text | 10 条 | 通过 |
| `docs/hardware/debug-trace/02-trace.mdx`（E2） | 354 | 2 | 114 | bash/c/ini/mermaid/tcl/text | 12 条 | 通过 |

逐项核对：

- **GNSS 更新率口径修正**：M10S 一列改为「10 Hz（GPS + Galileo），高性能 20 Hz；出厂默认组合 GPS + Galileo + 北斗 B1I 为 3 Hz（高性能 12 Hz）」，并注明 NEO-M8 的 5 Hz 是「双系统并发」上限、单系统可到 10 Hz（M8Q 18 Hz）。出处标到 MAX-M10S §1.2 Table 1/Table 2 与 NEO-M8 §1.3 Table 1，把「混为一谈」的旧写法拆开了。
- **lwIP 广播行为修正**：改为「Linux 不设 `SO_BROADCAST` 会返回 `EACCES`；ESP-IDF 的 lwIP 默认 `IP_SOF_BROADCAST = 0`（`lwip/opt.h`，`lwipopts.h` 未覆盖），不设也能发出去」，并挂了 esp-lwip 的 `opt.h` 链接。这比原来「一律 EACCES」准确。
- **BLE 连接功耗可复算**：1 s 连接间隔、每事件 1 ms @150 mA + 其余 7 µA → 0.001×150 mA + 0.999×0.007 mA ≈ 0.157 mA = **157 µA**，与正文一致（旧值 150 是按「活动电流占满整个间隔」算的）。
- **trace 页**：354 行、114 行表格（CoreSight 组件、ITM 通道、ETM 与 SWO 对比、RTT 缓冲区），12 条来源含 OpenOCD 文档、SEGGER RTT、ESP-IDF tracing、内核 CoreSight 文档与 ST 数据手册，全 200。
- E1 三页非空 293 / 289 / 288，落在「目标 280～340」内；E2 三页 71 / 347 / 354，符合 new_pages 口径。

## 7. Q 任务：连续第四轮由 E2 执行

`docs/hardware/index.mdx` 在本轮 E2 提交 `b252d4c` 里一并改好：标题「十三个横向专题」、两处正文、专题表尾加「调试与追踪 `./debug-trace/`」。产物里 `href=/docs/hardware/debug-trace/` 2 处、「十三个横向专题」7 处、「调试与追踪」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
