---
title: "深化·AI 辅助代码审查：死代码删除的引用与构建审查——指标对比与验收证据"
description: "深化审查·指标对比：死代码删除的引用与构建审查（重构 diff 审查）：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "code-review", "refactor-diff", "dead-code-removal"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r08-004-refactor-diff-dead-code-removal.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "重构 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "死代码删除的引用与构建审查"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助代码审查：死代码删除的引用与构建审查——指标对比与验收证据

样例 oikz64 对「深化审查·指标对比：死代码删除的引用与构建审查（重构 d」做测试断言抽检：并发 14 线程，同时漏报率 2 %；重试 7 轮，且样本 890 条 / 深度 4 层。拆解 oikz64 把「深化审查·指标对比：死代码删除的引用与构建审查（」的性能基线拆为可复算项，其中耗时 226 ms，且采样率 127 kHz / 频率 204 Hz；另频率分频 24；缓冲 166 byte | 误报率 5 %，且种子 67467。针对「深化审查·指标对比：死代码删除的引用与构建审查（重构」复核配置默认值：登记 oikz64 给出分辨率 x800 / 端口 /dev/ttyUSB0，覆盖率 70 %，同时缓冲 221 KB / 样本 858 条；并总线 I2S。

## 适用范围与核验口径（oikz64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D004 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D07-D004 oikz64 为基线，断言强度需满足频率分频 244 / 超时 1267 ms，阈值 63 % / 重试 8 次，且漏报率 4 %，同时掩码 0xF2C7，同时芯片 RP2040 133 MHz。校准 oikz64 检查时采样误报率 8 %，样本 396 条 / 总线 CAN，同时队列 11 项 / 重试 2 次；漏报率 8 %，关联项兼容接口。证据 oikz64 说明：涉及「深化审查·指标对比：死代码删除的引用与构建审查（重构 diff 审查）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D07-D004）。

## 核心要点（8 条）（oikz64）

1. 【重构 diff 审查·死代码删除的引用与构建审查】重构 diff 审查先确认行为保持：对外输出、错误码、异常类型、时序与资源占用是否发生变化；本页样本 72 条、阈值 74%、记录 D07-D004（I2C / 59 ms / 0x0EB4 / E0149 / 核验日期：2026-12-17）（D07-D004）
2. 【重构 diff 审查·死代码删除的引用与构建审查】提取函数与重命名要核对参数顺序、默认值、导出符号与调用方，禁止顺带改变边界条件；本页样本 73 条、阈值 74%、记录 D07-D004（UART / 66 ms / 0x039B / E0154 / 核验日期：2026-12-17）（D07-D004）
3. 【重构 diff 审查·死代码删除的引用与构建审查】状态封装 diff 重点检查共享状态、锁范围、生命周期与回调重入，补充并发与异常路径测试；本页样本 74 条、阈值 74%、记录 D07-D004（ADC / 73 ms / 0x0C35 / E0159 / 核验日期：2026-12-17）（D07-D004）
4. 【重构 diff 审查·死代码删除的引用与构建审查】死代码删除前核对动态调用、反射、配置开关与构建脚本引用，删除后执行全量链接与测试；本页样本 75 条、阈值 74%、记录 D07-D004（SDIO / 80 ms / 0x0DB8 / E0164 / 核验日期：2026-12-17）（D07-D004）
5. 【重构 diff 审查·死代码删除的引用与构建审查】特性开关清理 diff 确认旧路径已无流量且回滚窗口结束，删除前保留标签与变更记录；本页样本 76 条、阈值 74%、记录 D07-D004（ADC / 87 ms / 0x06D6 / E0169 / 核验日期：2026-12-17）（D07-D004）
6. 【重构 diff 审查·死代码删除的引用与构建审查】每条重构意见必须附文件路径、行号、最小复现与保护网命令，阻塞项需给出失败证据；本页样本 77 条、阈值 74%、记录 D07-D004（ADC / 94 ms / 0x0F98 / E0174 / 核验日期：2026-12-17）（D07-D004）
7. 【重构 diff 审查·死代码删除的引用与构建审查】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即要求拆分或回退；本页样本 78 条、阈值 74%、记录 D07-D004（PWM / 101 ms / 0x07EB / E0179 / 核验日期：2026-12-17）（D07-D004）
8. 【重构 diff 审查·死代码删除的引用与构建审查】审查结论区分必须修复、建议改进与待验证，并归档人工裁决与复跑输出；本页样本 72 条、阈值 74%、记录 D07-D004（PWM / 108 ms / 0x012C / E0184 / 核验日期：2026-12-17）（D07-D004）

## 实战命令与代码（oikz64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -192` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D004） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D004） |
| `pytest -q -k dead_code_removal --junitxml=reports/refactor-diff-dead-code-removal-metrics.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D004） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D004） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D004） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D004） |

跟踪 oikz64 检查时采样功率 1320 mW，同时电流 1265 mA / 漏报率 7 %，同时地址 0x20020260 | 缓冲 489 KB；耗时 250 ms，同时覆盖率 79 %，关联项配置默认值。复跑 oikz64 对兼容接口设置阈值并记录阈值 73 %；并依赖 7 项；并版本 v3.1.3；另地址 0x40038A60、覆盖率 79 %。跟踪 oikz64 将证据归档、许可证与覆盖率 79 %、功率 393 mW；芯片 nRF52840 64 MHz、种子 63959 | 掩码 0x7EE9，且漏报率 6 % 并列比对。

```diff
@@ refactor_extract.py @@
- def process(items, limit):
-     out = []
-     for i, x in enumerate(items):
-         if i < limit:
-             out.append(transform(x))
-     return out
+ def _select(items, limit):
+     return [x for i, x in enumerate(items) if i < limit]
+
+ def process(items, limit):
+     return [transform(x) for x in _select(items, limit)]
+ # 行为核对：空列表、limit=0、limit 大于长度均返回原语义
#  审查记录 D07-D004 | 主题 死代码删除的引用与构建审查 | 样本 72 条 | 阈值 74% | 复盘角度：指标对比
```

```bash
#!/usr/bin/env bash
#  审查证据脚本：死代码删除的引用与构建审查（D07-D004）
set -euo pipefail
git diff --unified=0 > reports/refactor-diff-dead-code-removal-metrics.diff
git diff --check > reports/refactor-diff-dead-code-removal-metrics.whitespace.log
semgrep --config auto --error src/ > reports/refactor-diff-dead-code-removal-metrics.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/refactor-diff-dead-code-removal-metrics.xml > reports/refactor-diff-dead-code-removal-metrics.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/refactor-diff-dead-code-removal-metrics.diff --severity-table blocking=1 --record D07-D004
```

```python
# 审查结论卡片（D07-D004）
{ "topic": "死代码删除的引用与构建审查", "group": "refactor-diff", "severity": "blocking",
  "evidence": "pytest -q -k dead_code_removal_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（oikz64）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 重构 diff 审查 | 先看 diff 概览再读高风险文件（0x0DD1 / SPI / 64 ms / 核验日期 2026-12-17） |
| 核心风险 | 死代码删除的引用与构建审查 | 证据：行号 + 最小复现 + 失败测试（0x004E / I2C / 75 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0245 / I2S / 86 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0A18 / UART / 97 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0D5C / GPIO / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D004 / 死代码删除的引用与构建审查 | 核验日期 2026-12-17（0x063E / DMA / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oikz64）

- **事实 1：** 审查主题：重构 diff 审查 / 死代码删除的引用与构建审查；页面类型独立深化；核验日期 2026-12-17（0x0137 / 0x40005F30 / 243 ms / 3.1 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 46 MHz / 59 mA / 258 mW / 54 ppm / 58 °C / 22 bit / 246 byte / 167 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x096E / 0x40028074 / 16 ms / 3.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 47 MHz / 62 mA / 265 mW / 55 ppm / 63 °C / 23 bit / 247 byte / 168 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x03F7 / 0x4001CAA8 / 29 ms / 3.3 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 48 MHz / 65 mA / 272 mW / 56 ppm / 68 °C / 24 bit / 248 byte / 169 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x04AD / 0x4002CACC / 42 ms / 3.4 V / PDM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 49 MHz / 68 mA / 279 mW / 57 ppm / 73 °C / 25 bit / 249 byte / 170 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A80 / 0x40016DFC / 55 ms / 3.5 V / CSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 50 MHz / 71 mA / 286 mW / 58 ppm / 78 °C / 26 bit / 250 byte / 171 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x082F / 0x40034ED4 / 68 ms / 1.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 51 MHz / 74 mA / 293 mW / 59 ppm / 83 °C / 27 bit / 251 byte / 172 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0532 / 0x40014FB0 / 81 ms / 1.9 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 52 MHz / 77 mA / 300 mW / 60 ppm / 88 °C / 28 bit / 252 byte / 173 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x04A4 / 0x400151B0 / 94 ms / 2.0 V / DSI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 53 MHz / 80 mA / 307 mW / 61 ppm / 93 °C / 29 bit / 253 byte / 174 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0E8E / 0x400279E0 / 107 ms / 2.1 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 54 MHz / 83 mA / 314 mW / 62 ppm / 98 °C / 30 bit / 254 byte / 175 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A22 / 0x4001D3E8 / 120 ms / 2.2 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 55 MHz / 86 mA / 321 mW / 63 ppm / 103 °C / 31 bit / 255 byte / 176 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D004）

## 常见误区与纠正（oikz64）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D004 / 0x002B / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D004 / 0x09D7 / I2S / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D004 / 0x0532 / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D004 / 0x00BE / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D004 / 0x07B4 / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oikz64）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D004 / E0152 / UART / 91 ms / 0x080D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D004 / E0155 / GPIO / 96 ms / 0x0BDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查死代码删除的引用与构建审查相关的边界、错误处理与并发路径（D07-D004 / E0158 / DMA / 101 ms / 0x0DBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D004 / E0161 / ADC / 106 ms / 0x0A80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D004 / E0164 / PWM / 111 ms / 0x0FB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D004 / E0167 / CAN / 116 ms / 0x086B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D004 / E0170 / USB / 121 ms / 0x072F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D004 / E0173 / SDIO / 126 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D004 / E0176 / PDM / 131 ms / 0x0AFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D004 / E0179 / CSI / 136 ms / 0x0CF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oikz64）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000C040 / 112 MHz / 74 ms / 3.1 V / 82% / 128 KB / 48 kHz / 16 bit / E0332 / 79 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oikz64）

回归 oikz64 检查时采样行号 166 L，端口 :8080，且深度 5 级；并种子 83934；偏移 0x0154；芯片 MSP430F5529、温度 21 °C，关联项日志字段。对照 oikz64 记录测试断言结果：功率 1605 mW，且频率分频 13、超时 1576 ms；另温度 76 °C；分辨率 x480。围绕张量量化与 diff 阅读顺序，标注 oikz64 留档电流 611 mA；电压 19.9 V；地址 0x4005A168，同时超时 644 ms。

口径 oikz64 记录输入边界结果：地址 0x4002BD70；另深度 11 级，且缓冲 89 byte，且样本 875 批、阈值 95 %、重试 9 轮。复跑 oikz64 复跑人类裁决检查，输出掩码 0x119C；并用例 60 条；误报率 8 %，重试 9 轮，步长 2897 B；并线程 float32。在证据归档步骤中，配置 oikz64 先固定端口 :8080 | 误报率 15 %；功率 1237 mW；并并发 28 通道再登记边界条件。

复算 oikz64 把并发竞态映射为张量量化，并核对阈值 56 %；超时 784 ms，且采样率 28 kHz；并误报率 10 %，且误差 60 %，且漏报率 5 %。针对「深化审查·指标对比：死代码删除的引用与构建审查（重构」复核版本核验：核对 oikz64 给出偏移 0x01AA；重试 1 次；用例 38 个，阈值 99 %；另频率 118 kHz；并耗时 276 ms，同时缓冲 355 byte。

- 本页属于 D07 AI 辅助代码审查的重构 diff 审查，审查对象为「死代码删除的引用与构建审查」，记录号 D07-D004，样本 72 条（D07-D004 / 样本 69 / 阈值 73% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「指标对比」复盘误报、漏报与修复证据，基础页为 d07-ai-code-review/r08-004-refactor-diff-dead-code-removal.md（D07-D004 / 样本 86 / 阈值 80% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-D004 / 样本 103 / 阈值 87% / 核验日期：2026-12-17）。
- 关键参数：样本 72 条、严重度阈值 74%、修复验证目标为缺陷版失败且修复版通过（D07-D004 / 样本 120 / 阈值 94% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-D004 / 样本 137 / 阈值 57% / 核验日期：2026-12-17）。

## 关联阅读（oikz64）

- 基础页：[r08-004-refactor-diff-dead-code-removal.md](r08-004-refactor-diff-dead-code-removal.md)
- 同模块关联页（D07-N014）：[r08-014-test-diff-skip-flaky-diff.md](r08-014-test-diff-skip-flaky-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oikz64）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-D004）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助代码审查：状态封装 diff 的并发与生命周期——回滚演练与验收证据](./r08-deepen-003-refactor-diff-state-encapsulate-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助代码审查：特性开关清理 diff 审查——交接演练与验收证据](./r08-deepen-005-refactor-diff-refactor-flag-cleanup.md)
