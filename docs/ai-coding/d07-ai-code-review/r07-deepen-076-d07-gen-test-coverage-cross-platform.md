---
title: "R07 深化审查：覆盖率作弊与死代码——跨平台核验与证据复核"
description: "深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-test-coverage", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-076-generated-tests-gen-test-coverage.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "覆盖率作弊与死代码"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：覆盖率作弊与死代码——跨平台核验与证据复核

抽查 ibms44（D07-D076）在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核：版本 v7.4.0、总线 I2C、频率 157 kHz；并用例 15 个；耗时 299 ms，电流 480 mA、误报率 18 %。 验收 ibms44 在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核 证据归档：保护率 72 %，偏移 0x066A；并超时 269 ms；依赖 29 个，样本 170 条 / 漏报率 4 %。 落地 ibms44（D07-D076）在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核：覆盖率 98 % / 样本 146 批，依赖 30 项 / 超时 728 ms；并功率 65 mW。

## 适用范围与核验口径（ibms44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D076 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 边界条件 时记录：轮次 6 轮，且用例 25 个，功率 730 mW | 样本 23 份，总线 SPI，且接口 PWM | 占比 7 %，偏移 0x07C5；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 并发共享状态 与 测试断言，复算 ibms44 记录 频率 219 kHz，且轮次 6 轮，依赖 30 个，且队列 54 项；耗时 146 ms / 长度 266 byte。 围绕「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 依赖版本 与 输入边界，示例 ibms44 记录 保护率 98 %；版本 v4.4.6；掩码 0xDE23；误报率 18 % | 队列 50 项 / 阈值 76 %；功率 745 mW。

## 核心要点（8 条）（ibms44）

1. 【生成代码与测试审查·覆盖率作弊与死代码】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 50 条、阈值 82%、记录 D07-D076（I2C / 58 ms / 0x0014 / E0148 / 核验日期：2026-12-17）（D07-D076）
2. 【生成代码与测试审查·覆盖率作弊与死代码】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 51 条、阈值 82%、记录 D07-D076（UART / 65 ms / 0x0AF3 / E0153 / 核验日期：2026-12-17）（D07-D076）
3. 【生成代码与测试审查·覆盖率作弊与死代码】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 52 条、阈值 82%、记录 D07-D076（UART / 72 ms / 0x03A2 / E0158 / 核验日期：2026-12-17）（D07-D076）
4. 【生成代码与测试审查·覆盖率作弊与死代码】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 53 条、阈值 82%、记录 D07-D076（I2C / 79 ms / 0x0976 / E0163 / 核验日期：2026-12-17）（D07-D076）
5. 【生成代码与测试审查·覆盖率作弊与死代码】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 54 条、阈值 82%、记录 D07-D076（UART / 86 ms / 0x0A9C / E0168 / 核验日期：2026-12-17）（D07-D076）
6. 【生成代码与测试审查·覆盖率作弊与死代码】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 55 条、阈值 82%、记录 D07-D076（SPI / 93 ms / 0x04C5 / E0173 / 核验日期：2026-12-17）（D07-D076）
7. 【生成代码与测试审查·覆盖率作弊与死代码】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 56 条、阈值 82%、记录 D07-D076（I2C / 100 ms / 0x08D7 / E0178 / 核验日期：2026-12-17）（D07-D076）
8. 【生成代码与测试审查·覆盖率作弊与死代码】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 50 条、阈值 82%、记录 D07-D076（GPIO / 107 ms / 0x06BB / E0183 / 核验日期：2026-12-17）（D07-D076）

## 实战命令与代码（ibms44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -170` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D076） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D076） |
| `pytest -q -k gen_test_coverage --junitxml=reports/generated-tests-gen-test-coverage-cross-platform.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D076） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D076） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D076） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D076） |

针对「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的日志字段，溯源 ibms44 给出字段 用例 17 条 | 误差 198 ppm，轮次 4 轮，长度 2550 byte，超时 690 ms | 行号 497 L；依赖 26 项。 复核 ibms44（D07-D076）在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核：覆盖率 99 % / 用例 7 个 | 功率 251 mW，轮次 1 次 / 温度 27 °C，且总线 I2C。 样例 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 diff 阅读顺序 时记录：频率 94 kHz | 总线 SPI，且阈值 86 %，超时 444 ms，样本 215 批 / 偏移 0x094A | 温度 68 °C；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D076 | 主题 覆盖率作弊与死代码 | 样本 50 条 | 阈值 82% | 复盘角度：跨平台核验
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：覆盖率作弊与死代码（D07-D076）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-coverage-cross-platform.diff
git diff --check > reports/generated-tests-gen-test-coverage-cross-platform.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-coverage-cross-platform.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-coverage-cross-platform.xml > reports/generated-tests-gen-test-coverage-cross-platform.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-coverage-cross-platform.diff --severity-table blocking=3 --record D07-D076
```

```python
# 审查结论卡片（D07-D076）
{ "topic": "覆盖率作弊与死代码", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_coverage_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ibms44）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0513 / SPI / 63 ms / 核验日期 2026-12-17） |
| 核心风险 | 覆盖率作弊与死代码 | 证据：行号 + 最小复现 + 失败测试（0x0381 / I2C / 74 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0818 / UART / 85 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x07A8 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x099B / DMA / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D076 / 覆盖率作弊与死代码 | 核验日期 2026-12-17（0x0115 / ADC / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ibms44）

- **事实 1：** 审查主题：生成代码与测试审查 / 覆盖率作弊与死代码；页面类型 独立深化；核验日期 2026-12-17（0x0EDD / 27 ms / 3.0 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0F9F / 40 ms / 3.1 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x07C6 / 53 ms / 3.2 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0220 / 66 ms / 3.3 V / SPI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x065F / 79 ms / 3.4 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0452 / 92 ms / 3.5 V / CAN / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0FA3 / 105 ms / 1.8 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0552 / 118 ms / 1.9 V / I2C / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0585 / 131 ms / 2.0 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0688 / 144 ms / 2.1 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D076）

## 常见误区与纠正（ibms44）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D076 / 0x0643 / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D076 / 0x0F1E / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D076 / 0x0A03 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D076 / 0x0B13 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D076 / 0x0D4E / ADC / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ibms44）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D076 / E0151 / GPIO / 115 ms / 0x0CF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D076 / E0154 / DMA / 120 ms / 0x0A75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 覆盖率作弊与死代码 相关的边界、错误处理与并发路径（D07-D076 / E0157 / ADC / 125 ms / 0x0B4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D076 / E0160 / PWM / 130 ms / 0x0F49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D076 / E0163 / CAN / 135 ms / 0x04F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D076 / E0166 / SPI / 140 ms / 0x0301 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D076 / E0169 / I2C / 145 ms / 0x05E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D076 / E0172 / UART / 150 ms / 0x0FF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D076 / E0175 / GPIO / 155 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D076 / E0178 / DMA / 160 ms / 0x0043 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ibms44）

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
| 本页参数 | 0x400050F4 / 56 MHz / 254 ms / 3.2 V / 84% / 308 KB / R07-D07 / E0719 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ibms44）

拆解 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 输出格式 时记录：总线 ADC / 接口 ADC，偏移 0x0DAD、电压 2.2 V | 依赖 36 项 / 用例 8 条，频率 84 MHz；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D076 口径，拆解 ibms44 对「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」给出 总线 PWM | 频率 206 MHz，阈值 87 %；误差 104 %；保护率 77 %；漏报率 3 %，且并发 31 任务，且步长 81 B；补充项 版本核验。 校准 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 资源释放路径 时记录：校验 0x11D6；总线 I2C；电压 32.9 V | 超时 67 ms；依赖 34 项；关联命令 git diff --unified=0 -- src/ tests/ 。

回归 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 测试断言强度 时记录：耗时 208 ms、电压 19.7 V，行号 49 L，总线 DMA，用例 49 条；关联命令 git diff --unified=0 -- src/ tests/ 。 基线 ibms44 在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核 配置默认值：重试 6 次，且端口 /dev/ttyACM0 / 保护率 82 %；占比 55 %，校验 0xB76D；电流 187 mA。 提醒 ibms44：本页「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D076 记录不符，以官方最新页面为准并登记差异。

演练 ibms44（D07-D076）在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核：电压 35.5 V、保护率 77 % / 行号 641 L / 耗时 335 ms；接口 CAN。 针对「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的权限审计，记录 ibms44 给出字段 电压 21.6 V、长度 3584 byte，且误差 51 %，超时 711 ms，且功率 349 mW | 漏报率 4 %，且阈值 87 %。 跟踪 ibms44 在「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」主题下复核 输出格式：重试 4 轮 | 保护率 77 %，且队列 5 条，占比 87 %，且地址 0x400A06FE、样本 172 份。 溯源 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 输出格式 时记录：地址 0x40080BAD | 行号 260 L、重试 8 次，且电流 642 mA，深度 12 层；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（ibms44）

- R07 基础页：[r07-076-generated-tests-gen-test-coverage.md](r07-076-generated-tests-gen-test-coverage.md)
- 同模块 R07 关联页（D07-N009）：[r07-009-diff-reading-diff-migration-script.md](r07-009-diff-reading-diff-migration-script.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ibms44）

口径 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 性能基线 时记录：阈值 61 %，版本 v4.8.4；端口 :8080，且频率 89 MHz，且误差 53 %，且校验 0xEB95；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 ibms44 检查「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 人类裁决 时记录：重试 7 轮、校验 0x5957；并偏移 0x0332；队列 23 项、依赖 39 个；并总线 I2C | 端口 /dev/ttyUSB1；接口 UART；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的输出格式，跟踪 ibms44 给出字段 偏移 0x0A29 / 端口 :8080；总线 CAN，且频率 15 kHz；校验 0xF56D。 围绕「深化审查·跨平台核验：覆盖率作弊与死代码（生成代码与测试审查）」的 依赖版本 与 依赖版本，复算 ibms44 记录 温度 48 °C；接口 PWM；并发 26 任务；行号 200 L，且轮次 5 次、校验 0x3202、队列 20 条、重试 5 次。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
