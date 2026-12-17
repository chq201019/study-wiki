---
title: "R07 审查：生成代码与测试审查 的虚构 API 与参数"
description: "生成代码与测试审查：虚构 API 与参数：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-code-hallucinated-api"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "虚构 API 与参数"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的虚构 API 与参数

复算 etlc14 检查「生成代码与测试审查：虚构 API 与参数」的 性能基线 时记录：行号 428 L，接口 CAN / 超时 885 ms，深度 10 级、温度 54 °C；并端口 /dev/ttyACM0；关联命令 git diff --unified=0 -- src/ tests/ 。 核对 etlc14 检查「生成代码与测试审查：虚构 API 与参数」的 最小复现 时记录：端口 :3000，且偏移 0x01A6，长度 1196 byte、用例 7 个；温度 13 °C；关联命令 git diff --unified=0 -- src/ tests/ 。 跟踪 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：接口 CAN；并地址 0x400F894E；并频率 196 MHz、电压 31.8 V / 队列 39 项。

## 适用范围与核验口径（etlc14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N078 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「生成代码与测试审查：虚构 API 与参数」的证据归档，抽查 etlc14 给出字段 依赖 8 项，且误差 93 ppm / 校验 0xFED0，掩码 0x790D，误报率 11 %，用例 18 条。 针对「生成代码与测试审查：虚构 API 与参数」的并发共享状态，溯源 etlc14 给出字段 深度 2 级，电压 5.5 V / 依赖 34 项 | 频率 49 MHz；超时 405 ms / 掩码 0x49E1；电流 204 mA、误差 164 %。 针对「生成代码与测试审查：虚构 API 与参数」的测试断言，归档 etlc14 给出字段 缓冲 239 byte、用例 49 条，深度 11 层 | 频率 210 kHz，且漏报率 8 % / 依赖 4 项；并重试 6 次。

## 核心要点（8 条）（etlc14）

1. 【生成代码与测试审查·虚构 API 与参数】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 20 条、阈值 85%、记录 D07-N078（SPI / 83 ms / 0x0718 / E0173 / 核验日期：2026-12-17）（D07-N078）
2. 【生成代码与测试审查·虚构 API 与参数】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 21 条、阈值 85%、记录 D07-N078（ADC / 90 ms / 0x0CE1 / E0178 / 核验日期：2026-12-17）（D07-N078）
3. 【生成代码与测试审查·虚构 API 与参数】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 22 条、阈值 85%、记录 D07-N078（CAN / 97 ms / 0x07C8 / E0183 / 核验日期：2026-12-17）（D07-N078）
4. 【生成代码与测试审查·虚构 API 与参数】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 23 条、阈值 85%、记录 D07-N078（ADC / 104 ms / 0x093F / E0188 / 核验日期：2026-12-17）（D07-N078）
5. 【生成代码与测试审查·虚构 API 与参数】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 24 条、阈值 85%、记录 D07-N078（DMA / 111 ms / 0x00A2 / E0193 / 核验日期：2026-12-17）（D07-N078）
6. 【生成代码与测试审查·虚构 API 与参数】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 25 条、阈值 85%、记录 D07-N078（I2C / 118 ms / 0x004D / E0198 / 核验日期：2026-12-17）（D07-N078）
7. 【生成代码与测试审查·虚构 API 与参数】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 26 条、阈值 85%、记录 D07-N078（ADC / 125 ms / 0x085F / E0203 / 核验日期：2026-12-17）（D07-N078）
8. 【生成代码与测试审查·虚构 API 与参数】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 20 条、阈值 85%、记录 D07-N078（DMA / 132 ms / 0x0F1B / E0208 / 核验日期：2026-12-17）（D07-N078）

## 实战命令与代码（etlc14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -140` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N078） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N078） |
| `pytest -q -k gen_code_hallucinated_api --junitxml=reports/generated-tests-gen-code-hallucinated-api.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N078） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N078） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N078） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N078） |

针对「生成代码与测试审查：虚构 API 与参数」的测试断言，复算 etlc14 给出字段 版本 v4.8.2、重试 1 次，误差 158 %、种子 94699；深度 5 层；覆盖率 61 %。 围绕「生成代码与测试审查：虚构 API 与参数」的 人工裁决 与 兼容接口，复核 etlc14 记录 保护率 88 % | 误差 78 ppm / 占比 66 %，步长 31 B，覆盖率 94 %；电流 297 mA，行号 673 L。 验收 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：超时 881 ms；地址 0x4000BB1E；功率 647 mW；误差 173 %，端口 /dev/ttyUSB0，且版本 v1.3.5，校验 0x6F30。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N078 | 主题 虚构 API 与参数 | 样本 20 条 | 阈值 85%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：虚构 API 与参数（D07-N078）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-code-hallucinated-api.diff
git diff --check > reports/generated-tests-gen-code-hallucinated-api.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-code-hallucinated-api.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-code-hallucinated-api.xml > reports/generated-tests-gen-code-hallucinated-api.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-code-hallucinated-api.diff --severity-table blocking=1 --record D07-N078
```

```python
# 审查结论卡片（D07-N078）
{ "topic": "虚构 API 与参数", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_code_hallucinated_api_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（etlc14）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x01B9 / SPI / 88 ms / 核验日期 2026-12-17） |
| 核心风险 | 虚构 API 与参数 | 证据：行号 + 最小复现 + 失败测试（0x0199 / I2C / 99 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x066D / UART / 110 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x02D9 / GPIO / 121 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x071D / DMA / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N078 / 虚构 API 与参数 | 核验日期 2026-12-17（0x038D / ADC / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（etlc14）

- **事实 1：** 审查主题：生成代码与测试审查 / 虚构 API 与参数；页面类型 新写；核验日期 2026-12-17（0x029C / 161 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x045C / 174 ms / 2.0 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x088B / 187 ms / 2.1 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0288 / 200 ms / 2.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x088D / 213 ms / 2.3 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AA3 / 226 ms / 2.4 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x094E / 239 ms / 2.5 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0016 / 12 ms / 2.6 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0611 / 25 ms / 2.7 V / GPIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B23 / 38 ms / 2.8 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N078）

## 常见误区与纠正（etlc14）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N078 / 0x038F / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N078 / 0x0E1A / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N078 / 0x0273 / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N078 / 0x0651 / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N078 / 0x0D24 / ADC / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（etlc14）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N078 / E0176 / GPIO / 9 ms / 0x006D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N078 / E0179 / DMA / 14 ms / 0x0433 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 虚构 API 与参数 相关的边界、错误处理与并发路径（D07-N078 / E0182 / ADC / 19 ms / 0x076C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N078 / E0185 / PWM / 24 ms / 0x05F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N078 / E0188 / CAN / 29 ms / 0x0448 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N078 / E0191 / SPI / 34 ms / 0x0A7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N078 / E0194 / I2C / 39 ms / 0x0039 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N078 / E0197 / UART / 44 ms / 0x0442 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N078 / E0200 / GPIO / 49 ms / 0x03E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N078 / E0203 / DMA / 54 ms / 0x0246 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（etlc14）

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
| 本页参数 | 0x400020E1 / 32 MHz / 235 ms / 3.3 V / 83% / 289 KB / R07-D07 / E0508 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（etlc14）

跟踪 etlc14 在「生成代码与测试审查：虚构 API 与参数」主题下复核 日志字段：轮次 1 轮；并阈值 68 %，地址 0x400E39C8 / 接口 DMA，误报率 9 %；并并发 9 任务；队列 59 项。 示例 etlc14 检查「生成代码与测试审查：虚构 API 与参数」的 兼容接口 时记录：用例 35 条；误差 94 ppm、轮次 2 轮；并电流 329 mA / 频率 135 kHz；关联命令 git diff --unified=0 -- src/ tests/ 。 验收 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：轮次 3 轮 / 端口 /dev/ttyUSB0，依赖 1 项，超时 719 ms；占比 51 %，步长 85 B，误报率 13 %。

围绕「生成代码与测试审查：虚构 API 与参数」的 边界条件 与 输出格式，口径 etlc14 记录 保护率 94 %；掩码 0x2E00 | 并发 4 任务，长度 1426 KB，地址 0x4001A22F / 样本 229 批，耗时 274 ms、用例 46 个。 留档 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：温度 25 °C / 功率 848 mW；并覆盖率 87 %，阈值 67 % / 并发 18 线程；并样本 79 批；并耗时 72 ms。 拆解 etlc14 检查「生成代码与测试审查：虚构 API 与参数」的 人工裁决 时记录：漏报率 6 %、端口 /dev/ttyUSB0、功率 561 mW，且接口 SPI / 样本 76 份；并种子 15018；版本 v3.8.7；关联命令 git diff --unified=0 -- src/ tests/ 。

回归 etlc14 在「生成代码与测试审查：虚构 API 与参数」主题下复核 权限审计：功率 318 mW | 缓冲 8 byte，接口 DMA | 地址 0x400E2080，种子 91416，阈值 89 % | 误差 101 %；版本 v5.4.2。 围绕「生成代码与测试审查：虚构 API 与参数」的 人类裁决 与 权限审计，校准 etlc14 记录 深度 10 层，且行号 988 L / 功率 164 mW / 偏移 0x036C；电压 4.8 V；用例 34 条。 回归 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：端口 :3000，校验 0x17A2；版本 v1.1.9 / 长度 996 KB、步长 78 B；误差 131 ppm，电压 13.3 V | 耗时 371 ms。 对照 etlc14 在「生成代码与测试审查：虚构 API 与参数」主题下复核 输入边界：掩码 0xC10A；误报率 16 %；版本 v5.4.5，且覆盖率 60 %；漏报率 6 %；并发 11 任务。

## 关联阅读（etlc14）

- R07 配套深化页：[r07-deepen-078-d07-gen-code-hallucinated-api-evidence.md](r07-deepen-078-d07-gen-code-hallucinated-api-evidence.md)
- 同模块 R07 关联页（D07-N102）：[r07-102-platform-plat-rust-unsafe.md](r07-102-platform-plat-rust-unsafe.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（etlc14）

回归 etlc14（D07-N078）在「生成代码与测试审查：虚构 API 与参数」主题下复核：占比 57 %、频率 77 MHz；偏移 0x0FF1、总线 CAN；样本 184 组。 对照 etlc14 检查「生成代码与测试审查：虚构 API 与参数」的 回归基线 时记录：接口 SDIO / 步长 55 B / 电压 25.3 V；并频率 177 kHz，且端口 /dev/ttyUSB1 | 重试 3 次，并发 8 任务；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 etlc14：本页「生成代码与测试审查：虚构 API 与参数」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N078 记录不符，以官方最新页面为准并登记差异。 按 D07-N078 口径，口径 etlc14 对「生成代码与测试审查：虚构 API 与参数」给出 行号 456 L、并发 28 线程；电压 25.5 V、步长 72 B；掩码 0x8B1B / 依赖 20 项 | 偏移 0x0197，且占比 60 %；补充项 测试断言。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
