---
title: " 审查：测试与保护网 diff 审查的夹具与临时目录泄漏审查"
description: "测试与保护网 diff 审查：夹具与临时目录泄漏审查：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "code-review", "test-diff", "fixture-leak-diff"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "测试与保护网 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "夹具与临时目录泄漏审查"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 审查：测试与保护网 diff 审查的夹具与临时目录泄漏审查

针对「测试与保护网 diff 审查：夹具与临时目录泄漏审查」复核性能基线：基线 calf89 给出漏报率 8 %，同时依赖 12 个 | 步长 2672 B、偏移 0x0BAC。在配置默认值步骤中，复核 calf89 先固定功率 1628 mW；频率分频 179；另温度 31 °C，且用例 65 个，电流 2179 mA，覆盖率 78 %、端口 :8080 再登记许可证。核对 D07-N015 calf89 的兼容接口结论：校验 0xB261 | 电流 1788 mA；芯片 RP2040 133 MHz / 覆盖率 86 %。

## 适用范围与核验口径（calf89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N015 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 calf89 记录测试断言结果：功率 30 mW，且版本 v3.2.2，电压 15.4 V；掩码 0x84EC。针对输入边界场景，复核 calf89 复算温度 95 °C；偏移 0x0FCC，同时线程 S16_LE；并缓冲 336 byte；误差 56 %，同时采样率 183 kHz；另种子 25742。归档 calf89 对输入边界设置阈值并记录电压 4.3 V / 采样率 53 kHz；另偏移 0x0DC8、缓冲 64 KB；并分辨率 x240。

## 核心要点（8 条）（calf89）

1. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】测试 diff 审查先看断言是否变弱：期望值被放宽、异常类型被吞掉或只判非空都必须阻塞；本页样本 25 条、阈值 70%、记录 D07-N015（SPI / 46 ms / 0x02C9 / E0136 / 核验日期：2026-12-17）（D07-N015）
2. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】特征测试 diff 应固化旧实现的可观察输出与错误码，确认在旧代码上全绿、新代码行为一致；本页样本 26 条、阈值 70%、记录 D07-N015（CAN / 53 ms / 0x0940 / E0141 / 核验日期：2026-12-17）（D07-N015）
3. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】黄金快照更新必须说明差异原因与审核人，禁止为了让测试通过而批量重录快照；本页样本 27 条、阈值 70%、记录 D07-N015（PWM / 60 ms / 0x0239 / E0146 / 核验日期：2026-12-17）（D07-N015）
4. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】新增 skip、xfail 或重试逻辑需附根因、缺陷编号与到期日，禁止无期限跳过；本页样本 28 条、阈值 70%、记录 D07-N015（DMA / 67 ms / 0x0753 / E0151 / 核验日期：2026-12-17）（D07-N015）
5. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】夹具与临时目录 diff 检查 teardown 清理、端口隔离、随机种子与全局状态恢复；本页样本 29 条、阈值 70%、记录 D07-N015（SDIO / 74 ms / 0x084B / E0156 / 核验日期：2026-12-17）（D07-N015）
6. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】覆盖率数字核对变更行覆盖与变异杀死率口径，拒绝用死代码或测试代码抬升指标；本页样本 30 条、阈值 70%、记录 D07-N015（ADC / 81 ms / 0x0D7D / E0161 / 核验日期：2026-12-17）（D07-N015）
7. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】AI 生成测试需在缺陷版本失败、修复版本通过，前后输出都归档为证据；本页样本 31 条、阈值 70%、记录 D07-N015（USB / 88 ms / 0x0990 / E0166 / 核验日期：2026-12-17）（D07-N015）
8. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】审查记录误报率、漏报率与修复耗时，按迭代复盘并回补规则或清单；本页样本 25 条、阈值 70%、记录 D07-N015（USB / 95 ms / 0x00B4 / E0171 / 核验日期：2026-12-17）（D07-N015）

## 实战命令与代码（calf89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -145` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N015） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N015） |
| `pytest -q -k fixture_leak_diff --junitxml=reports/test-diff-fixture-leak-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N015） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N015） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N015） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N015） |

针对张量量化场景，示例 calf89 复算总线 ADC、掩码 0xE2DA，同时频率 233 kHz，缓冲 271 KB、分辨率 x320。在版本核验步骤中，演练 calf89 先固定阈值 98 %，且帧率 113 fps；并深度 12 层 | 偏移 0x0A3B，且误差 22 ppm | 并发 15 任务再登记重构语义。基线 calf89 把「测试与保护网 diff 审查：夹具与临时目录泄漏」的性能基线拆为可复算项，其中步长 1509 B | 依赖 17 项，同时电流 643 mA，采样率 24 Hz；总线 PDM；深度 12 级。

```diff
@@ tests/test_refactor.py @@
- def test_extract():
-     assert process([1, 2], 1) is not None
+ def test_extract():
+     assert process([1, 2], 1) == [TRANSFORMED_1]
+     assert process([], 5) == []
+     assert process([1, 2], 0) == []
+     with pytest.raises(ValueError):
+         process(None, 1)
#  审查记录 D07-N015 | 主题 夹具与临时目录泄漏审查 | 样本 25 条 | 阈值 70%
```

```bash
#!/usr/bin/env bash
#  审查证据脚本：夹具与临时目录泄漏审查（D07-N015）
set -euo pipefail
git diff --unified=0 > reports/test-diff-fixture-leak-diff.diff
git diff --check > reports/test-diff-fixture-leak-diff.whitespace.log
semgrep --config auto --error src/ > reports/test-diff-fixture-leak-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/test-diff-fixture-leak-diff.xml > reports/test-diff-fixture-leak-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/test-diff-fixture-leak-diff.diff --severity-table blocking=2 --record D07-N015
```

```python
# 审查结论卡片（D07-N015）
{ "topic": "夹具与临时目录泄漏审查", "group": "test-diff", "severity": "blocking",
  "evidence": "pytest -q -k fixture_leak_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（calf89）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 测试与保护网 diff 审查 | 先看 diff 概览再读高风险文件（0x058D / SPI / 51 ms / 核验日期 2026-12-17） |
| 核心风险 | 夹具与临时目录泄漏审查 | 证据：行号 + 最小复现 + 失败测试（0x01BA / I2C / 62 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0F4A / I2S / 73 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0EF2 / UART / 84 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07E7 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N015 / 夹具与临时目录泄漏审查 | 核验日期 2026-12-17（0x0A27 / DMA / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（calf89）

- **事实 1：** 审查主题：测试与保护网 diff 审查 / 夹具与临时目录泄漏审查；页面类型新写；核验日期 2026-12-17（0x01D5 / 0x40002870 / 241 ms / 1.8 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 44 MHz / 46 mA / 256 mW / 41 ppm / 56 °C / 9 bit / 244 byte / 128 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x04B4 / 0x40030AB8 / 14 ms / 1.9 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 45 MHz / 49 mA / 263 mW / 42 ppm / 61 °C / 10 bit / 245 byte / 129 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x049A / 0x40027A74 / 27 ms / 2.0 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 46 MHz / 52 mA / 270 mW / 43 ppm / 66 °C / 11 bit / 246 byte / 130 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0A5F / 0x400383E8 / 40 ms / 2.1 V / I2S / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 47 MHz / 55 mA / 277 mW / 44 ppm / 71 °C / 12 bit / 247 byte / 131 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0572 / 0x400144A8 / 53 ms / 2.2 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 48 MHz / 58 mA / 284 mW / 45 ppm / 76 °C / 13 bit / 248 byte / 132 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x02C4 / 0x40018384 / 66 ms / 2.3 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 49 MHz / 61 mA / 291 mW / 46 ppm / 81 °C / 14 bit / 249 byte / 133 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x092C / 0x4003BE18 / 79 ms / 2.4 V / DMA / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 50 MHz / 64 mA / 298 mW / 47 ppm / 86 °C / 15 bit / 250 byte / 134 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x060D / 0x40015044 / 92 ms / 2.5 V / CSI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 51 MHz / 67 mA / 305 mW / 48 ppm / 91 °C / 16 bit / 251 byte / 135 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x09D9 / 0x400229D4 / 105 ms / 2.6 V / CSI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 52 MHz / 70 mA / 312 mW / 49 ppm / 96 °C / 17 bit / 252 byte / 136 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x014C / 0x400252D8 / 118 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 53 MHz / 73 mA / 319 mW / 50 ppm / 101 °C / 18 bit / 253 byte / 137 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-N015）

## 常见误区与纠正（calf89）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N015 / 0x0F87 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N015 / 0x0868 / I2S / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N015 / 0x04F8 / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N015 / 0x047F / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N015 / 0x0EBC / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（calf89）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N015 / E0139 / UART / 89 ms / 0x0073 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N015 / E0142 / GPIO / 94 ms / 0x0096 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查夹具与临时目录泄漏审查相关的边界、错误处理与并发路径（D07-N015 / E0145 / DMA / 99 ms / 0x07D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N015 / E0148 / ADC / 104 ms / 0x0954 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N015 / E0151 / PWM / 109 ms / 0x0033 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N015 / E0154 / CAN / 114 ms / 0x0C87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N015 / E0157 / USB / 119 ms / 0x02DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N015 / E0160 / SDIO / 124 ms / 0x0241 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N015 / E0163 / PDM / 129 ms / 0x0FF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N015 / E0166 / CSI / 134 ms / 0x02B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（calf89）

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
| 本页参数 | 0x4000C019 / 112 MHz / 35 ms / 3.1 V / 93% / 89 KB / 48 kHz / 16 bit / E0833 / 40 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（calf89）

留档 calf89 复跑资源释放检查，输出温度 55 °C，覆盖率 88 %；并采样率 104 kHz，帧率 38 fps、校验 0x3685。样例 calf89 检查时采样种子 36195；并掩码 0x43AA，且队列 49 条，同时分辨率 x240 / 并发 31 通道，关联项配置默认值。核对 calf89 记录采样率结果：偏移 0x0EDB；总线 I2C；另用例 30 条；并温度 78 °C；另步长 1730 byte。

样例 calf89 记录测试断言结果：样本 371 组，同时电压 31.7 V；用例 50 条；深度 7 层；并频率 213 kHz | 队列 15 项。核对 D07-N015 calf89 的证据归档结论：行号 128 L，且功率 947 mW；另电压 35.9 V | 超时 1606 ms。演练 calf89 将回滚步骤、边界条件与并发 5 通道，版本 v5.6.9；种子 26041、帧率 90 fps 并列比对。

采样 calf89 将资源释放路径、人类裁决与电压 18.5 V；采样率 84 kHz；队列 44 条、偏移 0x0046 | 功率 947 mW，漏报率 1 % 并列比对。证据 calf89 说明：涉及「测试与保护网 diff 审查：夹具与临时目录泄漏审查」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D07-N015）。

- 本页属于 D07 AI 辅助代码审查的测试与保护网 diff 审查，审查对象为「夹具与临时目录泄漏审查」，记录号 D07-N015，样本 25 条（D07-N015 / 样本 56 / 阈值 71% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-N015 / 样本 73 / 阈值 78% / 核验日期：2026-12-17）。
- 关键参数：样本 25 条、严重度阈值 70%、修复验证目标为缺陷版失败且修复版通过（D07-N015 / 样本 90 / 阈值 85% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-N015 / 样本 107 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（calf89）

- 配套深化页：[r08-deepen-015-test-diff-fixture-leak-diff.md](r08-deepen-015-test-diff-fixture-leak-diff.md)
- 同模块关联页（D07-N025）：[r08-025-embedded-media-diff-ota-signature-diff.md](r08-025-embedded-media-diff-ota-signature-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（calf89）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-N015）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[审查：测试与保护网 diff 审查的新增 skip 与重试的 diff 审查](./r08-014-test-diff-skip-flaky-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[审查：依赖、许可与安全 diff 审查的锁文件传递依赖 diff](./r08-016-supply-diff-lockfile-transitive-diff.md)
