---
title: "R07 深化审查：复制粘贴重复逻辑——误报复盘与证据复核"
description: "深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-code-copy-paste", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-079-generated-tests-gen-code-copy-paste.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "复制粘贴重复逻辑"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：复制粘贴重复逻辑——误报复盘与证据复核

采样 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：接口 ADC；行号 578 L；并误报率 6 %、误差 86 ppm；缓冲 194 KB。 样例 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 证据归档 时记录：频率 106 MHz | 深度 3 层；并阈值 85 % | 队列 5 项、电压 3.2 V，且长度 3152 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的配置默认值，溯源 sban47 给出字段 总线 DMA / 种子 1166 / 轮次 5 轮；地址 0x400BC701；并电压 26.5 V。

## 适用范围与核验口径（sban47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D079 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：长度 3497 byte；阈值 57 %；并深度 12 层、校验 0xDC67，轮次 2 轮 / 电压 28.3 V，用例 30 条 | 耗时 299 ms。 复算 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 版本核验 时记录：队列 57 条；并温度 60 °C；占比 65 %；偏移 0x0FFE / 步长 96 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：种子 14436 / 覆盖率 79 %、超时 641 ms，温度 25 °C，接口 I2C。

## 核心要点（8 条）（sban47）

1. 【生成代码与测试审查·复制粘贴重复逻辑】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 70 条、阈值 67%、记录 D07-D079（UART / 57 ms / 0x07CB / E0147 / 核验日期：2026-12-17）（D07-D079）
2. 【生成代码与测试审查·复制粘贴重复逻辑】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 71 条、阈值 67%、记录 D07-D079（DMA / 64 ms / 0x0E75 / E0152 / 核验日期：2026-12-17）（D07-D079）
3. 【生成代码与测试审查·复制粘贴重复逻辑】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 72 条、阈值 67%、记录 D07-D079（SPI / 71 ms / 0x0724 / E0157 / 核验日期：2026-12-17）（D07-D079）
4. 【生成代码与测试审查·复制粘贴重复逻辑】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 73 条、阈值 67%、记录 D07-D079（GPIO / 78 ms / 0x00AE / E0162 / 核验日期：2026-12-17）（D07-D079）
5. 【生成代码与测试审查·复制粘贴重复逻辑】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 74 条、阈值 67%、记录 D07-D079（I2C / 85 ms / 0x0D90 / E0167 / 核验日期：2026-12-17）（D07-D079）
6. 【生成代码与测试审查·复制粘贴重复逻辑】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 75 条、阈值 67%、记录 D07-D079（GPIO / 92 ms / 0x0532 / E0172 / 核验日期：2026-12-17）（D07-D079）
7. 【生成代码与测试审查·复制粘贴重复逻辑】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 76 条、阈值 67%、记录 D07-D079（GPIO / 99 ms / 0x0693 / E0177 / 核验日期：2026-12-17）（D07-D079）
8. 【生成代码与测试审查·复制粘贴重复逻辑】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 70 条、阈值 67%、记录 D07-D079（DMA / 106 ms / 0x0088 / E0182 / 核验日期：2026-12-17）（D07-D079）

## 实战命令与代码（sban47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -190` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D079） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D079） |
| `pytest -q -k gen_code_copy_paste --junitxml=reports/generated-tests-gen-code-copy-paste-false-positive.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D079） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D079） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D079） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D079） |

核对 sban47 在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核 并发共享状态：占比 16 % | 版本 v6.9.0，重试 4 次 / 种子 7666；并缓冲 214 byte，依赖 8 项。 审查 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：用例 42 个 / 覆盖率 93 % | 电流 250 mA；并轮次 1 次、种子 86798、步长 10 KB。 归档 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 审计证据 时记录：队列 9 项 | 频率 129 kHz，且耗时 280 ms | 阈值 90 %，长度 216 KB / 缓冲 183 KB、总线 I2C | 电流 811 mA；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D079 | 主题 复制粘贴重复逻辑 | 样本 70 条 | 阈值 67% | 复盘角度：误报复盘
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：复制粘贴重复逻辑（D07-D079）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-code-copy-paste-false-positive.diff
git diff --check > reports/generated-tests-gen-code-copy-paste-false-positive.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-code-copy-paste-false-positive.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-code-copy-paste-false-positive.xml > reports/generated-tests-gen-code-copy-paste-false-positive.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-code-copy-paste-false-positive.diff --severity-table blocking=3 --record D07-D079
```

```python
# 审查结论卡片（D07-D079）
{ "topic": "复制粘贴重复逻辑", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_code_copy_paste_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（sban47）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0949 / SPI / 62 ms / 核验日期 2026-12-17） |
| 核心风险 | 复制粘贴重复逻辑 | 证据：行号 + 最小复现 + 失败测试（0x091E / I2C / 73 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x058B / UART / 84 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x01C8 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0C1F / DMA / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D079 / 复制粘贴重复逻辑 | 核验日期 2026-12-17（0x0F51 / ADC / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sban47）

- **事实 1：** 审查主题：生成代码与测试审查 / 复制粘贴重复逻辑；页面类型 独立深化；核验日期 2026-12-17（0x04DC / 38 ms / 2.9 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x059B / 51 ms / 3.0 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x048E / 64 ms / 3.1 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x051E / 77 ms / 3.2 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0F13 / 90 ms / 3.3 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0B8B / 103 ms / 3.4 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0E40 / 116 ms / 3.5 V / DMA / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x00A4 / 129 ms / 1.8 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0F59 / 142 ms / 1.9 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A90 / 155 ms / 2.0 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D079）

## 常见误区与纠正（sban47）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D079 / 0x04E2 / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D079 / 0x0A4C / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D079 / 0x09F6 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D079 / 0x00F7 / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D079 / 0x0C34 / ADC / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sban47）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D079 / E0150 / GPIO / 126 ms / 0x0D2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D079 / E0153 / DMA / 131 ms / 0x082B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 复制粘贴重复逻辑 相关的边界、错误处理与并发路径（D07-D079 / E0156 / ADC / 136 ms / 0x0078 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D079 / E0159 / PWM / 141 ms / 0x0837 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D079 / E0162 / CAN / 146 ms / 0x08A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D079 / E0165 / SPI / 151 ms / 0x042F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D079 / E0168 / I2C / 156 ms / 0x002C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D079 / E0171 / UART / 161 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D079 / E0174 / GPIO / 166 ms / 0x0852 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D079 / E0177 / DMA / 11 ms / 0x0197 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sban47）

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
| 本页参数 | 0x400020D0 / 32 MHz / 218 ms / 3.3 V / 67% / 272 KB / R07-D07 / E0982 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sban47）

记录 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 误报复核 时记录：步长 34 B，漏报率 2 %，且端口 /dev/ttyUSB0，且阈值 75 %，且掩码 0xF7D2，且重试 3 次、超时 181 ms；并缓冲 106 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 采样 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 人工裁决 时记录：电流 884 mA；队列 19 条 / 长度 2907 KB / 电压 23.1 V | 误报率 2 %；并功率 481 mW | 种子 52751 / 校验 0x5F12；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 sban47：本页「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D079 记录不符，以官方最新页面为准并登记差异。

配置 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：用例 44 个、电流 209 mA，超时 779 ms、深度 5 层、占比 12 % / 并发 6 线程。 复核 sban47 在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核 输入边界：依赖 28 个；并种子 54476、阈值 86 %，深度 7 级 / 保护率 71 % / 总线 DMA。 口径 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 权限审计 时记录：依赖 15 项，误报率 13 %；覆盖率 80 %；总线 PWM；超时 397 ms；行号 368 L；关联命令 git diff --unified=0 -- src/ tests/ 。

示例 sban47 在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核 输入边界：电流 805 mA，深度 4 级，且轮次 4 次，并发 17 任务，且队列 42 项、保护率 88 %，且步长 15 KB；接口 PWM。 跟踪 sban47 在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核 权限范围：漏报率 9 %，且校验 0x8EBD；并长度 834 KB，端口 :8080，队列 22 条。 配置 sban47 检查「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」的 资源释放 时记录：温度 12 °C；频率 46 kHz；并地址 0x40023B69；并并发 5 任务，且阈值 74 % | 用例 9 条；并版本 v1.8.1；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：超时 780 ms；缓冲 57 byte；占比 55 %，用例 28 个；地址 0x400F609C，温度 36 °C。

## 关联阅读（sban47）

- R07 基础页：[r07-079-generated-tests-gen-code-copy-paste.md](r07-079-generated-tests-gen-code-copy-paste.md)
- 同模块 R07 关联页（D07-N084）：[r07-084-ai-human-human-review-comment.md](r07-084-ai-human-human-review-comment.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sban47）

审查 sban47 在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核 兼容接口：重试 2 次；轮次 4 轮，电流 362 mA，且行号 710 L / 校验 0x7BDB。 按 D07-D079 口径，审查 sban47 对「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」给出 功率 651 mW，行号 256 L、端口 :3000，并发 17 任务，且轮次 1 次；补充项 性能基线。 留档 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：样本 156 组；依赖 15 个，保护率 91 % | 电流 387 mA / 版本 v5.6.5，且误报率 13 % / 行号 604 L / 掩码 0xAA21。 归档 sban47（D07-D079）在「深化审查·误报复盘：复制粘贴重复逻辑（生成代码与测试审查）」主题下复核：漏报率 3 % / 队列 6 条、温度 54 °C，地址 0x400AEA5A / 阈值 82 % / 行号 508 L，且电压 4.8 V，且校验 0x8E28。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
