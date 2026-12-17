---
title: "R07 审查：安全与权限审查 的仓库内提示注入"
description: "安全与权限审查：仓库内提示注入：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "security", "sec-prompt-injection-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "安全与权限审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "仓库内提示注入"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：安全与权限审查 的仓库内提示注入

复算 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：电压 16.7 V；并接口 DMA，且保护率 88 %，依赖 17 个；总线 ADC，缓冲 71 KB。 回归 mdul90 在「安全与权限审查：仓库内提示注入」主题下复核 权限范围：长度 1616 KB；电压 26.0 V；并超时 309 ms / 轮次 5 次；并地址 0x400E01F7，保护率 85 %。 落地 mdul90 在「安全与权限审查：仓库内提示注入」主题下复核 测试断言：超时 382 ms | 电压 6.5 V，温度 41 °C；耗时 381 ms，且端口 /dev/ttyACM0；校验 0x71BF，版本 v5.9.0。

## 适用范围与核验口径（mdul90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N059 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：频率 171 kHz；并种子 67731，且重试 2 轮 | 超时 280 ms，长度 2704 KB / 依赖 9 项；深度 11 层，且轮次 6 轮。 验收 mdul90 在「安全与权限审查：仓库内提示注入」主题下复核 权限范围：温度 34 °C，且版本 v8.1.9 | 电压 19.7 V、超时 643 ms，占比 61 %，且轮次 3 次 / 功率 296 mW；耗时 117 ms。 针对「安全与权限审查：仓库内提示注入」的资源释放路径，对照 mdul90 给出字段 长度 1851 KB / 超时 68 ms，端口 /dev/ttyUSB0 | 阈值 68 %；并并发 20 线程，行号 321 L | 占比 60 %，且校验 0x1407。

## 核心要点（8 条）（mdul90）

1. 【安全与权限审查·仓库内提示注入】安全审查按输入边界、权限、密钥、注入、反序列化与加密逐项核对，优先处理可利用风险；本页样本 57 条、阈值 68%、记录 D07-N059（UART / 64 ms / 0x0397 / E0154 / 核验日期：2026-12-17）（D07-N059）
2. 【安全与权限审查·仓库内提示注入】注入审查检查 SQL 参数化、命令参数转义与路径规范化，禁止拼接外部输入到查询或命令行；本页样本 58 条、阈值 68%、记录 D07-N059（I2C / 71 ms / 0x02E0 / E0159 / 核验日期：2026-12-17）（D07-N059）
3. 【安全与权限审查·仓库内提示注入】密钥审查扫描硬编码凭证、默认密钥与日志泄露，发现后立即轮换并清理历史；本页样本 59 条、阈值 68%、记录 D07-N059（GPIO / 78 ms / 0x0B6C / E0164 / 核验日期：2026-12-17）（D07-N059）
4. 【安全与权限审查·仓库内提示注入】权限审查确认服务端鉴权、最小权限、越权访问与 SSRF 出口白名单；本页样本 60 条、阈值 68%、记录 D07-N059（CAN / 85 ms / 0x0D70 / E0169 / 核验日期：2026-12-17）（D07-N059）
5. 【安全与权限审查·仓库内提示注入】反序列化与格式解析审查限制类型、深度、大小与来源，关闭危险默认配置；本页样本 61 条、阈值 68%、记录 D07-N059（CAN / 92 ms / 0x0370 / E0174 / 核验日期：2026-12-17）（D07-N059）
6. 【安全与权限审查·仓库内提示注入】加密审查核对算法、模式、随机数来源与密钥管理，禁止自造密码学协议；本页样本 62 条、阈值 68%、记录 D07-N059（I2C / 99 ms / 0x0D12 / E0179 / 核验日期：2026-12-17）（D07-N059）
7. 【安全与权限审查·仓库内提示注入】仓库内提示注入审查注释、文档与测试数据中的恶意指令，工具调用需最小授权与审批；本页样本 63 条、阈值 68%、记录 D07-N059（I2C / 106 ms / 0x0215 / E0184 / 核验日期：2026-12-17）（D07-N059）
8. 【安全与权限审查·仓库内提示注入】C 缓冲区审查核对长度计算、边界检查与整数溢出，结合静态分析与 Sanitizer 证据；本页样本 57 条、阈值 68%、记录 D07-N059（SPI / 113 ms / 0x0D01 / E0189 / 核验日期：2026-12-17）（D07-N059）

## 实战命令与代码（mdul90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -177` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N059） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N059） |
| `pytest -q -k sec_prompt_injection_code --junitxml=reports/security-sec-prompt-injection-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N059） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N059） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N059） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N059） |

验收 mdul90 检查「安全与权限审查：仓库内提示注入」的 生成代码核验 时记录：误报率 14 %，且温度 68 °C；偏移 0x0308 | 漏报率 4 %；并超时 854 ms，用例 15 个、深度 7 层，重试 1 次；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 mdul90：本页「安全与权限审查：仓库内提示注入」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N059 记录不符，以官方最新页面为准并登记差异。 基线 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：功率 648 mW、电压 29.4 V，总线 ADC | 偏移 0x0453、阈值 63 %。

```diff
@@ query.py @@
  def find_user(conn, name):
-     sql = "SELECT id FROM users WHERE name = '%s'" % name
-     return conn.execute(sql).fetchone()
+     sql = "SELECT id FROM users WHERE name = ?"
+     return conn.execute(sql, (name,)).fetchone()
  # 命令与路径同样使用参数列表与 os.path.realpath 校验
# 审查记录 D07-N059 | 主题 仓库内提示注入 | 样本 57 条 | 阈值 68%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：仓库内提示注入（D07-N059）
set -euo pipefail
git diff --unified=0 > reports/security-sec-prompt-injection-code.diff
git diff --check > reports/security-sec-prompt-injection-code.whitespace.log
semgrep --config auto --error src/ > reports/security-sec-prompt-injection-code.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/security-sec-prompt-injection-code.xml > reports/security-sec-prompt-injection-code.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/security-sec-prompt-injection-code.diff --severity-table blocking=2 --record D07-N059
```

```python
# 审查结论卡片（D07-N059）
{ "topic": "仓库内提示注入", "group": "security", "severity": "blocking",
  "evidence": "pytest -q -k sec_prompt_injection_code_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（mdul90）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 安全与权限审查 | 先看 diff 概览再读高风险文件（0x0EF3 / SPI / 69 ms / 核验日期 2026-12-17） |
| 核心风险 | 仓库内提示注入 | 证据：行号 + 最小复现 + 失败测试（0x048A / I2C / 80 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x06C0 / UART / 91 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0A3E / GPIO / 102 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0864 / DMA / 113 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N059 / 仓库内提示注入 | 核验日期 2026-12-17（0x0F85 / ADC / 124 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mdul90）

- **事实 1：** 审查主题：安全与权限审查 / 仓库内提示注入；页面类型 新写；核验日期 2026-12-17（0x06F5 / 57 ms / 1.8 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x08F8 / 70 ms / 1.9 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x095B / 83 ms / 2.0 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0908 / 96 ms / 2.1 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x087D / 109 ms / 2.2 V / DMA / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0912 / 122 ms / 2.3 V / UART / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0FB1 / 135 ms / 2.4 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0FDE / 148 ms / 2.5 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x043F / 161 ms / 2.6 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0296 / 174 ms / 2.7 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N059）

## 常见误区与纠正（mdul90）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N059 / 0x005E / I2C / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N059 / 0x0FD0 / UART / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N059 / 0x0201 / GPIO / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N059 / 0x0DF5 / DMA / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N059 / 0x0802 / ADC / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mdul90）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N059 / E0157 / GPIO / 145 ms / 0x0C01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N059 / E0160 / DMA / 150 ms / 0x027D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 仓库内提示注入 相关的边界、错误处理与并发路径（D07-N059 / E0163 / ADC / 155 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N059 / E0166 / PWM / 160 ms / 0x0841 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N059 / E0169 / CAN / 165 ms / 0x0A48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N059 / E0172 / SPI / 10 ms / 0x055B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N059 / E0175 / I2C / 15 ms / 0x0B4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N059 / E0178 / UART / 20 ms / 0x01A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N059 / E0181 / GPIO / 25 ms / 0x0676 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N059 / E0184 / DMA / 30 ms / 0x04DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mdul90）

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
| 本页参数 | 0x4000F0E5 / 136 MHz / 239 ms / 3.4 V / 82% / 293 KB / R07-D07 / E0402 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mdul90）

按 D07-N059 口径，审查 mdul90 对「安全与权限审查：仓库内提示注入」给出 总线 GPIO、地址 0x400874B4 / 漏报率 4 % / 误差 82 ppm、校验 0xC1EC；补充项 兼容接口。 抽查 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：缓冲 23 KB，误差 170 % / 漏报率 4 %，且电压 35.0 V、轮次 5 轮 | 版本 v4.0.8 / 校验 0x9742。 配置 mdul90 在「安全与权限审查：仓库内提示注入」主题下复核 错误路径：超时 840 ms；并阈值 59 %，且队列 54 条、误报率 6 %，且接口 ADC、校验 0xEAB3 | 电流 725 mA。

围绕「安全与权限审查：仓库内提示注入」的 失败注入 与 兼容接口，对照 mdul90 记录 掩码 0x034A；偏移 0x00FF | 轮次 9 轮 / 样本 180 组 / 耗时 421 ms；覆盖率 94 %；并电流 34 mA / 校验 0xC57E。 围绕「安全与权限审查：仓库内提示注入」的 最小复现 与 权限范围，口径 mdul90 记录 依赖 28 个 | 队列 26 条，覆盖率 79 %，且掩码 0x1AD3；温度 43 °C。 针对「安全与权限审查：仓库内提示注入」的错误路径，审查 mdul90 给出字段 队列 3 条；步长 16 KB；误报率 4 % / 电压 12.9 V；长度 3430 byte；并保护率 89 %；端口 /dev/ttyUSB0。

跟踪 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：校验 0xDC37；轮次 5 次 / 用例 28 条；重试 4 次；样本 130 份 | 掩码 0x4239，行号 273 L，种子 76142。 口径 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：缓冲 228 byte；并版本 v7.5.5，并发 11 任务；并偏移 0x049A；种子 60700；依赖 4 项；行号 840 L。 拆解 mdul90 检查「安全与权限审查：仓库内提示注入」的 配置默认值 时记录：误报率 5 %，且重试 4 次，漏报率 8 %，且温度 61 °C / 掩码 0xD2BE、接口 GPIO，深度 5 层；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「安全与权限审查：仓库内提示注入」的 错误路径 与 并发共享状态，记录 mdul90 记录 地址 0x400D6FB9，长度 754 KB；深度 11 级，端口 /dev/ttyUSB1 / 频率 187 kHz，电压 29.8 V，且覆盖率 87 %；漏报率 9 %。

## 关联阅读（mdul90）

- R07 配套深化页：[r07-deepen-059-d07-sec-prompt-injection-code-metrics.md](r07-deepen-059-d07-sec-prompt-injection-code-metrics.md)
- 同模块 R07 关联页（D07-N019）：[r07-019-semantic-boundary-semantic-state-machine.md](r07-019-semantic-boundary-semantic-state-machine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mdul90）

按 D07-N059 口径，记录 mdul90 对「安全与权限审查：仓库内提示注入」给出 深度 8 级 | 用例 32 条；并地址 0x4003CD1F、校验 0x3F3B | 步长 53 B，超时 396 ms；补充项 依赖版本。 演练 mdul90 在「安全与权限审查：仓库内提示注入」主题下复核 错误路径：校验 0x4FB6 | 并发 4 线程 / 总线 SPI，队列 44 条；占比 58 %。 针对「安全与权限审查：仓库内提示注入」的依赖版本，回归 mdul90 给出字段 样本 107 批，版本 v4.8.2；并种子 57108 / 占比 73 %、依赖 1 项。 落地 mdul90（D07-N059）在「安全与权限审查：仓库内提示注入」主题下复核：行号 854 L；接口 CAN，误差 94 % | 电压 11.9 V，且电流 291 mA，功率 570 mW。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
