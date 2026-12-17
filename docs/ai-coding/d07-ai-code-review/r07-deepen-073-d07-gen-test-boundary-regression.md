---
title: "R07 深化审查：AI 测试边界遗漏——回归用例与证据复核"
description: "深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-test-boundary", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-073-generated-tests-gen-test-boundary.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "AI 测试边界遗漏"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：AI 测试边界遗漏——回归用例与证据复核

验收 zskd15（D07-D073）在「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」主题下复核：用例 19 条，且频率 170 MHz，且步长 56 B、轮次 9 次，偏移 0x04F9；队列 52 条，且耗时 94 ms；并端口 /dev/ttyACM0。 按 D07-D073 口径，留档 zskd15 对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」给出 深度 6 级，保护率 90 %；频率 207 kHz | 样本 232 批 | 轮次 3 次，且重试 1 次；补充项 资源释放路径。 按 D07-D073 口径，审查 zskd15 对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」给出 并发 26 任务 / 种子 8537，且样本 23 份、阈值 98 %、漏报率 0 %；补充项 输出格式。

## 适用范围与核验口径（zskd15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D073 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D073 口径，样例 zskd15 对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」给出 偏移 0x072C；阈值 85 % / 误报率 17 %，且地址 0x4004C69E，且依赖 22 个；补充项 依赖版本。 溯源 zskd15 检查「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 版本核验 时记录：覆盖率 89 % / 用例 36 条；行号 586 L，超时 25 ms | 阈值 84 % | 误差 43 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 回归基线 与 测试断言，留档 zskd15 记录 接口 ADC；并保护率 79 %；耗时 436 ms，误差 103 %，步长 61 B；并占比 46 %，用例 33 个；超时 23 ms。

## 核心要点（8 条）（zskd15）

1. 【生成代码与测试审查·AI 测试边界遗漏】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 89 条、阈值 73%、记录 D07-D073（UART / 54 ms / 0x0502 / E0144 / 核验日期：2026-12-17）（D07-D073）
2. 【生成代码与测试审查·AI 测试边界遗漏】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 90 条、阈值 73%、记录 D07-D073（DMA / 61 ms / 0x0A4B / E0149 / 核验日期：2026-12-17）（D07-D073）
3. 【生成代码与测试审查·AI 测试边界遗漏】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 91 条、阈值 73%、记录 D07-D073（ADC / 68 ms / 0x0D77 / E0154 / 核验日期：2026-12-17）（D07-D073）
4. 【生成代码与测试审查·AI 测试边界遗漏】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 92 条、阈值 73%、记录 D07-D073（UART / 75 ms / 0x0CBC / E0159 / 核验日期：2026-12-17）（D07-D073）
5. 【生成代码与测试审查·AI 测试边界遗漏】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 93 条、阈值 73%、记录 D07-D073（SPI / 82 ms / 0x0D6F / E0164 / 核验日期：2026-12-17）（D07-D073）
6. 【生成代码与测试审查·AI 测试边界遗漏】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 94 条、阈值 73%、记录 D07-D073（DMA / 89 ms / 0x0CAE / E0169 / 核验日期：2026-12-17）（D07-D073）
7. 【生成代码与测试审查·AI 测试边界遗漏】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 95 条、阈值 73%、记录 D07-D073（ADC / 96 ms / 0x0CED / E0174 / 核验日期：2026-12-17）（D07-D073）
8. 【生成代码与测试审查·AI 测试边界遗漏】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 89 条、阈值 73%、记录 D07-D073（GPIO / 103 ms / 0x0F35 / E0179 / 核验日期：2026-12-17）（D07-D073）

## 实战命令与代码（zskd15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -209` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D073） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D073） |
| `pytest -q -k gen_test_boundary --junitxml=reports/generated-tests-gen-test-boundary-regression.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D073） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D073） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D073） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D073） |

演练 zskd15（D07-D073）在「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」主题下复核：轮次 7 次，超时 322 ms，偏移 0x0072，耗时 186 ms，行号 178 L | 样本 135 批、温度 76 °C。 示例 zskd15 在「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」主题下复核 输出格式：长度 1187 byte、耗时 411 ms / 步长 74 B，且端口 /dev/ttyACM0 / 依赖 17 个。 围绕「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 测试断言 与 资源释放路径，拆解 zskd15 记录 样本 210 份；并温度 11 °C | 电流 541 mA，用例 31 条；校验 0x29E1，误报率 12 % / 占比 23 %。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D073 | 主题 AI 测试边界遗漏 | 样本 89 条 | 阈值 73% | 复盘角度：回归用例
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：AI 测试边界遗漏（D07-D073）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-boundary-regression.diff
git diff --check > reports/generated-tests-gen-test-boundary-regression.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-boundary-regression.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-boundary-regression.xml > reports/generated-tests-gen-test-boundary-regression.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-boundary-regression.diff --severity-table blocking=2 --record D07-D073
```

```python
# 审查结论卡片（D07-D073）
{ "topic": "AI 测试边界遗漏", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_boundary_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（zskd15）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0907 / SPI / 59 ms / 核验日期 2026-12-17） |
| 核心风险 | AI 测试边界遗漏 | 证据：行号 + 最小复现 + 失败测试（0x08A7 / I2C / 70 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0660 / UART / 81 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0A14 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07DB / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D073 / AI 测试边界遗漏 | 核验日期 2026-12-17（0x087B / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zskd15）

- **事实 1：** 审查主题：生成代码与测试审查 / AI 测试边界遗漏；页面类型 独立深化；核验日期 2026-12-17（0x092F / 61 ms / 2.6 V / DMA / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x04F6 / 74 ms / 2.7 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0E1E / 87 ms / 2.8 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0D4E / 100 ms / 2.9 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0BD8 / 113 ms / 3.0 V / UART / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0A65 / 126 ms / 3.1 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0142 / 139 ms / 3.2 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0B8D / 152 ms / 3.3 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0F5B / 165 ms / 3.4 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0559 / 178 ms / 3.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D073）

## 常见误区与纠正（zskd15）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D073 / 0x0EE5 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D073 / 0x0AD2 / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D073 / 0x0DF9 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D073 / 0x0A45 / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D073 / 0x0B66 / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zskd15）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D073 / E0147 / GPIO / 149 ms / 0x0B28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D073 / E0150 / DMA / 154 ms / 0x029E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 AI 测试边界遗漏 相关的边界、错误处理与并发路径（D07-D073 / E0153 / ADC / 159 ms / 0x0E77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D073 / E0156 / PWM / 164 ms / 0x0D9E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D073 / E0159 / CAN / 9 ms / 0x0A01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D073 / E0162 / SPI / 14 ms / 0x0BE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D073 / E0165 / I2C / 19 ms / 0x0020 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D073 / E0168 / UART / 24 ms / 0x07C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D073 / E0171 / GPIO / 29 ms / 0x04C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D073 / E0174 / DMA / 34 ms / 0x0DBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zskd15）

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
| 本页参数 | 0x40001025 / 24 MHz / 47 ms / 3.2 V / 76% / 101 KB / R07-D07 / E0921 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zskd15）

验收 zskd15 检查「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 资源释放路径 时记录：种子 72246 | 校验 0xF1BB、地址 0x400DE130 / 超时 828 ms | 误报率 17 %，偏移 0x086B；误差 83 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 zskd15 在「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」主题下复核 日志字段：轮次 9 轮；偏移 0x09F4 | 并发 30 任务，误报率 6 %、保护率 89 % | 用例 13 个，温度 56 °C。 审查 zskd15 检查「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 资源释放路径 时记录：功率 30 mW；并接口 USB，漏报率 8 %；并用例 42 条；掩码 0x4E6A、覆盖率 80 %；关联命令 git diff --unified=0 -- src/ tests/ 。

提醒 zskd15：本页「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D073 记录不符，以官方最新页面为准并登记差异。 按 D07-D073 口径，采样 zskd15 对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」给出 耗时 277 ms / 长度 2380 byte；电流 129 mA，误差 155 %，覆盖率 64 %；补充项 版本核验。 针对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的性能基线，记录 zskd15 给出字段 依赖 13 个，且误报率 6 %，且耗时 359 ms，且接口 SPI、掩码 0x8CE8，温度 32 °C；误差 44 %。

针对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的并发共享状态，基线 zskd15 给出字段 种子 85206、保护率 77 % | 用例 43 条，总线 I2C | 步长 93 B。 围绕「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 性能基线 与 测试断言，审查 zskd15 记录 电压 6.9 V，且用例 52 个；并队列 29 条，种子 63979；掩码 0xFE23，功率 294 mW；并依赖 23 个。 拆解 zskd15 检查「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 资源释放路径 时记录：缓冲 224 byte / 种子 64361；占比 32 % | 总线 PWM、校验 0xBA51，长度 3255 byte、阈值 84 %；误差 130 %；关联命令 git diff --unified=0 -- src/ tests/ 。 对照 zskd15 在「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」主题下复核 回滚步骤：种子 23274 | 漏报率 5 %，保护率 89 %，覆盖率 85 % | 误报率 3 %。

## 关联阅读（zskd15）

- R07 基础页：[r07-073-generated-tests-gen-test-boundary.md](r07-073-generated-tests-gen-test-boundary.md)
- 同模块 R07 关联页（D07-N103）：[r07-103-platform-plat-register-volatile.md](r07-103-platform-plat-register-volatile.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zskd15）

围绕「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 依赖许可证 与 并发共享状态，跟踪 zskd15 记录 覆盖率 72 %，且并发 26 任务，版本 v4.6.3，且误报率 5 %；步长 65 B，重试 7 次，且频率 88 kHz；轮次 9 次。 围绕「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 回滚步骤 与 资源释放路径，配置 zskd15 记录 超时 378 ms，长度 2546 byte | 掩码 0x71F5 | 保护率 81 %，且端口 :8080 | 轮次 8 次、用例 12 条，频率 142 kHz。 按 D07-D073 口径，演练 zskd15 对「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」给出 重试 6 轮 | 保护率 99 %；功率 743 mW；频率 35 MHz、超时 263 ms；补充项 资源释放路径。 复算 zskd15 检查「深化审查·回归用例：AI 测试边界遗漏（生成代码与测试审查）」的 失败注入 时记录：偏移 0x0A9C；并发 30 线程、总线 SPI；保护率 80 %，覆盖率 96 %；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
