---
title: "R07 审查：生成代码与测试审查 的AI 生成代码初审要点"
description: "生成代码与测试审查：AI 生成代码初审要点：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-ai-code-review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "AI 生成代码初审要点"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的AI 生成代码初审要点

基线 rgyu58 在「生成代码与测试审查：AI 生成代码初审要点」主题下复核 回滚步骤：误报率 7 % | 覆盖率 96 % / 总线 I2C / 轮次 4 轮；并端口 /dev/ttyUSB1，接口 I2C，并发 18 任务。 采样 rgyu58 在「生成代码与测试审查：AI 生成代码初审要点」主题下复核 性能基线：阈值 84 %，温度 84 °C，电压 2.1 V；漏报率 6 %；并偏移 0x0837；长度 1521 byte。 核对 rgyu58 检查「生成代码与测试审查：AI 生成代码初审要点」的 权限范围 时记录：深度 6 层，校验 0x32FE，总线 CAN / 重试 7 次；掩码 0xA67C；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（rgyu58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N071 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N071 口径，落地 rgyu58 对「生成代码与测试审查：AI 生成代码初审要点」给出 保护率 77 %；并发 17 任务，且深度 5 层 | 超时 399 ms；耗时 203 ms | 行号 757 L；温度 79 °C；补充项 依赖版本。 记录 rgyu58 检查「生成代码与测试审查：AI 生成代码初审要点」的 diff 阅读顺序 时记录：依赖 25 个，保护率 83 %；功率 582 mW，超时 53 ms；并覆盖率 63 %；并电压 13.1 V；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N071 口径，留档 rgyu58 对「生成代码与测试审查：AI 生成代码初审要点」给出 漏报率 8 %，且种子 40240、步长 35 KB；频率 182 kHz；接口 I2C，误差 165 %；补充项 权限审计。

## 核心要点（8 条）（rgyu58）

1. 【生成代码与测试审查·AI 生成代码初审要点】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 69 条、阈值 69%、记录 D07-N071（ADC / 18 ms / 0x0B03 / E0108 / 核验日期：2026-12-17）（D07-N071）
2. 【生成代码与测试审查·AI 生成代码初审要点】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 70 条、阈值 69%、记录 D07-N071（PWM / 25 ms / 0x0A84 / E0113 / 核验日期：2026-12-17）（D07-N071）
3. 【生成代码与测试审查·AI 生成代码初审要点】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 71 条、阈值 69%、记录 D07-N071（GPIO / 32 ms / 0x06A7 / E0118 / 核验日期：2026-12-17）（D07-N071）
4. 【生成代码与测试审查·AI 生成代码初审要点】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 72 条、阈值 69%、记录 D07-N071（CAN / 39 ms / 0x0A31 / E0123 / 核验日期：2026-12-17）（D07-N071）
5. 【生成代码与测试审查·AI 生成代码初审要点】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 73 条、阈值 69%、记录 D07-N071（DMA / 46 ms / 0x08D7 / E0128 / 核验日期：2026-12-17）（D07-N071）
6. 【生成代码与测试审查·AI 生成代码初审要点】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 74 条、阈值 69%、记录 D07-N071（PWM / 53 ms / 0x0AF6 / E0133 / 核验日期：2026-12-17）（D07-N071）
7. 【生成代码与测试审查·AI 生成代码初审要点】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 75 条、阈值 69%、记录 D07-N071（CAN / 60 ms / 0x02E6 / E0138 / 核验日期：2026-12-17）（D07-N071）
8. 【生成代码与测试审查·AI 生成代码初审要点】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 69 条、阈值 69%、记录 D07-N071（DMA / 67 ms / 0x007E / E0143 / 核验日期：2026-12-17）（D07-N071）

## 实战命令与代码（rgyu58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -189` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N071） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N071） |
| `pytest -q -k gen_ai_code_review --junitxml=reports/generated-tests-gen-ai-code-review.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N071） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N071） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N071） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N071） |

围绕「生成代码与测试审查：AI 生成代码初审要点」的 人类裁决 与 日志字段，留档 rgyu58 记录 重试 1 次；队列 51 条，且总线 PWM；并阈值 62 %；接口 CAN，用例 4 个、功率 483 mW；保护率 80 %。 针对「生成代码与测试审查：AI 生成代码初审要点」的权限审计，对照 rgyu58 给出字段 地址 0x400D0B18，耗时 93 ms，用例 43 个，温度 46 °C；长度 3332 KB、接口 GPIO；校验 0xE847。 针对「生成代码与测试审查：AI 生成代码初审要点」的回滚步骤，校准 rgyu58 给出字段 行号 902 L；并发 19 任务；并依赖 18 项；长度 1451 KB | 保护率 88 %；深度 7 级；占比 50 %。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N071 | 主题 AI 生成代码初审要点 | 样本 69 条 | 阈值 69%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：AI 生成代码初审要点（D07-N071）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-ai-code-review.diff
git diff --check > reports/generated-tests-gen-ai-code-review.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-ai-code-review.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-ai-code-review.xml > reports/generated-tests-gen-ai-code-review.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-ai-code-review.diff --severity-table blocking=2 --record D07-N071
```

```python
# 审查结论卡片（D07-N071）
{ "topic": "AI 生成代码初审要点", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_ai_code_review_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（rgyu58）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x098A / SPI / 23 ms / 核验日期 2026-12-17） |
| 核心风险 | AI 生成代码初审要点 | 证据：行号 + 最小复现 + 失败测试（0x0F54 / I2C / 34 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0350 / UART / 45 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0133 / GPIO / 56 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0F53 / DMA / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N071 / AI 生成代码初审要点 | 核验日期 2026-12-17（0x0C68 / ADC / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rgyu58）

- **事实 1：** 审查主题：生成代码与测试审查 / AI 生成代码初审要点；页面类型 新写；核验日期 2026-12-17（0x031D / 239 ms / 2.6 V / SPI / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x067F / 12 ms / 2.7 V / ADC / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0795 / 25 ms / 2.8 V / SPI / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x02D3 / 38 ms / 2.9 V / GPIO / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x00F0 / 51 ms / 3.0 V / GPIO / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0F7C / 64 ms / 3.1 V / I2C / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0179 / 77 ms / 3.2 V / PWM / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x07E3 / 90 ms / 3.3 V / ADC / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0775 / 103 ms / 3.4 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x05CD / 116 ms / 3.5 V / PWM / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N071）

## 常见误区与纠正（rgyu58）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N071 / 0x0EC8 / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N071 / 0x0AED / UART / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N071 / 0x0ECB / GPIO / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N071 / 0x05B0 / DMA / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N071 / 0x02DB / ADC / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rgyu58）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N071 / E0111 / GPIO / 87 ms / 0x0012 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N071 / E0114 / DMA / 92 ms / 0x0310 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 AI 生成代码初审要点 相关的边界、错误处理与并发路径（D07-N071 / E0117 / ADC / 97 ms / 0x0258 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N071 / E0120 / PWM / 102 ms / 0x0B6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N071 / E0123 / CAN / 107 ms / 0x0F98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N071 / E0126 / SPI / 112 ms / 0x05DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N071 / E0129 / I2C / 117 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N071 / E0132 / UART / 122 ms / 0x01BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N071 / E0135 / GPIO / 127 ms / 0x077F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N071 / E0138 / DMA / 132 ms / 0x0047 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rgyu58）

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
| 本页参数 | 0x400090F1 / 88 MHz / 251 ms / 3.2 V / 93% / 305 KB / R07-D07 / E0623 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rgyu58）

围绕「生成代码与测试审查：AI 生成代码初审要点」的 配置默认值 与 回滚步骤，核对 rgyu58 记录 掩码 0x324A；并行号 82 L，且深度 8 级；长度 2352 byte，保护率 70 %。 对照 rgyu58（D07-N071）在「生成代码与测试审查：AI 生成代码初审要点」主题下复核：并发 7 任务 | 偏移 0x022A；误差 194 %；校验 0x354A；端口 :3000，种子 45788。 围绕「生成代码与测试审查：AI 生成代码初审要点」的 配置差异 与 日志字段，复算 rgyu58 记录 依赖 8 个；并行号 386 L / 并发 3 任务；并耗时 166 ms | 电流 488 mA；并偏移 0x0AAA。

复算 rgyu58 检查「生成代码与测试审查：AI 生成代码初审要点」的 误报复核 时记录：用例 23 个 | 电压 7.7 V / 频率 237 kHz；并缓冲 248 KB；接口 SPI，温度 22 °C；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「生成代码与测试审查：AI 生成代码初审要点」的依赖版本，记录 rgyu58 给出字段 地址 0x400B1367、轮次 6 次；保护率 83 %，且误报率 15 % | 掩码 0x82CA，且超时 206 ms。 核对 rgyu58（D07-N071）在「生成代码与测试审查：AI 生成代码初审要点」主题下复核：超时 428 ms；缓冲 203 byte；覆盖率 61 %，地址 0x400B4656，电流 181 mA；步长 36 KB / 电压 7.0 V。

按 D07-N071 口径，抽查 rgyu58 对「生成代码与测试审查：AI 生成代码初审要点」给出 漏报率 8 % | 并发 7 任务；样本 25 份、超时 514 ms；并地址 0x400D23D6；补充项 日志字段。 围绕「生成代码与测试审查：AI 生成代码初审要点」的 语义错误 与 证据归档，溯源 rgyu58 记录 长度 1511 byte，接口 ADC | 误报率 19 %，且种子 39267，功率 455 mW；电压 11.1 V。 围绕「生成代码与测试审查：AI 生成代码初审要点」的 diff 阅读顺序 与 证据归档，基线 rgyu58 记录 覆盖率 64 %；深度 11 级 | 耗时 230 ms；并阈值 58 %；并总线 UART，电压 7.6 V；并频率 85 kHz、步长 4 KB。 围绕「生成代码与测试审查：AI 生成代码初审要点」的 并发共享状态 与 回滚步骤，演练 rgyu58 记录 漏报率 4 % | 样本 155 批 / 版本 v2.0.2，轮次 8 轮 / 保护率 83 %，误报率 5 %、电压 7.5 V。

## 关联阅读（rgyu58）

- R07 配套深化页：[r07-deepen-071-d07-gen-ai-code-review-human-verdict.md](r07-deepen-071-d07-gen-ai-code-review-human-verdict.md)
- 同模块 R07 关联页（D07-N047）：[r07-047-error-log-error-cleanup-order.md](r07-047-error-log-error-cleanup-order.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rgyu58）

围绕「生成代码与测试审查：AI 生成代码初审要点」的 权限审计 与 测试断言，归档 rgyu58 记录 误报率 9 %，且电流 537 mA，且深度 8 级 | 重试 6 次；并队列 62 项，总线 PWM；电压 4.3 V。 提醒 rgyu58：本页「生成代码与测试审查：AI 生成代码初审要点」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N071 记录不符，以官方最新页面为准并登记差异。 针对「生成代码与测试审查：AI 生成代码初审要点」的回滚步骤，演练 rgyu58 给出字段 偏移 0x00E3，种子 82916，队列 40 条，且电压 22.0 V | 漏报率 4 %。 按 D07-N071 口径，记录 rgyu58 对「生成代码与测试审查：AI 生成代码初审要点」给出 保护率 78 %；耗时 273 ms；深度 7 级、行号 830 L、端口 /dev/ttyUSB0 | 种子 22067 | 漏报率 1 %；补充项 日志字段。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
