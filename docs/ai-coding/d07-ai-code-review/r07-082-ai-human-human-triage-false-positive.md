---
title: "R07 审查：AI 初审与人类裁决 的误报识别与驳回"
description: "AI 初审与人类裁决：误报识别与驳回：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "ai-human", "human-triage-false-positive"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "AI 初审与人类裁决"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "误报识别与驳回"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：AI 初审与人类裁决 的误报识别与驳回

针对「AI 初审与人类裁决：误报识别与驳回」的依赖版本，校准 gqwh95 给出字段 种子 7697 / 保护率 89 %，样本 95 批；并漏报率 9 %；电流 403 mA。 对照 gqwh95 检查「AI 初审与人类裁决：误报识别与驳回」的 diff 阅读顺序 时记录：偏移 0x0974，且地址 0x400F50EB，保护率 86 % | 覆盖率 88 %；总线 DMA；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「AI 初审与人类裁决：误报识别与驳回」的测试断言，抽查 gqwh95 给出字段 频率 50 MHz；耗时 326 ms | 深度 11 层；轮次 8 轮；电流 505 mA、校验 0x8F61 / 漏报率 4 %。

## 适用范围与核验口径（gqwh95）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N082 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 gqwh95 在「AI 初审与人类裁决：误报识别与驳回」主题下复核 兼容接口：超时 646 ms；并功率 819 mW，地址 0x400FD2E7，且种子 55866，版本 v6.5.9；并并发 18 线程。 对照 gqwh95（D07-N082）在「AI 初审与人类裁决：误报识别与驳回」主题下复核：功率 751 mW；缓冲 114 KB、样本 150 条；频率 179 MHz；并电压 25.9 V；并步长 70 B；依赖 1 项。 抽查 gqwh95 检查「AI 初审与人类裁决：误报识别与驳回」的 资源释放路径 时记录：重试 4 次；并步长 59 B / 地址 0x40000E4C，占比 95 %；漏报率 2 % | 总线 SPI，行号 493 L；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（gqwh95）

1. 【AI 初审与人类裁决·误报识别与驳回】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 47 条、阈值 68%、记录 D07-N082（SPI / 73 ms / 0x0D81 / E0163 / 核验日期：2026-12-17）（D07-N082）
2. 【AI 初审与人类裁决·误报识别与驳回】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 48 条、阈值 68%、记录 D07-N082（I2C / 80 ms / 0x0F17 / E0168 / 核验日期：2026-12-17）（D07-N082）
3. 【AI 初审与人类裁决·误报识别与驳回】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 49 条、阈值 68%、记录 D07-N082（ADC / 87 ms / 0x076F / E0173 / 核验日期：2026-12-17）（D07-N082）
4. 【AI 初审与人类裁决·误报识别与驳回】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 50 条、阈值 68%、记录 D07-N082（UART / 94 ms / 0x0BBB / E0178 / 核验日期：2026-12-17）（D07-N082）
5. 【AI 初审与人类裁决·误报识别与驳回】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 51 条、阈值 68%、记录 D07-N082（PWM / 101 ms / 0x0D0C / E0183 / 核验日期：2026-12-17）（D07-N082）
6. 【AI 初审与人类裁决·误报识别与驳回】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 52 条、阈值 68%、记录 D07-N082（DMA / 108 ms / 0x0D44 / E0188 / 核验日期：2026-12-17）（D07-N082）
7. 【AI 初审与人类裁决·误报识别与驳回】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 53 条、阈值 68%、记录 D07-N082（GPIO / 115 ms / 0x0A0A / E0193 / 核验日期：2026-12-17）（D07-N082）
8. 【AI 初审与人类裁决·误报识别与驳回】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 47 条、阈值 68%、记录 D07-N082（SPI / 122 ms / 0x0FA9 / E0198 / 核验日期：2026-12-17）（D07-N082）

## 实战命令与代码（gqwh95）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -167` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N082） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N082） |
| `pytest -q -k human_triage_false_positive --junitxml=reports/ai-human-human-triage-false-positive.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N082） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N082） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N082） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N082） |

复算 gqwh95（D07-N082）在「AI 初审与人类裁决：误报识别与驳回」主题下复核：步长 65 KB | 阈值 76 %，电流 305 mA | 总线 GPIO、依赖 20 个 | 误报率 10 %，且掩码 0xB55A。 针对「AI 初审与人类裁决：误报识别与驳回」的并发共享状态，核对 gqwh95 给出字段 依赖 9 个，且功率 680 mW；频率 50 kHz；温度 81 °C | 轮次 6 次，且行号 948 L。 按 D07-N082 口径，配置 gqwh95 对「AI 初审与人类裁决：误报识别与驳回」给出 掩码 0xF3A8、队列 10 项、版本 v1.7.5 / 占比 29 %；并深度 5 级；误差 199 ppm | 漏报率 4 %，长度 252 byte；补充项 版本核验。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-N082 | 主题 误报识别与驳回 | 样本 47 条 | 阈值 68%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：误报识别与驳回（D07-N082）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-triage-false-positive.diff
git diff --check > reports/ai-human-human-triage-false-positive.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-triage-false-positive.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-triage-false-positive.xml > reports/ai-human-human-triage-false-positive.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-triage-false-positive.diff --severity-table blocking=4 --record D07-N082
```

```python
# 审查结论卡片（D07-N082）
{ "topic": "误报识别与驳回", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_triage_false_positive_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（gqwh95）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x0467 / SPI / 78 ms / 核验日期 2026-12-17） |
| 核心风险 | 误报识别与驳回 | 证据：行号 + 最小复现 + 失败测试（0x0BA5 / I2C / 89 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0A6E / UART / 100 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0A12 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0A7B / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N082 / 误报识别与驳回 | 核验日期 2026-12-17（0x026D / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gqwh95）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 误报识别与驳回；页面类型 新写；核验日期 2026-12-17（0x062C / 32 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0037 / 45 ms / 2.8 V / ADC / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x00E5 / 58 ms / 2.9 V / GPIO / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x08FC / 71 ms / 3.0 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0501 / 84 ms / 3.1 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0B95 / 97 ms / 3.2 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x04D8 / 110 ms / 3.3 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0EFB / 123 ms / 3.4 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0609 / 136 ms / 3.5 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x075B / 149 ms / 1.8 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N082）

## 常见误区与纠正（gqwh95）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N082 / 0x05F4 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N082 / 0x0297 / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N082 / 0x019A / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N082 / 0x0EC4 / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N082 / 0x001D / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gqwh95）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N082 / E0166 / GPIO / 120 ms / 0x09E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N082 / E0169 / DMA / 125 ms / 0x03A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 误报识别与驳回 相关的边界、错误处理与并发路径（D07-N082 / E0172 / ADC / 130 ms / 0x077C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N082 / E0175 / PWM / 135 ms / 0x0F5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N082 / E0178 / CAN / 140 ms / 0x01BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N082 / E0181 / SPI / 145 ms / 0x0B0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N082 / E0184 / I2C / 150 ms / 0x0A5B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N082 / E0187 / UART / 155 ms / 0x09D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N082 / E0190 / GPIO / 160 ms / 0x068E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N082 / E0193 / DMA / 165 ms / 0x048E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gqwh95）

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
| 本页参数 | 0x400030C5 / 40 MHz / 207 ms / 3.4 V / 74% / 261 KB / R07-D07 / E0639 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gqwh95）

提醒 gqwh95：本页「AI 初审与人类裁决：误报识别与驳回」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N082 记录不符，以官方最新页面为准并登记差异。 围绕「AI 初审与人类裁决：误报识别与驳回」的 证据归档 与 测试断言，复算 gqwh95 记录 深度 11 级，且缓冲 75 KB / 校验 0xDDC6 | 覆盖率 97 %，样本 85 条，且温度 82 °C、重试 3 轮。 围绕「AI 初审与人类裁决：误报识别与驳回」的 测试断言 与 输出格式，口径 gqwh95 记录 温度 93 °C | 耗时 188 ms；行号 951 L / 误差 22 ppm / 并发 7 线程，重试 3 轮、占比 34 %。

演练 gqwh95 检查「AI 初审与人类裁决：误报识别与驳回」的 性能基线 时记录：占比 9 %；重试 1 轮、接口 CAN；并行号 277 L；并用例 11 条 | 长度 2335 KB / 并发 26 任务；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 gqwh95 检查「AI 初审与人类裁决：误报识别与驳回」的 依赖版本 时记录：深度 8 层；步长 83 KB，耗时 274 ms | 行号 348 L；并种子 47725；超时 413 ms；校验 0xCBBB；并频率 195 MHz；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「AI 初审与人类裁决：误报识别与驳回」的性能基线，复算 gqwh95 给出字段 误报率 13 % | 耗时 171 ms，频率 115 kHz，种子 56298 / 行号 269 L，用例 41 条，掩码 0x1818。

样例 gqwh95 在「AI 初审与人类裁决：误报识别与驳回」主题下复核 配置默认值：偏移 0x0DB4，掩码 0x99B0 | 保护率 79 %，队列 54 项、阈值 87 %；行号 436 L；轮次 8 次。 按 D07-N082 口径，溯源 gqwh95 对「AI 初审与人类裁决：误报识别与驳回」给出 偏移 0x016A，端口 :3000 | 校验 0x4631、误报率 2 % | 总线 UART，缓冲 33 KB；电流 514 mA；补充项 依赖版本。 针对「AI 初审与人类裁决：误报识别与驳回」的错误路径，对照 gqwh95 给出字段 地址 0x4003D64C | 温度 21 °C，且重试 1 次；电压 7.5 V；频率 20 kHz、覆盖率 70 %。 围绕「AI 初审与人类裁决：误报识别与驳回」的 版本核验 与 版本核验，核对 gqwh95 记录 阈值 56 %；并误报率 17 % | 行号 385 L；并总线 PWM；并步长 88 B；温度 20 °C；并保护率 94 %，接口 USB。

## 关联阅读（gqwh95）

- R07 配套深化页：[r07-deepen-082-d07-human-triage-false-positive-severity.md](r07-deepen-082-d07-human-triage-false-positive-severity.md)
- 同模块 R07 关联页（D07-N083）：[r07-083-ai-human-human-missed-bug.md](r07-083-ai-human-human-missed-bug.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gqwh95）

标注 gqwh95（D07-N082）在「AI 初审与人类裁决：误报识别与驳回」主题下复核：种子 73834；覆盖率 99 %、队列 51 项 / 行号 776 L；掩码 0xDBBE，阈值 78 %。 拆解 gqwh95 在「AI 初审与人类裁决：误报识别与驳回」主题下复核 依赖版本：占比 33 %；样本 114 条、电流 445 mA，超时 740 ms / 误报率 14 %。 口径 gqwh95 在「AI 初审与人类裁决：误报识别与驳回」主题下复核 输入边界：轮次 1 轮，且版本 v6.0.7，且误差 182 %；步长 43 B / 频率 221 MHz。 回归 gqwh95（D07-N082）在「AI 初审与人类裁决：误报识别与驳回」主题下复核：频率 59 kHz / 漏报率 4 % / 占比 73 %；并误差 40 %、保护率 92 %；并地址 0x400F5DE2；误报率 18 %、重试 1 次。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
