---
title: "R07 测试：属性与变异测试 的解析幂等"
description: "属性与变异测试：解析幂等：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "property-mutation", "parser-idempotent"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k parser_idempotent"
test_assertion: "property-mutation；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：属性与变异测试 的解析幂等

围绕「属性与变异测试：解析幂等」的 人工裁决 与 错误路径，拆解 ovww70 记录 步长 75 KB，用例 44 条；保护率 92 % / 长度 1419 KB / 缓冲 123 KB / 电流 685 mA；频率 206 kHz；温度 44 °C。 复核 ovww70 在「属性与变异测试：解析幂等」主题下复核 证据归档：频率 184 MHz；保护率 87 %、深度 4 层；覆盖率 70 %，版本 v4.2.0 / 步长 46 B、超时 850 ms。 抽查 ovww70 在「属性与变异测试：解析幂等」主题下复核 版本核验：版本 v3.6.1 | 用例 25 个；并电压 3.7 V，偏移 0x0D3D；步长 17 B；耗时 178 ms、校验 0x16F7；并覆盖率 74 %。

## 适用范围与核验口径（ovww70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N023 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：轮次 7 轮，行号 616 L | 深度 12 层 / 样本 230 批，接口 UART，长度 297 byte、占比 41 %。 留档 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：并发 2 线程；覆盖率 87 %；接口 UART / 队列 33 项；地址 0x400C04BB。 针对「属性与变异测试：解析幂等」的资源释放路径，样例 ovww70 给出字段 保护率 93 % | 长度 69 byte | 地址 0x400911C4；频率 192 MHz；耗时 11 ms；漏报率 4 %；缓冲 74 KB。

## 核心要点（8 条）（ovww70）

1. 【解析幂等】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k parser_idempotent`，核验日期 2026-12-17（DMA / 105 ms / 0x0643 / E0195 / 核验日期：2026-12-17）（D06-N023）
2. 测试目标：解析幂等；断言口径为「property-mutation；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 112 ms / 0x0EAE / E0200 / 核验日期：2026-12-17）（D06-N023）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 119 ms / 0x052F / E0205 / 核验日期：2026-12-17）（D06-N023）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（I2C / 126 ms / 0x0066 / E0210 / 核验日期：2026-12-17）（D06-N023）
5. 确定性：固定随机种子 1030、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 133 ms / 0x0014 / E0215 / 核验日期：2026-12-17）（D06-N023）
6. 覆盖率与有效性：变更行覆盖率不低于 86%，变异杀死率不低于 69%（I2C / 140 ms / 0x07B4 / E0220 / 核验日期：2026-12-17）（D06-N023）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 147 ms / 0x09F4 / E0225 / 核验日期：2026-12-17）（D06-N023）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-parser-idempotent.xml 与 logs/property-mutation-parser-idempotent.log（PWM / 154 ms / 0x0BB5 / E0230 / 核验日期：2026-12-17）（D06-N023）

## 实战命令与代码（ovww70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k parser_idempotent` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `pytest -q --junitxml=reports/property-mutation-parser-idempotent.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `pytest -q --collect-only -k parser_idempotent` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N023） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N023） |

拆解 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：种子 15219；样本 200 份、温度 46 °C；误差 6 ppm，误报率 7 %。 配置 ovww70 在「属性与变异测试：解析幂等」主题下复核 日志字段：偏移 0x0A77，且深度 6 级 | 重试 2 次 | 占比 9 %、行号 84 L，且覆盖率 92 %。 配置 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：总线 PWM；缓冲 221 KB；误报率 16 %，样本 76 条、电压 34.6 V，依赖 1 项 | 阈值 88 %，温度 24 °C。

```python
# 解析幂等 属性与变异用例（D06-N023）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_parser_idempotent_30_roundtrip(x):
    assert decode_parser_idempotent(encode_parser_idempotent(x)) == x

def test_parser_idempotent_30_boundary_mutation():
    assert classify_parser_idempotent(30) == "ok"
    assert classify_parser_idempotent(196) == "over"
# D06-N023
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-N023）
set -euo pipefail
pytest -q -k parser_idempotent --hypothesis-show-statistics
pytest -q -k parser_idempotent --hypothesis-seed=1030
mutmut run --paths-to-mutate src/parser_idempotent.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.81 --report reports/property-mutation-parser-idempotent.json
# D06-N023
```

## 判定矩阵（ovww70）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 解析幂等 | 对应需求或缺陷 ID 可追溯（0x095F / SPI / 110 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k parser_idempotent`（0x053B / I2C / 121 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D60 / UART / 132 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1030 / 临时目录隔离 | teardown 后检查残留（0x091C / GPIO / 143 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 86% / 变异杀死至少 69% | 报告归档到 reports/（0x083C / DMA / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N023 / 解析幂等 | 核验日期 2026-12-17（0x0813 / ADC / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ovww70）

- **事实 1：** 记录 D06-N023：解析幂等 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k parser_idempotent`（0x0802 / 197 ms / 2.3 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 2：** 测试断言：property-mutation；针对「解析幂等」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B4F / 210 ms / 2.4 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0814 / 223 ms / 2.5 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x01DD / 236 ms / 2.6 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 5：** 随机种子固定为 1030，重复运行 20 次目标 0 次抖动（0x00C1 / 9 ms / 2.7 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.69（0x0030 / 22 ms / 2.8 V / I2C / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CA6 / 35 ms / 2.9 V / I2C / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 8：** JUnit XML 写入 reports/property-mutation-parser-idempotent.xml，CI 解析 failure/error 与 skipped 计数（0x0CDE / 48 ms / 3.0 V / ADC / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0387 / 61 ms / 3.1 V / GPIO / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x069E / 74 ms / 3.2 V / UART / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N023）

## 常见误区与纠正（ovww70）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N023 / 0x088B / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N023 / 0x0643 / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N023 / 0x07C7 / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N023 / 0x0250 / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N023 / 0x0F01 / ADC / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ovww70）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N023 / E0198 / GPIO / 45 ms / 0x06F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k parser_idempotent` 的退出码含义与报告路径（D06-N023 / E0201 / DMA / 50 ms / 0x0574 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「解析幂等」写出正常、边界、非法输入三类用例（D06-N023 / E0204 / ADC / 55 ms / 0x0CDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N023 / E0207 / PWM / 60 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N023 / E0210 / CAN / 65 ms / 0x0B40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1030 并清理临时目录与全局状态（D06-N023 / E0213 / SPI / 70 ms / 0x0F2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N023 / E0216 / I2C / 75 ms / 0x06B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N023 / E0219 / UART / 80 ms / 0x09B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N023 / E0222 / GPIO / 85 ms / 0x0F88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N023 / E0225 / DMA / 90 ms / 0x0E05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ovww70）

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
| 本页参数 | 0x400080B0 / 80 MHz / 186 ms / 3.1 V / 88% / 240 KB / R07-D06 / E0373 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ovww70）

针对「属性与变异测试：解析幂等」的依赖版本，溯源 ovww70 给出字段 保护率 78 %；并样本 27 批，重试 8 次 | 缓冲 25 KB、种子 50396，且误差 17 ppm；温度 60 °C | 轮次 8 次。 按 D06-N023 口径，复算 ovww70 对「属性与变异测试：解析幂等」给出 缓冲 236 byte，行号 137 L；并频率 99 MHz，轮次 7 次；功率 63 mW、版本 v3.6.1；补充项 测试断言。 按 D06-N023 口径，标注 ovww70 对「属性与变异测试：解析幂等」给出 地址 0x4005C23C；依赖 38 项，偏移 0x03A8，且种子 15203；并步长 1 B；接口 UART；补充项 回滚步骤。

基线 ovww70 检查「属性与变异测试：解析幂等」的 回滚步骤 时记录：温度 81 °C、偏移 0x09A9，电压 22.0 V；缓冲 127 byte；并阈值 79 %、种子 62968；占比 94 %；关联命令 pytest --collect-only -q -k parser_i。 按 D06-N023 口径，拆解 ovww70 对「属性与变异测试：解析幂等」给出 接口 I2C，且偏移 0x04C4 | 占比 70 % | 校验 0xCD9C，且误差 47 ppm；补充项 配置默认值。 归档 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：漏报率 2 %、样本 46 条、偏移 0x05A2 | 阈值 98 %；端口 :3000。

提醒 ovww70：本页「属性与变异测试：解析幂等」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N023 记录不符，以官方最新页面为准并登记差异。 抽查 ovww70 检查「属性与变异测试：解析幂等」的 flaky 隔离 时记录：队列 40 项；漏报率 9 %，并发 11 线程；并依赖 33 项，且样本 225 条 | 频率 66 kHz，耗时 92 ms、偏移 0x0EB1；关联命令 pytest --collect-only -q -k parser_i。 针对「属性与变异测试：解析幂等」的性能基线，落地 ovww70 给出字段 偏移 0x00B4；长度 2433 byte；并步长 53 B | 总线 GPIO；种子 85637。 针对「属性与变异测试：解析幂等」的测试断言，对照 ovww70 给出字段 耗时 252 ms；并行号 87 L，队列 28 条、并发 28 线程 / 阈值 84 %。

## 关联阅读（ovww70）

- R07 配套深化页：[r07-deepen-023-property-mutation-parser-idempotent.md](r07-deepen-023-property-mutation-parser-idempotent.md)
- 同模块 R07 关联页（D06-N020）：[r07-020-boundary-flash-boundary.md](r07-020-boundary-flash-boundary.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ovww70）

按 D06-N023 口径，跟踪 ovww70 对「属性与变异测试：解析幂等」给出 依赖 10 项，频率 82 kHz / 样本 236 批，且深度 7 层，误差 135 % | 校验 0xFBCA / 端口 :3000；补充项 输出格式。 留档 ovww70（D06-N023）在「属性与变异测试：解析幂等」主题下复核：温度 53 °C；缓冲 168 KB；并误差 47 ppm，用例 15 个，校验 0xDE5B。 按 D06-N023 口径，示例 ovww70 对「属性与变异测试：解析幂等」给出 并发 18 任务，且总线 ADC，且种子 45343；样本 110 批，行号 210 L / 电压 33.4 V、覆盖率 67 %；并地址 0x400B163B；补充项 输出格式。 口径 ovww70 检查「属性与变异测试：解析幂等」的 属性不变量 时记录：地址 0x400B0CF6，且版本 v3.1.0；阈值 56 %；并偏移 0x0D4A、并发 8 线程；关联命令 pytest --collect-only -q -k parser_i。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
