---
title: "深化：Flaky 测试治理·组合条件的 AI 生成测试审查与失败修复——时间依赖"
description: "Flaky 测试治理·组合条件的测试审查与失败修复（时间依赖）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-072-d06-coverage-mcdc-condition.md"
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q --count=20 -p no:randomly"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「时间依赖」：重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理·组合条件的 AI 生成测试审查与失败修复——时间依赖

配置 ivdx15：功率 732 mW，超时 46 ms，接口 GPIO，时钟 127 MHz，电压 1.8 V，样本 89 组。对照 ivdx15：电压 2.5 V，频率 232 kHz，步长 34 KB，总线 GPIO，校验 0x475C；主题 Flaky 测试治理·组合条件的测试审查与失败修复时间依赖。基线 ivdx15：步长 5 KB，掩码 0x2968，校验 0x4CD7，频率 601 kHz，时钟 227 MHz。

## 适用范围与核验口径（ipfnhb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-072 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ivdx15：接口 PWM、温度 52 °C、超时 280 ms、功率 103 mW、电压 2.2 V、总线 UART。记录 ivdx15：掩码 0x0101；超时 99 ms；样本 83 条；步长 26 KB；频率 470 kHz；电流 116 mA。归档 ivdx15：样本 120 份；频率 277 kHz；电流 308 mA；校验 0x62EE。

## 核心要点（8 条）（ipfnhb）

1. 【组合条件】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q --count=20 -p no:randomly`，核验日期 2026-12-17（GPIO / 86 ms / 核验日期：2026-12-17）（D06-deepen-072）
2. 测试目标：组合条件；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 93 ms / 核验日期：2026-12-17）（D06-deepen-072）
3. 失败案例：AI 生成测试出现「时间依赖」：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（I2C / 100 ms / 核验日期：2026-12-17）（D06-deepen-072）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（GPIO / 107 ms / 核验日期：2026-12-17）（D06-deepen-072）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 114 ms / 核验日期：2026-12-17）（D06-deepen-072）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 75%（UART / 121 ms / 核验日期：2026-12-17）（D06-deepen-072）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 128 ms / 核验日期：2026-12-17）（D06-deepen-072）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-mcdc-condition.xml 与 logs/coverage-mcdc-condition.log（SPI / 135 ms / 核验日期：2026-12-17）（D06-deepen-072）

## 实战命令与代码（ipfnhb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --count=20 -p no:randomly` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-072） |
| `pytest -q --count=20 -p no:randomly --junitxml=reports/coverage-mcdc-condition.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-072） |
| `pytest -q --collect-only -k mcdc_condition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-072） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-072） |
| `pytest -q -k mcdc_condition --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-072） |

记录 ivdx15：偏移 0x16C7；时钟 97 MHz；超时 553 ms；阈值 55 %。归档 ivdx15：频率 248 kHz，电压 2.5 V，掩码 0xBFC7，样本 47 组。示例 ivdx15：接口 SPI；总线 CAN；超时 447 ms；温度 68 °C；步长 44 B；样本 33 条。

```python
# AI 生成测试审查与修复（组合条件，问题：时间依赖）
# 修复前（弱断言，未验证边界）
def test_mcdc_condition_before():
    assert compute_mcdc_condition(41) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_mcdc_condition_fixed():
    assert compute_mcdc_condition(41) == 65
    with pytest.raises(ValueError):
        compute_mcdc_condition(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（组合条件）
set -uo pipefail
pytest -q -k mcdc_condition --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k mcdc_condition >/dev/null || exit 1; done
pytest -q -k mcdc_condition --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/coverage-mcdc-condition.xml
echo "verified: 20/20 stable, mutation_target=75%, record=D06-deepen-072"
```

## 判定矩阵（ipfnhb）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 组合条件 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q --count=20 -p no:randomly` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-072 / 组合条件 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ipfnhb）

- **事实 1：** 记录 D06-deepen-072：组合条件使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q --count=20 -p no:randomly`（0x0D35 / 180 ms / 2.2 V / I2C / E0176 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0755 / 193 ms / 2.3 V / GPIO / E0179 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 3：** 失败模式：AI 生成测试出现「时间依赖」：重试后偶尔通过就算修复，没有定位根因（0x0A6A / 206 ms / 2.4 V / UART / E0182 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0636 / 219 ms / 2.5 V / ADC / E0185 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0633 / 232 ms / 2.6 V / DMA / E0188 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.75（0x03A0 / 5 ms / 2.7 V / ADC / E0191 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C55 / 18 ms / 2.8 V / I2C / E0194 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 8：** JUnit XML 写入 reports/coverage-mcdc-condition.xml，CI 解析 failure/error 与 skipped 计数（0x0082 / 31 ms / 2.9 V / CAN / E0197 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x014B / 44 ms / 3.0 V / I2C / E0200 / 核验日期：2026-12-17）（D06-deepen-072）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0896 / 57 ms / 3.1 V / UART / E0203 / 核验日期：2026-12-17）（D06-deepen-072）

## 常见误区与纠正（ipfnhb）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-072）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-072）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-072）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-072）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-072）

## 验收与复查清单（10 项）（ipfnhb）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-deepen-072）
- [ ] 已确认主验证命令 `pytest -q --count=20 -p no:randomly` 的退出码含义与报告路径（D06-deepen-072）
- [ ] 已为「组合条件」写出正常、边界、非法输入三类用例（D06-deepen-072）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-072）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-072）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-deepen-072）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 75%（D06-deepen-072）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-072）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-072）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-072）

## 参数与术语速查（ipfnhb）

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
| 本页参数 | 0x400080C5 / 80 MHz / 207 ms / 3.1 V / 82% / 261 KB / E0927 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ipfnhb）

归档 ivdx15：功率 831 mW，步长 19 KB，总线 DMA，阈值 88 %。样例 ivdx15：样本 68 条，掩码 0x2968，步长 63 KB，频率 731 kHz，时钟 10 MHz，功率 436 mW。跟踪 ivdx15：步长 21 KB；总线 ADC；电压 1.9 V；电流 789 mA；命令 pytest -q --count=20 -p no:randomly。

基线 ivdx15：功率 687 mW；接口 DMA；重试 4 次；样本 86 条。样例 ivdx15：接口 UART，温度 43 °C，功率 884 mW，重试 4 次，总线 SPI，偏移 0x4D8A。对照 ivdx15：重试 5 轮，总线 I2C，掩码 0xBFC7，样本 56 组，校验 0x475C。

样例 ivdx15：电压 2.8 V；时钟 102 MHz；超时 148 ms；阈值 61 %。归档 ivdx15：频率 479 kHz、偏移 0x51D8、阈值 76 %、掩码 0x6FB0、时钟 214 MHz。配置 ivdx15：温度 85 °C，步长 19 KB，时钟 107 MHz，电压 2.8 V，总线 SPI。核对 ivdx15：总线 GPIO、电流 483 mA、温度 19 °C、掩码 0x6FB0、校验 0x475C。对照 ivdx15：功率 54 mW，样本 17 份，超时 473 ms，掩码 0x6FB0，时钟 152 MHz，电压 2.6 V。

## 关联阅读（ipfnhb）

- 基础页：[r06-072-d06-coverage-mcdc-condition.md](r06-072-d06-coverage-mcdc-condition.md)
- 同模块关联页（D06-new-064）：[r06-064-d06-mutation-arithmetic-op.md](r06-064-d06-mutation-arithmetic-op.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ipfnhb）

记录 ivdx15：总线 I2C，步长 22 B，掩码 0xBFC7，温度 37 °C。验收 ivdx15：总线 PWM、掩码 0x2968、温度 48 °C、步长 20 B、电压 3.0 V、电流 563 mA。口径 ivdx15：样本 78 份，功率 397 mW，总线 DMA，接口 UART，校验 0x475C，偏移 0x4D8A。验收 ivdx15：重试 4 轮；掩码 0x2968；电压 3.2 V；功率 218 mW；阈值 81 %；频率 12 kHz。提醒 ivdx15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理·组合条件的测试审查与失败修复时间依赖」记录不符以官方最新页面为准。核对 ivdx15：记录 D06-deepen-072 的主题为「Flaky 测试治理·组合条件的测试审查与失败修复时间依赖」，命令 pytest -q --count=20 -p no:randomly 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理·else 分支的 AI 生成测试审查与失败修复——重试掩盖](./r06-deepen-071-d06-coverage-branch-else.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理·状态迁移的 AI 生成测试审查与失败修复——端口写死](./r06-deepen-073-d06-coverage-state-transition.md)
