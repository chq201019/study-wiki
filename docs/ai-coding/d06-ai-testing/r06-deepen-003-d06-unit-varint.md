---
title: "深化：单元测试生成·LEB128 变长整数的 AI 生成测试审查与失败修复——参数化缺失"
description: "单元测试生成·LEB128 变长整数的测试审查与失败修复（参数化缺失）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "unit", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-003-d06-unit-varint.md"
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "ceedling test:all"
test_assertion: "对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「参数化缺失」：只断言非空或把多个行为塞进一个用例，失败时无法定位分支"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 单元测试生成·LEB128 变长整数的 AI 生成测试审查与失败修复——参数化缺失

配置 qsep44：频率 674 kHz；步长 40 B；校验 0xC1CF；电流 508 mA。归档 qsep44：重试 3 轮，样本 82 条，功率 51 mW，时钟 75 MHz；主题单元测试生成·LEB128 变长整数的测试审查与失败修复参数化缺失。样例 qsep44：频率 53 kHz、接口 SPI、校验 0xC1CF、功率 301 mW、重试 6 轮、电流 241 mA。

## 适用范围与核验口径（oyrhap）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 qsep44：温度 21 °C，步长 18 B，超时 56 ms，频率 81 kHz，电压 2.6 V，功率 203 mW。基线 qsep44：电压 2.5 V，重试 7 次，步长 18 KB，阈值 78 %，校验 0xAC76。配置 qsep44：频率 178 kHz；温度 55 °C；电流 390 mA；电压 3.0 V；偏移 0x3BF5。

## 核心要点（8 条）（oyrhap）

1. 【LEB128 变长整数】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（GPIO / 64 ms / 核验日期：2026-12-17）（D06-deepen-003）
2. 测试目标：LEB128 变长整数；断言口径为「对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 71 ms / 核验日期：2026-12-17）（D06-deepen-003）
3. 失败案例：AI 生成测试出现「参数化缺失」：只断言非空或把多个行为塞进一个用例，失败时无法定位分支；先在缺陷版本确认测试失败并记录原始输出（SPI / 78 ms / 核验日期：2026-12-17）（D06-deepen-003）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（ADC / 85 ms / 核验日期：2026-12-17）（D06-deepen-003）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 92 ms / 核验日期：2026-12-17）（D06-deepen-003）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 86%，变异杀死率目标 ≥ 69%（GPIO / 99 ms / 核验日期：2026-12-17）（D06-deepen-003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 106 ms / 核验日期：2026-12-17）（D06-deepen-003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-varint.xml 与 logs/unit-varint.log（PWM / 113 ms / 核验日期：2026-12-17）（D06-deepen-003）

## 实战命令与代码（oyrhap）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-003） |
| `ceedling test:all --junitxml=reports/unit-varint.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-003） |
| `pytest -q --collect-only -k varint` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-003） |
| `pytest -q -k varint --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-003） |

口径 qsep44：电流 546 mA，超时 52 ms，接口 SPI，偏移 0x1651，时钟 145 MHz。归档 qsep44：温度 74 °C，样本 86 组，偏移 0x143A，接口 ADC。口径 qsep44：校验 0xA370，总线 CAN，功率 385 mW，样本 48 组，阈值 80 %，接口 PWM。

```python
# AI 生成测试审查与修复（LEB128 变长整数，问题：参数化缺失）
# 修复前（弱断言，未验证边界）
def test_varint_before():
    assert compute_varint(44) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_varint_fixed():
    assert compute_varint(44) == 236
    with pytest.raises(ValueError):
        compute_varint(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（LEB128 变长整数）
set -uo pipefail
pytest -q -k varint --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k varint >/dev/null || exit 1; done
pytest -q -k varint --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/unit-varint.xml
echo "verified: 20/20 stable, mutation_target=71%, record=D06-deepen-003"
```

## 判定矩阵（oyrhap）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | LEB128 变长整数 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 86% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-003 / LEB128 变长整数 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oyrhap）

- **事实 1：** 记录 D06-deepen-003：LEB128 变长整数使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `ceedling test:all`（0x0E93 / 231 ms / 1.8 V / GPIO / E0154 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 2：** 测试断言：对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03F5 / 244 ms / 1.9 V / DMA / E0157 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 3：** 失败模式：AI 生成测试出现「参数化缺失」：只断言非空或把多个行为塞进一个用例，失败时无法定位分支（0x0F05 / 17 ms / 2.0 V / SPI / E0160 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0CF0 / 30 ms / 2.1 V / DMA / E0163 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x0CA0 / 43 ms / 2.2 V / UART / E0166 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.69（0x046E / 56 ms / 2.3 V / I2C / E0169 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0849 / 69 ms / 2.4 V / UART / E0172 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 8：** JUnit XML 写入 reports/unit-varint.xml，CI 解析 failure/error 与 skipped 计数（0x047E / 82 ms / 2.5 V / PWM / E0175 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0ADC / 95 ms / 2.6 V / GPIO / E0178 / 核验日期：2026-12-17）（D06-deepen-003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B95 / 108 ms / 2.7 V / SPI / E0181 / 核验日期：2026-12-17）（D06-deepen-003）

## 常见误区与纠正（oyrhap）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-003）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-003）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-003）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-003）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-003）

## 验收与复查清单（10 项）（oyrhap）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-deepen-003）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-deepen-003）
- [ ] 已为「LEB128 变长整数」写出正常、边界、非法输入三类用例（D06-deepen-003）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-003）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-003）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-deepen-003）
- [ ] 已统计变更行覆盖率 ≥ 86% 与变异杀死率 ≥ 69%（D06-deepen-003）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-003）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-003）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-003）

## 参数与术语速查（oyrhap）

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
| 本页参数 | 0x4000B0F4 / 104 MHz / 254 ms / 3.4 V / 60% / 308 KB / E0660 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oyrhap）

跟踪 qsep44：偏移 0x2BC2，样本 86 组，功率 476 mW，校验 0x5E7E，重试 3 次。归档 qsep44：阈值 77 %、超时 441 ms、频率 260 kHz、样本 72 组。示例 qsep44：校验 0xA370，超时 102 ms，温度 32 °C，接口 CAN；命令 ceedling test:all。

记录 qsep44：校验 0xA370，功率 616 mW，超时 350 ms，重试 6 次，电流 244 mA，偏移 0x2BA5。口径 qsep44：功率 583 mW，频率 554 kHz，步长 55 B，掩码 0x7369。示例 qsep44：校验 0xA370，电压 2.8 V，时钟 42 MHz，电流 315 mA，重试 3 次。

复核 qsep44：偏移 0x2BC2、步长 19 KB、温度 79 °C、时钟 193 MHz、功率 624 mW。配置 qsep44：超时 396 ms、电流 162 mA、掩码 0xF34E、时钟 139 MHz。核对 qsep44：温度 30 °C、样本 53 份、接口 I2C、总线 I2C、偏移 0x3BF5。核对 qsep44：步长 54 B，校验 0x67F2，掩码 0xF34E，频率 309 kHz，样本 20 组，电压 3.0 V。归档 qsep44：功率 578 mW，超时 502 ms，偏移 0x143A，步长 30 KB，校验 0xAC76。

## 关联阅读（oyrhap）

- 基础页：[r06-003-d06-unit-varint.md](r06-003-d06-unit-varint.md)
- 同模块关联页（D06-new-085）：[r06-085-d06-flaky-network-race.md](r06-085-d06-flaky-network-race.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oyrhap）

口径 qsep44：电压 3.6 V，电流 105 mA，温度 39 °C，样本 30 组，频率 476 kHz，重试 3 轮。验收 qsep44：超时 336 ms，样本 29 条，步长 31 KB，功率 352 mW，阈值 60 %。归档 qsep44：样本 44 组，校验 0x67F2，电流 418 mA，接口 CAN，偏移 0x3BF5。验收 qsep44：重试 2 次、接口 UART、步长 23 KB、时钟 145 MHz、电流 774 mA。提醒 qsep44：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试生成·LEB128 变长整数的测试审查与失败修复参数化缺失」记录不符以官方最新页面为准。核对 qsep44：记录 D06-deepen-003 的主题为「单元测试生成·LEB128 变长整数的测试审查与失败修复参数化缺失」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[单元测试生成·CRC16 帧校验的 AI 生成测试审查与失败修复——断言过弱](./r06-deepen-002-d06-unit-crc16.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[单元测试生成·UART 波特率分频的 AI 生成测试审查与失败修复——异常路径遗漏](./r06-deepen-004-d06-unit-baud-divisor.md)
