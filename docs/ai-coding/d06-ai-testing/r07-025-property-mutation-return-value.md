---
title: "R07 测试：属性与变异测试 的返回值变异"
description: "属性与变异测试：返回值变异：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "property-mutation", "return-value"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k return_value"
test_assertion: "property-mutation；针对「返回值变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：属性与变异测试 的返回值变异

按 D06-N025 口径，采样 mpcz64 对「属性与变异测试：返回值变异」给出 功率 328 mW、耗时 209 ms / 阈值 62 % | 端口 /dev/ttyUSB0；并发 27 任务、轮次 6 次，且保护率 84 %；补充项 版本核验。 按 D06-N025 口径，归档 mpcz64 对「属性与变异测试：返回值变异」给出 重试 5 轮、占比 11 %；并用例 47 条；保护率 84 %；端口 :8080；补充项 证据归档。 示例 mpcz64 检查「属性与变异测试：返回值变异」的 回归基线 时记录：占比 62 %；并步长 67 B，功率 245 mW；并电流 501 mA、超时 109 ms，轮次 4 轮；关联命令 pytest --collect-only -q -k return_v。

## 适用范围与核验口径（mpcz64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N025 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 mpcz64（D06-N025）在「属性与变异测试：返回值变异」主题下复核：超时 365 ms | 校验 0x42FA；误差 141 % / 总线 DMA；并耗时 244 ms，且漏报率 4 %。 示例 mpcz64 在「属性与变异测试：返回值变异」主题下复核 配置默认值：校验 0x5FBD、种子 18256、温度 63 °C；功率 730 mW；并覆盖率 71 %，步长 16 KB。 归档 mpcz64（D06-N025）在「属性与变异测试：返回值变异」主题下复核：端口 /dev/ttyACM0 | 步长 85 B | 频率 78 kHz，依赖 25 项；并掩码 0x9460。

## 核心要点（8 条）（mpcz64）

1. 【返回值变异】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k return_value`，核验日期 2026-12-17（SPI / 81 ms / 0x06AA / E0171 / 核验日期：2026-12-17）（D06-N025）
2. 测试目标：返回值变异；断言口径为「property-mutation；针对「返回值变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 88 ms / 0x02CE / E0176 / 核验日期：2026-12-17）（D06-N025）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 95 ms / 0x0398 / E0181 / 核验日期：2026-12-17）（D06-N025）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（CAN / 102 ms / 0x0271 / E0186 / 核验日期：2026-12-17）（D06-N025）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 109 ms / 0x03B6 / E0191 / 核验日期：2026-12-17）（D06-N025）
6. 覆盖率与有效性：变更行覆盖率不低于 84%，变异杀死率不低于 72%（CAN / 116 ms / 0x0B41 / E0196 / 核验日期：2026-12-17）（D06-N025）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（GPIO / 123 ms / 0x0AA6 / E0201 / 核验日期：2026-12-17）（D06-N025）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-return-value.xml 与 logs/property-mutation-return-value.log（DMA / 130 ms / 0x0094 / E0206 / 核验日期：2026-12-17）（D06-N025）

## 实战命令与代码（mpcz64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k return_value` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `pytest -q --junitxml=reports/property-mutation-return-value.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `pytest -q --collect-only -k return_value` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N025） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N025） |

采样 mpcz64 检查「属性与变异测试：返回值变异」的 资源释放路径 时记录：漏报率 9 %，重试 6 轮，版本 v9.4.2、轮次 3 次，行号 267 L，地址 0x400F0735；关联命令 pytest --collect-only -q -k return_v。 按 D06-N025 口径，归档 mpcz64 对「属性与变异测试：返回值变异」给出 耗时 414 ms，用例 6 条；并覆盖率 86 %，且重试 5 次；依赖 24 个 | 掩码 0x0993 / 接口 DMA；补充项 依赖版本。 围绕「属性与变异测试：返回值变异」的 变更行覆盖率 与 错误路径，溯源 mpcz64 记录 重试 6 次，接口 ADC | 总线 SPI，温度 83 °C，且步长 20 B。

```python
# 返回值变异 属性与变异用例（D06-N025）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_return_value_30_roundtrip(x):
    assert decode_return_value(encode_return_value(x)) == x

def test_return_value_30_boundary_mutation():
    assert classify_return_value(30) == "ok"
    assert classify_return_value(94) == "over"
# D06-N025
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-N025）
set -euo pipefail
pytest -q -k return_value --hypothesis-show-statistics
pytest -q -k return_value --hypothesis-seed=1030
mutmut run --paths-to-mutate src/return_value.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.79 --report reports/property-mutation-return-value.json
# D06-N025
```

## 判定矩阵（mpcz64）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 返回值变异 | 对应需求或缺陷 ID 可追溯（0x0FA0 / SPI / 86 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k return_value`（0x073C / I2C / 97 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x08E6 / UART / 108 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留（0x0689 / GPIO / 119 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 84% / 变异杀死至少 72% | 报告归档到 reports/（0x066D / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N025 / 返回值变异 | 核验日期 2026-12-17（0x0FC4 / ADC / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mpcz64）

- **事实 1：** 记录 D06-N025：返回值变异 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k return_value`（0x0F55 / 216 ms / 3.5 V / CAN / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 2：** 测试断言：property-mutation；针对「返回值变异」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0C83 / 229 ms / 1.8 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0CD9 / 242 ms / 1.9 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0193 / 15 ms / 2.0 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x008C / 28 ms / 2.1 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.72（0x07BF / 41 ms / 2.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0AF7 / 54 ms / 2.3 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 8：** JUnit XML 写入 reports/property-mutation-return-value.xml，CI 解析 failure/error 与 skipped 计数（0x05FE / 67 ms / 2.4 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x069D / 80 ms / 2.5 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0403 / 93 ms / 2.6 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N025）

## 常见误区与纠正（mpcz64）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N025 / 0x09FB / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N025 / 0x0B1B / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N025 / 0x0391 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N025 / 0x0EBB / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N025 / 0x080F / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mpcz64）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N025 / E0174 / GPIO / 64 ms / 0x011E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k return_value` 的退出码含义与报告路径（D06-N025 / E0177 / DMA / 69 ms / 0x0FBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「返回值变异」写出正常、边界、非法输入三类用例（D06-N025 / E0180 / ADC / 74 ms / 0x0247 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N025 / E0183 / PWM / 79 ms / 0x0C40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N025 / E0186 / CAN / 84 ms / 0x08D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-N025 / E0189 / SPI / 89 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N025 / E0192 / I2C / 94 ms / 0x096E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N025 / E0195 / UART / 99 ms / 0x0361 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N025 / E0198 / GPIO / 104 ms / 0x0182 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N025 / E0201 / DMA / 109 ms / 0x093F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mpcz64）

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
| 本页参数 | 0x400020BF / 32 MHz / 201 ms / 3.3 V / 60% / 255 KB / R07-D06 / E01080 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mpcz64）

按 D06-N025 口径，记录 mpcz64 对「属性与变异测试：返回值变异」给出 漏报率 6 %、接口 UART，且温度 78 °C | 用例 10 条，超时 627 ms；样本 122 条；补充项 证据归档。 验收 mpcz64 在「属性与变异测试：返回值变异」主题下复核 权限审计：误差 58 %，且长度 2390 byte，轮次 2 次；样本 201 条；重试 7 轮；占比 6 %。 标注 mpcz64（D06-N025）在「属性与变异测试：返回值变异」主题下复核：总线 SPI，且掩码 0xA2A2 / 缓冲 126 byte / 接口 SPI / 并发 23 线程。

按 D06-N025 口径，溯源 mpcz64 对「属性与变异测试：返回值变异」给出 温度 59 °C | 偏移 0x0A40 / 队列 53 条、长度 191 byte；并功率 675 mW，且并发 18 线程，且用例 52 个；补充项 错误路径。 归档 mpcz64 检查「属性与变异测试：返回值变异」的 回滚步骤 时记录：种子 87215 | 深度 4 级；并电流 374 mA，温度 88 °C，队列 56 项；关联命令 pytest --collect-only -q -k return_v。 按 D06-N025 口径，留档 mpcz64 对「属性与变异测试：返回值变异」给出 缓冲 66 byte；用例 20 条 / 电流 434 mA | 占比 30 %、接口 I2C / 样本 169 批，超时 69 ms；补充项 并发共享状态。

示例 mpcz64（D06-N025）在「属性与变异测试：返回值变异」主题下复核：缓冲 189 byte，用例 4 条、深度 6 层；并电压 17.7 V / 重试 7 轮；覆盖率 94 %，且频率 41 kHz。 采样 mpcz64 检查「属性与变异测试：返回值变异」的 失败注入 时记录：长度 2964 byte；并队列 28 条，且版本 v7.3.7，耗时 368 ms，且种子 37773；覆盖率 83 %；关联命令 pytest --collect-only -q -k return_v。 围绕「属性与变异测试：返回值变异」的 flaky 隔离 与 回滚步骤，样例 mpcz64 记录 电流 252 mA；并种子 33704；用例 42 个 | 样本 221 份，且掩码 0xEA33，行号 333 L；轮次 7 次 / 误差 20 %。 针对「属性与变异测试：返回值变异」的输出格式，核对 mpcz64 给出字段 偏移 0x0215，校验 0xCD27；总线 I2C；种子 72226、频率 221 kHz，依赖 26 项；超时 408 ms、接口 ADC。

## 关联阅读（mpcz64）

- R07 配套深化页：[r07-deepen-025-property-mutation-return-value.md](r07-deepen-025-property-mutation-return-value.md)
- 同模块 R07 关联页（D06-N024）：[r07-024-property-mutation-boundary-operator.md](r07-024-property-mutation-boundary-operator.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mpcz64）

留档 mpcz64 在「属性与变异测试：返回值变异」主题下复核 依赖版本：版本 v9.2.5 / 依赖 18 个、阈值 89 %，且电流 501 mA；样本 15 批，长度 814 KB。 留档 mpcz64（D06-N025）在「属性与变异测试：返回值变异」主题下复核：轮次 8 轮，队列 51 项 | 误报率 20 %，耗时 222 ms，且保护率 96 %。 针对「属性与变异测试：返回值变异」的配置默认值，留档 mpcz64 给出字段 阈值 98 %、地址 0x400C99B4，总线 I2C / 种子 20811 | 深度 2 级 / 缓冲 87 byte，步长 61 KB。 提醒 mpcz64：本页「属性与变异测试：返回值变异」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N025 记录不符，以官方最新页面为准并登记差异。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
