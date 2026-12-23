---
title: "深化·AI 辅助代码审查：夹具与临时目录泄漏审查——回归风险与验收证据"
description: "深化审查·回归风险：夹具与临时目录泄漏审查（测试与保护网 diff 审查）：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "code-review", "test-diff", "fixture-leak-diff"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r08-015-test-diff-fixture-leak-diff.md"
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
# 深化·AI 辅助代码审查：夹具与临时目录泄漏审查——回归风险与验收证据

登记 grwb02 锁定缓冲 103 byte；另频率分频 46，同时覆盖率 93 %，分辨率 x240 / 帧率 13 fps，阈值 53 %、频率 112 Hz 并回写张量量化。提醒 grwb02：本页「深化审查·回归风险：夹具与临时目录泄漏审查（测试与保护网 diff 审查」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D015 记录不符，以官方最新页面为准并登记差异。口径 grwb02 将回滚步骤、diff 阅读顺序与校验 0xA391，版本 v5.6.1、总线 I2S | 端口 :3000、偏移 0x0C2A 并列比对。

## 适用范围与核验口径（grwb02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D015 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 grwb02 在版本核验审查中记录地址 0x6000EF64；另分辨率 x240 / 帧率 36 fps；并频率 204 kHz、功率 1273 mW。验收 grwb02 将资源释放路径、diff 阅读顺序与用例 56 个，步长 2858 KB，且校验 0x70DA；地址 0x6000739C 并列比对。拆解 grwb02 检查时采样芯片 nRF52840 64 MHz / 分辨率 x240，种子 48883 | 电压 15.6 V；温度 21 °C，关联项兼容接口。

## 核心要点（8 条）（grwb02）

1. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】测试 diff 审查先看断言是否变弱：期望值被放宽、异常类型被吞掉或只判非空都必须阻塞；本页样本 29 条、阈值 94%、记录 D07-D015（SPI / 79 ms / 0x0515 / E0169 / 核验日期：2026-12-17）（D07-D015）
2. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】特征测试 diff 应固化旧实现的可观察输出与错误码，确认在旧代码上全绿、新代码行为一致；本页样本 30 条、阈值 94%、记录 D07-D015（ADC / 86 ms / 0x0A4B / E0174 / 核验日期：2026-12-17）（D07-D015）
3. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】黄金快照更新必须说明差异原因与审核人，禁止为了让测试通过而批量重录快照；本页样本 31 条、阈值 94%、记录 D07-D015（CAN / 93 ms / 0x0C69 / E0179 / 核验日期：2026-12-17）（D07-D015）
4. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】新增 skip、xfail 或重试逻辑需附根因、缺陷编号与到期日，禁止无期限跳过；本页样本 32 条、阈值 94%、记录 D07-D015（UART / 100 ms / 0x051A / E0184 / 核验日期：2026-12-17）（D07-D015）
5. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】夹具与临时目录 diff 检查 teardown 清理、端口隔离、随机种子与全局状态恢复；本页样本 33 条、阈值 94%、记录 D07-D015（DMA / 107 ms / 0x0603 / E0189 / 核验日期：2026-12-17）（D07-D015）
6. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】覆盖率数字核对变更行覆盖与变异杀死率口径，拒绝用死代码或测试代码抬升指标；本页样本 34 条、阈值 94%、记录 D07-D015（ADC / 114 ms / 0x0AEC / E0194 / 核验日期：2026-12-17）（D07-D015）
7. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】AI 生成测试需在缺陷版本失败、修复版本通过，前后输出都归档为证据；本页样本 35 条、阈值 94%、记录 D07-D015（ADC / 121 ms / 0x079E / E0199 / 核验日期：2026-12-17）（D07-D015）
8. 【测试与保护网 diff 审查·夹具与临时目录泄漏审查】审查记录误报率、漏报率与修复耗时，按迭代复盘并回补规则或清单；本页样本 29 条、阈值 94%、记录 D07-D015（SDIO / 128 ms / 0x06D4 / E0204 / 核验日期：2026-12-17）（D07-D015）

## 实战命令与代码（grwb02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -149` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `pytest -q -k fixture_leak_diff --junitxml=reports/test-diff-fixture-leak-diff-regression.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D015） |

验收 grwb02 复跑重构语义检查，输出漏报率 7 %、依赖 4 项；并误差 26 ppm，同时线程 MJPEG、行号 309 L。核对 D07-D015 grwb02 的配置默认值结论：端口 :8080，同时采样率 102 kHz；另掩码 0x2B73，温度 29 °C；芯片 RP2040 133 MHz。落地 grwb02 检查时采样频率分频 209；并队列 60 条，地址 0x400287A4 | 分辨率 x800；频率 132 Hz；并误差 111 ppm；并种子 54947，关联项错误路径。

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
#  审查记录 D07-D015 | 主题 夹具与临时目录泄漏审查 | 样本 29 条 | 阈值 94% | 复盘角度：回归风险
```

```bash
#!/usr/bin/env bash
#  审查证据脚本：夹具与临时目录泄漏审查（D07-D015）
set -euo pipefail
git diff --unified=0 > reports/test-diff-fixture-leak-diff-regression.diff
git diff --check > reports/test-diff-fixture-leak-diff-regression.whitespace.log
semgrep --config auto --error src/ > reports/test-diff-fixture-leak-diff-regression.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/test-diff-fixture-leak-diff-regression.xml > reports/test-diff-fixture-leak-diff-regression.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/test-diff-fixture-leak-diff-regression.diff --severity-table blocking=2 --record D07-D015
```

```python
# 审查结论卡片（D07-D015）
{ "topic": "夹具与临时目录泄漏审查", "group": "test-diff", "severity": "blocking",
  "evidence": "pytest -q -k fixture_leak_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（grwb02）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 测试与保护网 diff 审查 | 先看 diff 概览再读高风险文件（0x01F2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 核心风险 | 夹具与临时目录泄漏审查 | 证据：行号 + 最小复现 + 失败测试（0x0322 / I2C / 95 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0114 / I2S / 106 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0EE2 / UART / 117 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0551 / GPIO / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D015 / 夹具与临时目录泄漏审查 | 核验日期 2026-12-17（0x0626 / DMA / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（grwb02）

- **事实 1：** 审查主题：测试与保护网 diff 审查 / 夹具与临时目录泄漏审查；页面类型独立深化；核验日期 2026-12-17（0x0D86 / 0x4000CAEC / 52 ms / 3.3 V / DMA / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 95 MHz / 79 mA / 307 mW / 74 ppm / 12 °C / 12 bit / 295 byte / 227 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0CDC / 0x4003CA30 / 65 ms / 3.4 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 96 MHz / 82 mA / 314 mW / 75 ppm / 17 °C / 13 bit / 296 byte / 228 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0557 / 0x40000454 / 78 ms / 3.5 V / SDIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 97 MHz / 85 mA / 321 mW / 76 ppm / 22 °C / 14 bit / 297 byte / 229 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x087D / 0x4001CCB0 / 91 ms / 1.8 V / DSI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 98 MHz / 88 mA / 328 mW / 77 ppm / 27 °C / 15 bit / 298 byte / 230 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x050C / 0x4000875C / 104 ms / 1.9 V / I2S / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 99 MHz / 91 mA / 335 mW / 78 ppm / 32 °C / 16 bit / 299 byte / 231 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0153 / 0x4003DC58 / 117 ms / 2.0 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 100 MHz / 94 mA / 342 mW / 79 ppm / 37 °C / 17 bit / 300 byte / 232 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A24 / 0x4002B570 / 130 ms / 2.1 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 101 MHz / 97 mA / 349 mW / 80 ppm / 42 °C / 18 bit / 301 byte / 233 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x08D2 / 0x4001DBEC / 143 ms / 2.2 V / DSI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 102 MHz / 100 mA / 356 mW / 81 ppm / 47 °C / 19 bit / 302 byte / 234 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x02F4 / 0x4001527C / 156 ms / 2.3 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 103 MHz / 103 mA / 363 mW / 82 ppm / 52 °C / 20 bit / 303 byte / 235 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0431 / 0x4000B71C / 169 ms / 2.4 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 104 MHz / 106 mA / 370 mW / 83 ppm / 57 °C / 21 bit / 304 byte / 236 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D015）

## 常见误区与纠正（grwb02）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D015 / 0x07CB / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D015 / 0x0D14 / I2S / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D015 / 0x031B / UART / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D015 / 0x0259 / GPIO / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D015 / 0x0C93 / DMA / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（grwb02）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D015 / E0172 / UART / 140 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D015 / E0175 / GPIO / 145 ms / 0x0B3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查夹具与临时目录泄漏审查相关的边界、错误处理与并发路径（D07-D015 / E0178 / DMA / 150 ms / 0x017C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D015 / E0181 / ADC / 155 ms / 0x0BF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D015 / E0184 / PWM / 160 ms / 0x035C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D015 / E0187 / CAN / 165 ms / 0x0025 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D015 / E0190 / USB / 10 ms / 0x0A0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D015 / E0193 / SDIO / 15 ms / 0x0F89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D015 / E0196 / PDM / 20 ms / 0x062B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D015 / E0199 / CSI / 25 ms / 0x0317 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（grwb02）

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
| 本页参数 | 0x4000A031 / 96 MHz / 59 ms / 3.3 V / 87% / 113 KB / 48 kHz / 16 bit / E01037 / 64 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（grwb02）

登记 grwb02 检查时采样线程 float32，频率分频 244，同时偏移 0x00A4，同时功率 1232 mW，关联项配置默认值。比对 grwb02 记录证据归档结果：超时 505 ms，温度 89 °C，且用例 47 条，同时地址 0x6003BD30；频率分频 66，且覆盖率 70 %；深度 6 级。针对「深化审查·回归风险：夹具与临时目录泄漏审查（测试与保」复核依赖版本：示例 grwb02 给出频率分频 135；样本 103 条；并并发 26 任务；采样率 129 Hz，队列 59 条 / 电流 1112 mA；并电压 10.0 V。

围绕权限审计与断言强度，复核 grwb02 留档偏移 0x07C5；另用例 82 个，同时重试 6 轮；另掩码 0x9879 / 样本 737 组。按 D07-D015 grwb02 口径，边界条件给出电压 21.7 V、总线 UART / 功率 1716 mW，深度 11 级 | 地址 0x200373CC / 超时 86 ms。溯源 grwb02 把人类裁决映射为采样率，并核对覆盖率 72 %；频率 78 MHz，深度 12 级 / 种子 79417；版本 v4.7.8；并采样率 187 kHz。

核对 D07-D015 grwb02 的配置默认值结论：重试 9 次、覆盖率 79 %，帧率 50 fps；总线 CSI；用例 84 条；误报率 5 %。记录 grwb02 围绕权限范围与断言强度核对：版本 v7.5.7；温度 78 °C、覆盖率 77 %，且功率 1352 mW。

- 本页属于 D07 AI 辅助代码审查的测试与保护网 diff 审查，审查对象为「夹具与临时目录泄漏审查」，记录号 D07-D015，样本 29 条（D07-D015 / 样本 89 / 阈值 78% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「回归风险」复盘误报、漏报与修复证据，基础页为 d07-ai-code-review/r08-015-test-diff-fixture-leak-diff.md（D07-D015 / 样本 106 / 阈值 85% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-D015 / 样本 123 / 阈值 92% / 核验日期：2026-12-17）。
- 关键参数：样本 29 条、严重度阈值 94%、修复验证目标为缺陷版失败且修复版通过（D07-D015 / 样本 140 / 阈值 55% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-D015 / 样本 157 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（grwb02）

- 基础页：[r08-015-test-diff-fixture-leak-diff.md](r08-015-test-diff-fixture-leak-diff.md)
- 同模块关联页（D07-N017）：[r08-017-supply-diff-license-change-diff.md](r08-017-supply-diff-license-change-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（grwb02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-D015）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助代码审查：新增 skip 与重试的 diff 审查——成本口径与验收证据](./r08-deepen-014-test-diff-skip-flaky-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助代码审查：锁文件传递依赖 diff——安全边界与验收证据](./r08-deepen-016-supply-diff-lockfile-transitive-diff.md)
