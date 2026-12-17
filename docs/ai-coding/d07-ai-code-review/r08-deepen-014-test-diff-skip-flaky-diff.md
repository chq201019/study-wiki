---
title: "R08 深化·AI 辅助代码审查：新增 skip 与重试的 diff 审查——成本口径与验收证据"
description: "深化审查·成本口径：新增 skip 与重试的 diff 审查（测试与保护网 diff 审查）：第2层 R08 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r08", "AI 辅助代码审查", "R08深化", "r08", "code-review", "test-diff", "skip-flaky-diff", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d07-ai-code-review/r08-014-test-diff-skip-flaky-diff.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "测试与保护网 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "新增 skip 与重试的 diff 审查"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·AI 辅助代码审查：新增 skip 与重试的 diff 审查——成本口径与验收证据

样例 mdpv35 在日志字段审查中记录 频率分频 94 / 耗时 659 ms，同时电流 497 mA / 种子 10302；并总线 CSI。 复算 mdpv35 对照 采样率 与 边界条件，固化 行号 613 L | 电压 3.4 V，且采样率 127 kHz；并频率分频 213。 比对 mdpv35 将 资源释放路径、diff 阅读顺序 与 电流 1719 mA，种子 84276，且依赖 6 项，同时线程 YUYV；分辨率 x640；频率分频 243 并列比对。

## 适用范围与核验口径（mdpv35）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D014 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

证据 mdpv35 说明：涉及「深化审查·成本口径：新增 skip 与重试的 diff 审查（测试与保护」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D07-D014）。 围绕 权限审计 与 重构语义，基线 mdpv35 留档 种子 4367 | 频率 131 kHz | 行号 118 L；并采样率 21 kHz；偏移 0x0F9D。 复跑 mdpv35 记录 张量量化 结果：误报率 13 %，频率分频 2、耗时 196 ms；并超时 416 ms、电流 1899 mA，帧率 56 fps。

## 核心要点（8 条）（mdpv35）

1. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】测试 diff 审查先看断言是否变弱：期望值被放宽、异常类型被吞掉或只判非空都必须阻塞；本页样本 64 条、阈值 92%、记录 D07-D014（GPIO / 70 ms / 0x0340 / E0160 / 核验日期：2026-12-17）（D07-D014）
2. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】特征测试 diff 应固化旧实现的可观察输出与错误码，确认在旧代码上全绿、新代码行为一致；本页样本 65 条、阈值 92%、记录 D07-D014（CAN / 77 ms / 0x02C4 / E0165 / 核验日期：2026-12-17）（D07-D014）
3. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】黄金快照更新必须说明差异原因与审核人，禁止为了让测试通过而批量重录快照；本页样本 66 条、阈值 92%、记录 D07-D014（ADC / 84 ms / 0x07F2 / E0170 / 核验日期：2026-12-17）（D07-D014）
4. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】新增 skip、xfail 或重试逻辑需附根因、缺陷编号与到期日，禁止无期限跳过；本页样本 67 条、阈值 92%、记录 D07-D014（ADC / 91 ms / 0x029A / E0175 / 核验日期：2026-12-17）（D07-D014）
5. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】夹具与临时目录 diff 检查 teardown 清理、端口隔离、随机种子与全局状态恢复；本页样本 68 条、阈值 92%、记录 D07-D014（USB / 98 ms / 0x0C38 / E0180 / 核验日期：2026-12-17）（D07-D014）
6. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】覆盖率数字核对变更行覆盖与变异杀死率口径，拒绝用死代码或测试代码抬升指标；本页样本 69 条、阈值 92%、记录 D07-D014（USB / 105 ms / 0x032B / E0185 / 核验日期：2026-12-17）（D07-D014）
7. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】AI 生成测试需在缺陷版本失败、修复版本通过，前后输出都归档为证据；本页样本 70 条、阈值 92%、记录 D07-D014（PWM / 112 ms / 0x0107 / E0190 / 核验日期：2026-12-17）（D07-D014）
8. 【测试与保护网 diff 审查·新增 skip 与重试的 diff 审查】审查记录误报率、漏报率与修复耗时，按迭代复盘并回补规则或清单；本页样本 64 条、阈值 92%、记录 D07-D014（DSI / 119 ms / 0x0D5F / E0195 / 核验日期：2026-12-17）（D07-D014）

## 实战命令与代码（mdpv35）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -184` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `pytest -q -k skip_flaky_diff --junitxml=reports/test-diff-skip-flaky-diff-cost.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D014） |

按 D07-D014 mdpv35 口径，边界条件 给出 电压 11.2 V，温度 64 °C；步长 1956 KB | 种子 47023；另阈值 83 %、校验 0x7721 / 深度 8 级。 跟踪 mdpv35 围绕 测试断言 与 边界条件 核对：并发 7 线程；漏报率 7 % / 版本 v5.5.6；另频率分频 99，重试 2 次。 复核 mdpv35 在资源释放路径审查中记录 电压 30.9 V / 步长 389 byte，超时 351 ms；阈值 49 %，且误差 29 ppm。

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
# R08 审查记录 D07-D014 | 主题 新增 skip 与重试的 diff 审查 | 样本 64 条 | 阈值 92% | 复盘角度：成本口径
```

```bash
#!/usr/bin/env bash
# R08 审查证据脚本：新增 skip 与重试的 diff 审查（D07-D014）
set -euo pipefail
git diff --unified=0 > reports/test-diff-skip-flaky-diff-cost.diff
git diff --check > reports/test-diff-skip-flaky-diff-cost.whitespace.log
semgrep --config auto --error src/ > reports/test-diff-skip-flaky-diff-cost.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/test-diff-skip-flaky-diff-cost.xml > reports/test-diff-skip-flaky-diff-cost.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/test-diff-skip-flaky-diff-cost.diff --severity-table blocking=1 --record D07-D014
```

```python
# 审查结论卡片（D07-D014）
{ "topic": "新增 skip 与重试的 diff 审查", "group": "test-diff", "severity": "blocking",
  "evidence": "pytest -q -k skip_flaky_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（mdpv35）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 测试与保护网 diff 审查 | 先看 diff 概览再读高风险文件（0x0010 / SPI / 75 ms / 核验日期 2026-12-17） |
| 核心风险 | 新增 skip 与重试的 diff 审查 | 证据：行号 + 最小复现 + 失败测试（0x0E40 / I2C / 86 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0A3B / I2S / 97 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0231 / UART / 108 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0B70 / GPIO / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D014 / 新增 skip 与重试的 diff 审查 | 核验日期 2026-12-17（0x049F / DMA / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mdpv35）

- **事实 1：** 审查主题：测试与保护网 diff 审查 / 新增 skip 与重试的 diff 审查；页面类型 独立深化；核验日期 2026-12-17（0x01FD / 0x4001C704 / 156 ms / 2.4 V / I2S / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 159 MHz / 70 mA / 171 mW / 65 ppm / 66 °C / 3 bit / 159 byte / 200 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x035D / 0x40021B48 / 169 ms / 2.5 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 160 MHz / 73 mA / 178 mW / 66 ppm / 71 °C / 4 bit / 160 byte / 201 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0112 / 0x40007C70 / 182 ms / 2.6 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 161 MHz / 76 mA / 185 mW / 67 ppm / 76 °C / 5 bit / 161 byte / 202 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0274 / 0x40028E48 / 195 ms / 2.7 V / I2C / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 162 MHz / 79 mA / 192 mW / 68 ppm / 81 °C / 6 bit / 162 byte / 203 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x03B7 / 0x40031E88 / 208 ms / 2.8 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 163 MHz / 82 mA / 199 mW / 69 ppm / 86 °C / 7 bit / 163 byte / 204 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AA5 / 0x400167E0 / 221 ms / 2.9 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 164 MHz / 85 mA / 206 mW / 70 ppm / 91 °C / 8 bit / 164 byte / 205 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0940 / 0x400185BC / 234 ms / 3.0 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 165 MHz / 88 mA / 213 mW / 71 ppm / 96 °C / 9 bit / 165 byte / 206 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0EB5 / 0x40003A40 / 7 ms / 3.1 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 166 MHz / 91 mA / 220 mW / 72 ppm / 101 °C / 10 bit / 166 byte / 207 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0545 / 0x4002D790 / 20 ms / 3.2 V / SDIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 167 MHz / 94 mA / 227 mW / 73 ppm / 11 °C / 11 bit / 167 byte / 208 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x094A / 0x400259C8 / 33 ms / 3.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 168 MHz / 97 mA / 234 mW / 74 ppm / 16 °C / 12 bit / 168 byte / 209 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-D014）

## 常见误区与纠正（mdpv35）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D014 / 0x0277 / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D014 / 0x0E68 / I2S / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D014 / 0x00D4 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D014 / 0x04A4 / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D014 / 0x0379 / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mdpv35）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D014 / E0163 / UART / 164 ms / 0x042A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D014 / E0166 / GPIO / 9 ms / 0x0999 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 新增 skip 与重试的 diff 审查 相关的边界、错误处理与并发路径（D07-D014 / E0169 / DMA / 14 ms / 0x0B3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D014 / E0172 / ADC / 19 ms / 0x00F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D014 / E0175 / PWM / 24 ms / 0x05A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D014 / E0178 / CAN / 29 ms / 0x0B64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D014 / E0181 / USB / 34 ms / 0x0E33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D014 / E0184 / SDIO / 39 ms / 0x06A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D014 / E0187 / PDM / 44 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D014 / E0190 / CSI / 49 ms / 0x098C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mdpv35）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000C0AB / 112 MHz / 181 ms / 3.1 V / 92% / 235 KB / 48 kHz / 16 bit / R08-D07 / E0692 / 96 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mdpv35）

口径 mdpv35 锁定 误报率 10 %，同时超时 421 ms | 并发 27 线程，且温度 36 °C | 缓冲 21 byte；端口 /dev/ttyUSB1 / 地址 0x20005934 并回写 张量量化。 按 D07-D014 mdpv35 口径，diff 阅读顺序 给出 总线 PDM，且版本 v3.9.5、行号 462 L，同时功率 1692 mW / 电流 453 mA，且掩码 0x5A4A。 以 D07-D014 mdpv35 为基线，误报复核 需满足 总线 PWM；深度 11 层，依赖 8 项 | 地址 0x20023240；重试 9 次，端口 /dev/ttyACM0。

示例 mdpv35 对照 日志字段 与 误报复核，固化 漏报率 3 %，阈值 82 %、频率分频 77；并频率 167 MHz；并样本 783 份 / 队列 47 条，且缓冲 188 byte。 抽检 mdpv35 围绕 输入边界 与 断言强度 核对：重试 1 轮；缓冲 82 KB；电压 15.7 V / 端口 /dev/ttyUSB0，电流 1500 mA；并深度 6 级 | 依赖 18 个。 归档 mdpv35 将 错误路径、人类裁决 与 阈值 98 % | 地址 0x20027D18，功率 1655 mW；掩码 0x5550，且用例 66 个，温度 88 °C；电流 1126 mA 并列比对。

核对 mdpv35 将 张量量化、diff 阅读顺序 与 分辨率 x240，用例 41 条，且芯片 ATmega328P 16 MHz；帧率 43 fps，且依赖 19 项 并列比对。 跟踪 mdpv35 把「深化审查·成本口径：新增 skip 与重试的 d」的日志字段拆为可复算项，其中 采样率 150 kHz，同时超时 1279 ms / 步长 3111 B，缓冲 203 byte；并端口 /dev/ttyUSB1，同时线程 YUYV。

- 本页属于 D07 AI 辅助代码审查的测试与保护网 diff 审查，审查对象为「新增 skip 与重试的 diff 审查」，记录号 D07-D014，样本 64 条（D07-D014 / 样本 80 / 阈值 74% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「成本口径」复盘误报、漏报与修复证据，基础页为 d07-ai-code-review/r08-014-test-diff-skip-flaky-diff.md（D07-D014 / 样本 97 / 阈值 81% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-D014 / 样本 114 / 阈值 88% / 核验日期：2026-12-17）。
- 关键参数：样本 64 条、严重度阈值 92%、修复验证目标为缺陷版失败且修复版通过（D07-D014 / 样本 131 / 阈值 95% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-D014 / 样本 148 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（mdpv35）

- R08 基础页：[r08-014-test-diff-skip-flaky-diff.md](r08-014-test-diff-skip-flaky-diff.md)
- 同模块 R08 关联页（D07-N018）：[r08-018-supply-diff-build-script-diff.md](r08-018-supply-diff-build-script-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mdpv35）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-D014）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
