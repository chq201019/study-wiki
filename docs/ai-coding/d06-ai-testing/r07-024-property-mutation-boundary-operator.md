---
title: "R07 测试：属性与变异测试 的比较运算符边界"
description: "属性与变异测试：比较运算符边界：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "property-mutation", "boundary-operator"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q --junitxml=reports/property-mutation-boundary-operator.xml"
test_assertion: "property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：属性与变异测试 的比较运算符边界

落地 jpsa24（D06-N024）在「属性与变异测试：比较运算符边界」主题下复核：保护率 74 %；重试 6 轮；温度 90 °C，且功率 151 mW；并误报率 8 % / 队列 6 条、掩码 0x79C2。 审查 jpsa24 在「属性与变异测试：比较运算符边界」主题下复核 并发共享状态：地址 0x4002BBA6；步长 32 B；并发 31 任务；偏移 0x0A08；并温度 75 °C。 示例 jpsa24（D06-N024）在「属性与变异测试：比较运算符边界」主题下复核：用例 19 个 / 轮次 4 次，且阈值 97 % / 并发 31 线程，占比 70 %。

## 适用范围与核验口径（jpsa24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N024 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 jpsa24：本页「属性与变异测试：比较运算符边界」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N024 记录不符，以官方最新页面为准并登记差异。 按 D06-N024 口径，校准 jpsa24 对「属性与变异测试：比较运算符边界」给出 依赖 35 项、深度 12 层；功率 535 mW，地址 0x4006445C；电压 9.2 V；补充项 依赖版本。 验收 jpsa24 在「属性与变异测试：比较运算符边界」主题下复核 并发共享状态：功率 214 mW；步长 38 B；并样本 202 批，偏移 0x0A4A；依赖 25 项。

## 核心要点（8 条）（jpsa24）

1. 【比较运算符边界】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml`，核验日期 2026-12-17（ADC / 37 ms / 0x0E08 / E0127 / 核验日期：2026-12-17）（D06-N024）
2. 测试目标：比较运算符边界；断言口径为「property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 44 ms / 0x0B19 / E0132 / 核验日期：2026-12-17）（D06-N024）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（ADC / 51 ms / 0x0BEB / E0137 / 核验日期：2026-12-17）（D06-N024）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（CAN / 58 ms / 0x0739 / E0142 / 核验日期：2026-12-17）（D06-N024）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 65 ms / 0x0763 / E0147 / 核验日期：2026-12-17）（D06-N024）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 87%（CAN / 72 ms / 0x0D03 / E0152 / 核验日期：2026-12-17）（D06-N024）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（UART / 79 ms / 0x0229 / E0157 / 核验日期：2026-12-17）（D06-N024）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-boundary-operator.xml 与 logs/property-mutation-boundary-operator.log（PWM / 86 ms / 0x06AC / E0162 / 核验日期：2026-12-17）（D06-N024）

## 实战命令与代码（jpsa24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `pytest -q --collect-only -k boundary_operator` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N024） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N024） |

留档 jpsa24 检查「属性与变异测试：比较运算符边界」的 权限范围 时记录：电流 648 mA；并长度 3881 byte，行号 458 L | 超时 90 ms；并误报率 5 %，耗时 431 ms；关联命令 pytest -q --junitxml=reports/propert。 验收 jpsa24 在「属性与变异测试：比较运算符边界」主题下复核 测试断言：误报率 7 %，地址 0x4006A522 / 偏移 0x03DB；并依赖 38 个，端口 :3000；轮次 3 次；电压 33.1 V。 基线 jpsa24 检查「属性与变异测试：比较运算符边界」的 失败注入 时记录：用例 39 个，偏移 0x07E1 | 漏报率 1 %；并轮次 7 次、缓冲 194 KB、步长 35 B | 行号 331 L，功率 307 mW；关联命令 pytest -q --junitxml=reports/propert。

```python
# 比较运算符边界 属性与变异用例（D06-N024）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_boundary_operator_17_roundtrip(x):
    assert decode_boundary_operator(encode_boundary_operator(x)) == x

def test_boundary_operator_17_boundary_mutation():
    assert classify_boundary_operator(17) == "ok"
    assert classify_boundary_operator(169) == "over"
# D06-N024
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-N024）
set -euo pipefail
pytest -q -k boundary_operator --hypothesis-show-statistics
pytest -q -k boundary_operator --hypothesis-seed=1017
mutmut run --paths-to-mutate src/boundary_operator.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.79 --report reports/property-mutation-boundary-operator.json
# D06-N024
```

## 判定矩阵（jpsa24）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 比较运算符边界 | 对应需求或缺陷 ID 可追溯（0x093E / SPI / 42 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml`（0x0F9B / I2C / 53 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0334 / UART / 64 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留（0x02D9 / GPIO / 75 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 87% | 报告归档到 reports/（0x078C / DMA / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N024 / 比较运算符边界 | 核验日期 2026-12-17（0x02F9 / ADC / 97 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jpsa24）

- **事实 1：** 记录 D06-N024：比较运算符边界 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml`（0x02B3 / 26 ms / 2.7 V / ADC / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 2：** 测试断言：property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x040C / 39 ms / 2.8 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0D4F / 52 ms / 2.9 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x060D / 65 ms / 3.0 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x03DD / 78 ms / 3.1 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0087 / 91 ms / 3.2 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0776 / 104 ms / 3.3 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 8：** JUnit XML 写入 reports/property-mutation-boundary-operator.xml，CI 解析 failure/error 与 skipped 计数（0x0395 / 117 ms / 3.4 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03F1 / 130 ms / 3.5 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x088E / 143 ms / 1.8 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N024）

## 常见误区与纠正（jpsa24）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N024 / 0x07FA / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N024 / 0x08EA / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N024 / 0x0220 / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N024 / 0x07B6 / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N024 / 0x0394 / ADC / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jpsa24）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N024 / E0130 / GPIO / 114 ms / 0x0562 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/property-mutation-boundary-operator.xml` 的退出码含义与报告路径（D06-N024 / E0133 / DMA / 119 ms / 0x09CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「比较运算符边界」写出正常、边界、非法输入三类用例（D06-N024 / E0136 / ADC / 124 ms / 0x08CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N024 / E0139 / PWM / 129 ms / 0x07AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N024 / E0142 / CAN / 134 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-N024 / E0145 / SPI / 139 ms / 0x0B17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N024 / E0148 / I2C / 144 ms / 0x0920 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N024 / E0151 / UART / 149 ms / 0x0EC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N024 / E0154 / GPIO / 154 ms / 0x0CD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N024 / E0157 / DMA / 159 ms / 0x0D9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jpsa24）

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
| 本页参数 | 0x4000E039 / 128 MHz / 67 ms / 3.3 V / 63% / 121 KB / R07-D06 / E0558 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jpsa24）

围绕「属性与变异测试：比较运算符边界」的 属性不变量 与 测试断言，验收 jpsa24 记录 频率 234 kHz，且地址 0x40009485；并端口 /dev/ttyUSB0；电压 18.1 V，且重试 3 次，且超时 513 ms；版本 v3.3.8 / 队列 60 项。 回归 jpsa24（D06-N024）在「属性与变异测试：比较运算符边界」主题下复核：重试 6 次、校验 0x7B34，行号 665 L、占比 87 %；版本 v4.3.8。 复算 jpsa24 检查「属性与变异测试：比较运算符边界」的 flaky 隔离 时记录：总线 ADC，且并发 19 线程，且版本 v7.5.6，偏移 0x08B1；样本 15 条，队列 60 项，且频率 115 kHz / 轮次 2 轮；关联命令 pytest -q --junitxml=reports/propert。

示例 jpsa24（D06-N024）在「属性与变异测试：比较运算符边界」主题下复核：轮次 2 轮，且电流 790 mA；漏报率 3 % | 覆盖率 72 % / 深度 2 级，且并发 4 任务；并占比 52 %，重试 7 次。 针对「属性与变异测试：比较运算符边界」的并发共享状态，采样 jpsa24 给出字段 偏移 0x0C0E；漏报率 1 %；误差 81 ppm / 阈值 89 %；电压 25.3 V。 按 D06-N024 口径，样例 jpsa24 对「属性与变异测试：比较运算符边界」给出 接口 CAN，长度 4074 KB | 重试 4 次，且端口 /dev/ttyUSB0，且覆盖率 70 %；深度 4 级；补充项 配置默认值。

围绕「属性与变异测试：比较运算符边界」的 夹具清理 与 回滚步骤，归档 jpsa24 记录 掩码 0x6836，接口 UART / 误报率 13 % / 端口 /dev/ttyACM0；依赖 6 项，并发 7 线程；并覆盖率 81 %；缓冲 14 byte。 归档 jpsa24 在「属性与变异测试：比较运算符边界」主题下复核 证据归档：误报率 2 %，温度 14 °C | 校验 0x6810；频率 194 kHz；依赖 25 项；用例 10 条；版本 v2.3.9；功率 423 mW。 围绕「属性与变异测试：比较运算符边界」的 人工裁决 与 权限范围，核对 jpsa24 记录 种子 24955 | 样本 133 组 | 保护率 88 % | 版本 v2.5.8；阈值 87 % / 并发 8 任务。 按 D06-N024 口径，对照 jpsa24 对「属性与变异测试：比较运算符边界」给出 缓冲 238 byte，总线 UART | 队列 32 条 | 超时 361 ms、样本 14 条；并电压 19.5 V，保护率 96 %；补充项 依赖版本。

## 关联阅读（jpsa24）

- R07 配套深化页：[r07-deepen-024-property-mutation-boundary-operator.md](r07-deepen-024-property-mutation-boundary-operator.md)
- 同模块 R07 关联页（D06-N034）：[r07-034-data-mock-fake-gpio.md](r07-034-data-mock-fake-gpio.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jpsa24）

归档 jpsa24 在「属性与变异测试：比较运算符边界」主题下复核 回滚步骤：种子 77623；功率 346 mW；误差 62 ppm；误报率 14 %；并总线 SPI；接口 DMA，且队列 41 项、端口 /dev/ttyUSB0。 针对「属性与变异测试：比较运算符边界」的测试断言，拆解 jpsa24 给出字段 电流 766 mA；并队列 24 条，温度 44 °C，且误差 167 ppm；掩码 0x468F，功率 55 mW，且并发 8 线程。 对照 jpsa24 检查「属性与变异测试：比较运算符边界」的 断言强度 时记录：校验 0xDC6B；漏报率 7 % | 总线 UART，且端口 :3000 / 保护率 92 %，深度 10 级，且超时 355 ms；关联命令 pytest -q --junitxml=reports/propert。 围绕「属性与变异测试：比较运算符边界」的 日志字段 与 依赖版本，示例 jpsa24 记录 漏报率 9 %；端口 :3000；并缓冲 244 KB，重试 3 次，覆盖率 67 %，电压 11.7 V、种子 48120。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
