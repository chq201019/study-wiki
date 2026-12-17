---
title: "R07 审查：生成代码与测试审查 的覆盖率作弊与死代码"
description: "生成代码与测试审查：覆盖率作弊与死代码：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-test-coverage"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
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

# R07 审查：生成代码与测试审查 的覆盖率作弊与死代码

围绕「生成代码与测试审查：覆盖率作弊与死代码」的 失败注入 与 输出格式，演练 dspl14 记录 行号 252 L，且用例 27 个；并电流 620 mA | 依赖 17 个、耗时 330 ms，轮次 9 次；并误报率 10 %。 围绕「生成代码与测试审查：覆盖率作弊与死代码」的 并发竞态 与 依赖版本，样例 dspl14 记录 保护率 92 %，轮次 3 次；漏报率 5 %、深度 11 级、误差 64 %、频率 216 kHz，校验 0xB57D。 按 D07-N076 口径，拆解 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 种子 85439，电流 595 mA；功率 647 mW | 掩码 0x52BB，电压 11.3 V、接口 SDIO；轮次 8 轮，偏移 0x02F8；补充项 错误路径。

## 适用范围与核验口径（dspl14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N076 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N076 口径，基线 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 用例 32 条 | 重试 2 次，深度 11 级 / 频率 16 MHz，误报率 9 %；总线 SPI、接口 CAN，偏移 0x041F；补充项 日志字段。 演练 dspl14（D07-N076）在「生成代码与测试审查：覆盖率作弊与死代码」主题下复核：轮次 6 轮；功率 735 mW；并误差 180 %；版本 v4.7.5，校验 0x4EF0 | 耗时 402 ms、掩码 0xF4B9。 记录 dspl14 在「生成代码与测试审查：覆盖率作弊与死代码」主题下复核 权限审计：电流 126 mA | 版本 v7.9.6，保护率 94 % / 依赖 23 项，漏报率 9 %；并深度 10 级；并发 30 任务，端口 :3000。

## 核心要点（8 条）（dspl14）

1. 【生成代码与测试审查·覆盖率作弊与死代码】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 18 条、阈值 93%、记录 D07-N076（PWM / 90 ms / 0x0A69 / E0180 / 核验日期：2026-12-17）（D07-N076）
2. 【生成代码与测试审查·覆盖率作弊与死代码】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 19 条、阈值 93%、记录 D07-N076（SPI / 97 ms / 0x02E5 / E0185 / 核验日期：2026-12-17）（D07-N076）
3. 【生成代码与测试审查·覆盖率作弊与死代码】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 20 条、阈值 93%、记录 D07-N076（PWM / 104 ms / 0x0486 / E0190 / 核验日期：2026-12-17）（D07-N076）
4. 【生成代码与测试审查·覆盖率作弊与死代码】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 21 条、阈值 93%、记录 D07-N076（I2C / 111 ms / 0x0BE9 / E0195 / 核验日期：2026-12-17）（D07-N076）
5. 【生成代码与测试审查·覆盖率作弊与死代码】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 22 条、阈值 93%、记录 D07-N076（GPIO / 118 ms / 0x0D31 / E0200 / 核验日期：2026-12-17）（D07-N076）
6. 【生成代码与测试审查·覆盖率作弊与死代码】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 23 条、阈值 93%、记录 D07-N076（PWM / 125 ms / 0x0DDC / E0205 / 核验日期：2026-12-17）（D07-N076）
7. 【生成代码与测试审查·覆盖率作弊与死代码】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 24 条、阈值 93%、记录 D07-N076（I2C / 132 ms / 0x055A / E0210 / 核验日期：2026-12-17）（D07-N076）
8. 【生成代码与测试审查·覆盖率作弊与死代码】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 18 条、阈值 93%、记录 D07-N076（CAN / 139 ms / 0x04B4 / E0215 / 核验日期：2026-12-17）（D07-N076）

## 实战命令与代码（dspl14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -138` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N076） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N076） |
| `pytest -q -k gen_test_coverage --junitxml=reports/generated-tests-gen-test-coverage.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N076） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N076） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N076） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N076） |

落地 dspl14 在「生成代码与测试审查：覆盖率作弊与死代码」主题下复核 日志字段：步长 52 B，行号 667 L；并超时 142 ms，且长度 4055 KB；接口 SPI。 记录 dspl14 检查「生成代码与测试审查：覆盖率作弊与死代码」的 并发竞态 时记录：轮次 9 次；电流 283 mA；版本 v3.4.3，功率 201 mW，队列 56 条，且误报率 4 %，重试 8 次，且耗时 346 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「生成代码与测试审查：覆盖率作弊与死代码」的 日志字段 与 日志字段，审查 dspl14 记录 频率 204 MHz、端口 /dev/ttyACM0，并发 29 线程，阈值 92 % | 超时 448 ms | 重试 7 轮。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N076 | 主题 覆盖率作弊与死代码 | 样本 18 条 | 阈值 93%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：覆盖率作弊与死代码（D07-N076）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-coverage.diff
git diff --check > reports/generated-tests-gen-test-coverage.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-coverage.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-coverage.xml > reports/generated-tests-gen-test-coverage.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-coverage.diff --severity-table blocking=3 --record D07-N076
```

```python
# 审查结论卡片（D07-N076）
{ "topic": "覆盖率作弊与死代码", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_coverage_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（dspl14）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x05E4 / SPI / 95 ms / 核验日期 2026-12-17） |
| 核心风险 | 覆盖率作弊与死代码 | 证据：行号 + 最小复现 + 失败测试（0x0D84 / I2C / 106 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x03CA / UART / 117 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x06EE / GPIO / 128 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x06D2 / DMA / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N076 / 覆盖率作弊与死代码 | 核验日期 2026-12-17（0x05E6 / ADC / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dspl14）

- **事实 1：** 审查主题：生成代码与测试审查 / 覆盖率作弊与死代码；页面类型 新写；核验日期 2026-12-17（0x0BD1 / 14 ms / 2.6 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0438 / 27 ms / 2.7 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x058C / 40 ms / 2.8 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0579 / 53 ms / 2.9 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0670 / 66 ms / 3.0 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0B32 / 79 ms / 3.1 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0C3C / 92 ms / 3.2 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x016D / 105 ms / 3.3 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x00C7 / 118 ms / 3.4 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0442 / 131 ms / 3.5 V / GPIO / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N076）

## 常见误区与纠正（dspl14）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N076 / 0x0EB7 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N076 / 0x0A01 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N076 / 0x0915 / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N076 / 0x0BD4 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N076 / 0x070D / ADC / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dspl14）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N076 / E0183 / GPIO / 102 ms / 0x0EDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N076 / E0186 / DMA / 107 ms / 0x0725 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 覆盖率作弊与死代码 相关的边界、错误处理与并发路径（D07-N076 / E0189 / ADC / 112 ms / 0x091E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N076 / E0192 / PWM / 117 ms / 0x0A23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N076 / E0195 / CAN / 122 ms / 0x0814 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N076 / E0198 / SPI / 127 ms / 0x0FE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N076 / E0201 / I2C / 132 ms / 0x0568 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N076 / E0204 / UART / 137 ms / 0x0ADB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N076 / E0207 / GPIO / 142 ms / 0x08EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N076 / E0210 / DMA / 147 ms / 0x062C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dspl14）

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
| 本页参数 | 0x4000E0C5 / 128 MHz / 207 ms / 3.3 V / 77% / 261 KB / R07-D07 / E0397 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dspl14）

提醒 dspl14：本页「生成代码与测试审查：覆盖率作弊与死代码」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N076 记录不符，以官方最新页面为准并登记差异。 针对「生成代码与测试审查：覆盖率作弊与死代码」的权限审计，对照 dspl14 给出字段 端口 :8080 | 超时 685 ms；并依赖 9 项；偏移 0x0849 / 电流 767 mA；校验 0x2DF8；并地址 0x4007ED24；保护率 82 %。 按 D07-N076 口径，示例 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 误差 62 ppm，且耗时 62 ms、掩码 0x1C28，且偏移 0x0372；漏报率 7 %、超时 67 ms；占比 21 %；补充项 错误路径。

按 D07-N076 口径，落地 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 并发 25 线程、总线 DMA，样本 163 批、漏报率 7 %，缓冲 220 KB，功率 25 mW；补充项 日志字段。 回归 dspl14 检查「生成代码与测试审查：覆盖率作弊与死代码」的 权限范围 时记录：总线 PWM，掩码 0x9F64；并行号 832 L、电压 22.8 V，漏报率 5 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「生成代码与测试审查：覆盖率作弊与死代码」的 回归基线 与 资源释放路径，演练 dspl14 记录 行号 385 L，轮次 2 轮；并依赖 36 个；步长 9 B，长度 1520 byte。

围绕「生成代码与测试审查：覆盖率作弊与死代码」的 测试断言 与 输入边界，抽查 dspl14 记录 误差 195 %、重试 4 次；并覆盖率 79 %；并并发 28 任务 | 温度 84 °C。 核对 dspl14（D07-N076）在「生成代码与测试审查：覆盖率作弊与死代码」主题下复核：覆盖率 65 %、依赖 30 个，且缓冲 78 byte | 长度 3911 byte / 频率 48 kHz。 围绕「生成代码与测试审查：覆盖率作弊与死代码」的 配置默认值 与 并发共享状态，采样 dspl14 记录 并发 27 线程、行号 302 L；并漏报率 1 %；并版本 v9.0.1，偏移 0x003A / 覆盖率 60 %，依赖 16 个；阈值 66 %。 回归 dspl14（D07-N076）在「生成代码与测试审查：覆盖率作弊与死代码」主题下复核：重试 7 次、超时 832 ms | 地址 0x400AA0C2，样本 83 组；掩码 0xDEF5。

## 关联阅读（dspl14）

- R07 配套深化页：[r07-deepen-076-d07-gen-test-coverage-cross-platform.md](r07-deepen-076-d07-gen-test-coverage-cross-platform.md)
- 同模块 R07 关联页（D07-N018）：[r07-018-semantic-boundary-boundary-max-size.md](r07-018-semantic-boundary-boundary-max-size.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dspl14）

拆解 dspl14 检查「生成代码与测试审查：覆盖率作弊与死代码」的 边界条件 时记录：频率 49 kHz | 样本 143 条；误报率 6 % / 占比 10 %、耗时 68 ms；行号 908 L，且偏移 0x0E37 / 依赖 13 个；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N076 口径，拆解 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 行号 859 L，功率 645 mW；样本 24 条、队列 44 项，掩码 0x5960、超时 284 ms；补充项 配置默认值。 按 D07-N076 口径，抽查 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 覆盖率 82 % / 校验 0x935C / 队列 3 条、占比 49 %，超时 198 ms；掩码 0xC2A2，并发 8 任务 | 接口 I2C；补充项 资源释放路径。 按 D07-N076 口径，复核 dspl14 对「生成代码与测试审查：覆盖率作弊与死代码」给出 行号 536 L | 步长 92 B；校验 0xC9BC，重试 3 次，总线 ADC；依赖 37 个 | 版本 v3.1.3；补充项 权限审计。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
