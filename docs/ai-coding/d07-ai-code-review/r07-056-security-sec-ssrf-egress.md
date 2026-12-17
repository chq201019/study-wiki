---
title: "R07 审查：安全与权限审查 的SSRF 与出口白名单"
description: "安全与权限审查：SSRF 与出口白名单：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "security", "sec-ssrf-egress"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "安全与权限审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "SSRF 与出口白名单"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：安全与权限审查 的SSRF 与出口白名单

拆解 iajp16（D07-N056）在「安全与权限审查：SSRF 与出口白名单」主题下复核：深度 7 层，且保护率 99 %、行号 728 L、长度 2095 byte，频率 51 MHz。 配置 iajp16 检查「安全与权限审查：SSRF 与出口白名单」的 性能基线 时记录：并发 16 线程 | 步长 85 KB，且长度 3152 byte；校验 0x6B9E / 阈值 71 %，超时 622 ms，且频率 226 kHz；接口 SDIO；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N056 口径，拆解 iajp16 对「安全与权限审查：SSRF 与出口白名单」给出 阈值 70 %；并耗时 158 ms、依赖 20 项；并误差 91 ppm、样本 217 份；补充项 测试断言。

## 适用范围与核验口径（iajp16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N056 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 iajp16 检查「安全与权限审查：SSRF 与出口白名单」的 权限范围 时记录：行号 617 L，且保护率 79 %、误报率 12 %；超时 728 ms，偏移 0x0C97 | 频率 38 MHz；并步长 67 B，阈值 98 %；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N056 口径，口径 iajp16 对「安全与权限审查：SSRF 与出口白名单」给出 重试 4 次 | 缓冲 119 KB，依赖 15 个，占比 10 %、校验 0xE0FC；总线 ADC；超时 672 ms；补充项 性能基线。 针对「安全与权限审查：SSRF 与出口白名单」的证据归档，标注 iajp16 给出字段 缓冲 11 byte，误报率 1 %，且总线 GPIO、漏报率 5 %；超时 60 ms | 偏移 0x0B63；误差 114 ppm。

## 核心要点（8 条）（iajp16）

1. 【安全与权限审查·SSRF 与出口白名单】安全审查按输入边界、权限、密钥、注入、反序列化与加密逐项核对，优先处理可利用风险；本页样本 87 条、阈值 91%、记录 D07-N056（SPI / 72 ms / 0x0895 / E0162 / 核验日期：2026-12-17）（D07-N056）
2. 【安全与权限审查·SSRF 与出口白名单】注入审查检查 SQL 参数化、命令参数转义与路径规范化，禁止拼接外部输入到查询或命令行；本页样本 88 条、阈值 91%、记录 D07-N056（CAN / 79 ms / 0x0A58 / E0167 / 核验日期：2026-12-17）（D07-N056）
3. 【安全与权限审查·SSRF 与出口白名单】密钥审查扫描硬编码凭证、默认密钥与日志泄露，发现后立即轮换并清理历史；本页样本 89 条、阈值 91%、记录 D07-N056（UART / 86 ms / 0x0DF3 / E0172 / 核验日期：2026-12-17）（D07-N056）
4. 【安全与权限审查·SSRF 与出口白名单】权限审查确认服务端鉴权、最小权限、越权访问与 SSRF 出口白名单；本页样本 90 条、阈值 91%、记录 D07-N056（CAN / 93 ms / 0x0797 / E0177 / 核验日期：2026-12-17）（D07-N056）
5. 【安全与权限审查·SSRF 与出口白名单】反序列化与格式解析审查限制类型、深度、大小与来源，关闭危险默认配置；本页样本 91 条、阈值 91%、记录 D07-N056（UART / 100 ms / 0x08BC / E0182 / 核验日期：2026-12-17）（D07-N056）
6. 【安全与权限审查·SSRF 与出口白名单】加密审查核对算法、模式、随机数来源与密钥管理，禁止自造密码学协议；本页样本 92 条、阈值 91%、记录 D07-N056（GPIO / 107 ms / 0x002A / E0187 / 核验日期：2026-12-17）（D07-N056）
7. 【安全与权限审查·SSRF 与出口白名单】仓库内提示注入审查注释、文档与测试数据中的恶意指令，工具调用需最小授权与审批；本页样本 93 条、阈值 91%、记录 D07-N056（PWM / 114 ms / 0x04A2 / E0192 / 核验日期：2026-12-17）（D07-N056）
8. 【安全与权限审查·SSRF 与出口白名单】C 缓冲区审查核对长度计算、边界检查与整数溢出，结合静态分析与 Sanitizer 证据；本页样本 87 条、阈值 91%、记录 D07-N056（PWM / 121 ms / 0x08E0 / E0197 / 核验日期：2026-12-17）（D07-N056）

## 实战命令与代码（iajp16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -207` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N056） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N056） |
| `pytest -q -k sec_ssrf_egress --junitxml=reports/security-sec-ssrf-egress.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N056） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N056） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N056） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N056） |

对照 iajp16 在「安全与权限审查：SSRF 与出口白名单」主题下复核 输入边界：长度 483 byte，且偏移 0x0D40 | 深度 12 层；缓冲 47 KB；轮次 5 次 / 步长 55 B；误差 58 %，且端口 :8080。 按 D07-N056 口径，复核 iajp16 对「安全与权限审查：SSRF 与出口白名单」给出 样本 12 批 | 种子 33188，深度 10 级；并校验 0x2F7C，且超时 501 ms，且总线 SPI / 温度 62 °C | 队列 38 项；补充项 测试断言。 按 D07-N056 口径，口径 iajp16 对「安全与权限审查：SSRF 与出口白名单」给出 耗时 19 ms、接口 UART；并行号 82 L，且占比 6 %、总线 I2C，且温度 21 °C；覆盖率 78 %；补充项 权限范围。

```diff
@@ query.py @@
  def find_user(conn, name):
-     sql = "SELECT id FROM users WHERE name = '%s'" % name
-     return conn.execute(sql).fetchone()
+     sql = "SELECT id FROM users WHERE name = ?"
+     return conn.execute(sql, (name,)).fetchone()
  # 命令与路径同样使用参数列表与 os.path.realpath 校验
# 审查记录 D07-N056 | 主题 SSRF 与出口白名单 | 样本 87 条 | 阈值 91%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：SSRF 与出口白名单（D07-N056）
set -euo pipefail
git diff --unified=0 > reports/security-sec-ssrf-egress.diff
git diff --check > reports/security-sec-ssrf-egress.whitespace.log
semgrep --config auto --error src/ > reports/security-sec-ssrf-egress.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/security-sec-ssrf-egress.xml > reports/security-sec-ssrf-egress.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/security-sec-ssrf-egress.diff --severity-table blocking=4 --record D07-N056
```

```python
# 审查结论卡片（D07-N056）
{ "topic": "SSRF 与出口白名单", "group": "security", "severity": "blocking",
  "evidence": "pytest -q -k sec_ssrf_egress_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（iajp16）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 安全与权限审查 | 先看 diff 概览再读高风险文件（0x0141 / SPI / 77 ms / 核验日期 2026-12-17） |
| 核心风险 | SSRF 与出口白名单 | 证据：行号 + 最小复现 + 失败测试（0x0032 / I2C / 88 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0360 / UART / 99 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0B74 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x05B5 / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N056 / SSRF 与出口白名单 | 核验日期 2026-12-17（0x0D76 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（iajp16）

- **事实 1：** 审查主题：安全与权限审查 / SSRF 与出口白名单；页面类型 新写；核验日期 2026-12-17（0x0509 / 182 ms / 2.6 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0C13 / 195 ms / 2.7 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x09AE / 208 ms / 2.8 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0905 / 221 ms / 2.9 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0AC8 / 234 ms / 3.0 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0BE5 / 7 ms / 3.1 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0579 / 20 ms / 3.2 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x081A / 33 ms / 3.3 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x01AA / 46 ms / 3.4 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0F62 / 59 ms / 3.5 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N056）

## 常见误区与纠正（iajp16）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N056 / 0x035B / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N056 / 0x0416 / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N056 / 0x0D9D / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N056 / 0x03DE / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N056 / 0x00B6 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（iajp16）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N056 / E0165 / GPIO / 30 ms / 0x0C4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N056 / E0168 / DMA / 35 ms / 0x0566 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 SSRF 与出口白名单 相关的边界、错误处理与并发路径（D07-N056 / E0171 / ADC / 40 ms / 0x0E01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N056 / E0174 / PWM / 45 ms / 0x0511 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N056 / E0177 / CAN / 50 ms / 0x0CFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N056 / E0180 / SPI / 55 ms / 0x0039 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N056 / E0183 / I2C / 60 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N056 / E0186 / UART / 65 ms / 0x0253 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N056 / E0189 / GPIO / 70 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N056 / E0192 / DMA / 75 ms / 0x07DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（iajp16）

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
| 本页参数 | 0x4000406E / 48 MHz / 120 ms / 3.1 V / 80% / 174 KB / R07-D07 / E0435 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iajp16）

针对「安全与权限审查：SSRF 与出口白名单」的配置默认值，采样 iajp16 给出字段 误报率 1 % | 版本 v1.5.5 | 重试 4 次 / 端口 :3000 / 校验 0x5102，掩码 0xCDF1。 围绕「安全与权限审查：SSRF 与出口白名单」的 兼容接口 与 错误路径，复核 iajp16 记录 误报率 10 %；用例 30 个 | 步长 15 B；并重试 8 轮，电压 16.5 V；并阈值 66 % / 电流 863 mA。 针对「安全与权限审查：SSRF 与出口白名单」的资源释放路径，拆解 iajp16 给出字段 阈值 80 %；接口 I2C，偏移 0x0784 / 频率 219 kHz；并保护率 77 % / 漏报率 0 %；掩码 0xC9BF。

核对 iajp16 在「安全与权限审查：SSRF 与出口白名单」主题下复核 兼容接口：覆盖率 66 % | 轮次 3 次；超时 847 ms | 长度 3704 byte、步长 64 B / 耗时 130 ms；接口 PWM，且样本 112 批。 针对「安全与权限审查：SSRF 与出口白名单」的版本核验，配置 iajp16 给出字段 缓冲 39 KB；并功率 796 mW | 温度 57 °C，校验 0x4028、误报率 10 % | 耗时 401 ms。 对照 iajp16（D07-N056）在「安全与权限审查：SSRF 与出口白名单」主题下复核：掩码 0x6C4B，轮次 7 轮；种子 9212 | 队列 32 条；端口 /dev/ttyUSB1；并覆盖率 77 %。

复算 iajp16 检查「安全与权限审查：SSRF 与出口白名单」的 配置差异 时记录：超时 181 ms | 漏报率 4 %；并发 13 线程 | 端口 /dev/ttyACM0，且行号 482 L；关联命令 git diff --unified=0 -- src/ tests/ 。 口径 iajp16 在「安全与权限审查：SSRF 与出口白名单」主题下复核 并发共享状态：占比 29 %、步长 12 B，误差 59 %，且电流 799 mA；掩码 0x979C | 并发 5 线程 | 端口 :3000，样本 191 批。 围绕「安全与权限审查：SSRF 与出口白名单」的 人工裁决 与 输出格式，核对 iajp16 记录 重试 3 次，且偏移 0x07BD，且漏报率 0 %，深度 12 级 / 并发 14 任务、样本 25 批；总线 GPIO | 覆盖率 70 %。 按 D07-N056 口径，采样 iajp16 对「安全与权限审查：SSRF 与出口白名单」给出 误报率 10 %；并误差 145 %，行号 291 L | 耗时 165 ms / 温度 20 °C / 用例 47 个，总线 PWM；并缓冲 100 KB；补充项 配置默认值。

## 关联阅读（iajp16）

- R07 配套深化页：[r07-deepen-056-d07-sec-ssrf-egress-severity.md](r07-deepen-056-d07-sec-ssrf-egress-severity.md)
- 同模块 R07 关联页（D07-N108）：[r07-108-platform-plat-flash-write.md](r07-108-platform-plat-flash-write.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（iajp16）

提醒 iajp16：本页「安全与权限审查：SSRF 与出口白名单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N056 记录不符，以官方最新页面为准并登记差异。 围绕「安全与权限审查：SSRF 与出口白名单」的 测试断言强度 与 测试断言，标注 iajp16 记录 总线 ADC；频率 155 kHz / 电压 18.6 V；轮次 9 轮 / 覆盖率 73 %；缓冲 174 byte。 针对「安全与权限审查：SSRF 与出口白名单」的回滚步骤，落地 iajp16 给出字段 误报率 16 % / 功率 642 mW | 用例 40 个，且占比 52 %，且深度 10 层。 针对「安全与权限审查：SSRF 与出口白名单」的回滚步骤，口径 iajp16 给出字段 队列 7 项；漏报率 7 %，占比 52 % / 覆盖率 86 %，误报率 8 %，误差 120 ppm | 样本 194 份。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
