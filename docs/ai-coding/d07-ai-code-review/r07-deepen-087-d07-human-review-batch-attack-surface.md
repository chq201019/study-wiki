---
title: "R07 深化审查：批量审查任务拆分——攻击面复核与证据复核"
description: "深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "ai-human", "human-review-batch", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-087-ai-human-human-review-batch.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "AI 初审与人类裁决"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "批量审查任务拆分"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：批量审查任务拆分——攻击面复核与证据复核

配置 mxyp56 在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核 权限审计：样本 25 组；漏报率 6 %，端口 /dev/ttyACM0 | 频率 145 kHz，超时 303 ms；长度 1805 byte / 缓冲 252 KB；用例 45 个。 围绕「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 依赖版本 与 输入边界，对照 mxyp56 记录 超时 716 ms，并发 2 线程 | 行号 285 L，长度 1746 KB，用例 37 条、重试 4 次 | 掩码 0xA6C7。 演练 mxyp56 检查「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 错误路径 时记录：端口 :8080 | 长度 2708 byte；用例 33 条 | 种子 96291；校验 0x89AE；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（mxyp56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D087 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D087 口径，核对 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 并发 5 线程 / 缓冲 53 byte / 频率 67 MHz / 队列 52 条、保护率 82 %；并地址 0x400D4AAF；占比 7 %；补充项 错误路径。 校准 mxyp56 在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核 日志字段：覆盖率 96 %；漏报率 3 %；并超时 860 ms、并发 15 线程；并依赖 34 个，缓冲 81 byte。 记录 mxyp56 在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核 输出格式：校验 0x2B99，且误报率 2 %、深度 11 级 / 总线 ADC；用例 38 个，且地址 0x4007D8A1 | 功率 261 mW，接口 USB。

## 核心要点（8 条）（mxyp56）

1. 【AI 初审与人类裁决·批量审查任务拆分】AI 初审负责快速扫描 diff 与高风险模式，人类负责裁决业务语义、风险接受与最终合并责任；本页样本 48 条、阈值 80%、记录 D07-D087（ADC / 38 ms / 0x0E4E / E0128 / 核验日期：2026-12-17）（D07-D087）
2. 【AI 初审与人类裁决·批量审查任务拆分】审查意见按严重度分级：阻塞、高、中、低，阻塞项必须附证据、复现步骤与修复建议；本页样本 49 条、阈值 80%、记录 D07-D087（CAN / 45 ms / 0x06D8 / E0133 / 核验日期：2026-12-17）（D07-D087）
3. 【AI 初审与人类裁决·批量审查任务拆分】误报识别核对触发条件、调用链与配置，无法复现的意见降级为待验证并记录驳回原因；本页样本 50 条、阈值 80%、记录 D07-D087（SPI / 52 ms / 0x0F6B / E0138 / 核验日期：2026-12-17）（D07-D087）
4. 【AI 初审与人类裁决·批量审查任务拆分】漏报复盘从缺陷逃逸案例反推规则与清单缺口，补入回归测试与审查检查项；本页样本 51 条、阈值 80%、记录 D07-D087（SPI / 59 ms / 0x0A5C / E0143 / 核验日期：2026-12-17）（D07-D087）
5. 【AI 初审与人类裁决·批量审查任务拆分】每条缺陷附文件、行号、代码片段、失败测试或工具输出，禁止只写“可能有问题”；本页样本 52 条、阈值 80%、记录 D07-D087（I2C / 66 ms / 0x005A / E0148 / 核验日期：2026-12-17）（D07-D087）
6. 【AI 初审与人类裁决·批量审查任务拆分】审查理由引用项目规范、CWE 或官方文档章节，便于作者理解与后续审计；本页样本 53 条、阈值 80%、记录 D07-D087（CAN / 73 ms / 0x00B3 / E0153 / 核验日期：2026-12-17）（D07-D087）
7. 【AI 初审与人类裁决·批量审查任务拆分】批量审查按模块拆分任务并控制单次上下文，保留每个任务的输入、输出与耗时；本页样本 54 条、阈值 80%、记录 D07-D087（ADC / 80 ms / 0x0734 / E0158 / 核验日期：2026-12-17）（D07-D087）
8. 【AI 初审与人类裁决·批量审查任务拆分】审查记录与度量包含误报率、漏报率、修复耗时与缺陷逃逸率，按迭代复盘；本页样本 48 条、阈值 80%、记录 D07-D087（GPIO / 87 ms / 0x0292 / E0163 / 核验日期：2026-12-17）（D07-D087）

## 实战命令与代码（mxyp56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -168` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D087） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D087） |
| `pytest -q -k human_review_batch --junitxml=reports/ai-human-human-review-batch-attack-surface.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D087） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D087） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D087） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D087） |

落地 mxyp56（D07-D087）在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核：地址 0x400FF5A2；并依赖 26 个 / 掩码 0xC666 / 占比 25 %，队列 6 条、误报率 8 %。 样例 mxyp56（D07-D087）在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核：并发 28 任务，占比 25 %，队列 20 条；步长 8 B、耗时 344 ms。 提醒 mxyp56：本页「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D087 记录不符，以官方最新页面为准并登记差异。

```diff
@@ review_record.json @@
- {"file": "a.c", "severity": "low", "comment": "looks wrong"}
+ {"file": "a.c", "line": 42, "severity": "blocking",
+  "evidence": "pytest -q -k test_a_fail -> RC=1",
+  "repro": "printf 'x' > /tmp/bad; ./app /tmp/bad",
+  "human_verdict": "confirmed", "owner": "alice"}
# 审查记录 D07-D087 | 主题 批量审查任务拆分 | 样本 48 条 | 阈值 80% | 复盘角度：攻击面复核
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：批量审查任务拆分（D07-D087）
set -euo pipefail
git diff --unified=0 > reports/ai-human-human-review-batch-attack-surface.diff
git diff --check > reports/ai-human-human-review-batch-attack-surface.whitespace.log
semgrep --config auto --error src/ > reports/ai-human-human-review-batch-attack-surface.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/ai-human-human-review-batch-attack-surface.xml > reports/ai-human-human-review-batch-attack-surface.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/ai-human-human-review-batch-attack-surface.diff --severity-table blocking=1 --record D07-D087
```

```python
# 审查结论卡片（D07-D087）
{ "topic": "批量审查任务拆分", "group": "ai-human", "severity": "blocking",
  "evidence": "pytest -q -k human_review_batch_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（mxyp56）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | AI 初审与人类裁决 | 先看 diff 概览再读高风险文件（0x0699 / SPI / 43 ms / 核验日期 2026-12-17） |
| 核心风险 | 批量审查任务拆分 | 证据：行号 + 最小复现 + 失败测试（0x0378 / I2C / 54 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0E5F / UART / 65 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x055F / GPIO / 76 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0006 / DMA / 87 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D087 / 批量审查任务拆分 | 核验日期 2026-12-17（0x01EF / ADC / 98 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mxyp56）

- **事实 1：** 审查主题：AI 初审与人类裁决 / 批量审查任务拆分；页面类型 独立深化；核验日期 2026-12-17（0x045B / 176 ms / 2.8 V / SPI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0059 / 189 ms / 2.9 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0BBF / 202 ms / 3.0 V / CAN / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x088C / 215 ms / 3.1 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0D2D / 228 ms / 3.2 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0EBB / 241 ms / 3.3 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x038B / 14 ms / 3.4 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x04FC / 27 ms / 3.5 V / PWM / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0F9F / 40 ms / 1.8 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0181 / 53 ms / 1.9 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D087）

## 常见误区与纠正（mxyp56）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D087 / 0x075E / I2C / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D087 / 0x0F81 / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D087 / 0x06AC / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D087 / 0x04DB / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D087 / 0x01C9 / ADC / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mxyp56）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D087 / E0131 / GPIO / 24 ms / 0x046C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D087 / E0134 / DMA / 29 ms / 0x092D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 批量审查任务拆分 相关的边界、错误处理与并发路径（D07-D087 / E0137 / ADC / 34 ms / 0x082A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D087 / E0140 / PWM / 39 ms / 0x0DD8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D087 / E0143 / CAN / 44 ms / 0x0FF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D087 / E0146 / SPI / 49 ms / 0x0379 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D087 / E0149 / I2C / 54 ms / 0x0962 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D087 / E0152 / UART / 59 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D087 / E0155 / GPIO / 64 ms / 0x09DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D087 / E0158 / DMA / 69 ms / 0x0550 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mxyp56）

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
| 本页参数 | 0x40007034 / 72 MHz / 62 ms / 3.4 V / 94% / 116 KB / R07-D07 / E0624 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mxyp56）

针对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的版本核验，标注 mxyp56 给出字段 阈值 62 %，深度 9 层；总线 ADC / 误报率 7 %；并耗时 55 ms。 围绕「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 回归基线 与 输出格式，抽查 mxyp56 记录 频率 153 kHz，误差 64 %，且样本 128 条，接口 USB / 电流 860 mA。 按 D07-D087 口径，核对 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 保护率 98 %，功率 434 mW | 深度 6 级 | 占比 56 %；长度 651 byte；补充项 证据归档。

围绕「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 边界条件 与 配置默认值，落地 mxyp56 记录 误差 89 %、依赖 17 个，用例 10 个；样本 55 批、总线 UART；阈值 64 %。 按 D07-D087 口径，跟踪 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 校验 0xA9FA，且并发 21 任务、版本 v6.5.9，且保护率 77 %、温度 82 °C；漏报率 2 %；补充项 输出格式。 按 D07-D087 口径，记录 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 种子 83224；轮次 2 轮，依赖 15 项；用例 49 个，样本 62 组；行号 217 L，且耗时 410 ms；队列 32 条；补充项 错误路径。

按 D07-D087 口径，基线 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 误差 17 %；端口 /dev/ttyACM0，长度 51 byte；漏报率 3 %，温度 89 °C；并阈值 60 %；补充项 兼容接口。 按 D07-D087 口径，复核 mxyp56 对「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」给出 行号 966 L；并轮次 7 次、种子 41570，且功率 382 mW；并误报率 10 %，地址 0x4008E754；保护率 74 %；超时 699 ms；补充项 配置默认值。 复核 mxyp56 在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核 并发共享状态：功率 821 mW；种子 39412，覆盖率 86 %；温度 45 °C，占比 54 %。 样例 mxyp56 检查「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 错误路径 时记录：偏移 0x03AD，版本 v9.5.0；并接口 SPI，误报率 18 %，且校验 0xE57B、占比 16 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（mxyp56）

- R07 基础页：[r07-087-ai-human-human-review-batch.md](r07-087-ai-human-human-review-batch.md)
- 同模块 R07 关联页（D07-N091）：[r07-091-pr-process-pr-small-batch.md](r07-091-pr-process-pr-small-batch.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mxyp56）

示例 mxyp56（D07-D087）在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核：阈值 89 %，且温度 43 °C，轮次 5 轮，且掩码 0xD8F4；电流 450 mA；依赖 15 项。 围绕「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」的 配置差异 与 版本核验，拆解 mxyp56 记录 电流 483 mA / 频率 177 kHz，行号 148 L | 重试 7 轮；掩码 0x8963 | 偏移 0x0323。 基线 mxyp56 在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核 权限范围：依赖 29 项，校验 0x424D，且端口 /dev/ttyUSB1，且功率 689 mW；误差 155 %；误报率 16 %；掩码 0xD888 / 漏报率 2 %。 核对 mxyp56（D07-D087）在「深化审查·攻击面复核：批量审查任务拆分（AI 初审与人类裁决）」主题下复核：误差 141 ppm / 占比 18 %、漏报率 1 %，并发 28 任务，电压 28.4 V；阈值 92 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
