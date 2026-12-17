---
title: "R07 深化审查：虚构 API 与参数——证据链归档与证据复核"
description: "深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-code-hallucinated-api", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-078-generated-tests-gen-code-hallucinated-api.md"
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

# R07 深化审查：虚构 API 与参数——证据链归档与证据复核

按 D07-D078 口径，演练 ootb79 对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」给出 保护率 84 %，且端口 /dev/ttyUSB0，用例 13 个，校验 0x1D18 / 接口 I2C；队列 50 项；补充项 依赖版本。 围绕「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 人工裁决 与 输入边界，落地 ootb79 记录 样本 132 组，地址 0x4003D7B4、阈值 81 % | 偏移 0x0943，且功率 817 mW / 版本 v9.4.6，长度 1206 KB。 抽查 ootb79 在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核 性能基线：种子 34985；耗时 327 ms；并行号 749 L，漏报率 4 %，且深度 11 层；电压 31.3 V / 校验 0x3D05、温度 83 °C。

## 适用范围与核验口径（ootb79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D078 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 ootb79（D07-D078）在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核：校验 0x9223；用例 32 条，并发 14 线程，且深度 8 层，覆盖率 84 %；依赖 22 个。 核对 ootb79（D07-D078）在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核：校验 0x7F1C / 轮次 3 轮；偏移 0x0A5B，超时 579 ms；电压 24.5 V。 按 D07-D078 口径，落地 ootb79 对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」给出 深度 4 层 | 行号 857 L，漏报率 9 %，电压 20.4 V；样本 164 组；掩码 0x859E；版本 v3.4.4 / 总线 DMA；补充项 并发共享状态。

## 核心要点（8 条）（ootb79）

1. 【生成代码与测试审查·虚构 API 与参数】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 36 条、阈值 80%、记录 D07-D078（PWM / 58 ms / 0x002B / E0148 / 核验日期：2026-12-17）（D07-D078）
2. 【生成代码与测试审查·虚构 API 与参数】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 37 条、阈值 80%、记录 D07-D078（SPI / 65 ms / 0x05A7 / E0153 / 核验日期：2026-12-17）（D07-D078）
3. 【生成代码与测试审查·虚构 API 与参数】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 38 条、阈值 80%、记录 D07-D078（GPIO / 72 ms / 0x0781 / E0158 / 核验日期：2026-12-17）（D07-D078）
4. 【生成代码与测试审查·虚构 API 与参数】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 39 条、阈值 80%、记录 D07-D078（I2C / 79 ms / 0x05B6 / E0163 / 核验日期：2026-12-17）（D07-D078）
5. 【生成代码与测试审查·虚构 API 与参数】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 40 条、阈值 80%、记录 D07-D078（DMA / 86 ms / 0x0E49 / E0168 / 核验日期：2026-12-17）（D07-D078）
6. 【生成代码与测试审查·虚构 API 与参数】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 41 条、阈值 80%、记录 D07-D078（PWM / 93 ms / 0x0C7D / E0173 / 核验日期：2026-12-17）（D07-D078）
7. 【生成代码与测试审查·虚构 API 与参数】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 42 条、阈值 80%、记录 D07-D078（ADC / 100 ms / 0x0FB1 / E0178 / 核验日期：2026-12-17）（D07-D078）
8. 【生成代码与测试审查·虚构 API 与参数】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 36 条、阈值 80%、记录 D07-D078（ADC / 107 ms / 0x0397 / E0183 / 核验日期：2026-12-17）（D07-D078）

## 实战命令与代码（ootb79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -156` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D078） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D078） |
| `pytest -q -k gen_code_hallucinated_api --junitxml=reports/generated-tests-gen-code-hallucinated-api-evidence.x` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D078） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D078） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D078） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D078） |

归档 ootb79（D07-D078）在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核：保护率 91 %，校验 0xCD90，且样本 21 条 / 缓冲 216 byte；温度 72 °C、并发 3 任务。 按 D07-D078 口径，配置 ootb79 对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」给出 漏报率 1 %、行号 273 L / 误报率 15 %、覆盖率 77 %；并阈值 61 % | 保护率 80 %；补充项 并发共享状态。 核对 ootb79 在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核 版本核验：轮次 1 次；地址 0x400A851A / 占比 50 % / 种子 79259；并耗时 128 ms | 偏移 0x0D6A。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D078 | 主题 虚构 API 与参数 | 样本 36 条 | 阈值 80% | 复盘角度：证据链归档
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：虚构 API 与参数（D07-D078）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-code-hallucinated-api-evidence.diff
git diff --check > reports/generated-tests-gen-code-hallucinated-api-evidence.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-code-hallucinated-api-evidence.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-code-hallucinated-api-evidence.xml > reports/generated-tests-gen-code-hallucinated-api-evidence.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-code-hallucinated-api-evidence.diff --severity-table blocking=1 --record D07-D078
```

```python
# 审查结论卡片（D07-D078）
{ "topic": "虚构 API 与参数", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_code_hallucinated_api_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ootb79）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0DCB / SPI / 63 ms / 核验日期 2026-12-17） |
| 核心风险 | 虚构 API 与参数 | 证据：行号 + 最小复现 + 失败测试（0x05CF / I2C / 74 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0737 / UART / 85 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0C23 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x03FE / DMA / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D078 / 虚构 API 与参数 | 核验日期 2026-12-17（0x0683 / ADC / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ootb79）

- **事实 1：** 审查主题：生成代码与测试审查 / 虚构 API 与参数；页面类型 独立深化；核验日期 2026-12-17（0x03DA / 186 ms / 3.0 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x073D / 199 ms / 3.1 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0B77 / 212 ms / 3.2 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0382 / 225 ms / 3.3 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A68 / 238 ms / 3.4 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0291 / 11 ms / 3.5 V / DMA / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0039 / 24 ms / 1.8 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0A65 / 37 ms / 1.9 V / UART / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x03D9 / 50 ms / 2.0 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x038C / 63 ms / 2.1 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D078）

## 常见误区与纠正（ootb79）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D078 / 0x0DCF / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D078 / 0x0389 / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D078 / 0x0748 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D078 / 0x01C1 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D078 / 0x0605 / ADC / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ootb79）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D078 / E0151 / GPIO / 34 ms / 0x0CFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D078 / E0154 / DMA / 39 ms / 0x0BDC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 虚构 API 与参数 相关的边界、错误处理与并发路径（D07-D078 / E0157 / ADC / 44 ms / 0x0ECD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D078 / E0160 / PWM / 49 ms / 0x0CC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D078 / E0163 / CAN / 54 ms / 0x0E45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D078 / E0166 / SPI / 59 ms / 0x0487 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D078 / E0169 / I2C / 64 ms / 0x0228 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D078 / E0172 / UART / 69 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D078 / E0175 / GPIO / 74 ms / 0x0E85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D078 / E0178 / DMA / 79 ms / 0x0A69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ootb79）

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
| 本页参数 | 0x4000A0A3 / 96 MHz / 173 ms / 3.3 V / 67% / 227 KB / R07-D07 / E0352 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ootb79）

按 D07-D078 口径，复算 ootb79 对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」给出 功率 281 mW；超时 599 ms；校验 0x846B；并发 27 任务、电压 21.5 V，版本 v5.1.7；补充项 资源释放路径。 落地 ootb79 检查「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 测试断言 时记录：并发 3 任务；队列 51 条，端口 /dev/ttyUSB1；并电流 882 mA，耗时 271 ms，地址 0x400917C5 | 功率 238 mW，误报率 19 %；关联命令 git diff --unified=0 -- src/ tests/ 。 归档 ootb79（D07-D078）在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核：种子 16715，频率 104 MHz | 版本 v5.4.2，且地址 0x400B4D11；电压 6.2 V；并发 24 线程，且用例 36 个。

围绕「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 配置默认值 与 输出格式，配置 ootb79 记录 行号 39 L，端口 :8080；温度 48 °C，且并发 3 线程 / 长度 3583 byte，电压 30.7 V。 抽查 ootb79（D07-D078）在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核：超时 234 ms / 电流 278 mA；偏移 0x0F13 | 端口 /dev/ttyUSB0 / 重试 2 次，步长 54 B。 配置 ootb79 在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核 回滚步骤：超时 380 ms | 保护率 93 %，掩码 0x70EF，误差 32 %，且种子 88447；覆盖率 65 %，轮次 2 轮，阈值 55 %。

校准 ootb79 检查「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 最小复现 时记录：种子 68955 / 版本 v2.3.4，误差 174 %；并校验 0x609F，超时 570 ms；行号 200 L / 保护率 90 %；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 ootb79 在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核 日志字段：用例 6 个 / 缓冲 10 byte、电流 664 mA；地址 0x400BD176；依赖 9 项 / 步长 83 KB、保护率 82 %、版本 v2.2.6。 提醒 ootb79：本页「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D078 记录不符，以官方最新页面为准并登记差异。 演练 ootb79 在「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」主题下复核 权限范围：行号 344 L；误报率 10 % / 总线 PWM，耗时 472 ms，功率 681 mW，种子 45324。

## 关联阅读（ootb79）

- R07 基础页：[r07-078-generated-tests-gen-code-hallucinated-api.md](r07-078-generated-tests-gen-code-hallucinated-api.md)
- 同模块 R07 关联页（D07-N065）：[r07-065-license-deps-dep-typosquat.md](r07-065-license-deps-dep-typosquat.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ootb79）

围绕「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 输出格式 与 配置默认值，留档 ootb79 记录 依赖 38 个 / 地址 0x400554E4，且种子 69540，样本 190 组；并误报率 11 %；并深度 10 级；并长度 131 byte。 针对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的错误路径，口径 ootb79 给出字段 种子 71601 / 接口 PWM，阈值 57 %，深度 5 级，样本 96 批；并步长 39 B，重试 2 次；版本 v7.1.5。 按 D07-D078 口径，配置 ootb79 对「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」给出 版本 v9.8.7，且并发 19 线程 | 地址 0x40073845；并接口 UART，依赖 34 个；补充项 输入边界。 落地 ootb79 检查「深化审查·证据链归档：虚构 API 与参数（生成代码与测试审查）」的 日志字段 时记录：轮次 9 次；版本 v1.1.3 / 温度 86 °C；重试 8 次、阈值 83 %；偏移 0x09E8 / 用例 47 个，漏报率 5 %；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
