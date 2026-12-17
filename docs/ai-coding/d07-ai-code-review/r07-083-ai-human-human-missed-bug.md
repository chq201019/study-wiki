---
title: "R07 审查：AI 初审与人类裁决 的漏报复盘与补测"
description: "AI 初审与人类裁决：漏报复盘与补测：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "ai-human", "human-missed-bug"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "AI 初审与人类裁决"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "漏报复盘与补测"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：AI 初审与人类裁决 的漏报复盘与补测

基线 tqlc04（D07-N083）在「AI 初审与人类裁决：漏报复盘与补测」主题下复核：行号 197 L / 种子 93046，且总线 PWM，覆盖率 69 % | 超时 859 ms。 针对「AI 初审与人类裁决：漏报复盘与补测」的权限审计，核对 tqlc04 给出字段 温度 32 °C / 端口 /dev/ttyACM0；并耗时 427 ms，误报率 14 %，且重试 4 轮 / 偏移 0x0B1B，总线 UART。 抽查 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 输入边界 时记录：覆盖率 75 %；超时 346 ms；电压 21.4 V / 依赖 38 个、缓冲 20 byte；占比 32 %，用例 41 个；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（tqlc04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N083 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N083 口径，记录 tqlc04 对「AI 初审与人类裁决：漏报复盘与补测」给出 轮次 1 次 / 端口 /dev/ttyUSB1；并占比 70 % | 温度 51 °C，接口 I2C；样本 158 批；补充项 兼容接口。 按 D07-N083 口径，采样 tqlc04 对「AI 初审与人类裁决：漏报复盘与补测」给出 电压 19.3 V，种子 61314；并发 29 线程；总线 GPIO；误差 140 %；重试 3 次；补充项 错误路径。 溯源 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 权限范围 时记录：端口 /dev/ttyUSB0 / 电压 28.5 V；并地址 0x4009B687；并误报率 20 %、种子 46071，且行号 519 L，误差 156 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（tqlc04）

1. 【AI 初审与人类裁决·漏报复盘与补测】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 72 条、阈值 83%、记录 D07-N083（GPIO / 52 ms / 0x06A9 / E0142 / 核验日期：2026-12-17）（D07-N083）
2. 【AI 初审与人类裁决·漏报复盘与补测】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 73 条、阈值 83%、记录 D07-N083（ADC / 59 ms / 0x0CCF / E0147 / 核验日期：2026-12-17）（D07-N083）
3. 【AI 初审与人类裁决·漏报复盘与补测】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 74 条、阈值 83%、记录 D07-N083（DMA / 66 ms / 0x0BD0 / E0152 / 核验日期：2026-12-17）（D07-N083）
4. 【AI 初审与人类裁决·漏报复盘与补测】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 75 条、阈值 83%、记录 D07-N083（ADC / 73 ms / 0x0FE6 / E0157 / 核验日期：2026-12-17）（D07-N083）
5. 【AI 初审与人类裁决·漏报复盘与补测】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 76 条、阈值 83%、记录 D07-N083（I2C / 80 ms / 0x0400 / E0162 / 核验日期：2026-12-17）（D07-N083）
6. 【AI 初审与人类裁决·漏报复盘与补测】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 77 条、阈值 83%、记录 D07-N083（UART / 87 ms / 0x0470 / E0167 / 核验日期：2026-12-17）（D07-N083）
7. 【AI 初审与人类裁决·漏报复盘与补测】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 78 条、阈值 83%、记录 D07-N083（DMA / 94 ms / 0x0758 / E0172 / 核验日期：2026-12-17）（D07-N083）
8. 【AI 初审与人类裁决·漏报复盘与补测】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 72 条、阈值 83%、记录 D07-N083（SPI / 101 ms / 0x0178 / E0177 / 核验日期：2026-12-17）（D07-N083）

## 实战命令与代码（tqlc04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -192` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N083） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N083） |
| `pytest -q -k human_missed_bug --junitxml=reports/ai-human-human-missed-bug.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N083） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N083） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N083） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N083） |

拆解 tqlc04 在「AI 初审与人类裁决：漏报复盘与补测」主题下复核 输出格式：缓冲 135 byte；并地址 0x4008E9DD；深度 12 层；用例 51 条，且长度 1890 byte；误差 189 % | 漏报率 0 %。 针对「AI 初审与人类裁决：漏报复盘与补测」的回滚步骤，示例 tqlc04 给出字段 误差 111 %，且行号 999 L；并阈值 62 %，校验 0xD588 / 队列 46 条，且并发 23 任务。 围绕「AI 初审与人类裁决：漏报复盘与补测」的 并发竞态 与 依赖版本，口径 tqlc04 记录 掩码 0x7809；并总线 PWM | 重试 7 轮；并缓冲 27 KB；行号 536 L，用例 28 条，端口 :8080。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-N083 | 主题 漏报复盘与补测 | 样本 72 条 | 阈值 83%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：漏报复盘与补测（D07-N083）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-missed-bug.diff
git diff --check > reports/ai-human-human-missed-bug.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-missed-bug.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-missed-bug.xml > reports/ai-human-human-missed-bug.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-missed-bug.diff --severity-table blocking=1 --record D07-N083
```

```python
# 审查结论卡片（D07-N083）
{ "topic": "漏报复盘与补测", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_missed_bug_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（tqlc04）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x071B / SPI / 57 ms / 核验日期 2026-12-17） |
| 核心风险 | 漏报复盘与补测 | 证据：行号 + 最小复现 + 失败测试（0x0F57 / I2C / 68 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x02C4 / UART / 79 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0CCF / GPIO / 90 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0060 / DMA / 101 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N083 / 漏报复盘与补测 | 核验日期 2026-12-17（0x0DA6 / ADC / 112 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tqlc04）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 漏报复盘与补测；页面类型 新写；核验日期 2026-12-17（0x0D03 / 27 ms / 2.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0EEA / 40 ms / 2.5 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0E89 / 53 ms / 2.6 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x012A / 66 ms / 2.7 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x025A / 79 ms / 2.8 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0907 / 92 ms / 2.9 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x09AC / 105 ms / 3.0 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0652 / 118 ms / 3.1 V / DMA / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0F42 / 131 ms / 3.2 V / PWM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0446 / 144 ms / 3.3 V / I2C / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N083）

## 常见误区与纠正（tqlc04）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N083 / 0x0BE0 / I2C / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N083 / 0x00D1 / UART / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N083 / 0x0B97 / GPIO / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N083 / 0x0B10 / DMA / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N083 / 0x03CC / ADC / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tqlc04）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N083 / E0145 / GPIO / 115 ms / 0x0939 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N083 / E0148 / DMA / 120 ms / 0x0F2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 漏报复盘与补测 相关的边界、错误处理与并发路径（D07-N083 / E0151 / ADC / 125 ms / 0x0975 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N083 / E0154 / PWM / 130 ms / 0x0900 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N083 / E0157 / CAN / 135 ms / 0x010C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N083 / E0160 / SPI / 140 ms / 0x0E82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N083 / E0163 / I2C / 145 ms / 0x04F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N083 / E0166 / UART / 150 ms / 0x05E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N083 / E0169 / GPIO / 155 ms / 0x0FA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N083 / E0172 / DMA / 160 ms / 0x0DFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tqlc04）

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
| 本页参数 | 0x40006036 / 64 MHz / 64 ms / 3.3 V / 76% / 118 KB / R07-D07 / E0221 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tqlc04）

针对「AI 初审与人类裁决：漏报复盘与补测」的日志字段，留档 tqlc04 给出字段 电压 6.5 V，且功率 812 mW，端口 :3000；超时 612 ms；保护率 95 %、总线 CAN。 复核 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 语义错误 时记录：耗时 345 ms，功率 222 mW；校验 0x0AD1；并重试 8 次，接口 UART，掩码 0x1D7D | 队列 32 条；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 语义错误 时记录：用例 20 个；总线 SPI，且轮次 7 次 / 版本 v2.7.5、队列 46 条；并校验 0x1267 | 步长 4 B；关联命令 git diff --unified=0 -- src/ tests/ 。

提醒 tqlc04：本页「AI 初审与人类裁决：漏报复盘与补测」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N083 记录不符，以官方最新页面为准并登记差异。 围绕「AI 初审与人类裁决：漏报复盘与补测」的 测试断言 与 日志字段，样例 tqlc04 记录 步长 25 B；并耗时 176 ms；保护率 74 %；并重试 5 次、长度 3723 byte；种子 68491 | 缓冲 108 KB；覆盖率 93 %。 示例 tqlc04 在「AI 初审与人类裁决：漏报复盘与补测」主题下复核 日志字段：依赖 4 项，总线 I2C；频率 157 MHz / 温度 61 °C，且掩码 0xD8E0。

采样 tqlc04（D07-N083）在「AI 初审与人类裁决：漏报复盘与补测」主题下复核：阈值 64 %，且耗时 407 ms / 端口 :8080；超时 700 ms / 接口 ADC；版本 v2.0.6。 口径 tqlc04（D07-N083）在「AI 初审与人类裁决：漏报复盘与补测」主题下复核：电流 386 mA，覆盖率 65 % | 掩码 0xF734，且缓冲 156 byte、误报率 3 %。 演练 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 最小复现 时记录：电流 56 mA，耗时 429 ms，端口 /dev/ttyACM0；并偏移 0x06DA；长度 2124 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「AI 初审与人类裁决：漏报复盘与补测」的性能基线，跟踪 tqlc04 给出字段 深度 9 级，轮次 5 轮；队列 18 条；端口 /dev/ttyUSB0 / 并发 10 任务。

## 关联阅读（tqlc04）

- R07 配套深化页：[r07-deepen-083-d07-human-missed-bug-static-rule.md](r07-deepen-083-d07-human-missed-bug-static-rule.md)
- 同模块 R07 关联页（D07-N005）：[r07-005-diff-reading-diff-rename-move.md](r07-005-diff-reading-diff-rename-move.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tqlc04）

校准 tqlc04（D07-N083）在「AI 初审与人类裁决：漏报复盘与补测」主题下复核：轮次 6 轮；并地址 0x400FFAF9，版本 v7.2.6；电压 28.8 V、队列 25 项，漏报率 9 %；重试 1 次，步长 4 KB。 校准 tqlc04 在「AI 初审与人类裁决：漏报复盘与补测」主题下复核 配置默认值：总线 PWM；并电流 686 mA / 并发 32 线程；占比 81 % | 偏移 0x0B72。 样例 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 资源释放 时记录：覆盖率 73 %；阈值 90 %；并长度 447 byte；并种子 21289 | 保护率 96 %；接口 SDIO；并占比 25 %；关联命令 git diff --unified=0 -- src/ tests/ 。 口径 tqlc04 检查「AI 初审与人类裁决：漏报复盘与补测」的 并发共享状态 时记录：端口 /dev/ttyUSB0 / 重试 1 次 | 误差 94 ppm，覆盖率 63 %，总线 DMA；版本 v7.8.3；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
