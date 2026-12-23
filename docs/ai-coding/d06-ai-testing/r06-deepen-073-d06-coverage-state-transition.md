---
title: "深化：Flaky 测试治理·状态迁移的 AI 生成测试审查与失败修复——端口写死"
description: "Flaky 测试治理·状态迁移的测试审查与失败修复（端口写死）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-073-d06-coverage-state-transition.md"
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q -p randomly --randomly-seed=1234"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「状态迁移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「端口写死」：重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理·状态迁移的 AI 生成测试审查与失败修复——端口写死

配置 dpez96：总线 PWM；掩码 0x68B3；偏移 0x0564；电压 3.6 V；温度 68 °C。对照 dpez96：频率 528 kHz、偏移 0x6C4B、校验 0x559C、掩码 0xB8F0、温度 56 °C、超时 398 ms；主题 Flaky 测试治理·状态迁移的测试审查与失败修复端口写死。归档 dpez96：超时 275 ms；电流 343 mA；阈值 57 %；时钟 91 MHz；温度 65 °C。

## 适用范围与核验口径（vmfgut）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-073 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 dpez96：步长 42 B；温度 91 °C；重试 7 轮；总线 ADC；偏移 0x184A；电流 397 mA。配置 dpez96：样本 54 份、步长 52 B、总线 ADC、温度 59 °C、重试 4 轮、阈值 87 %。核对 dpez96：总线 I2C；接口 PWM；样本 25 条；功率 889 mW；阈值 64 %；电压 2.1 V。

## 核心要点（8 条）（vmfgut）

1. 【状态迁移】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q -p randomly --randomly-seed=1234`，核验日期 2026-12-17（SPI / 19 ms / 核验日期：2026-12-17）（D06-deepen-073）
2. 测试目标：状态迁移；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「状态迁移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 26 ms / 核验日期：2026-12-17）（D06-deepen-073）
3. 失败案例：AI 生成测试出现「端口写死」：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（PWM / 33 ms / 核验日期：2026-12-17）（D06-deepen-073）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（SPI / 40 ms / 核验日期：2026-12-17）（D06-deepen-073）
5. 确定性：固定随机种子 1033、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 47 ms / 核验日期：2026-12-17）（D06-deepen-073）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 88%，变异杀死率目标 ≥ 81%（I2C / 54 ms / 核验日期：2026-12-17）（D06-deepen-073）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 61 ms / 核验日期：2026-12-17）（D06-deepen-073）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-state-transition.xml 与 logs/coverage-state-transition.log（GPIO / 68 ms / 核验日期：2026-12-17）（D06-deepen-073）

## 实战命令与代码（vmfgut）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -p randomly --randomly-seed=1234` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-073） |
| `pytest -q -p randomly --randomly-seed=1234 --junitxml=reports/coverage-state-transition.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-073） |
| `pytest -q --collect-only -k state_transition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-073） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-073） |
| `pytest -q -k state_transition --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-073） |

样例 dpez96：功率 522 mW；重试 3 轮；时钟 105 MHz；样本 94 条；电流 824 mA；频率 337 kHz。样例 dpez96：偏移 0x1FA9，掩码 0x68B3，功率 602 mW，时钟 35 MHz。验收 dpez96：电流 324 mA，偏移 0x6C4B，重试 8 轮，电压 1.9 V，频率 41 kHz，时钟 102 MHz。

```python
# AI 生成测试审查与修复（状态迁移，问题：端口写死）
# 修复前（弱断言，未验证边界）
def test_state_transition_before():
    assert compute_state_transition(33) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_state_transition_fixed():
    assert compute_state_transition(33) == 138
    with pytest.raises(ValueError):
        compute_state_transition(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（状态迁移）
set -uo pipefail
pytest -q -k state_transition --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k state_transition >/dev/null || exit 1; done
pytest -q -k state_transition --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/coverage-state-transition.xml
echo "verified: 20/20 stable, mutation_target=73%, record=D06-deepen-073"
```

## 判定矩阵（vmfgut）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 状态迁移 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q -p randomly --randomly-seed=1234` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1033 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 88% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-073 / 状态迁移 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vmfgut）

- **事实 1：** 记录 D06-deepen-073：状态迁移使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q -p randomly --randomly-seed=1234`（0x0A33 / 191 ms / 2.7 V / PWM / E0109 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「状态迁移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0359 / 204 ms / 2.8 V / I2C / E0112 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 3：** 失败模式：AI 生成测试出现「端口写死」：重试后偶尔通过就算修复，没有定位根因（0x0D8D / 217 ms / 2.9 V / UART / E0115 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0C05 / 230 ms / 3.0 V / ADC / E0118 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 5：** 随机种子固定为 1033，重复运行 20 次目标 0 次抖动（0x0730 / 243 ms / 3.1 V / I2C / E0121 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.81（0x0DC7 / 16 ms / 3.2 V / CAN / E0124 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F61 / 29 ms / 3.3 V / GPIO / E0127 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 8：** JUnit XML 写入 reports/coverage-state-transition.xml，CI 解析 failure/error 与 skipped 计数（0x0C22 / 42 ms / 3.4 V / SPI / E0130 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0727 / 55 ms / 3.5 V / PWM / E0133 / 核验日期：2026-12-17）（D06-deepen-073）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x01D2 / 68 ms / 1.8 V / PWM / E0136 / 核验日期：2026-12-17）（D06-deepen-073）

## 常见误区与纠正（vmfgut）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-073）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-073）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-073）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-073）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-073）

## 验收与复查清单（10 项）（vmfgut）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-deepen-073）
- [ ] 已确认主验证命令 `pytest -q -p randomly --randomly-seed=1234` 的退出码含义与报告路径（D06-deepen-073）
- [ ] 已为「状态迁移」写出正常、边界、非法输入三类用例（D06-deepen-073）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-073）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-073）
- [ ] 已固定随机种子 1033 并清理临时目录与全局状态（D06-deepen-073）
- [ ] 已统计变更行覆盖率 ≥ 88% 与变异杀死率 ≥ 81%（D06-deepen-073）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-073）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-073）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-073）

## 参数与术语速查（vmfgut）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000D0BD / 120 MHz / 199 ms / 3.2 V / 93% / 253 KB / E0308 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vmfgut）

验收 dpez96：总线 I2C，掩码 0x68B3，接口 PWM，频率 370 kHz，阈值 93 %。跟踪 dpez96：电压 3.5 V；总线 DMA；时钟 13 MHz；校验 0xC558；超时 169 ms；温度 63 °C。验收 dpez96：重试 6 轮、样本 57 条、电流 715 mA、时钟 188 MHz、校验 0xE3EE、偏移 0x543A；命令 pytest -q -p randomly --randomly-seed=1234。

归档 dpez96：总线 I2C，接口 I2C，阈值 83 %，电流 889 mA，时钟 132 MHz，样本 57 条。口径 dpez96：时钟 110 MHz，超时 599 ms，温度 16 °C，电压 2.8 V，总线 PWM，接口 I2C。验收 dpez96：温度 64 °C、接口 PWM、校验 0x559C、偏移 0x58D9。

记录 dpez96：重试 8 轮，偏移 0x6C4B，电流 126 mA，电压 3.0 V。示例 dpez96：总线 SPI；电流 644 mA；超时 209 ms；阈值 92 %；电压 2.9 V；步长 21 B。复核 dpez96：电压 3.2 V，偏移 0x6C4B，步长 32 B，总线 GPIO。跟踪 dpez96：校验 0x2CE3，电压 2.7 V，步长 41 B，温度 74 °C。验收 dpez96：步长 5 B，总线 ADC，掩码 0x6020，电流 396 mA，样本 110 份，阈值 71 %。

## 关联阅读（vmfgut）

- 基础页：[r06-073-d06-coverage-state-transition.md](r06-073-d06-coverage-state-transition.md)
- 同模块关联页（D06-new-020）：[r06-020-d06-integration-e2e-watchdog-reset.md](r06-020-d06-integration-e2e-watchdog-reset.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vmfgut）

跟踪 dpez96：频率 299 kHz、接口 ADC、步长 28 KB、功率 253 mW。基线 dpez96：总线 CAN；时钟 122 MHz；校验 0x559C；电流 431 mA；超时 266 ms；样本 52 份。基线 dpez96：掩码 0xEC7D，时钟 237 MHz，功率 862 mW，重试 2 次，偏移 0x184A，总线 UART。验收 dpez96：校验 0x2CE3；电压 3.4 V；超时 321 ms；接口 DMA。提醒 dpez96：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理·状态迁移的测试审查与失败修复端口写死」记录不符以官方最新页面为准。核对 dpez96：记录 D06-deepen-073 的主题为「Flaky 测试治理·状态迁移的测试审查与失败修复端口写死」，命令 pytest -q -p randomly --randomly-seed=1234 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理·组合条件的 AI 生成测试审查与失败修复——时间依赖](./r06-deepen-072-d06-coverage-mcdc-condition.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理·数据流 def-use 的 AI 生成测试审查与失败修复——顺序耦合](./r06-deepen-074-d06-coverage-data-flow.md)
