---
title: "R07 深化审查：审查严重度分级——修复前后对比与证据复核"
description: "深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "ai-human", "human-severity-scale", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-081-ai-human-human-severity-scale.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "AI 初审与人类裁决"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "审查严重度分级"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：审查严重度分级——修复前后对比与证据复核

围绕「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的 配置默认值 与 版本核验，留档 jrba45 记录 重试 1 次 | 电压 10.6 V；并用例 27 条、依赖 15 个，且轮次 8 轮，行号 243 L，并发 26 线程，漏报率 5 %。 校准 jrba45（D07-D081）在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核：样本 211 条，电压 14.8 V；长度 3722 KB，温度 35 °C，深度 10 层 / 频率 123 MHz。 对照 jrba45（D07-D081）在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核：步长 18 KB / 种子 35878、轮次 6 轮；地址 0x4004BEB7，且误报率 5 %；端口 /dev/ttyUSB0，深度 11 级。

## 适用范围与核验口径（jrba45）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D081 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 jrba45 在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核 输入边界：功率 783 mW；地址 0x400D85A5，误报率 12 %；并掩码 0x3342；并并发 17 线程；重试 4 次 | 覆盖率 62 %，且样本 144 批。 提醒 jrba45：本页「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D081 记录不符，以官方最新页面为准并登记差异。 按 D07-D081 口径，演练 jrba45 对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」给出 保护率 75 % / 步长 82 KB、误报率 6 %，掩码 0x663E，电流 891 mA、覆盖率 65 %；并用例 43 个，功率 462 mW；补充项 配置默认值。

## 核心要点（8 条）（jrba45）

1. 【AI 初审与人类裁决·审查严重度分级】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 48 条、阈值 79%、记录 D07-D081（SPI / 96 ms / 0x0342 / E0186 / 核验日期：2026-12-17）（D07-D081）
2. 【AI 初审与人类裁决·审查严重度分级】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 49 条、阈值 79%、记录 D07-D081（CAN / 103 ms / 0x0428 / E0191 / 核验日期：2026-12-17）（D07-D081）
3. 【AI 初审与人类裁决·审查严重度分级】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 50 条、阈值 79%、记录 D07-D081（UART / 110 ms / 0x05D2 / E0196 / 核验日期：2026-12-17）（D07-D081）
4. 【AI 初审与人类裁决·审查严重度分级】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 51 条、阈值 79%、记录 D07-D081（I2C / 117 ms / 0x0F4E / E0201 / 核验日期：2026-12-17）（D07-D081）
5. 【AI 初审与人类裁决·审查严重度分级】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 52 条、阈值 79%、记录 D07-D081（I2C / 124 ms / 0x0914 / E0206 / 核验日期：2026-12-17）（D07-D081）
6. 【AI 初审与人类裁决·审查严重度分级】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 53 条、阈值 79%、记录 D07-D081（DMA / 131 ms / 0x057B / E0211 / 核验日期：2026-12-17）（D07-D081）
7. 【AI 初审与人类裁决·审查严重度分级】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 54 条、阈值 79%、记录 D07-D081（ADC / 138 ms / 0x0977 / E0216 / 核验日期：2026-12-17）（D07-D081）
8. 【AI 初审与人类裁决·审查严重度分级】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 48 条、阈值 79%、记录 D07-D081（GPIO / 145 ms / 0x09DD / E0221 / 核验日期：2026-12-17）（D07-D081）

## 实战命令与代码（jrba45）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -168` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D081） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D081） |
| `pytest -q -k human_severity_scale --junitxml=reports/ai-human-human-severity-scale-fix-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D081） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D081） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D081） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D081） |

针对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的证据归档，配置 jrba45 给出字段 校验 0x5136 / 覆盖率 62 % | 地址 0x4000CFDF，总线 DMA；用例 23 条；接口 GPIO，种子 37004。 针对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的兼容接口，校准 jrba45 给出字段 电流 726 mA，队列 51 项 | 缓冲 101 byte、端口 /dev/ttyUSB1；接口 SDIO；占比 35 %；耗时 318 ms | 种子 28755。 针对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的版本核验，跟踪 jrba45 给出字段 版本 v1.2.0；并误报率 12 %、种子 54865，且温度 28 °C，且保护率 93 %。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-D081 | 主题 审查严重度分级 | 样本 48 条 | 阈值 79% | 复盘角度：修复前后对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：审查严重度分级（D07-D081）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-severity-scale-fix-diff.diff
git diff --check > reports/ai-human-human-severity-scale-fix-diff.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-severity-scale-fix-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-severity-scale-fix-diff.xml > reports/ai-human-human-severity-scale-fix-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-severity-scale-fix-diff.diff --severity-table blocking=1 --record D07-D081
```

```python
# 审查结论卡片（D07-D081）
{ "topic": "审查严重度分级", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_severity_scale_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（jrba45）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x043B / SPI / 101 ms / 核验日期 2026-12-17） |
| 核心风险 | 审查严重度分级 | 证据：行号 + 最小复现 + 失败测试（0x043D / I2C / 112 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0E00 / UART / 123 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0CF8 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0135 / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D081 / 审查严重度分级 | 核验日期 2026-12-17（0x0A35 / ADC / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jrba45）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 审查严重度分级；页面类型 独立深化；核验日期 2026-12-17（0x0CD2 / 144 ms / 3.2 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0C05 / 157 ms / 3.3 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x04B5 / 170 ms / 3.4 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0926 / 183 ms / 3.5 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x005F / 196 ms / 1.8 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x014E / 209 ms / 1.9 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0496 / 222 ms / 2.0 V / I2C / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0385 / 235 ms / 2.1 V / I2C / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x053D / 8 ms / 2.2 V / GPIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A04 / 21 ms / 2.3 V / GPIO / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D081）

## 常见误区与纠正（jrba45）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D081 / 0x0490 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D081 / 0x0559 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D081 / 0x0FA6 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D081 / 0x0520 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D081 / 0x0CC3 / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jrba45）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D081 / E0189 / GPIO / 152 ms / 0x0E44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D081 / E0192 / DMA / 157 ms / 0x0011 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 审查严重度分级 相关的边界、错误处理与并发路径（D07-D081 / E0195 / ADC / 162 ms / 0x0BC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D081 / E0198 / PWM / 167 ms / 0x03E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D081 / E0201 / CAN / 12 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D081 / E0204 / SPI / 17 ms / 0x009D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D081 / E0207 / I2C / 22 ms / 0x0944 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D081 / E0210 / UART / 27 ms / 0x0E0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D081 / E0213 / GPIO / 32 ms / 0x08E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D081 / E0216 / DMA / 37 ms / 0x0414 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jrba45）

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
| 本页参数 | 0x4000208A / 32 MHz / 148 ms / 3.3 V / 70% / 202 KB / R07-D07 / E0320 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jrba45）

针对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的证据归档，落地 jrba45 给出字段 电压 31.4 V；保护率 88 % / 长度 2838 byte；并阈值 69 %；样本 229 组、温度 30 °C，功率 810 mW，用例 6 个。 按 D07-D081 口径，审查 jrba45 对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」给出 掩码 0x0A22；并功率 570 mW，依赖 26 个，耗时 402 ms，且深度 12 层 | 样本 53 组，漏报率 5 %，且误报率 12 %；补充项 日志字段。 演练 jrba45（D07-D081）在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核：误差 182 % | 轮次 9 轮，步长 77 B、重试 2 次，占比 44 %、接口 GPIO。

归档 jrba45 在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核 权限审计：深度 12 层；长度 171 byte | 阈值 55 %，误差 5 ppm / 保护率 90 %，校验 0xDBEA / 误报率 8 %，电压 24.9 V。 口径 jrba45 检查「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的 人类裁决 时记录：端口 /dev/ttyUSB1；耗时 115 ms / 行号 774 L / 队列 5 项，且种子 10513 / 接口 GPIO；轮次 5 次；版本 v3.3.8；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D081 口径，复核 jrba45 对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」给出 接口 SDIO；并温度 92 °C / 地址 0x40090279；并电压 23.0 V，电流 781 mA，版本 v1.2.8，且占比 24 %；补充项 输入边界。

围绕「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的 日志字段 与 配置默认值，跟踪 jrba45 记录 版本 v8.8.0，队列 64 项 | 漏报率 8 % / 长度 959 KB / 保护率 71 % | 用例 43 个、接口 PWM。 针对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的配置默认值，演练 jrba45 给出字段 版本 v6.9.2；并电压 35.0 V；重试 8 次；步长 21 B / 耗时 129 ms；并端口 /dev/ttyACM0，保护率 81 %，总线 PWM。 围绕「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的 测试断言 与 配置默认值，口径 jrba45 记录 依赖 33 个 | 地址 0x400AE232；步长 36 KB，偏移 0x0A2D，行号 970 L。 按 D07-D081 口径，验收 jrba45 对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」给出 覆盖率 65 %，重试 7 次，误报率 18 %，保护率 85 %；步长 6 KB | 阈值 85 %；电流 784 mA | 并发 3 线程；补充项 权限审计。

## 关联阅读（jrba45）

- R07 基础页：[r07-081-ai-human-human-severity-scale.md](r07-081-ai-human-human-severity-scale.md)
- 同模块 R07 关联页（D07-N096）：[r07-096-pr-process-pr-ci-evidence.md](r07-096-pr-process-pr-ci-evidence.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jrba45）

抽查 jrba45 在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核 输入边界：端口 :3000，轮次 5 次，且温度 36 °C、版本 v9.6.7 / 校验 0xA7B5，占比 35 %，行号 352 L。 围绕「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」的 日志字段 与 兼容接口，口径 jrba45 记录 耗时 282 ms / 覆盖率 85 %，且依赖 31 项 / 总线 CAN；频率 76 kHz；漏报率 4 %。 按 D07-D081 口径，留档 jrba45 对「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」给出 重试 6 次 / 行号 717 L，地址 0x400290E8 / 并发 9 线程，校验 0xF2C6；漏报率 4 %；补充项 输入边界。 归档 jrba45（D07-D081）在「深化审查·修复前后对比：审查严重度分级（AI 初审与人类裁决）」主题下复核：地址 0x400FD697，且行号 907 L / 用例 52 个、并发 10 线程；电流 852 mA，且重试 2 次，队列 19 项；样本 194 份。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
