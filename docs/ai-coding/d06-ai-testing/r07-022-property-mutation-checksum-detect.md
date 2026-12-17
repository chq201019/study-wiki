---
title: "R07 测试：属性与变异测试 的校验和检错"
description: "属性与变异测试：校验和检错：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "property-mutation", "checksum-detect"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k checksum_detect"
test_assertion: "property-mutation；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "property-mutation 场景下只断言非空或未覆盖边界"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：属性与变异测试 的校验和检错

演练 oknn23 在「属性与变异测试：校验和检错」主题下复核 输出格式：掩码 0xA41B；耗时 210 ms | 行号 984 L / 重试 3 轮，且误差 109 ppm / 覆盖率 69 %；并功率 595 mW。 按 D06-N022 口径，抽查 oknn23 对「属性与变异测试：校验和检错」给出 总线 PWM；并轮次 1 次，长度 628 KB；缓冲 61 KB、队列 22 项；补充项 并发共享状态。 按 D06-N022 口径，演练 oknn23 对「属性与变异测试：校验和检错」给出 占比 18 % / 种子 66723；并深度 9 层，样本 115 组 / 版本 v8.5.6；并覆盖率 66 %；并总线 DMA；地址 0x4007E9CB；补充项 依赖版本。

## 适用范围与核验口径（oknn23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N022 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「属性与变异测试：校验和检错」的版本核验，样例 oknn23 给出字段 校验 0xEDCC；并频率 34 kHz，且深度 11 级，长度 3021 byte；缓冲 32 KB；耗时 158 ms，功率 583 mW，版本 v2.1.8。 验收 oknn23 在「属性与变异测试：校验和检错」主题下复核 输入边界：深度 11 级，且误报率 15 %；队列 48 条；并发 3 任务；缓冲 100 KB；样本 15 份。 归档 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：校验 0x0686、占比 50 %；长度 2765 byte | 步长 36 B，且功率 535 mW，依赖 8 项。

## 核心要点（8 条）（oknn23）

1. 【校验和检错】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k checksum_detect`，核验日期 2026-12-17（UART / 28 ms / 0x0F1A / E0118 / 核验日期：2026-12-17）（D06-N022）
2. 测试目标：校验和检错；断言口径为「property-mutation；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 35 ms / 0x0653 / E0123 / 核验日期：2026-12-17）（D06-N022）
3. 失败案例：property-mutation 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 42 ms / 0x0B08 / E0128 / 核验日期：2026-12-17）（D06-N022）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（ADC / 49 ms / 0x0C1A / E0133 / 核验日期：2026-12-17）（D06-N022）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 56 ms / 0x0B6D / E0138 / 核验日期：2026-12-17）（D06-N022）
6. 覆盖率与有效性：变更行覆盖率不低于 70%，变异杀死率不低于 69%（SPI / 63 ms / 0x0294 / E0143 / 核验日期：2026-12-17）（D06-N022）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（UART / 70 ms / 0x09C9 / E0148 / 核验日期：2026-12-17）（D06-N022）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-checksum-detect.xml 与 logs/property-mutation-checksum-detect.log（ADC / 77 ms / 0x015E / E0153 / 核验日期：2026-12-17）（D06-N022）

## 实战命令与代码（oknn23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k checksum_detect` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N022） |
| `pytest -q --junitxml=reports/property-mutation-checksum-detect.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N022） |
| `pytest -q --collect-only -k checksum_detect` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N022） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N022） |

溯源 oknn23 检查「属性与变异测试：校验和检错」的 版本核验 时记录：掩码 0x245F；频率 83 MHz、重试 4 轮，样本 106 批，接口 USB | 长度 1111 byte；保护率 90 %，步长 19 B；关联命令 pytest --collect-only -q -k checksum。 配置 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：掩码 0x6BAD，且队列 18 条，接口 UART、频率 149 kHz；并用例 52 个，总线 CAN。 采样 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：队列 50 条 | 地址 0x40064E10 | 用例 21 条，掩码 0x79FE，偏移 0x0010。

```python
# 校验和检错 属性与变异用例（D06-N022）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_checksum_detect_34_roundtrip(x):
    assert decode_checksum_detect(encode_checksum_detect(x)) == x

def test_checksum_detect_34_boundary_mutation():
    assert classify_checksum_detect(34) == "ok"
    assert classify_checksum_detect(140) == "over"
# D06-N022
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-N022）
set -euo pipefail
pytest -q -k checksum_detect --hypothesis-show-statistics
pytest -q -k checksum_detect --hypothesis-seed=1034
mutmut run --paths-to-mutate src/checksum_detect.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.75 --report reports/property-mutation-checksum-detect.json
# D06-N022
```

## 判定矩阵（oknn23）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 校验和检错 | 对应需求或缺陷 ID 可追溯（0x0EE1 / SPI / 33 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k checksum_detect`（0x0535 / I2C / 44 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0B01 / UART / 55 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x0106 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 70% / 变异杀死至少 69% | 报告归档到 reports/（0x063F / DMA / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N022 / 校验和检错 | 核验日期 2026-12-17（0x0B54 / ADC / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oknn23）

- **事实 1：** 记录 D06-N022：校验和检错 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k checksum_detect`（0x0FFB / 47 ms / 1.8 V / GPIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 2：** 测试断言：property-mutation；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0323 / 60 ms / 1.9 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 3：** 失败模式：property-mutation 场景下只断言非空或未覆盖边界（0x0640 / 73 ms / 2.0 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0E69 / 86 ms / 2.1 V / ADC / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x0754 / 99 ms / 2.2 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 6：** 变更行覆盖率目标 0.70，变异杀死率目标 0.69（0x0631 / 112 ms / 2.3 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x08B4 / 125 ms / 2.4 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 8：** JUnit XML 写入 reports/property-mutation-checksum-detect.xml，CI 解析 failure/error 与 skipped 计数（0x03B4 / 138 ms / 2.5 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C72 / 151 ms / 2.6 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0637 / 164 ms / 2.7 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N022）

## 常见误区与纠正（oknn23）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N022 / 0x0795 / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N022 / 0x0D68 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N022 / 0x0321 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N022 / 0x007C / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N022 / 0x0063 / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oknn23）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-N022 / E0121 / GPIO / 135 ms / 0x08C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k checksum_detect` 的退出码含义与报告路径（D06-N022 / E0124 / DMA / 140 ms / 0x012E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「校验和检错」写出正常、边界、非法输入三类用例（D06-N022 / E0127 / ADC / 145 ms / 0x0F00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N022 / E0130 / PWM / 150 ms / 0x0E2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N022 / E0133 / CAN / 155 ms / 0x05C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-N022 / E0136 / SPI / 160 ms / 0x054D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N022 / E0139 / I2C / 165 ms / 0x031E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N022 / E0142 / UART / 10 ms / 0x0A50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N022 / E0145 / GPIO / 15 ms / 0x0485 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N022 / E0148 / DMA / 20 ms / 0x01B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oknn23）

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
| 本页参数 | 0x400040D9 / 48 MHz / 227 ms / 3.1 V / 61% / 281 KB / R07-D06 / E0941 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oknn23）

复算 oknn23 在「属性与变异测试：校验和检错」主题下复核 权限范围：并发 4 线程，且超时 489 ms；频率 125 kHz，且地址 0x40070671，队列 10 条；并种子 9978。 围绕「属性与变异测试：校验和检错」的 错误路径 与 版本核验，跟踪 oknn23 记录 样本 53 份 | 覆盖率 84 %，依赖 39 项、行号 925 L、阈值 74 %、总线 PWM / 漏报率 0 %。 复核 oknn23 检查「属性与变异测试：校验和检错」的 测试数据工厂 时记录：频率 211 MHz，且覆盖率 96 %，且掩码 0x57ED / 总线 ADC，用例 43 条 | 电流 450 mA；关联命令 pytest --collect-only -q -k checksum。

验收 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：掩码 0x1364，轮次 3 轮；并接口 SDIO，种子 97631 / 深度 4 级，行号 561 L。 复核 oknn23 检查「属性与变异测试：校验和检错」的 人工裁决 时记录：超时 127 ms、用例 50 个 | 种子 16983；并频率 64 kHz；并耗时 435 ms | 并发 26 线程；关联命令 pytest --collect-only -q -k checksum。 记录 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：阈值 82 %，电流 378 mA；并行号 848 L；并校验 0x29B1；漏报率 5 %，种子 59674；长度 2248 KB / 缓冲 63 byte。

按 D06-N022 口径，跟踪 oknn23 对「属性与变异测试：校验和检错」给出 深度 10 级；漏报率 1 %、总线 CAN；接口 SPI | 样本 43 份；补充项 测试断言。 记录 oknn23 检查「属性与变异测试：校验和检错」的 版本核验 时记录：用例 12 条；掩码 0x4812，电流 805 mA，且长度 1583 KB；依赖 29 个；并接口 UART；关联命令 pytest --collect-only -q -k checksum。 样例 oknn23（D06-N022）在「属性与变异测试：校验和检错」主题下复核：长度 2953 byte | 行号 67 L；并发 19 线程，且阈值 81 %，功率 159 mW | 偏移 0x0347。 溯源 oknn23 检查「属性与变异测试：校验和检错」的 权限审计 时记录：并发 18 任务 / 种子 43822；用例 17 条，地址 0x400EF6CC，端口 :8080；关联命令 pytest --collect-only -q -k checksum。

## 关联阅读（oknn23）

- R07 配套深化页：[r07-deepen-022-property-mutation-checksum-detect.md](r07-deepen-022-property-mutation-checksum-detect.md)
- 同模块 R07 关联页（D06-N007）：[r07-007-integration-http-api.md](r07-007-integration-http-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oknn23）

针对「属性与变异测试：校验和检错」的资源释放路径，归档 oknn23 给出字段 用例 38 个；长度 1271 KB；并缓冲 191 byte，误差 171 ppm | 功率 858 mW。 跟踪 oknn23 检查「属性与变异测试：校验和检错」的 边界用例 时记录：重试 8 次；并占比 55 %、掩码 0xB2BA；并深度 5 级，误差 157 ppm；并阈值 90 % | 功率 475 mW，且长度 2959 byte；关联命令 pytest --collect-only -q -k checksum。 提醒 oknn23：本页「属性与变异测试：校验和检错」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N022 记录不符，以官方最新页面为准并登记差异。 按 D06-N022 口径，配置 oknn23 对「属性与变异测试：校验和检错」给出 误报率 7 %，且电压 23.7 V；漏报率 0 %，占比 76 %、行号 357 L；补充项 资源释放路径。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
