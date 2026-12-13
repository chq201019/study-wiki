# 第 15 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`5caab30`（V）、`0358e14`（E1）、`c39eded`（E2），合并后 `449d6ad`；基线 `63a5cee`（第 14 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成，无阻断项。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-015.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-015.json
→ sources: 11 页，65 个 URL；失败 0 / 65     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/motor-driver.mdx` | 5 | 5/5 200 |
| `docs/hardware/esp-basics/01-what-is-esp32.mdx` | 5 | 5/5 200 |
| `docs/software/mcu-dsp/01-filters.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 DSP 栏目后复跑仍 OK） |
| `check_docid.py` | 715 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 715 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 715 文件 0 问题 |
| `check_frontmatter.py` | 715 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 717（第 14 轮 714，+3；验收预期 ≥717）
docs 下 .mdx = 715（712 → 715）
```

三个新页均产出：`build/docs/software/mcu-dsp/{index,01-filters,02-fft}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「嵌入式 Rust（3 篇）」之后、`softwareSidebar` 的 `],` 之前插入「嵌入式 DSP（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/motor-driver.mdx`（V） | 361 | 0（V 线不要求） | 53 | c/cpp/text | 5 条 | 通过 |
| `docs/hardware/esp-basics/01-what-is-esp32.mdx`（E1） | 296 | 3 | 121 | bash/c/mermaid | 5 条 | 通过 |
| `docs/software/mcu-dsp/01-filters.mdx`（E2） | 321 | 1 | 42 | c/mermaid/python/text | 6 条 | 通过 |

逐项核对：

- **DSP 页的算例可复算**：`fs = 1000 Hz`、输入 600 Hz，`f_alias = |600 − 1×1000| = 400 Hz`，符合采样混叠公式；一阶 RC 转折 20 kHz、采样 48 kHz 时「24 kHz 处只比通带低约 3.9 dB」——按 `1/√(1+(24/20)²)` 算得 −3.87 dB，对得上；正文据此说明一阶 RC 达不到 12 位 ADC 约 72 dB 动态范围，逻辑自洽。FIR 差分方程、窗函数、定点 Q 格式的实现都标了 CMSIS-DSP 对应 API 页与 TI MT-002、ST AN4841。
- **ESP32 入门页**：3 张 mermaid、121 行表格，5 条来源全部 Espressif 官方（数据手册、ESP-IDF get-started、memory-types、产品页），全 200。
- **电机驱动页**：5 条来源含 DRV8833、L298、TB6612FNG、ESP32 数据手册与 Arduino-ESP32 LEDC 文档，全 200。
- E1 三页非空行 296 / 292 / 322，落在「目标 280～340」内；E2 三页 63 / 321 / 329，符合 new_pages 口径。

## 7. Q 任务：本轮由 E2 执行，新规则生效

`docs/software/index.mdx` 本轮被 E2 一并修改（+5 行），正是 `Q-software-index` 要求的两处：

- `:::tip[嵌入式 DSP 专线]` 块（说明这条专线讲什么、入口 `./mcu-dsp/`）；
- 「## 下一步」新增「要在 MCU 上做滤波或频谱 → [嵌入式 DSP](./mcu-dsp/)」。

页面里 `./mcu-dsp/` 链接 2 处、「DSP」4 处；产物 `build/docs/software/index.html` 里有 3 处 `href=/docs/software/mcu-dsp/`（tip + 下一步 + 侧边栏）、「嵌入式 DSP」5 处。

这说明第 14 轮写进 `_ops/PIPELINE.md` 的「Q 并入 E2」规则**第一次生效**：第 9～14 轮连续六轮靠集中修复补的漏项，本轮在写作阶段就完成了，没有再多一个「复核 → 不通过 → 修复」的来回。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
