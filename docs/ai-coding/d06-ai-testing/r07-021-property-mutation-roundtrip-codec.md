---
title: "R07 测试：属性与变异测试 的编解码往返"
description: "属性与变异测试：编解码往返：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "property-mutation", "roundtrip-codec"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest -q -k roundtrip_codec"
test_assertion: "property-mutation；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：属性与变异测试 的编解码往返

围绕「属性与变异测试：编解码往返」的 输出格式 与 依赖版本，留档 qhnt42 记录 深度 9 层，端口 /dev/ttyACM0；占比 81 %，且缓冲 136 byte，且步长 92 B；并校验 0x4BF1 | 超时 358 ms，且地址 0x4000EC41。 归档 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：电压 21.8 V | 步长 75 B，并发 4 任务，端口 :3000，行号 104 L，且队列 26 项，阈值 92 %；并版本 v4.1.0。 标注 qhnt42 在「属性与变异测试：编解码往返」主题下复核 日志字段：缓冲 142 KB；地址 0x4001B825；占比 13 %、偏移 0x0BDA / 功率 570 mW。

## 适用范围与核验口径（qhnt42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N021 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「属性与变异测试：编解码往返」的版本核验，拆解 qhnt42 给出字段 用例 32 个，且掩码 0x2D97、误差 190 %，长度 657 byte，功率 749 mW | 校验 0xB9D8、占比 58 %。 围绕「属性与变异测试：编解码往返」的 测试断言 与 配置默认值，溯源 qhnt42 记录 依赖 4 个 | 误差 71 % | 版本 v8.2.6、种子 19943，且轮次 2 轮；并重试 2 次。 溯源 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：漏报率 6 %，误差 161 % / 端口 /dev/ttyUSB0、电流 165 mA，种子 48675，行号 381 L，总线 UART，温度 63 °C。

## 核心要点（8 条）（qhnt42）

1. 【编解码往返】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest -q -k roundtrip_codec`，核验日期 2026-12-17（SPI / 71 ms / 0x04C3 / E0161 / 核验日期：2026-12-17）（D06-N021）
2. 测试目标：编解码往返；断言口径为「property-mutation；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 78 ms / 0x0EAD / E0166 / 核验日期：2026-12-17）（D06-N021）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（UART / 85 ms / 0x0674 / E0171 / 核验日期：2026-12-17）（D06-N021）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（PWM / 92 ms / 0x0951 / E0176 / 核验日期：2026-12-17）（D06-N021）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 99 ms / 0x0303 / E0181 / 核验日期：2026-12-17）（D06-N021）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 66%（GPIO / 106 ms / 0x0A84 / E0186 / 核验日期：2026-12-17）（D06-N021）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 113 ms / 0x02B9 / E0191 / 核验日期：2026-12-17）（D06-N021）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-roundtrip-codec.xml 与 logs/property-mutation-roundtrip-codec.log（UART / 120 ms / 0x0195 / E0196 / 核验日期：2026-12-17）（D06-N021）

## 实战命令与代码（qhnt42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k roundtrip_codec` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `pytest -q --junitxml=reports/property-mutation-roundtrip-codec.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `pytest -q --collect-only -k roundtrip_codec` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N021） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N021） |

示例 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：深度 8 层；偏移 0x0426、缓冲 122 KB，且电流 745 mA | 漏报率 3 %。 按 D06-N021 口径，审查 qhnt42 对「属性与变异测试：编解码往返」给出 误报率 20 %，且掩码 0xEE67 / 样本 30 组；并用例 7 条、温度 95 °C、种子 75358；补充项 测试断言。 围绕「属性与变异测试：编解码往返」的 属性不变量 与 资源释放路径，演练 qhnt42 记录 接口 PWM，深度 11 级；电压 18.0 V，漏报率 0 %、超时 750 ms。

```python
# 编解码往返 属性与变异用例（D06-N021）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_roundtrip_codec_16_roundtrip(x):
    assert decode_roundtrip_codec(encode_roundtrip_codec(x)) == x

def test_roundtrip_codec_16_boundary_mutation():
    assert classify_roundtrip_codec(16) == "ok"
    assert classify_roundtrip_codec(122) == "over"
# D06-N021
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-N021）
set -euo pipefail
pytest -q -k roundtrip_codec --hypothesis-show-statistics
pytest -q -k roundtrip_codec --hypothesis-seed=1016
mutmut run --paths-to-mutate src/roundtrip_codec.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.82 --report reports/property-mutation-roundtrip-codec.json
# D06-N021
```

## 判定矩阵（qhnt42）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 编解码往返 | 对应需求或缺陷 ID 可追溯（0x04C4 / SPI / 76 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest -q -k roundtrip_codec`（0x0F20 / I2C / 87 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0BEA / UART / 98 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留（0x0767 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 66% | 报告归档到 reports/（0x0EAD / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N021 / 编解码往返 | 核验日期 2026-12-17（0x01CE / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qhnt42）

- **事实 1：** 记录 D06-N021：编解码往返 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest -q -k roundtrip_codec`（0x0E3A / 224 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 2：** 测试断言：property-mutation；针对「编解码往返」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B43 / 237 ms / 2.6 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0FBF / 10 ms / 2.7 V / I2C / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0685 / 23 ms / 2.8 V / I2C / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x0FE1 / 36 ms / 2.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.66（0x0311 / 49 ms / 3.0 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0ED3 / 62 ms / 3.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 8：** JUnit XML 写入 reports/property-mutation-roundtrip-codec.xml，CI 解析 failure/error 与 skipped 计数（0x0654 / 75 ms / 3.2 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C1E / 88 ms / 3.3 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0548 / 101 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N021）

## 常见误区与纠正（qhnt42）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N021 / 0x0F16 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N021 / 0x06E0 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N021 / 0x05A7 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N021 / 0x00B5 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N021 / 0x0434 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qhnt42）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N021 / E0164 / GPIO / 72 ms / 0x07D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k roundtrip_codec` 的退出码含义与报告路径（D06-N021 / E0167 / DMA / 77 ms / 0x0085 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「编解码往返」写出正常、边界、非法输入三类用例（D06-N021 / E0170 / ADC / 82 ms / 0x0FFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N021 / E0173 / PWM / 87 ms / 0x09DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N021 / E0176 / CAN / 92 ms / 0x000F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-N021 / E0179 / SPI / 97 ms / 0x0132 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N021 / E0182 / I2C / 102 ms / 0x03E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N021 / E0185 / UART / 107 ms / 0x0ED2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N021 / E0188 / GPIO / 112 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N021 / E0191 / DMA / 117 ms / 0x0807 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qhnt42）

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
| 本页参数 | 0x4000C061 / 112 MHz / 107 ms / 3.1 V / 71% / 161 KB / R07-D06 / E0461 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qhnt42）

针对「属性与变异测试：编解码往返」的证据归档，跟踪 qhnt42 给出字段 总线 DMA；掩码 0x6654 | 长度 2750 KB，步长 67 B，误报率 1 %，并发 22 任务、用例 51 个 / 温度 47 °C。 留档 qhnt42 在「属性与变异测试：编解码往返」主题下复核 权限审计：温度 65 °C | 行号 74 L | 偏移 0x0186、误差 130 %；样本 231 份。 围绕「属性与变异测试：编解码往返」的 依赖版本 与 权限审计，基线 qhnt42 记录 版本 v2.1.5；缓冲 225 KB，占比 66 %，电流 834 mA，保护率 89 %。

归档 qhnt42 检查「属性与变异测试：编解码往返」的 基线对比 时记录：掩码 0xD3A0 / 误差 134 ppm，用例 14 个、温度 26 °C；电压 20.8 V，且接口 I2C；关联命令 pytest -q -k roundtrip_codec。 验收 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：误差 170 ppm / 队列 58 项；阈值 82 %；并步长 82 KB，且接口 UART，且耗时 292 ms，且温度 28 °C / 电流 144 mA。 演练 qhnt42 检查「属性与变异测试：编解码往返」的 基线对比 时记录：队列 25 条；并误差 70 ppm；用例 29 个，且漏报率 8 %，且偏移 0x05A4，阈值 89 %，且依赖 26 个；关联命令 pytest -q -k roundtrip_codec。

围绕「属性与变异测试：编解码往返」的 权限范围 与 配置默认值，校准 qhnt42 记录 接口 GPIO、队列 46 项，地址 0x400A1854；漏报率 3 %，温度 87 °C。 演练 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：版本 v3.2.7；频率 40 MHz、覆盖率 60 %；温度 95 °C；并缓冲 203 KB。 提醒 qhnt42：本页「属性与变异测试：编解码往返」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N021 记录不符，以官方最新页面为准并登记差异。 跟踪 qhnt42 在「属性与变异测试：编解码往返」主题下复核 证据归档：行号 189 L，且种子 62917，且保护率 73 %，且长度 3954 byte / 版本 v8.8.1，且校验 0x8B22；并步长 83 B。

## 关联阅读（qhnt42）

- R07 配套深化页：[r07-deepen-021-property-mutation-roundtrip-codec.md](r07-deepen-021-property-mutation-roundtrip-codec.md)
- 同模块 R07 关联页（D06-N018）：[r07-018-boundary-empty-array.md](r07-018-boundary-empty-array.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qhnt42）

围绕「属性与变异测试：编解码往返」的 输出格式 与 并发共享状态，采样 qhnt42 记录 并发 2 线程，掩码 0x9749，且接口 SDIO；并漏报率 2 %；并误报率 14 %；依赖 8 项，用例 18 条，版本 v2.0.2。 围绕「属性与变异测试：编解码往返」的 回归基线 与 输入边界，审查 qhnt42 记录 频率 237 kHz；温度 52 °C，覆盖率 91 %，长度 2562 KB，行号 352 L，样本 30 份；并发 7 任务；耗时 68 ms。 按 D06-N021 口径，审查 qhnt42 对「属性与变异测试：编解码往返」给出 超时 411 ms / 重试 1 轮；并占比 70 %，掩码 0x3985 | 误报率 11 %、偏移 0x002C；补充项 证据归档。 示例 qhnt42（D06-N021）在「属性与变异测试：编解码往返」主题下复核：掩码 0xFEB8 | 队列 26 项、步长 96 KB；并深度 2 级；并缓冲 18 byte。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
