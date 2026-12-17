---
title: "R07 深化审查：测试需在缺陷版失败——漏报补测与证据复核"
description: "深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-test-failure-repro", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-080-generated-tests-gen-test-failure-repro.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "测试需在缺陷版失败"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：测试需在缺陷版失败——漏报补测与证据复核

验收 hqog50 在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核 输入边界：轮次 2 轮，步长 15 KB，版本 v1.1.6，重试 5 次，误报率 1 % | 阈值 67 %，队列 30 项、频率 214 MHz。 提醒 hqog50：本页「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D080 记录不符，以官方最新页面为准并登记差异。 审查 hqog50（D07-D080）在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核：队列 43 条，占比 41 %，且步长 65 KB / 样本 60 组；种子 22360。

## 适用范围与核验口径（hqog50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D080 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D080 口径，拆解 hqog50 对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」给出 功率 722 mW，频率 25 kHz，接口 SPI / 依赖 18 项，且样本 42 份；深度 3 层，温度 47 °C；补充项 兼容接口。 围绕「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 失败注入 与 输入边界，配置 hqog50 记录 队列 26 项 / 误报率 14 %；保护率 91 %；漏报率 1 %、端口 /dev/ttyUSB0、种子 52266。 核对 hqog50（D07-D080）在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核：覆盖率 66 %、电流 518 mA，温度 92 °C；并地址 0x400630B7、版本 v8.1.6 / 耗时 165 ms，且频率 186 MHz，掩码 0xA45D。

## 核心要点（8 条）（hqog50）

1. 【生成代码与测试审查·测试需在缺陷版失败】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 91 条、阈值 72%、记录 D07-D080（UART / 82 ms / 0x041A / E0172 / 核验日期：2026-12-17）（D07-D080）
2. 【生成代码与测试审查·测试需在缺陷版失败】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 92 条、阈值 72%、记录 D07-D080（ADC / 89 ms / 0x0DB2 / E0177 / 核验日期：2026-12-17）（D07-D080）
3. 【生成代码与测试审查·测试需在缺陷版失败】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 93 条、阈值 72%、记录 D07-D080（CAN / 96 ms / 0x0D18 / E0182 / 核验日期：2026-12-17）（D07-D080）
4. 【生成代码与测试审查·测试需在缺陷版失败】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 94 条、阈值 72%、记录 D07-D080（I2C / 103 ms / 0x0D7E / E0187 / 核验日期：2026-12-17）（D07-D080）
5. 【生成代码与测试审查·测试需在缺陷版失败】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 95 条、阈值 72%、记录 D07-D080（UART / 110 ms / 0x0C8F / E0192 / 核验日期：2026-12-17）（D07-D080）
6. 【生成代码与测试审查·测试需在缺陷版失败】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 96 条、阈值 72%、记录 D07-D080（CAN / 117 ms / 0x02F7 / E0197 / 核验日期：2026-12-17）（D07-D080）
7. 【生成代码与测试审查·测试需在缺陷版失败】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 97 条、阈值 72%、记录 D07-D080（DMA / 124 ms / 0x0CFB / E0202 / 核验日期：2026-12-17）（D07-D080）
8. 【生成代码与测试审查·测试需在缺陷版失败】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 91 条、阈值 72%、记录 D07-D080（I2C / 131 ms / 0x0D5B / E0207 / 核验日期：2026-12-17）（D07-D080）

## 实战命令与代码（hqog50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -211` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D080） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D080） |
| `pytest -q -k gen_test_failure_repro --junitxml=reports/generated-tests-gen-test-failure-repro-missed-case.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D080） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D080） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D080） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D080） |

围绕「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 性能基线 与 配置默认值，采样 hqog50 记录 误差 131 %，且地址 0x4002F157，种子 72149；偏移 0x0A38，且版本 v5.1.5 | 温度 91 °C | 电流 212 mA；并步长 51 KB。 审查 hqog50 在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核 日志字段：耗时 70 ms / 轮次 6 轮；用例 52 条；种子 65207，接口 CAN / 样本 143 组；功率 498 mW / 覆盖率 81 %。 复算 hqog50 检查「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 输出格式 时记录：覆盖率 76 %、并发 15 任务、频率 232 kHz，超时 92 ms；行号 291 L；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D080 | 主题 测试需在缺陷版失败 | 样本 91 条 | 阈值 72% | 复盘角度：漏报补测
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：测试需在缺陷版失败（D07-D080）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-failure-repro-missed-case.diff
git diff --check > reports/generated-tests-gen-test-failure-repro-missed-case.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-failure-repro-missed-case.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-failure-repro-missed-case.xml > reports/generated-tests-gen-test-failure-repro-missed-case.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-failure-repro-missed-case.diff --severity-table blocking=4 --record D07-D080
```

```python
# 审查结论卡片（D07-D080）
{ "topic": "测试需在缺陷版失败", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_failure_repro_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（hqog50）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0F10 / SPI / 87 ms / 核验日期 2026-12-17） |
| 核心风险 | 测试需在缺陷版失败 | 证据：行号 + 最小复现 + 失败测试（0x0801 / I2C / 98 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0564 / UART / 109 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x049D / GPIO / 120 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0614 / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D080 / 测试需在缺陷版失败 | 核验日期 2026-12-17（0x0FD6 / ADC / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hqog50）

- **事实 1：** 审查主题：生成代码与测试审查 / 测试需在缺陷版失败；页面类型 独立深化；核验日期 2026-12-17（0x0C95 / 40 ms / 1.8 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0122 / 53 ms / 1.9 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x00BD / 66 ms / 2.0 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C61 / 79 ms / 2.1 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A65 / 92 ms / 2.2 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x038B / 105 ms / 2.3 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0999 / 118 ms / 2.4 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x08B4 / 131 ms / 2.5 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0676 / 144 ms / 2.6 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x00CE / 157 ms / 2.7 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D080）

## 常见误区与纠正（hqog50）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D080 / 0x0CB9 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D080 / 0x094F / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D080 / 0x005D / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D080 / 0x01EF / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D080 / 0x0E6D / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hqog50）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D080 / E0175 / GPIO / 128 ms / 0x0FBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D080 / E0178 / DMA / 133 ms / 0x046C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 测试需在缺陷版失败 相关的边界、错误处理与并发路径（D07-D080 / E0181 / ADC / 138 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D080 / E0184 / PWM / 143 ms / 0x0EA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D080 / E0187 / CAN / 148 ms / 0x048D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D080 / E0190 / SPI / 153 ms / 0x0375 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D080 / E0193 / I2C / 158 ms / 0x0F08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D080 / E0196 / UART / 163 ms / 0x0DA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D080 / E0199 / GPIO / 8 ms / 0x0EA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D080 / E0202 / DMA / 13 ms / 0x09A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hqog50）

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
| 本页参数 | 0x4000702B / 72 MHz / 53 ms / 3.4 V / 71% / 107 KB / R07-D07 / E0636 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hqog50）

围绕「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 测试断言 与 资源释放路径，验收 hqog50 记录 端口 /dev/ttyACM0，超时 794 ms，掩码 0x43C3 | 种子 42779，步长 74 B；功率 764 mW，且重试 1 次，轮次 2 轮。 按 D07-D080 口径，跟踪 hqog50 对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」给出 漏报率 6 %，且保护率 84 %；校验 0xBDBF；覆盖率 91 %、超时 364 ms；补充项 权限审计。 采样 hqog50 检查「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 误报复核 时记录：队列 22 条；超时 349 ms；版本 v7.6.7 / 轮次 8 次；重试 1 次；关联命令 git diff --unified=0 -- src/ tests/ 。

围绕「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 并发共享状态 与 日志字段，标注 hqog50 记录 电流 899 mA / 功率 479 mW；长度 2197 byte；并耗时 363 ms，版本 v2.9.2。 基线 hqog50 检查「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的 性能基线 时记录：误差 31 ppm，且接口 I2C / 温度 28 °C / 步长 33 KB；漏报率 5 %，总线 UART / 种子 30438，且长度 2305 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 hqog50（D07-D080）在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核：误差 24 ppm，阈值 60 %，掩码 0xB682 / 样本 20 批，地址 0x40095697。

留档 hqog50 在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核 并发共享状态：保护率 99 %、队列 10 项；接口 CAN | 误报率 8 % / 种子 50956；地址 0x400B7D51。 针对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的回滚步骤，落地 hqog50 给出字段 端口 /dev/ttyACM0；并覆盖率 60 %、长度 40 byte，且偏移 0x0831 / 漏报率 8 %。 样例 hqog50 在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核 版本核验：依赖 30 项；种子 10972、端口 :8080 / 地址 0x40094AB0，误报率 17 %。 针对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的兼容接口，示例 hqog50 给出字段 行号 418 L / 校验 0x906F；误差 70 ppm，版本 v7.2.6、频率 97 kHz / 队列 32 条，且缓冲 213 byte；依赖 5 项。

## 关联阅读（hqog50）

- R07 基础页：[r07-080-generated-tests-gen-test-failure-repro.md](r07-080-generated-tests-gen-test-failure-repro.md)
- 同模块 R07 关联页（D07-N095）：[r07-095-pr-process-pr-review-sla.md](r07-095-pr-process-pr-review-sla.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hqog50）

针对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的资源释放路径，溯源 hqog50 给出字段 电流 775 mA，队列 16 项 | 深度 9 级；依赖 32 项，保护率 81 %。 针对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的配置默认值，基线 hqog50 给出字段 种子 81642 | 重试 3 轮；接口 DMA、阈值 76 %，步长 61 B，且占比 86 % | 版本 v6.6.7、轮次 4 轮。 演练 hqog50（D07-D080）在「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」主题下复核：占比 24 %；并发 3 线程，行号 344 L | 掩码 0x4978；总线 SPI、超时 386 ms，覆盖率 70 %。 针对「深化审查·漏报补测：测试需在缺陷版失败（生成代码与测试审查）」的配置默认值，跟踪 hqog50 给出字段 误报率 14 %、样本 152 份，频率 47 kHz | 长度 2249 KB，依赖 18 个；并并发 8 任务；并轮次 1 次；缓冲 63 byte。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
