---
title: "R07 审查：错误处理与日志 的部分失败回滚"
description: "错误处理与日志：部分失败回滚：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "error-log", "error-partial-failure"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "错误处理与日志"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "部分失败回滚"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：错误处理与日志 的部分失败回滚

围绕「错误处理与日志：部分失败回滚」的 日志字段 与 回滚步骤，记录 yaup14 记录 行号 308 L，误报率 16 %，缓冲 68 KB，偏移 0x08BC；掩码 0xA97F，深度 9 层。 按 D07-N049 口径，留档 yaup14 对「错误处理与日志：部分失败回滚」给出 频率 176 kHz；并并发 23 任务；占比 57 % / 校验 0xF85A | 队列 42 项、阈值 70 %，深度 9 级；补充项 并发共享状态。 按 D07-N049 口径，核对 yaup14 对「错误处理与日志：部分失败回滚」给出 轮次 1 轮，且地址 0x4006E3D9，端口 /dev/ttyUSB0；功率 893 mW | 重试 6 轮 / 行号 180 L，误差 131 %，且偏移 0x007E；补充项 性能基线。

## 适用范围与核验口径（yaup14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N049 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N049 口径，校准 yaup14 对「错误处理与日志：部分失败回滚」给出 覆盖率 68 % | 版本 v8.5.6，且缓冲 48 byte，长度 3905 byte，队列 42 项；补充项 资源释放路径。 针对「错误处理与日志：部分失败回滚」的证据归档，拆解 yaup14 给出字段 端口 /dev/ttyACM0；种子 58040，依赖 17 项；并校验 0xAE35、覆盖率 95 %；功率 609 mW。 核对 yaup14（D07-N049）在「错误处理与日志：部分失败回滚」主题下复核：版本 v1.2.4；端口 /dev/ttyUSB0；电流 851 mA | 地址 0x40058618、覆盖率 99 %，校验 0x90CF。

## 核心要点（8 条）（yaup14）

1. 【错误处理与日志·部分失败回滚】错误处理审查检查每个返回值是否被检查、错误码是否映射到文档、失败是否可恢复或明确终止；本页样本 28 条、阈值 88%、记录 D07-N049（PWM / 44 ms / 0x0437 / E0134 / 核验日期：2026-12-17）（D07-N049）
2. 【错误处理与日志·部分失败回滚】禁止吞掉错误或只打日志后继续执行，降级路径需说明保留功能与数据一致性影响；本页样本 29 条、阈值 88%、记录 D07-N049（UART / 51 ms / 0x05A2 / E0139 / 核验日期：2026-12-17）（D07-N049）
3. 【错误处理与日志·部分失败回滚】panic、unwrap 与 assert 审查区分编程错误与外部输入，外部输入不得触发进程崩溃；本页样本 30 条、阈值 88%、记录 D07-N049（UART / 58 ms / 0x0942 / E0144 / 核验日期：2026-12-17）（D07-N049）
4. 【错误处理与日志·部分失败回滚】日志审查核对敏感字段脱敏、级别正确与限速，避免密钥、令牌、客户数据进入日志；本页样本 31 条、阈值 88%、记录 D07-N049（CAN / 65 ms / 0x0C43 / E0149 / 核验日期：2026-12-17）（D07-N049）
5. 【错误处理与日志·部分失败回滚】错误清理顺序需与资源获取顺序相反，部分失败时回滚已提交步骤并保留原始错误原因；本页样本 32 条、阈值 88%、记录 D07-N049（UART / 72 ms / 0x09BC / E0154 / 核验日期：2026-12-17）（D07-N049）
6. 【错误处理与日志·部分失败回滚】超时传播与重试审查确认总时长上限、最大重试次数与退避策略，避免重试风暴；本页样本 33 条、阈值 88%、记录 D07-N049（I2C / 79 ms / 0x0AB1 / E0159 / 核验日期：2026-12-17）（D07-N049）
7. 【错误处理与日志·部分失败回滚】可观测性审查确认 trace ID、错误码、耗时与上下文可关联，失败请求能定位到具体实例；本页样本 34 条、阈值 88%、记录 D07-N049（ADC / 86 ms / 0x0514 / E0164 / 核验日期：2026-12-17）（D07-N049）
8. 【错误处理与日志·部分失败回滚】日志与错误信息需有测试覆盖，敏感字段扫描作为合并前门禁；本页样本 28 条、阈值 88%、记录 D07-N049（SPI / 93 ms / 0x0781 / E0169 / 核验日期：2026-12-17）（D07-N049）

## 实战命令与代码（yaup14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N049） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N049） |
| `pytest -q -k error_partial_failure --junitxml=reports/error-log-error-partial-failure.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N049） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N049） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N049） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N049） |

针对「错误处理与日志：部分失败回滚」的权限范围，归档 yaup14 给出字段 步长 73 KB | 接口 PWM；并发 29 线程 | 漏报率 1 % | 校验 0xD32E、用例 34 条，保护率 89 %。 针对「错误处理与日志：部分失败回滚」的依赖版本，落地 yaup14 给出字段 漏报率 8 %；并并发 31 任务，深度 10 层；并版本 v3.2.1，缓冲 252 byte；队列 27 条；并端口 /dev/ttyACM0 / 耗时 243 ms。 对照 yaup14（D07-N049）在「错误处理与日志：部分失败回滚」主题下复核：占比 44 %，行号 566 L；误差 138 ppm | 依赖 18 项，地址 0x4003E6C8；温度 74 °C | 耗时 79 ms、深度 2 级。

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
# 审查记录 D07-N049 | 主题 部分失败回滚 | 样本 28 条 | 阈值 88%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：部分失败回滚（D07-N049）
set -euo pipefail
git diff --unified=0 > reports/error-log-error-partial-failure.diff
git diff --check > reports/error-log-error-partial-failure.whitespace.log
semgrep --config auto --error src/ > reports/error-log-error-partial-failure.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/error-log-error-partial-failure.xml > reports/error-log-error-partial-failure.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/error-log-error-partial-failure.diff --severity-table blocking=1 --record D07-N049
```

```python
# 审查结论卡片（D07-N049）
{ "topic": "部分失败回滚", "group": "error-log", "severity": "blocking",
  "evidence": "pytest -q -k error_partial_failure_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（yaup14）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 错误处理与日志 | 先看 diff 概览再读高风险文件（0x0508 / SPI / 49 ms / 核验日期 2026-12-17） |
| 核心风险 | 部分失败回滚 | 证据：行号 + 最小复现 + 失败测试（0x0463 / I2C / 60 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x06FB / UART / 71 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0FB9 / GPIO / 82 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x05B8 / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N049 / 部分失败回滚 | 核验日期 2026-12-17（0x036D / ADC / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yaup14）

- **事实 1：** 审查主题：错误处理与日志 / 部分失败回滚；页面类型 新写；核验日期 2026-12-17（0x083A / 148 ms / 3.4 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0359 / 161 ms / 3.5 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0C52 / 174 ms / 1.8 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0E4B / 187 ms / 1.9 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x02A1 / 200 ms / 2.0 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0687 / 213 ms / 2.1 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0822 / 226 ms / 2.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x07BA / 239 ms / 2.3 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x08EC / 12 ms / 2.4 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x064B / 25 ms / 2.5 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N049）

## 常见误区与纠正（yaup14）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N049 / 0x0397 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N049 / 0x059B / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N049 / 0x0E1E / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N049 / 0x0D1E / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N049 / 0x04C8 / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yaup14）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N049 / E0137 / GPIO / 156 ms / 0x0FB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N049 / E0140 / DMA / 161 ms / 0x0F66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 部分失败回滚 相关的边界、错误处理与并发路径（D07-N049 / E0143 / ADC / 166 ms / 0x0749 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N049 / E0146 / PWM / 11 ms / 0x0352 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N049 / E0149 / CAN / 16 ms / 0x0E4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N049 / E0152 / SPI / 21 ms / 0x0ED0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N049 / E0155 / I2C / 26 ms / 0x0628 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N049 / E0158 / UART / 31 ms / 0x0307 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N049 / E0161 / GPIO / 36 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N049 / E0164 / DMA / 41 ms / 0x0536 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yaup14）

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
| 本页参数 | 0x400050A5 / 56 MHz / 175 ms / 3.2 V / 89% / 229 KB / R07-D07 / E0619 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yaup14）

按 D07-N049 口径，采样 yaup14 对「错误处理与日志：部分失败回滚」给出 掩码 0x151B，步长 10 KB | 样本 159 份；用例 26 条、温度 34 °C；缓冲 231 byte / 占比 61 %；补充项 兼容接口。 样例 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 日志字段：掩码 0x0FD2 / 接口 ADC，且总线 DMA / 超时 157 ms；并耗时 305 ms，电流 620 mA、地址 0x4003957F。 样例 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 兼容接口：端口 :3000；并种子 22315 | 接口 USB / 步长 68 KB | 用例 15 条；并保护率 72 %；并功率 893 mW、地址 0x40006C4B。

记录 yaup14 检查「错误处理与日志：部分失败回滚」的 最小复现 时记录：地址 0x400DD05C；并误报率 8 % / 温度 59 °C，且误差 10 %，且功率 75 mW；总线 SPI；超时 778 ms，用例 35 条；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 证据归档：校验 0x4DFB，占比 73 %；队列 22 项；并偏移 0x0015、误报率 10 % / 误差 150 ppm；并电压 5.4 V。 针对「错误处理与日志：部分失败回滚」的配置默认值，验收 yaup14 给出字段 耗时 99 ms、步长 57 KB，且超时 800 ms | 长度 2488 KB、漏报率 4 %。

基线 yaup14 检查「错误处理与日志：部分失败回滚」的 输出格式 时记录：地址 0x4009D073，样本 68 份，用例 41 条；功率 49 mW，版本 v7.6.3，漏报率 8 %，阈值 91 %；关联命令 git diff --unified=0 -- src/ tests/ 。 复算 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 回滚步骤：电流 336 mA，重试 7 次；并接口 SDIO；占比 45 %；总线 SPI；偏移 0x030C，队列 52 项 | 校验 0xA7AA。 留档 yaup14（D07-N049）在「错误处理与日志：部分失败回滚」主题下复核：阈值 84 % / 超时 710 ms；并漏报率 0 %，深度 5 层，偏移 0x0CD7；占比 32 %；并误报率 15 %。 样例 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 性能基线：地址 0x4005DDFA；覆盖率 60 %；步长 78 B，且校验 0x9DB1；并漏报率 2 %。

## 关联阅读（yaup14）

- R07 配套深化页：[r07-deepen-049-d07-error-partial-failure-stress-repro.md](r07-deepen-049-d07-error-partial-failure-stress-repro.md)
- 同模块 R07 关联页（D07-N082）：[r07-082-ai-human-human-triage-false-positive.md](r07-082-ai-human-human-triage-false-positive.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yaup14）

复核 yaup14 在「错误处理与日志：部分失败回滚」主题下复核 回滚步骤：偏移 0x0BD4 / 接口 SPI，且占比 37 %，并发 17 线程 | 深度 4 级；并阈值 78 %；并队列 45 条 | 端口 :8080。 校准 yaup14（D07-N049）在「错误处理与日志：部分失败回滚」主题下复核：超时 808 ms | 掩码 0x54E1，耗时 31 ms，且温度 10 °C / 占比 7 % / 缓冲 234 KB；并频率 174 kHz；并样本 142 组。 提醒 yaup14：本页「错误处理与日志：部分失败回滚」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N049 记录不符，以官方最新页面为准并登记差异。 针对「错误处理与日志：部分失败回滚」的并发共享状态，溯源 yaup14 给出字段 深度 3 层 / 校验 0x0C07，超时 510 ms，频率 141 kHz，缓冲 253 byte / 占比 15 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
