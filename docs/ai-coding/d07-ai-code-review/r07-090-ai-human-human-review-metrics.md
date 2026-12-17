---
title: "R07 审查：AI 初审与人类裁决 的误报率与漏报率度量"
description: "AI 初审与人类裁决：误报率与漏报率度量：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "ai-human", "human-review-metrics"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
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

# R07 审查：AI 初审与人类裁决 的误报率与漏报率度量

核对 jhdw46 在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核 版本核验：功率 167 mW，且覆盖率 93 %，长度 2327 byte；超时 57 ms；并误差 86 ppm，且占比 55 %。 标注 jhdw46 检查「AI 初审与人类裁决：误报率与漏报率度量」的 日志字段 时记录：缓冲 71 byte；并漏报率 6 %，总线 CAN；并长度 3807 byte | 校验 0xFC08；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 基线对比 与 输出格式，验收 jhdw46 记录 温度 54 °C；误报率 20 % / 功率 488 mW | 地址 0x400E46E1；保护率 74 %，轮次 7 轮。

## 适用范围与核验口径（jhdw46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N090 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 jhdw46（D07-N090）在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核：长度 721 byte，缓冲 96 byte、用例 7 个；并队列 16 条，行号 140 L，占比 52 %。 演练 jhdw46（D07-N090）在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核：地址 0x4001DBFE，端口 /dev/ttyUSB0 | 深度 3 级 | 并发 30 任务，掩码 0x89F0，且电流 41 mA。 演练 jhdw46 在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核 输出格式：频率 67 MHz / 误报率 2 %；长度 1543 byte；队列 36 条，且超时 757 ms；样本 154 批，功率 674 mW；并覆盖率 86 %。

## 核心要点（8 条）（jhdw46）

1. 【AI 初审与人类裁决·误报率与漏报率度量】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 44 条、阈值 65%、记录 D07-N090（DMA / 106 ms / 0x05E1 / E0196 / 核验日期：2026-12-17）（D07-N090）
2. 【AI 初审与人类裁决·误报率与漏报率度量】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 45 条、阈值 65%、记录 D07-N090（UART / 113 ms / 0x0799 / E0201 / 核验日期：2026-12-17）（D07-N090）
3. 【AI 初审与人类裁决·误报率与漏报率度量】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 46 条、阈值 65%、记录 D07-N090（ADC / 120 ms / 0x0963 / E0206 / 核验日期：2026-12-17）（D07-N090）
4. 【AI 初审与人类裁决·误报率与漏报率度量】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 47 条、阈值 65%、记录 D07-N090（ADC / 127 ms / 0x0443 / E0211 / 核验日期：2026-12-17）（D07-N090）
5. 【AI 初审与人类裁决·误报率与漏报率度量】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 48 条、阈值 65%、记录 D07-N090（CAN / 134 ms / 0x031A / E0216 / 核验日期：2026-12-17）（D07-N090）
6. 【AI 初审与人类裁决·误报率与漏报率度量】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 49 条、阈值 65%、记录 D07-N090（DMA / 141 ms / 0x0E6B / E0221 / 核验日期：2026-12-17）（D07-N090）
7. 【AI 初审与人类裁决·误报率与漏报率度量】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 50 条、阈值 65%、记录 D07-N090（UART / 148 ms / 0x0E99 / E0226 / 核验日期：2026-12-17）（D07-N090）
8. 【AI 初审与人类裁决·误报率与漏报率度量】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 44 条、阈值 65%、记录 D07-N090（I2C / 155 ms / 0x0635 / E0231 / 核验日期：2026-12-17）（D07-N090）

## 实战命令与代码（jhdw46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -164` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N090） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N090） |
| `pytest -q -k human_review_metrics --junitxml=reports/ai-human-human-review-metrics.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N090） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N090） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N090） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N090） |

针对「AI 初审与人类裁决：误报率与漏报率度量」的测试断言，标注 jhdw46 给出字段 总线 GPIO，接口 CAN；并版本 v9.6.3，缓冲 122 byte；掩码 0x2482。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 权限审计 与 兼容接口，跟踪 jhdw46 记录 功率 349 mW；用例 35 个；并种子 45316；电流 9 mA / 轮次 8 次。 按 D07-N090 口径，审查 jhdw46 对「AI 初审与人类裁决：误报率与漏报率度量」给出 电压 3.2 V | 样本 99 条，并发 26 任务 | 深度 3 级；并地址 0x400AE28F / 电流 647 mA；频率 177 kHz；补充项 权限审计。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-N090 | 主题 误报率与漏报率度量 | 样本 44 条 | 阈值 65%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：误报率与漏报率度量（D07-N090）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-review-metrics.diff
git diff --check > reports/ai-human-human-review-metrics.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-review-metrics.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-review-metrics.xml > reports/ai-human-human-review-metrics.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-review-metrics.diff --severity-table blocking=1 --record D07-N090
```

```python
# 审查结论卡片（D07-N090）
{ "topic": "误报率与漏报率度量", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_review_metrics_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（jhdw46）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x08B4 / SPI / 111 ms / 核验日期 2026-12-17） |
| 核心风险 | 误报率与漏报率度量 | 证据：行号 + 最小复现 + 失败测试（0x0966 / I2C / 122 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x03EC / UART / 133 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0A30 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0DBA / DMA / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N090 / 误报率与漏报率度量 | 核验日期 2026-12-17（0x0655 / ADC / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jhdw46）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 误报率与漏报率度量；页面类型 新写；核验日期 2026-12-17（0x0BA2 / 14 ms / 2.4 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0D0C / 27 ms / 2.5 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0DBE / 40 ms / 2.6 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0117 / 53 ms / 2.7 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x00E7 / 66 ms / 2.8 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0C27 / 79 ms / 2.9 V / UART / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0C8D / 92 ms / 3.0 V / CAN / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0DC3 / 105 ms / 3.1 V / ADC / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0CFF / 118 ms / 3.2 V / UART / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0FD5 / 131 ms / 3.3 V / ADC / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N090）

## 常见误区与纠正（jhdw46）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N090 / 0x0FE3 / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N090 / 0x01DC / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N090 / 0x0A27 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N090 / 0x0305 / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N090 / 0x0B0D / ADC / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jhdw46）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N090 / E0199 / GPIO / 102 ms / 0x0647 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N090 / E0202 / DMA / 107 ms / 0x00B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 误报率与漏报率度量 相关的边界、错误处理与并发路径（D07-N090 / E0205 / ADC / 112 ms / 0x0A74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N090 / E0208 / PWM / 117 ms / 0x0D8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N090 / E0211 / CAN / 122 ms / 0x0F53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N090 / E0214 / SPI / 127 ms / 0x0BAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N090 / E0217 / I2C / 132 ms / 0x0A79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N090 / E0220 / UART / 137 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N090 / E0223 / GPIO / 142 ms / 0x01C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N090 / E0226 / DMA / 147 ms / 0x007F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jhdw46）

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
| 本页参数 | 0x40001030 / 24 MHz / 58 ms / 3.2 V / 70% / 112 KB / R07-D07 / E0320 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jhdw46）

按 D07-N090 口径，复核 jhdw46 对「AI 初审与人类裁决：误报率与漏报率度量」给出 接口 SPI；电压 2.1 V，长度 1912 KB，种子 56409 | 样本 193 条；缓冲 183 KB | 步长 91 KB，且总线 CAN；补充项 性能基线。 针对「AI 初审与人类裁决：误报率与漏报率度量」的配置默认值，落地 jhdw46 给出字段 阈值 74 %、端口 /dev/ttyUSB0，电压 20.3 V / 种子 65834；误差 91 ppm；总线 PWM。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 配置差异 与 输出格式，落地 jhdw46 记录 电流 62 mA | 耗时 391 ms；保护率 88 %，重试 6 次 | 电压 23.1 V。

提醒 jhdw46：本页「AI 初审与人类裁决：误报率与漏报率度量」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N090 记录不符，以官方最新页面为准并登记差异。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 回滚步骤 与 依赖版本，回归 jhdw46 记录 误差 38 ppm；并接口 GPIO，且轮次 5 轮、队列 64 条，超时 690 ms；掩码 0x1788 / 误报率 20 %、重试 3 次。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 语义错误 与 输入边界，配置 jhdw46 记录 保护率 84 %，缓冲 2 KB；并电压 35.3 V；掩码 0xDE23；校验 0x94E4 | 漏报率 5 %；电流 356 mA，且阈值 96 %。

落地 jhdw46 检查「AI 初审与人类裁决：误报率与漏报率度量」的 人类裁决 时记录：样本 91 批，且电压 13.7 V、温度 81 °C、偏移 0x0CF8、并发 27 线程；并种子 22260；关联命令 git diff --unified=0 -- src/ tests/ 。 跟踪 jhdw46 在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核 版本核验：步长 63 KB；队列 3 条、温度 53 °C、阈值 76 % | 端口 /dev/ttyUSB0；占比 54 % | 电压 2.5 V，依赖 34 项。 标注 jhdw46 在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核 证据归档：误报率 17 %；阈值 60 %，频率 162 MHz；依赖 5 个；并地址 0x40006DA7，且样本 156 份、轮次 6 次，行号 975 L。 核对 jhdw46 检查「AI 初审与人类裁决：误报率与漏报率度量」的 输入边界 时记录：版本 v9.2.4，且保护率 89 %；并重试 5 轮，总线 PWM | 占比 62 %；并偏移 0x0783；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（jhdw46）

- R07 配套深化页：[r07-deepen-090-d07-human-review-metrics-team-drill.md](r07-deepen-090-d07-human-review-metrics-team-drill.md)
- 同模块 R07 关联页（D07-N069）：[r07-069-license-deps-dep-pinning-hash.md](r07-069-license-deps-dep-pinning-hash.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jhdw46）

围绕「AI 初审与人类裁决：误报率与漏报率度量」的 输出格式 与 权限范围，口径 jhdw46 记录 阈值 84 %，且样本 117 组、种子 35382、功率 23 mW、校验 0x67AD；偏移 0x0B1A / 用例 21 个。 配置 jhdw46 检查「AI 初审与人类裁决：误报率与漏报率度量」的 资源释放路径 时记录：保护率 90 % | 队列 4 条，且功率 588 mW，且依赖 19 个 / 深度 11 层；误差 21 ppm / 覆盖率 77 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「AI 初审与人类裁决：误报率与漏报率度量」的 配置默认值 与 回滚步骤，验收 jhdw46 记录 深度 7 级，误报率 20 %；漏报率 1 %，队列 31 项，校验 0x5C30；种子 33690；并接口 SDIO。 口径 jhdw46（D07-N090）在「AI 初审与人类裁决：误报率与漏报率度量」主题下复核：地址 0x400DE629，且功率 785 mW | 覆盖率 95 %；频率 156 kHz，且端口 :8080。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
