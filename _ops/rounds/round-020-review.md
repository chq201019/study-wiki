# 第 20 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`9580eb6`（E2）、`f7b5ea9`（E1）、`19f5132`（V），合并后 `9a8ccb6`；基线 `0d0da98`（第 18 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成。

## 0. 合并冲突处理

`_ops/rounds/round-020.json` 冲突，形态与前几轮相同：HEAD 侧是 E2 的 `e2_result`（音频 codec 三页统计 + 来源 + verification），入站侧是 V 的完成 note（4 页 446 条断言、14 处改正、2 处降级）。两边都保留：

- `notes` 保留 E2 的「发布提醒」，再接 V 的完成说明；
- 保留 `e2_result`。

解析后 `json.loads` 通过：round 20、11 条任务、9 条 notes、`e2_result` 存在，无冲突标记。合并提交 `9a8ccb6`（parents `c4bbc81` + `19f5132`）。

## 0.1 三条写作分支这次都合上了

与前几轮不同，本轮 `expand-existing-12`（`f7b5ea9`）、`expand-new-12`（`9580eb6`）、`verify-12`（`19f5132`）在复核开始前**都已在 HEAD 里**，不需要补合，gate 第一次跑就是 0 错 0 警。说明上一轮反馈的「分支刚提交就被合并动作错过」是时序问题，不是必然遗漏；仍建议把「复核前确认三条分支已进 HEAD」写进 `_ops/PIPELINE.md` 阶段 3 作为兜底。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-020.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-020.json
→ sources: 11 页，44 个 URL；失败 0 / 44     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/esp-basics/32-i2c-deep.mdx` | 10 | 10/10 200 |
| `docs/course/l4-peripherals/bus-timing.mdx` | 5 | 5/5 200 |
| `docs/hardware/audio-codec/01-codec-chip.mdx` | 4 | 4/4 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补音频 codec 栏目后复跑仍 OK） |
| `check_docid.py` | 730 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 730 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 730 文件 0 问题 |
| `check_frontmatter.py` | 730 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 732（第 19 轮 729，+3；验收预期 ≥732）
docs 下 .mdx = 730（727 → 730）
```

三个新页均产出：`build/docs/hardware/audio-codec/{index,01-codec-chip,02-codec-driver}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「车载电源（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「音频编解码器（3 篇）」。doc id 按 `sidebar_notes` 原文抄写并先核对了文件 frontmatter（`01-codec-chip` / `02-codec-driver`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/esp-basics/32-i2c-deep.mdx`（V） | 372 | 2 | 73 | c/mermaid/text | 10 条 | 通过 |
| `docs/course/l4-peripherals/bus-timing.mdx`（E1） | 287 | 1 | 126 | bash/mermaid/python | 5 条 | 通过 |
| `docs/hardware/audio-codec/01-codec-chip.mdx`（E2） | 332 | 2 | 108 | c/mermaid/python/text | 8 条 | 通过 |

逐项核对：

- **codec 的 PLL 算例可复算**：MCLK 12 MHz、P=1、R=1、K=8.192（J=8、D=1920），`12 000 000 × 8.192 / 2048 = 48 000 Hz` 正好整除；换 44.1 kHz 时 `K = 7.5264` 得 `44 100.0 Hz`、误差 0.0007%，与正文一致。这类「同一颗晶振出 48 k 与 44.1 k」的取舍正是 codec 配置最容易翻车的地方，正文给了可手算的路径。
- **I2S 对齐错误的诊断**：正文说「配错对齐方式时 16 bit 数据移位，音量小 6 dB 量级」，并给「静音时接近 0、说话时在 ±1000 以上」的串口判据与「DOUT 第一位是否紧贴 WCLK 边沿」的示波器判据——判据是可操作的，不是泛泛而谈。
- **I2C 深入课**：372 行、10 条来源（I2C-bus.org 规范与 Fm+、ESP32 TRM、TI SLVA689/SLVA704、ST DS5319）全 200。
- **总线时序课**：287 行、126 行表格（建立/保持时间、SPI 四模式、I2C 时序参数），5 条来源含 ESP-IDF SPI Master、sigrok-cli、RM0008、SLVA689，全 200。
- E1 三页非空 357 / 311 / 287（i2c-spi-uart 略超目标 340，在硬上限 450 内）；E2 三页 64 / 332 / 318，符合口径。

## 7. Q 任务：连续第六轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 提交 `9580eb6` 里一并改好：标题「十五个横向专题」、两处正文、专题表尾加「音频编解码器 `./audio-codec/`」。产物里 `href=/docs/hardware/audio-codec/` 2 处、「十五个横向专题」7 处、「音频编解码器」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
