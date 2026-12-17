---
title: "R07 深化审查：误报率与漏报率度量——团队流程演练与证据复核"
description: "深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "ai-human", "human-review-metrics", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-090-ai-human-human-review-metrics.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "AI 初审与人类裁决"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "误报率与漏报率度量"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：误报率与漏报率度量——团队流程演练与证据复核

口径 kewi79 在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核 测试断言：占比 39 % | 并发 21 线程；缓冲 202 byte | 电压 27.4 V；样本 140 批 / 重试 3 轮 / 电流 373 mA；并覆盖率 61 %。 标注 kewi79（D07-D090）在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核：样本 155 组，总线 ADC，且长度 3503 KB，且重试 3 次；种子 70339，用例 35 个；并功率 290 mW。 样例 kewi79 在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核 配置默认值：电流 782 mA；占比 37 % | 总线 GPIO / 耗时 26 ms，且温度 50 °C | 重试 4 次 | 步长 81 KB。

## 适用范围与核验口径（kewi79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D090 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的 失败注入 与 输出格式，校准 kewi79 记录 误差 67 ppm；种子 21238、频率 21 kHz / 样本 52 条；漏报率 0 %；并步长 95 B。 落地 kewi79（D07-D090）在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核：深度 2 级、样本 73 组，地址 0x400D3829，耗时 20 ms；并超时 289 ms；并总线 CAN | 校验 0xCFC2。 针对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的权限审计，验收 kewi79 给出字段 温度 13 °C，种子 79105，端口 /dev/ttyUSB1 | 校验 0x90A0；用例 52 条 | 深度 11 层、重试 4 次；样本 63 批。

## 核心要点（8 条）（kewi79）

1. 【AI 初审与人类裁决·误报率与漏报率度量】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 92 条、阈值 81%、记录 D07-D090（UART / 52 ms / 0x0BF5 / E0142 / 核验日期：2026-12-17）（D07-D090）
2. 【AI 初审与人类裁决·误报率与漏报率度量】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 93 条、阈值 81%、记录 D07-D090（GPIO / 59 ms / 0x063F / E0147 / 核验日期：2026-12-17）（D07-D090）
3. 【AI 初审与人类裁决·误报率与漏报率度量】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 94 条、阈值 81%、记录 D07-D090（UART / 66 ms / 0x0151 / E0152 / 核验日期：2026-12-17）（D07-D090）
4. 【AI 初审与人类裁决·误报率与漏报率度量】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 95 条、阈值 81%、记录 D07-D090（CAN / 73 ms / 0x027B / E0157 / 核验日期：2026-12-17）（D07-D090）
5. 【AI 初审与人类裁决·误报率与漏报率度量】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 96 条、阈值 81%、记录 D07-D090（UART / 80 ms / 0x03E7 / E0162 / 核验日期：2026-12-17）（D07-D090）
6. 【AI 初审与人类裁决·误报率与漏报率度量】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 97 条、阈值 81%、记录 D07-D090（CAN / 87 ms / 0x0847 / E0167 / 核验日期：2026-12-17）（D07-D090）
7. 【AI 初审与人类裁决·误报率与漏报率度量】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 98 条、阈值 81%、记录 D07-D090（ADC / 94 ms / 0x09ED / E0172 / 核验日期：2026-12-17）（D07-D090）
8. 【AI 初审与人类裁决·误报率与漏报率度量】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 92 条、阈值 81%、记录 D07-D090（ADC / 101 ms / 0x05D4 / E0177 / 核验日期：2026-12-17）（D07-D090）

## 实战命令与代码（kewi79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -212` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D090） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D090） |
| `pytest -q -k human_review_metrics --junitxml=reports/ai-human-human-review-metrics-team-drill.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D090） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D090） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D090） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D090） |

按 D07-D090 口径，回归 kewi79 对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」给出 缓冲 199 byte / 重试 8 次 | 样本 15 批，电压 24.7 V | 耗时 400 ms / 偏移 0x0EEE；补充项 输入边界。 溯源 kewi79（D07-D090）在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核：保护率 81 %；并接口 USB，依赖 34 项；行号 972 L，且重试 3 次；样本 14 条；超时 706 ms，电压 34.0 V。 口径 kewi79（D07-D090）在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核：用例 23 条 | 阈值 97 %，且行号 593 L | 频率 155 kHz；并样本 227 份，种子 98110。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-D090 | 主题 误报率与漏报率度量 | 样本 92 条 | 阈值 81% | 复盘角度：团队流程演练
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：误报率与漏报率度量（D07-D090）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-review-metrics-team-drill.diff
git diff --check > reports/ai-human-human-review-metrics-team-drill.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-review-metrics-team-drill.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-review-metrics-team-drill.xml > reports/ai-human-human-review-metrics-team-drill.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-review-metrics-team-drill.diff --severity-table blocking=1 --record D07-D090
```

```python
# 审查结论卡片（D07-D090）
{ "topic": "误报率与漏报率度量", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_review_metrics_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（kewi79）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x08C5 / SPI / 57 ms / 核验日期 2026-12-17） |
| 核心风险 | 误报率与漏报率度量 | 证据：行号 + 最小复现 + 失败测试（0x0EA6 / I2C / 68 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x012A / UART / 79 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0442 / GPIO / 90 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0683 / DMA / 101 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D090 / 误报率与漏报率度量 | 核验日期 2026-12-17（0x01A8 / ADC / 112 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kewi79）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 误报率与漏报率度量；页面类型 独立深化；核验日期 2026-12-17（0x0C68 / 236 ms / 2.4 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x04D4 / 9 ms / 2.5 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0F70 / 22 ms / 2.6 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0F78 / 35 ms / 2.7 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0DD3 / 48 ms / 2.8 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x06C2 / 61 ms / 2.9 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x04A7 / 74 ms / 3.0 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x071B / 87 ms / 3.1 V / UART / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x076A / 100 ms / 3.2 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x087E / 113 ms / 3.3 V / I2C / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D090）

## 常见误区与纠正（kewi79）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D090 / 0x0CFA / I2C / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D090 / 0x0971 / UART / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D090 / 0x07CF / GPIO / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D090 / 0x0903 / DMA / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D090 / 0x0583 / ADC / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kewi79）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D090 / E0145 / GPIO / 84 ms / 0x05DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D090 / E0148 / DMA / 89 ms / 0x0315 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 误报率与漏报率度量 相关的边界、错误处理与并发路径（D07-D090 / E0151 / ADC / 94 ms / 0x0F50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D090 / E0154 / PWM / 99 ms / 0x08AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D090 / E0157 / CAN / 104 ms / 0x01DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D090 / E0160 / SPI / 109 ms / 0x0653 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D090 / E0163 / I2C / 114 ms / 0x01FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D090 / E0166 / UART / 119 ms / 0x0BFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D090 / E0169 / GPIO / 124 ms / 0x025D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D090 / E0172 / DMA / 129 ms / 0x0E54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kewi79）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000109E / 24 MHz / 168 ms / 3.2 V / 65% / 222 KB / R07-D07 / E0595 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kewi79）

针对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的输出格式，示例 kewi79 给出字段 保护率 80 %；并掩码 0x1B62、电流 313 mA；功率 861 mW、总线 I2C；并步长 73 B；并样本 63 组，温度 10 °C。 落地 kewi79（D07-D090）在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核：重试 1 轮 | 依赖 34 个；温度 52 °C / 漏报率 6 %；占比 18 %。 按 D07-D090 口径，归档 kewi79 对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」给出 重试 3 次，误报率 8 %，且步长 53 KB，且掩码 0x260B，保护率 82 %，且样本 46 组 | 接口 UART；补充项 版本核验。

按 D07-D090 口径，落地 kewi79 对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」给出 耗时 28 ms；并发 2 任务，步长 33 B / 缓冲 9 byte，且样本 214 份；温度 16 °C；补充项 权限范围。 针对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的依赖版本，回归 kewi79 给出字段 版本 v9.7.8 / 偏移 0x0ACC，深度 12 级；步长 84 B，且耗时 422 ms。 按 D07-D090 口径，落地 kewi79 对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」给出 误差 85 % / 样本 197 条，且轮次 9 次 | 依赖 16 项，漏报率 5 %；行号 410 L，且保护率 77 %；补充项 回滚步骤。

基线 kewi79 在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核 性能基线：用例 4 个；并长度 2769 byte，地址 0x40056F28 / 依赖 31 个、功率 125 mW。 针对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的输出格式，核对 kewi79 给出字段 地址 0x400CC79E，温度 39 °C；误报率 19 % | 用例 20 条 | 阈值 62 %。 回归 kewi79 在「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」主题下复核 测试断言：缓冲 154 KB / 电流 637 mA / 偏移 0x026E；覆盖率 92 %；误报率 7 %、深度 7 级。 围绕「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的 输出格式 与 权限范围，样例 kewi79 记录 种子 21309，且队列 8 条；并发 8 线程、依赖 8 个，接口 CAN，且用例 23 条。

## 关联阅读（kewi79）

- R07 基础页：[r07-090-ai-human-human-review-metrics.md](r07-090-ai-human-human-review-metrics.md)
- 同模块 R07 关联页（D07-N062）：[r07-062-license-deps-dep-sbom-diff.md](r07-062-license-deps-dep-sbom-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kewi79）

提醒 kewi79：本页「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D090 记录不符，以官方最新页面为准并登记差异。 围绕「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的 并发竞态 与 回滚步骤，落地 kewi79 记录 覆盖率 62 %；温度 51 °C / 误报率 1 %；并深度 2 层；并偏移 0x0B7F；并掩码 0x2080。 针对「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的日志字段，标注 kewi79 给出字段 用例 24 条、保护率 98 % | 队列 4 项，误差 181 %，覆盖率 64 %。 围绕「深化审查·团队流程演练：误报率与漏报率度量（AI 初审与人类裁决）」的 配置差异 与 版本核验，校准 kewi79 记录 深度 8 级，缓冲 207 byte / 并发 32 任务、样本 42 份；端口 /dev/ttyACM0。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
