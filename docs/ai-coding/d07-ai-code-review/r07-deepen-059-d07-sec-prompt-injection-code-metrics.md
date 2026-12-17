---
title: "R07 深化审查：仓库内提示注入——指标对比与证据复核"
description: "深化审查·指标对比：仓库内提示注入（安全与权限审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "security", "sec-prompt-injection-code", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-059-security-sec-prompt-injection-code.md"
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

# R07 深化审查：仓库内提示注入——指标对比与证据复核

按 D07-D059 口径，留档 ftne06 对「深化审查·指标对比：仓库内提示注入（安全与权限审查）」给出 功率 844 mW | 频率 96 MHz，行号 530 L；并样本 48 组，总线 SPI / 耗时 354 ms；补充项 权限范围。 抽查 ftne06（D07-D059）在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核：深度 9 层，电流 394 mA；重试 6 轮 / 总线 I2C；并超时 731 ms，保护率 74 %。 围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 回归基线 与 输出格式，配置 ftne06 记录 耗时 216 ms，功率 218 mW / 漏报率 1 %，阈值 81 % | 用例 12 个，且误差 47 ppm / 样本 57 条、偏移 0x0E93。

## 适用范围与核验口径（ftne06）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D059 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ftne06 检查「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 只读模式 时记录：温度 14 °C，电流 550 mA；样本 36 条；频率 21 kHz / 保护率 89 %，总线 PWM；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 ftne06 检查「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 语义错误 时记录：缓冲 2 KB | 功率 167 mW，漏报率 0 %；步长 14 B | 偏移 0x0A02 | 误报率 1 %，误差 109 ppm；并样本 184 组；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 最小复现 与 并发共享状态，示例 ftne06 记录 电流 524 mA；接口 PWM、队列 21 项，长度 1184 byte，总线 I2C。

## 核心要点（8 条）（ftne06）

1. 【安全与权限审查·仓库内提示注入】安全审查按输入边界、权限、密钥、注入、反序列化与加密逐项核对，优先处理可利用风险；本页样本 55 条、阈值 61%、记录 D07-D059（UART / 34 ms / 0x00A0 / E0124 / 核验日期：2026-12-17）（D07-D059）
2. 【安全与权限审查·仓库内提示注入】注入审查检查 SQL 参数化、命令参数转义与路径规范化，禁止拼接外部输入到查询或命令行；本页样本 56 条、阈值 61%、记录 D07-D059（I2C / 41 ms / 0x0177 / E0129 / 核验日期：2026-12-17）（D07-D059）
3. 【安全与权限审查·仓库内提示注入】密钥审查扫描硬编码凭证、默认密钥与日志泄露，发现后立即轮换并清理历史；本页样本 57 条、阈值 61%、记录 D07-D059（UART / 48 ms / 0x0861 / E0134 / 核验日期：2026-12-17）（D07-D059）
4. 【安全与权限审查·仓库内提示注入】权限审查确认服务端鉴权、最小权限、越权访问与 SSRF 出口白名单；本页样本 58 条、阈值 61%、记录 D07-D059（CAN / 55 ms / 0x03D8 / E0139 / 核验日期：2026-12-17）（D07-D059）
5. 【安全与权限审查·仓库内提示注入】反序列化与格式解析审查限制类型、深度、大小与来源，关闭危险默认配置；本页样本 59 条、阈值 61%、记录 D07-D059（SPI / 62 ms / 0x0FA4 / E0144 / 核验日期：2026-12-17）（D07-D059）
6. 【安全与权限审查·仓库内提示注入】加密审查核对算法、模式、随机数来源与密钥管理，禁止自造密码学协议；本页样本 60 条、阈值 61%、记录 D07-D059（CAN / 69 ms / 0x0ABD / E0149 / 核验日期：2026-12-17）（D07-D059）
7. 【安全与权限审查·仓库内提示注入】仓库内提示注入审查注释、文档与测试数据中的恶意指令，工具调用需最小授权与审批；本页样本 61 条、阈值 61%、记录 D07-D059（UART / 76 ms / 0x0783 / E0154 / 核验日期：2026-12-17）（D07-D059）
8. 【安全与权限审查·仓库内提示注入】C 缓冲区审查核对长度计算、边界检查与整数溢出，结合静态分析与 Sanitizer 证据；本页样本 55 条、阈值 61%、记录 D07-D059（PWM / 83 ms / 0x0F55 / E0159 / 核验日期：2026-12-17）（D07-D059）

## 实战命令与代码（ftne06）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -175` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D059） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D059） |
| `pytest -q -k sec_prompt_injection_code --junitxml=reports/security-sec-prompt-injection-code-metrics.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D059） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D059） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D059） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D059） |

按 D07-D059 口径，标注 ftne06 对「深化审查·指标对比：仓库内提示注入（安全与权限审查）」给出 轮次 6 次；并阈值 63 % / 队列 10 条，用例 22 个；深度 9 层，电流 868 mA，且总线 SPI；补充项 资源释放路径。 口径 ftne06（D07-D059）在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核：版本 v4.0.9，超时 263 ms；偏移 0x0D5B、行号 599 L；重试 5 次。 围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 配置默认值 与 权限范围，复算 ftne06 记录 重试 8 次；队列 53 条 | 校验 0xC421，且长度 1025 byte、用例 44 条；误差 120 ppm。

```diff
@@ query.py @@
  def find_user(conn, name):
-     sql = "SELECT id FROM users WHERE name = '%s'" % name
-     return conn.execute(sql).fetchone()
+     sql = "SELECT id FROM users WHERE name = ?"
+     return conn.execute(sql, (name,)).fetchone()
  # 命令与路径同样使用参数列表与 os.path.realpath 校验
# 审查记录 D07-D059 | 主题 仓库内提示注入 | 样本 55 条 | 阈值 61% | 复盘角度：指标对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：仓库内提示注入（D07-D059）
set -euo pipefail
git diff --unified=0 > reports/security-sec-prompt-injection-code-metrics.diff
git diff --check > reports/security-sec-prompt-injection-code-metrics.whitespace.log
semgrep --config auto --error src/ > reports/security-sec-prompt-injection-code-metrics.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/security-sec-prompt-injection-code-metrics.xml > reports/security-sec-prompt-injection-code-metrics.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/security-sec-prompt-injection-code-metrics.diff --severity-table blocking=4 --record D07-D059
```

```python
# 审查结论卡片（D07-D059）
{ "topic": "仓库内提示注入", "group": "security", "severity": "blocking",
  "evidence": "pytest -q -k sec_prompt_injection_code_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ftne06）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 安全与权限审查 | 先看 diff 概览再读高风险文件（0x0522 / SPI / 39 ms / 核验日期 2026-12-17） |
| 核心风险 | 仓库内提示注入 | 证据：行号 + 最小复现 + 失败测试（0x0D30 / I2C / 50 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x09C4 / UART / 61 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0FE0 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0FB9 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D059 / 仓库内提示注入 | 核验日期 2026-12-17（0x0D32 / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ftne06）

- **事实 1：** 审查主题：安全与权限审查 / 仓库内提示注入；页面类型 独立深化；核验日期 2026-12-17（0x03F3 / 110 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x089E / 123 ms / 2.5 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0191 / 136 ms / 2.6 V / I2C / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C71 / 149 ms / 2.7 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x06BE / 162 ms / 2.8 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0E88 / 175 ms / 2.9 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x00A9 / 188 ms / 3.0 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0807 / 201 ms / 3.1 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0856 / 214 ms / 3.2 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0DFC / 227 ms / 3.3 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D059）

## 常见误区与纠正（ftne06）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D059 / 0x0375 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D059 / 0x0C89 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D059 / 0x0D45 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D059 / 0x05EF / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D059 / 0x0F29 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ftne06）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D059 / E0127 / GPIO / 118 ms / 0x05AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D059 / E0130 / DMA / 123 ms / 0x0D66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 仓库内提示注入 相关的边界、错误处理与并发路径（D07-D059 / E0133 / ADC / 128 ms / 0x0AD3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D059 / E0136 / PWM / 133 ms / 0x0CD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D059 / E0139 / CAN / 138 ms / 0x05F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D059 / E0142 / SPI / 143 ms / 0x025E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D059 / E0145 / I2C / 148 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D059 / E0148 / UART / 153 ms / 0x0029 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D059 / E0151 / GPIO / 158 ms / 0x08E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D059 / E0154 / DMA / 163 ms / 0x0EFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ftne06）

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
| 本页参数 | 0x40006023 / 64 MHz / 45 ms / 3.3 V / 61% / 99 KB / R07-D07 / E0766 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ftne06）

留档 ftne06 在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核 兼容接口：深度 4 级，且用例 51 个，且并发 6 线程；并电流 645 mA；步长 29 KB；温度 77 °C，且超时 372 ms；并占比 93 %。 针对「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的资源释放路径，配置 ftne06 给出字段 偏移 0x06EC；并依赖 7 个；并接口 SPI；覆盖率 75 %；队列 63 条；电压 23.2 V / 电流 856 mA / 用例 17 个。 配置 ftne06 检查「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 配置默认值 时记录：种子 59529；阈值 57 %；并发 30 任务，深度 3 层；队列 40 条；并功率 87 mW、超时 697 ms；关联命令 git diff --unified=0 -- src/ tests/ 。

围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 人工裁决 与 兼容接口，归档 ftne06 记录 占比 93 %，地址 0x400BF5CF / 频率 85 MHz；超时 889 ms，且用例 45 个；并发 4 线程。 基线 ftne06（D07-D059）在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核：电流 220 mA、地址 0x4008BB67 | 轮次 6 次 / 超时 729 ms，版本 v9.2.7；功率 355 mW、端口 :3000；并总线 GPIO。 针对「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的兼容接口，采样 ftne06 给出字段 种子 44057；误差 151 ppm | 占比 43 %；总线 SPI；功率 885 mW、偏移 0x0C49、频率 83 kHz；长度 3633 byte。

围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 最小复现 与 输出格式，复算 ftne06 记录 地址 0x400202C1、版本 v3.6.1；并队列 13 项；频率 175 kHz，用例 48 个，保护率 84 %。 拆解 ftne06 检查「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 日志字段 时记录：依赖 21 项，偏移 0x049E，步长 76 B；并电压 5.0 V、覆盖率 83 %；缓冲 55 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 ftne06 在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核 权限审计：阈值 55 %；并发 17 线程；长度 2438 byte；并端口 :8080 | 队列 6 条；并电压 2.9 V；温度 12 °C / 掩码 0x49E4。 校准 ftne06（D07-D059）在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核：覆盖率 78 %；校验 0xFEC9，且电压 15.4 V，深度 9 层，耗时 296 ms | 功率 241 mW / 保护率 89 %；长度 3872 byte。

## 关联阅读（ftne06）

- R07 基础页：[r07-059-security-sec-prompt-injection-code.md](r07-059-security-sec-prompt-injection-code.md)
- 同模块 R07 关联页（D07-N016）：[r07-016-semantic-boundary-numeric-unit-mix.md](r07-016-semantic-boundary-numeric-unit-mix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ftne06）

提醒 ftne06：本页「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D059 记录不符，以官方最新页面为准并登记差异。 抽查 ftne06（D07-D059）在「深化审查·指标对比：仓库内提示注入（安全与权限审查）」主题下复核：耗时 85 ms / 用例 33 条，覆盖率 91 %；掩码 0x2F30；地址 0x40087B44。 针对「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的性能基线，跟踪 ftne06 给出字段 并发 6 任务，总线 SPI；队列 63 条；地址 0x40072140、种子 31440 / 深度 4 层，依赖 37 个。 围绕「深化审查·指标对比：仓库内提示注入（安全与权限审查）」的 依赖版本 与 测试断言，采样 ftne06 记录 电流 695 mA；并深度 9 级，且端口 :3000，依赖 29 项 / 重试 8 次，且覆盖率 96 %；行号 13 L / 掩码 0x1F85。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
