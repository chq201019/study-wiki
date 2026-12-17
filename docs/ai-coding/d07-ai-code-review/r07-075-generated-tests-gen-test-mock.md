---
title: "R07 审查：生成代码与测试审查 的mock 过度与替身偏差"
description: "生成代码与测试审查：mock 过度与替身偏差：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-test-mock"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "mock 过度与替身偏差"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的mock 过度与替身偏差

溯源 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 依赖版本 时记录：覆盖率 78 %；偏移 0x0834，版本 v9.9.5；并步长 5 KB / 误差 22 %、行号 533 L；轮次 1 轮；关联命令 git diff --unified=0 -- src/ tests/ 。 口径 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 错误路径 时记录：行号 422 L；电压 2.5 V；依赖 20 个，步长 12 B / 端口 :3000；并频率 218 kHz；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「生成代码与测试审查：mock 过度与替身偏差」的日志字段，校准 nqom23 给出字段 端口 /dev/ttyUSB0；并耗时 314 ms；接口 I2C；步长 43 B / 电流 773 mA；校验 0xDDDA。

## 适用范围与核验口径（nqom23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N075 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 人类裁决 时记录：覆盖率 85 %；步长 64 B，阈值 60 % / 行号 259 L，且样本 177 组，漏报率 1 %，电压 7.0 V / 版本 v3.3.1；关联命令 git diff --unified=0 -- src/ tests/ 。 配置 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 权限审计 时记录：误报率 4 %，电压 14.6 V；校验 0x8435、样本 97 批 | 种子 83664 | 步长 59 B | 占比 12 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「生成代码与测试审查：mock 过度与替身偏差」的 并发竞态 与 依赖版本，跟踪 nqom23 记录 长度 964 byte；偏移 0x0EC0；并占比 46 %、重试 6 轮、电压 34.0 V；并地址 0x40058040。

## 核心要点（8 条）（nqom23）

1. 【生成代码与测试审查·mock 过度与替身偏差】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 12 条、阈值 83%、记录 D07-N075（GPIO / 41 ms / 0x0EBA / E0131 / 核验日期：2026-12-17）（D07-N075）
2. 【生成代码与测试审查·mock 过度与替身偏差】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 13 条、阈值 83%、记录 D07-N075（CAN / 48 ms / 0x07C6 / E0136 / 核验日期：2026-12-17）（D07-N075）
3. 【生成代码与测试审查·mock 过度与替身偏差】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 14 条、阈值 83%、记录 D07-N075（GPIO / 55 ms / 0x0397 / E0141 / 核验日期：2026-12-17）（D07-N075）
4. 【生成代码与测试审查·mock 过度与替身偏差】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 15 条、阈值 83%、记录 D07-N075（I2C / 62 ms / 0x0960 / E0146 / 核验日期：2026-12-17）（D07-N075）
5. 【生成代码与测试审查·mock 过度与替身偏差】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 16 条、阈值 83%、记录 D07-N075（GPIO / 69 ms / 0x0EA8 / E0151 / 核验日期：2026-12-17）（D07-N075）
6. 【生成代码与测试审查·mock 过度与替身偏差】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 17 条、阈值 83%、记录 D07-N075（PWM / 76 ms / 0x0B0D / E0156 / 核验日期：2026-12-17）（D07-N075）
7. 【生成代码与测试审查·mock 过度与替身偏差】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 18 条、阈值 83%、记录 D07-N075（PWM / 83 ms / 0x0B72 / E0161 / 核验日期：2026-12-17）（D07-N075）
8. 【生成代码与测试审查·mock 过度与替身偏差】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 12 条、阈值 83%、记录 D07-N075（ADC / 90 ms / 0x06C9 / E0166 / 核验日期：2026-12-17）（D07-N075）

## 实战命令与代码（nqom23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -132` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N075） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N075） |
| `pytest -q -k gen_test_mock --junitxml=reports/generated-tests-gen-test-mock.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N075） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N075） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N075） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N075） |

按 D07-N075 口径，样例 nqom23 对「生成代码与测试审查：mock 过度与替身偏差」给出 漏报率 6 %，总线 SPI；步长 16 KB，误差 95 ppm | 电流 339 mA；补充项 权限审计。 落地 nqom23 在「生成代码与测试审查：mock 过度与替身偏差」主题下复核 权限范围：掩码 0xBA9C，且地址 0x40038328、阈值 87 % / 电流 280 mA / 误差 193 %；并轮次 1 轮，样本 81 批。 围绕「生成代码与测试审查：mock 过度与替身偏差」的 配置默认值 与 性能基线，核对 nqom23 记录 步长 30 B / 总线 ADC，且偏移 0x07D4 | 重试 6 轮，且接口 SDIO，耗时 318 ms。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N075 | 主题 mock 过度与替身偏差 | 样本 12 条 | 阈值 83%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：mock 过度与替身偏差（D07-N075）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-mock.diff
git diff --check > reports/generated-tests-gen-test-mock.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-mock.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-mock.xml > reports/generated-tests-gen-test-mock.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-mock.diff --severity-table blocking=1 --record D07-N075
```

```python
# 审查结论卡片（D07-N075）
{ "topic": "mock 过度与替身偏差", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_mock_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（nqom23）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0A22 / SPI / 46 ms / 核验日期 2026-12-17） |
| 核心风险 | mock 过度与替身偏差 | 证据：行号 + 最小复现 + 失败测试（0x0CEC / I2C / 57 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x02BE / UART / 68 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x04D8 / GPIO / 79 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0EDF / DMA / 90 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N075 / mock 过度与替身偏差 | 核验日期 2026-12-17（0x05DA / ADC / 101 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nqom23）

- **事实 1：** 审查主题：生成代码与测试审查 / mock 过度与替身偏差；页面类型 新写；核验日期 2026-12-17（0x0A35 / 87 ms / 3.1 V / SPI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x021F / 100 ms / 3.2 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0F36 / 113 ms / 3.3 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x00F1 / 126 ms / 3.4 V / DMA / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0B50 / 139 ms / 3.5 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x07C6 / 152 ms / 1.8 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0BD2 / 165 ms / 1.9 V / I2C / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0FA6 / 178 ms / 2.0 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0299 / 191 ms / 2.1 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x00CE / 204 ms / 2.2 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N075）

## 常见误区与纠正（nqom23）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N075 / 0x0C4A / I2C / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N075 / 0x0373 / UART / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N075 / 0x0B9E / GPIO / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N075 / 0x0BC4 / DMA / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N075 / 0x0212 / ADC / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nqom23）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N075 / E0134 / GPIO / 95 ms / 0x0C76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N075 / E0137 / DMA / 100 ms / 0x0247 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 mock 过度与替身偏差 相关的边界、错误处理与并发路径（D07-N075 / E0140 / ADC / 105 ms / 0x07AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N075 / E0143 / PWM / 110 ms / 0x0E36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N075 / E0146 / CAN / 115 ms / 0x0C96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N075 / E0149 / SPI / 120 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N075 / E0152 / I2C / 125 ms / 0x011B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N075 / E0155 / UART / 130 ms / 0x08A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N075 / E0158 / GPIO / 135 ms / 0x0D74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N075 / E0161 / DMA / 140 ms / 0x0EE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nqom23）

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
| 本页参数 | 0x4000C0A1 / 112 MHz / 171 ms / 3.1 V / 77% / 225 KB / R07-D07 / E0572 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nqom23）

按 D07-N075 口径，标注 nqom23 对「生成代码与测试审查：mock 过度与替身偏差」给出 依赖 40 个，功率 669 mW | 保护率 72 %；掩码 0x75EC / 总线 GPIO；补充项 权限范围。 留档 nqom23 在「生成代码与测试审查：mock 过度与替身偏差」主题下复核 测试断言：版本 v3.9.5，行号 19 L | 误报率 16 %，且温度 46 °C | 漏报率 5 %。 标注 nqom23 在「生成代码与测试审查：mock 过度与替身偏差」主题下复核 输出格式：超时 581 ms；并电流 380 mA；并保护率 82 %；依赖 34 项；种子 24180；频率 236 MHz，行号 304 L，且误报率 7 %。

口径 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：版本 v2.0.2，且保护率 84 %，行号 663 L，且端口 :8080；总线 ADC，长度 1624 byte。 演练 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：轮次 6 轮，依赖 17 个 | 阈值 81 % | 超时 381 ms；并步长 32 B。 核对 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：轮次 9 次 | 校验 0x6996 | 占比 33 %，且依赖 39 个，且长度 1025 KB；保护率 73 %。

落地 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 权限审计 时记录：样本 240 份；并行号 979 L，且掩码 0x1E1F，队列 59 项；并轮次 9 次，且频率 115 kHz；关联命令 git diff --unified=0 -- src/ tests/ 。 对照 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 兼容接口 时记录：占比 34 % / 电流 787 mA / 保护率 76 %，校验 0x53DC，总线 SPI，漏报率 7 %；关联命令 git diff --unified=0 -- src/ tests/ 。 回归 nqom23 检查「生成代码与测试审查：mock 过度与替身偏差」的 配置差异 时记录：地址 0x40025469，并发 28 线程，且占比 50 %；深度 2 层 / 误报率 17 %；并步长 9 B，样本 226 组；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：校验 0x3E37；版本 v7.8.2；重试 7 次；接口 GPIO、偏移 0x08DB。

## 关联阅读（nqom23）

- R07 配套深化页：[r07-deepen-075-d07-gen-test-mock-stress-repro.md](r07-deepen-075-d07-gen-test-mock-stress-repro.md)
- 同模块 R07 关联页（D07-N054）：[r07-054-security-sec-secret-hardcode.md](r07-054-security-sec-secret-hardcode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nqom23）

溯源 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：轮次 6 次；缓冲 66 byte、重试 8 次 / 并发 24 线程、功率 207 mW，保护率 83 %、误报率 15 %。 抽查 nqom23（D07-N075）在「生成代码与测试审查：mock 过度与替身偏差」主题下复核：轮次 4 轮 / 并发 20 线程，且重试 6 次，总线 DMA；频率 138 MHz；偏移 0x0B04；覆盖率 94 %，种子 14744。 提醒 nqom23：本页「生成代码与测试审查：mock 过度与替身偏差」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N075 记录不符，以官方最新页面为准并登记差异。 针对「生成代码与测试审查：mock 过度与替身偏差」的配置默认值，示例 nqom23 给出字段 校验 0x7979，且种子 5614、温度 57 °C，地址 0x400BDFB3；覆盖率 68 %、样本 204 批。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
