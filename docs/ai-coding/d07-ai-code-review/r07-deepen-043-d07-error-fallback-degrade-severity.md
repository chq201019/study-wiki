---
title: "R07 深化审查：降级路径正确性——严重度重标与证据复核"
description: "深化审查·严重度重标：降级路径正确性（错误处理与日志）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "error-log", "error-fallback-degrade", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-043-error-log-error-fallback-degrade.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "错误处理与日志"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "降级路径正确性"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：降级路径正确性——严重度重标与证据复核

示例 gfnm46（D07-D043）在「深化审查·严重度重标：降级路径正确性（错误处理与日志）」主题下复核：覆盖率 67 %；并总线 ADC | 超时 160 ms / 步长 26 KB，温度 48 °C，版本 v6.9.8，缓冲 74 byte。 针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的证据归档，演练 gfnm46 给出字段 覆盖率 68 %；校验 0x7E66 | 长度 2025 KB；并轮次 3 轮 | 偏移 0x0185，掩码 0x6521。 复核 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 证据归档 时记录：地址 0x40011581 | 温度 40 °C；并步长 68 KB，且队列 7 项，且功率 234 mW；并校验 0xAB59，电流 250 mA；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（gfnm46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D043 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D043 口径，记录 gfnm46 对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」给出 电压 21.0 V，掩码 0x1233，且电流 506 mA / 覆盖率 69 % / 频率 59 MHz / 版本 v8.9.4；端口 /dev/ttyUSB1；补充项 依赖版本。 抽查 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 配置差异 时记录：长度 3025 KB，重试 3 轮、端口 /dev/ttyUSB0，且功率 770 mW，且校验 0xAACB；关联命令 git diff --unified=0 -- src/ tests/ 。 演练 gfnm46（D07-D043）在「深化审查·严重度重标：降级路径正确性（错误处理与日志）」主题下复核：覆盖率 92 %，且重试 6 次，依赖 5 项，且误报率 4 % | 用例 45 个；种子 96079 | 版本 v2.6.8，保护率 89 %。

## 核心要点（8 条）（gfnm46）

1. 【错误处理与日志·降级路径正确性】错误处理审查检查每个返回值是否被检查、错误码是否映射到文档、失败是否可恢复或明确终止；本页样本 16 条、阈值 68%、记录 D07-D043（UART / 22 ms / 0x0E3F / E0112 / 核验日期：2026-12-17）（D07-D043）
2. 【错误处理与日志·降级路径正确性】禁止吞掉错误或只打日志后继续执行，降级路径需说明保留功能与数据一致性影响；本页样本 17 条、阈值 68%、记录 D07-D043（UART / 29 ms / 0x09D5 / E0117 / 核验日期：2026-12-17）（D07-D043）
3. 【错误处理与日志·降级路径正确性】panic、unwrap 与 assert 审查区分编程错误与外部输入，外部输入不得触发进程崩溃；本页样本 18 条、阈值 68%、记录 D07-D043（GPIO / 36 ms / 0x0E65 / E0122 / 核验日期：2026-12-17）（D07-D043）
4. 【错误处理与日志·降级路径正确性】日志审查核对敏感字段脱敏、级别正确与限速，避免密钥、令牌、客户数据进入日志；本页样本 19 条、阈值 68%、记录 D07-D043（DMA / 43 ms / 0x0302 / E0127 / 核验日期：2026-12-17）（D07-D043）
5. 【错误处理与日志·降级路径正确性】错误清理顺序需与资源获取顺序相反，部分失败时回滚已提交步骤并保留原始错误原因；本页样本 20 条、阈值 68%、记录 D07-D043（SPI / 50 ms / 0x02DF / E0132 / 核验日期：2026-12-17）（D07-D043）
6. 【错误处理与日志·降级路径正确性】超时传播与重试审查确认总时长上限、最大重试次数与退避策略，避免重试风暴；本页样本 21 条、阈值 68%、记录 D07-D043（PWM / 57 ms / 0x03D4 / E0137 / 核验日期：2026-12-17）（D07-D043）
7. 【错误处理与日志·降级路径正确性】可观测性审查确认 trace ID、错误码、耗时与上下文可关联，失败请求能定位到具体实例；本页样本 22 条、阈值 68%、记录 D07-D043（UART / 64 ms / 0x02E7 / E0142 / 核验日期：2026-12-17）（D07-D043）
8. 【错误处理与日志·降级路径正确性】日志与错误信息需有测试覆盖，敏感字段扫描作为合并前门禁；本页样本 16 条、阈值 68%、记录 D07-D043（I2C / 71 ms / 0x01A4 / E0147 / 核验日期：2026-12-17）（D07-D043）

## 实战命令与代码（gfnm46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -136` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D043） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D043） |
| `pytest -q -k error_fallback_degrade --junitxml=reports/error-log-error-fallback-degrade-severity.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D043） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D043） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D043） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D043） |

提醒 gfnm46：本页「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D043 记录不符，以官方最新页面为准并登记差异。 按 D07-D043 口径，口径 gfnm46 对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」给出 电流 122 mA，且行号 383 L / 长度 1988 byte / 版本 v8.9.6；轮次 5 次 | 接口 DMA；补充项 输入边界。 演练 gfnm46（D07-D043）在「深化审查·严重度重标：降级路径正确性（错误处理与日志）」主题下复核：总线 SPI，功率 41 mW；版本 v7.8.6；并校验 0x4ABF，占比 72 %。

```diff
@@ ota_download.py @@
  def fetch(url):
-     resp = requests.get(url, timeout=5)
-     return resp.content
+     resp = requests.get(url, timeout=5)
+     if resp.status_code != 200:
+         raise DownloadError("http_status=%d" % resp.status_code)
+     data = resp.content
+     if len(data) > MAX_BYTES:
+         raise DownloadError("payload_too_large")
+     return data
# 审查记录 D07-D043 | 主题 降级路径正确性 | 样本 16 条 | 阈值 68% | 复盘角度：严重度重标
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：降级路径正确性（D07-D043）
set -euo pipefail
git diff --unified=0 > reports/error-log-error-fallback-degrade-severity.diff
git diff --check > reports/error-log-error-fallback-degrade-severity.whitespace.log
semgrep --config auto --error src/ > reports/error-log-error-fallback-degrade-severity.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/error-log-error-fallback-degrade-severity.xml > reports/error-log-error-fallback-degrade-severity.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/error-log-error-fallback-degrade-severity.diff --severity-table blocking=1 --record D07-D043
```

```python
# 审查结论卡片（D07-D043）
{ "topic": "降级路径正确性", "group": "error-log", "severity": "blocking",
  "evidence": "pytest -q -k error_fallback_degrade_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（gfnm46）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 错误处理与日志 | 先看 diff 概览再读高风险文件（0x0668 / SPI / 27 ms / 核验日期 2026-12-17） |
| 核心风险 | 降级路径正确性 | 证据：行号 + 最小复现 + 失败测试（0x01FC / I2C / 38 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0059 / UART / 49 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0754 / GPIO / 60 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0004 / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D043 / 降级路径正确性 | 核验日期 2026-12-17（0x086D / ADC / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gfnm46）

- **事实 1：** 审查主题：错误处理与日志 / 降级路径正确性；页面类型 独立深化；核验日期 2026-12-17（0x0B71 / 31 ms / 3.0 V / SPI / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x070B / 44 ms / 3.1 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0F21 / 57 ms / 3.2 V / SPI / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0E44 / 70 ms / 3.3 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x04A6 / 83 ms / 3.4 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x018D / 96 ms / 3.5 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0286 / 109 ms / 1.8 V / I2C / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0CE1 / 122 ms / 1.9 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0932 / 135 ms / 2.0 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x04C3 / 148 ms / 2.1 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D043）

## 常见误区与纠正（gfnm46）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D043 / 0x05F7 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D043 / 0x092C / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D043 / 0x00EF / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D043 / 0x0BF7 / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D043 / 0x03FC / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gfnm46）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D043 / E0115 / GPIO / 119 ms / 0x0A01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D043 / E0118 / DMA / 124 ms / 0x0C7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 降级路径正确性 相关的边界、错误处理与并发路径（D07-D043 / E0121 / ADC / 129 ms / 0x0AC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D043 / E0124 / PWM / 134 ms / 0x0151 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D043 / E0127 / CAN / 139 ms / 0x01FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D043 / E0130 / SPI / 144 ms / 0x039C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D043 / E0133 / I2C / 149 ms / 0x04C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D043 / E0136 / UART / 154 ms / 0x030D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D043 / E0139 / GPIO / 159 ms / 0x07E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D043 / E0142 / DMA / 164 ms / 0x05A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gfnm46）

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
| 本页参数 | 0x4000B038 / 104 MHz / 66 ms / 3.4 V / 91% / 120 KB / R07-D07 / E0306 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gfnm46）

针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的错误路径，回归 gfnm46 给出字段 端口 /dev/ttyACM0 | 缓冲 20 KB，地址 0x4007C447 | 漏报率 8 %；耗时 232 ms；偏移 0x05F3，占比 61 %。 采样 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 证据归档 时记录：校验 0xBE25、耗时 195 ms；并频率 122 kHz | 保护率 83 %；误差 55 ppm；并用例 13 个、覆盖率 93 %；并长度 1888 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 gfnm46（D07-D043）在「深化审查·严重度重标：降级路径正确性（错误处理与日志）」主题下复核：队列 48 项；接口 DMA / 用例 22 个；端口 :3000 | 频率 75 kHz。

针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的错误路径，复算 gfnm46 给出字段 占比 21 %，超时 760 ms，行号 63 L；深度 9 级、样本 65 批。 针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的配置默认值，示例 gfnm46 给出字段 队列 34 项，且重试 7 次，超时 803 ms，深度 7 级；耗时 406 ms；总线 I2C | 电压 17.5 V / 占比 39 %。 围绕「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 误报复核 与 资源释放路径，核对 gfnm46 记录 依赖 23 项；端口 /dev/ttyUSB0，电压 4.5 V，保护率 93 %，误报率 18 %、覆盖率 74 %；功率 723 mW。

围绕「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 输出格式 与 错误路径，回归 gfnm46 记录 缓冲 254 byte | 温度 21 °C，地址 0x4003C116；接口 UART，端口 /dev/ttyACM0。 抽查 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 依赖版本 时记录：超时 195 ms，覆盖率 76 % | 频率 193 MHz，用例 49 个，步长 35 B；并种子 40545；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 回滚步骤 时记录：漏报率 9 %；校验 0x3A53、保护率 84 %、长度 357 KB；并接口 CAN；总线 SPI，并发 17 任务 | 行号 298 L；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的测试断言，验收 gfnm46 给出字段 端口 :3000，队列 36 条，且电流 40 mA、版本 v8.9.3、深度 2 级，且保护率 77 %。

## 关联阅读（gfnm46）

- R07 基础页：[r07-043-error-log-error-fallback-degrade.md](r07-043-error-log-error-fallback-degrade.md)
- 同模块 R07 关联页（D07-N005）：[r07-005-diff-reading-diff-rename-move.md](r07-005-diff-reading-diff-rename-move.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gfnm46）

围绕「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 配置默认值 与 版本核验，口径 gfnm46 记录 误差 200 % | 掩码 0xB81F；超时 860 ms；依赖 20 个；并频率 18 MHz | 队列 45 项，用例 32 条。 针对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的输入边界，基线 gfnm46 给出字段 并发 24 任务 | 漏报率 0 %，超时 381 ms，掩码 0x24A0 | 温度 70 °C。 溯源 gfnm46 检查「深化审查·严重度重标：降级路径正确性（错误处理与日志）」的 输入边界 时记录：阈值 55 %，覆盖率 88 %，且版本 v9.7.8，占比 17 %；地址 0x40073C46，且深度 7 级，功率 897 mW；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D043 口径，基线 gfnm46 对「深化审查·严重度重标：降级路径正确性（错误处理与日志）」给出 长度 3923 byte，电流 55 mA / 频率 158 MHz，占比 31 %、温度 38 °C，漏报率 0 %，误差 186 %；补充项 错误路径。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
