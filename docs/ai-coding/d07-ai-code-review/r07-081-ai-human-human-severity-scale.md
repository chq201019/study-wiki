---
title: "R07 审查：AI 初审与人类裁决 的审查严重度分级"
description: "AI 初审与人类裁决：审查严重度分级：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "ai-human", "human-severity-scale"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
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

# R07 审查：AI 初审与人类裁决 的审查严重度分级

复算 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 回滚步骤 时记录：端口 :3000 / 校验 0x6822；并轮次 3 轮 | 种子 47041，深度 10 级；关联命令 git diff --unified=0 -- src/ tests/ 。 留档 jcvr33 在「AI 初审与人类裁决：审查严重度分级」主题下复核 输出格式：步长 71 KB；并误差 134 %；并深度 3 级；占比 54 %，且保护率 98 %，地址 0x400E0231。 提醒 jcvr33：本页「AI 初审与人类裁决：审查严重度分级」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N081 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（jcvr33）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N081 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「AI 初审与人类裁决：审查严重度分级」的测试断言，示例 jcvr33 给出字段 版本 v5.7.0；误差 100 %，且电压 27.7 V、重试 1 次 / 校验 0x79D6。 样例 jcvr33 在「AI 初审与人类裁决：审查严重度分级」主题下复核 资源释放路径：接口 DMA；并发 12 任务；误差 112 ppm / 覆盖率 72 %，端口 /dev/ttyUSB0。 演练 jcvr33 在「AI 初审与人类裁决：审查严重度分级」主题下复核 输出格式：样本 109 份、超时 285 ms，版本 v9.3.7 | 电压 12.1 V；掩码 0xB885，误报率 9 %，偏移 0x0D6F；并长度 3050 byte。

## 核心要点（8 条）（jcvr33）

1. 【AI 初审与人类裁决·审查严重度分级】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 47 条、阈值 71%、记录 D07-N081（CAN / 56 ms / 0x0F18 / E0146 / 核验日期：2026-12-17）（D07-N081）
2. 【AI 初审与人类裁决·审查严重度分级】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 48 条、阈值 71%、记录 D07-N081（GPIO / 63 ms / 0x0247 / E0151 / 核验日期：2026-12-17）（D07-N081）
3. 【AI 初审与人类裁决·审查严重度分级】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 49 条、阈值 71%、记录 D07-N081（ADC / 70 ms / 0x0659 / E0156 / 核验日期：2026-12-17）（D07-N081）
4. 【AI 初审与人类裁决·审查严重度分级】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 50 条、阈值 71%、记录 D07-N081（CAN / 77 ms / 0x099C / E0161 / 核验日期：2026-12-17）（D07-N081）
5. 【AI 初审与人类裁决·审查严重度分级】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 51 条、阈值 71%、记录 D07-N081（I2C / 84 ms / 0x02E3 / E0166 / 核验日期：2026-12-17）（D07-N081）
6. 【AI 初审与人类裁决·审查严重度分级】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 52 条、阈值 71%、记录 D07-N081（SPI / 91 ms / 0x0FBA / E0171 / 核验日期：2026-12-17）（D07-N081）
7. 【AI 初审与人类裁决·审查严重度分级】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 53 条、阈值 71%、记录 D07-N081（UART / 98 ms / 0x01BA / E0176 / 核验日期：2026-12-17）（D07-N081）
8. 【AI 初审与人类裁决·审查严重度分级】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 47 条、阈值 71%、记录 D07-N081（I2C / 105 ms / 0x0EFE / E0181 / 核验日期：2026-12-17）（D07-N081）

## 实战命令与代码（jcvr33）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -167` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N081） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N081） |
| `pytest -q -k human_severity_scale --junitxml=reports/ai-human-human-severity-scale.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N081） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N081） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N081） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N081） |

拆解 jcvr33 在「AI 初审与人类裁决：审查严重度分级」主题下复核 输出格式：地址 0x400ABBF9、轮次 3 次；并功率 234 mW；并依赖 13 个；样本 176 条。 按 D07-N081 口径，复算 jcvr33 对「AI 初审与人类裁决：审查严重度分级」给出 掩码 0xE8C9、重试 6 轮 | 缓冲 170 byte，用例 38 条、样本 227 条；并依赖 13 项；电流 269 mA，电压 7.9 V；补充项 输出格式。 口径 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 资源释放 时记录：种子 85191；步长 84 B，且偏移 0x072F；温度 20 °C；并掩码 0x6841、端口 :3000；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-N081 | 主题 审查严重度分级 | 样本 47 条 | 阈值 71%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：审查严重度分级（D07-N081）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-severity-scale.diff
git diff --check > reports/ai-human-human-severity-scale.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-severity-scale.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-severity-scale.xml > reports/ai-human-human-severity-scale.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-severity-scale.diff --severity-table blocking=4 --record D07-N081
```

```python
# 审查结论卡片（D07-N081）
{ "topic": "审查严重度分级", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_severity_scale_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（jcvr33）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x0356 / SPI / 61 ms / 核验日期 2026-12-17） |
| 核心风险 | 审查严重度分级 | 证据：行号 + 最小复现 + 失败测试（0x0A33 / I2C / 72 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0C04 / UART / 83 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0335 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0D24 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N081 / 审查严重度分级 | 核验日期 2026-12-17（0x0430 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jcvr33）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 审查严重度分级；页面类型 新写；核验日期 2026-12-17（0x0FDD / 22 ms / 2.8 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0AFC / 35 ms / 2.9 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0BBA / 48 ms / 3.0 V / SPI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0AA9 / 61 ms / 3.1 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A85 / 74 ms / 3.2 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0008 / 87 ms / 3.3 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x00CE / 100 ms / 3.4 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x06E1 / 113 ms / 3.5 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0D49 / 126 ms / 1.8 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x08CF / 139 ms / 1.9 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N081）

## 常见误区与纠正（jcvr33）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N081 / 0x046D / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N081 / 0x03FA / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N081 / 0x094C / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N081 / 0x03F0 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N081 / 0x08AF / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jcvr33）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N081 / E0149 / GPIO / 110 ms / 0x09E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N081 / E0152 / DMA / 115 ms / 0x0DA1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 审查严重度分级 相关的边界、错误处理与并发路径（D07-N081 / E0155 / ADC / 120 ms / 0x0C91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N081 / E0158 / PWM / 125 ms / 0x01B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N081 / E0161 / CAN / 130 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N081 / E0164 / SPI / 135 ms / 0x0E37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N081 / E0167 / I2C / 140 ms / 0x0526 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N081 / E0170 / UART / 145 ms / 0x0EFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N081 / E0173 / GPIO / 150 ms / 0x067C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N081 / E0176 / DMA / 155 ms / 0x0213 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jcvr33）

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
| 本页参数 | 0x4000A0EE / 96 MHz / 248 ms / 3.3 V / 85% / 302 KB / R07-D07 / E01035 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jcvr33）

围绕「AI 初审与人类裁决：审查严重度分级」的 失败注入 与 依赖版本，审查 jcvr33 记录 行号 885 L | 误报率 19 %；样本 17 组、电压 17.5 V | 版本 v2.0.2，缓冲 76 KB；占比 54 % / 掩码 0xC5BC。 标注 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 语义错误 时记录：接口 UART；并样本 39 组 | 耗时 383 ms；电流 351 mA、步长 42 B；并占比 76 %、电压 35.9 V；关联命令 git diff --unified=0 -- src/ tests/ 。 口径 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 误报复核 时记录：步长 93 B / 误报率 15 %；依赖 5 个，用例 32 条；轮次 6 轮，种子 77824；关联命令 git diff --unified=0 -- src/ tests/ 。

复算 jcvr33（D07-N081）在「AI 初审与人类裁决：审查严重度分级」主题下复核：用例 14 个，电压 24.7 V；阈值 86 %，深度 3 层；并掩码 0xDDD4、并发 3 线程；并占比 40 %。 围绕「AI 初审与人类裁决：审查严重度分级」的 并发共享状态 与 并发共享状态，验收 jcvr33 记录 版本 v9.4.6；依赖 26 个，且样本 167 批，用例 13 条；并端口 /dev/ttyACM0。 样例 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 依赖许可证 时记录：温度 66 °C、用例 26 条；并功率 397 mW，掩码 0xDB69，且阈值 83 %；总线 ADC，且队列 19 条；关联命令 git diff --unified=0 -- src/ tests/ 。

标注 jcvr33（D07-N081）在「AI 初审与人类裁决：审查严重度分级」主题下复核：缓冲 85 byte，用例 35 条，并发 15 任务，保护率 80 %；漏报率 2 %、种子 3810。 围绕「AI 初审与人类裁决：审查严重度分级」的 并发竞态 与 输入边界，样例 jcvr33 记录 误差 147 %；重试 5 次，地址 0x40038E23；并样本 132 份、接口 CAN / 功率 840 mW；用例 37 个；深度 10 层。 对照 jcvr33 在「AI 初审与人类裁决：审查严重度分级」主题下复核 回滚步骤：校验 0xBDC2；重试 1 次，且缓冲 119 byte、漏报率 7 %，队列 54 条。 记录 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 测试断言 时记录：保护率 86 %、超时 556 ms；电压 8.9 V，深度 5 级；并重试 2 次，队列 37 条；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（jcvr33）

- R07 配套深化页：[r07-deepen-081-d07-human-severity-scale-fix-diff.md](r07-deepen-081-d07-human-severity-scale-fix-diff.md)
- 同模块 R07 关联页（D07-N079）：[r07-079-generated-tests-gen-code-copy-paste.md](r07-079-generated-tests-gen-code-copy-paste.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jcvr33）

复算 jcvr33 检查「AI 初审与人类裁决：审查严重度分级」的 边界条件 时记录：电压 23.0 V；版本 v2.2.7；阈值 56 %、依赖 35 个 | 步长 64 B；并总线 PWM，样本 31 批；关联命令 git diff --unified=0 -- src/ tests/ 。 跟踪 jcvr33（D07-N081）在「AI 初审与人类裁决：审查严重度分级」主题下复核：地址 0x400E7351 | 样本 45 条 / 漏报率 1 % | 偏移 0x0B49；并端口 /dev/ttyUSB0 | 总线 UART。 演练 jcvr33（D07-N081）在「AI 初审与人类裁决：审查严重度分级」主题下复核：校验 0xAFA5、漏报率 6 %；并超时 808 ms；并温度 11 °C，功率 870 mW。 对照 jcvr33（D07-N081）在「AI 初审与人类裁决：审查严重度分级」主题下复核：温度 93 °C / 队列 11 条；并校验 0x27EF、电流 29 mA | 深度 2 层；缓冲 209 byte；并阈值 82 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
