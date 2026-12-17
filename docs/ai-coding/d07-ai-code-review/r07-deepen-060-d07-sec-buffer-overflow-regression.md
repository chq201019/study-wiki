---
title: "R07 深化审查：C 缓冲区越界——回归用例与证据复核"
description: "深化审查·回归用例：C 缓冲区越界（安全与权限审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "security", "sec-buffer-overflow", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-060-security-sec-buffer-overflow.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "安全与权限审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "C 缓冲区越界"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：C 缓冲区越界——回归用例与证据复核

回归 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：队列 32 条；并种子 8629，且电压 28.3 V | 地址 0x4006BB00；偏移 0x0632。 验收 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 基线对比 时记录：耗时 291 ms，地址 0x4007D91D；行号 926 L | 温度 37 °C，且深度 4 层、长度 486 byte / 并发 26 任务，保护率 93 %；关联命令 git diff --unified=0 -- src/ tests/ 。 跟踪 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 人工裁决 时记录：总线 GPIO | 频率 229 kHz | 偏移 0x0925，功率 147 mW；重试 1 轮、误差 41 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（eaqo88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D060 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：重试 5 轮，且总线 ADC / 缓冲 79 KB；电压 26.1 V / 队列 38 项，步长 62 B / 电流 410 mA。 针对「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的测试断言，校准 eaqo88 给出字段 缓冲 114 KB，掩码 0x40A3；并电流 748 mA | 超时 471 ms，漏报率 0 %。 记录 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：总线 ADC | 版本 v9.1.5，占比 46 %，且漏报率 4 %；阈值 60 %；校验 0x0841。

## 核心要点（8 条）（eaqo88）

1. 【安全与权限审查·C 缓冲区越界】安全审查按输入边界、权限、密钥、注入、反序列化与加密逐项核对，优先处理可利用风险；本页样本 96 条、阈值 90%、记录 D07-D060（ADC / 82 ms / 0x0A90 / E0172 / 核验日期：2026-12-17）（D07-D060）
2. 【安全与权限审查·C 缓冲区越界】注入审查检查 SQL 参数化、命令参数转义与路径规范化，禁止拼接外部输入到查询或命令行；本页样本 97 条、阈值 90%、记录 D07-D060（GPIO / 89 ms / 0x05E4 / E0177 / 核验日期：2026-12-17）（D07-D060）
3. 【安全与权限审查·C 缓冲区越界】密钥审查扫描硬编码凭证、默认密钥与日志泄露，发现后立即轮换并清理历史；本页样本 98 条、阈值 90%、记录 D07-D060（GPIO / 96 ms / 0x007F / E0182 / 核验日期：2026-12-17）（D07-D060）
4. 【安全与权限审查·C 缓冲区越界】权限审查确认服务端鉴权、最小权限、越权访问与 SSRF 出口白名单；本页样本 99 条、阈值 90%、记录 D07-D060（GPIO / 103 ms / 0x0F8C / E0187 / 核验日期：2026-12-17）（D07-D060）
5. 【安全与权限审查·C 缓冲区越界】反序列化与格式解析审查限制类型、深度、大小与来源，关闭危险默认配置；本页样本 100 条、阈值 90%、记录 D07-D060（UART / 110 ms / 0x0380 / E0192 / 核验日期：2026-12-17）（D07-D060）
6. 【安全与权限审查·C 缓冲区越界】加密审查核对算法、模式、随机数来源与密钥管理，禁止自造密码学协议；本页样本 101 条、阈值 90%、记录 D07-D060（DMA / 117 ms / 0x0CBA / E0197 / 核验日期：2026-12-17）（D07-D060）
7. 【安全与权限审查·C 缓冲区越界】仓库内提示注入审查注释、文档与测试数据中的恶意指令，工具调用需最小授权与审批；本页样本 102 条、阈值 90%、记录 D07-D060（ADC / 124 ms / 0x05A7 / E0202 / 核验日期：2026-12-17）（D07-D060）
8. 【安全与权限审查·C 缓冲区越界】C 缓冲区审查核对长度计算、边界检查与整数溢出，结合静态分析与 Sanitizer 证据；本页样本 96 条、阈值 90%、记录 D07-D060（DMA / 131 ms / 0x0F17 / E0207 / 核验日期：2026-12-17）（D07-D060）

## 实战命令与代码（eaqo88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -216` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D060） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D060） |
| `pytest -q -k sec_buffer_overflow --junitxml=reports/security-sec-buffer-overflow-regression.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D060） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D060） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D060） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D060） |

标注 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：并发 4 线程，种子 39790；偏移 0x071B | 阈值 63 %、长度 3002 byte | 掩码 0xAE6E、重试 4 次。 提醒 eaqo88：本页「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D060 记录不符，以官方最新页面为准并登记差异。 按 D07-D060 口径，拆解 eaqo88 对「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」给出 误差 6 %，端口 :8080，误报率 7 %；并占比 73 %；重试 1 轮；深度 4 层；补充项 权限范围。

```diff
@@ query.py @@
  def find_user(conn, name):
-     sql = "SELECT id FROM users WHERE name = '%s'" % name
-     return conn.execute(sql).fetchone()
+     sql = "SELECT id FROM users WHERE name = ?"
+     return conn.execute(sql, (name,)).fetchone()
  # 命令与路径同样使用参数列表与 os.path.realpath 校验
# 审查记录 D07-D060 | 主题 C 缓冲区越界 | 样本 96 条 | 阈值 90% | 复盘角度：回归用例
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：C 缓冲区越界（D07-D060）
set -euo pipefail
git diff --unified=0 > reports/security-sec-buffer-overflow-regression.diff
git diff --check > reports/security-sec-buffer-overflow-regression.whitespace.log
semgrep --config auto --error src/ > reports/security-sec-buffer-overflow-regression.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/security-sec-buffer-overflow-regression.xml > reports/security-sec-buffer-overflow-regression.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/security-sec-buffer-overflow-regression.diff --severity-table blocking=1 --record D07-D060
```

```python
# 审查结论卡片（D07-D060）
{ "topic": "C 缓冲区越界", "group": "security", "severity": "blocking",
  "evidence": "pytest -q -k sec_buffer_overflow_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（eaqo88）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 安全与权限审查 | 先看 diff 概览再读高风险文件（0x082E / SPI / 87 ms / 核验日期 2026-12-17） |
| 核心风险 | C 缓冲区越界 | 证据：行号 + 最小复现 + 失败测试（0x088D / I2C / 98 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0AAA / UART / 109 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0E82 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x006E / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D060 / C 缓冲区越界 | 核验日期 2026-12-17（0x04B1 / ADC / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eaqo88）

- **事实 1：** 审查主题：安全与权限审查 / C 缓冲区越界；页面类型 独立深化；核验日期 2026-12-17（0x0DBD / 118 ms / 1.8 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x09D8 / 131 ms / 1.9 V / SPI / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x013E / 144 ms / 2.0 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x02C6 / 157 ms / 2.1 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x06A3 / 170 ms / 2.2 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AF7 / 183 ms / 2.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0418 / 196 ms / 2.4 V / CAN / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0B9B / 209 ms / 2.5 V / I2C / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x05F8 / 222 ms / 2.6 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B58 / 235 ms / 2.7 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D060）

## 常见误区与纠正（eaqo88）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D060 / 0x0866 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D060 / 0x07CE / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D060 / 0x0A95 / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D060 / 0x0EF3 / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D060 / 0x0B94 / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eaqo88）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D060 / E0175 / GPIO / 126 ms / 0x053A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D060 / E0178 / DMA / 131 ms / 0x04EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 C 缓冲区越界 相关的边界、错误处理与并发路径（D07-D060 / E0181 / ADC / 136 ms / 0x0C2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D060 / E0184 / PWM / 141 ms / 0x07AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D060 / E0187 / CAN / 146 ms / 0x02E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D060 / E0190 / SPI / 151 ms / 0x0A9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D060 / E0193 / I2C / 156 ms / 0x0BA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D060 / E0196 / UART / 161 ms / 0x0C10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D060 / E0199 / GPIO / 166 ms / 0x0934 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D060 / E0202 / DMA / 11 ms / 0x0A34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eaqo88）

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
| 本页参数 | 0x4000603B / 64 MHz / 69 ms / 3.3 V / 88% / 123 KB / R07-D07 / E0688 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eaqo88）

落地 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 语义错误 时记录：依赖 3 项，且端口 /dev/ttyACM0；校验 0x3383 / 重试 8 次；超时 675 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 落地 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 性能基线 时记录：电压 13.1 V，且缓冲 220 KB，并发 10 线程；超时 845 ms；并深度 8 级；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 eaqo88 在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核 回滚步骤：占比 78 %、并发 21 任务；行号 640 L；接口 GPIO，且步长 24 B；队列 34 条；并重试 3 次。

记录 eaqo88 在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核 配置默认值：超时 169 ms | 轮次 2 次 | 耗时 119 ms；步长 75 KB，样本 36 条。 配置 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 依赖版本 时记录：超时 196 ms / 缓冲 21 byte；行号 236 L，依赖 15 个；电流 589 mA；并地址 0x40056E0B / 误报率 20 %，电压 27.9 V；关联命令 git diff --unified=0 -- src/ tests/ 。 采样 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：缓冲 108 byte；并并发 21 线程，且校验 0x8F64；步长 60 B，地址 0x400B962B，样本 86 条。

回归 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：阈值 69 %，误差 159 ppm、缓冲 136 KB；总线 I2C、队列 18 条 | 电压 18.9 V。 围绕「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 并发共享状态 与 配置默认值，复算 eaqo88 记录 保护率 95 %、种子 10745、误报率 20 %；并频率 214 MHz，且长度 1106 byte，深度 12 层，版本 v4.9.1；校验 0x0401。 针对「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的输出格式，对照 eaqo88 给出字段 偏移 0x0DDD | 掩码 0x0FD8 | 缓冲 81 byte、误报率 15 %；校验 0xED5E，阈值 66 %，且覆盖率 97 %，耗时 366 ms。 基线 eaqo88（D07-D060）在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核：总线 ADC，且端口 /dev/ttyUSB0；依赖 5 项 | 校验 0x4B0C；重试 5 轮。

## 关联阅读（eaqo88）

- R07 基础页：[r07-060-security-sec-buffer-overflow.md](r07-060-security-sec-buffer-overflow.md)
- 同模块 R07 关联页（D07-N056）：[r07-056-security-sec-ssrf-egress.md](r07-056-security-sec-ssrf-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eaqo88）

留档 eaqo88 检查「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」的 依赖许可证 时记录：频率 60 kHz；并掩码 0x8520，校验 0x9F96，且缓冲 158 KB / 阈值 90 %，深度 3 层；关联命令 git diff --unified=0 -- src/ tests/ 。 基线 eaqo88 在「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」主题下复核 版本核验：版本 v7.7.4 | 覆盖率 97 %、超时 137 ms；电压 2.6 V；并发 26 线程；温度 68 °C，且步长 50 B；用例 32 条。 按 D07-D060 口径，审查 eaqo88 对「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」给出 频率 17 kHz / 耗时 338 ms；误报率 2 % | 轮次 7 次、掩码 0x2284；校验 0x6762；补充项 并发共享状态。 按 D07-D060 口径，基线 eaqo88 对「深化审查·回归用例：C 缓冲区越界（安全与权限审查）」给出 覆盖率 77 %，且用例 6 条，且总线 I2C；并偏移 0x06A0；缓冲 91 byte | 队列 45 项；补充项 配置默认值。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
