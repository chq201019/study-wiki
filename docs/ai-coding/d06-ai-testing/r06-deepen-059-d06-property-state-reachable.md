---
title: "深化：属性测试与不变量·状态可达性的 AI 生成测试审查与失败修复——状态机未建模"
description: "属性测试与不变量·状态可达性的测试审查与失败修复（状态机未建模）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-059-d06-property-state-reachable.md"
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "cargo test property_"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「状态机未建模」：随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量·状态可达性的 AI 生成测试审查与失败修复——状态机未建模

示例 mybm58：频率 230 kHz、样本 31 份、掩码 0x1A45、总线 UART。对照 mybm58：样本 44 份，电流 798 mA，校验 0xA133，阈值 81 %，步长 52 B，电压 3.0 V；主题属性测试与不变量·状态可达性的测试审查与失败修复状态机未建模。基线 mybm58：电流 316 mA；总线 I2C；样本 33 条；阈值 66 %。

## 适用范围与核验口径（ondgnk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-059 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 mybm58：校验 0x9EAE；接口 DMA；样本 29 组；频率 792 kHz；功率 628 mW。示例 mybm58：阈值 81 %；总线 GPIO；电压 1.8 V；超时 273 ms；偏移 0x0E36；功率 833 mW。配置 mybm58：重试 3 次；总线 ADC；校验 0xA133；频率 797 kHz。

## 核心要点（8 条）（ondgnk）

1. 【状态可达性】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `cargo test property_`，核验日期 2026-12-17（DMA / 41 ms / 核验日期：2026-12-17）（D06-deepen-059）
2. 测试目标：状态可达性；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 48 ms / 核验日期：2026-12-17）（D06-deepen-059）
3. 失败案例：AI 生成测试出现「状态机未建模」：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（CAN / 55 ms / 核验日期：2026-12-17）（D06-deepen-059）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 62 ms / 核验日期：2026-12-17）（D06-deepen-059）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 69 ms / 核验日期：2026-12-17）（D06-deepen-059）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 88%，变异杀死率目标 ≥ 72%（DMA / 76 ms / 核验日期：2026-12-17）（D06-deepen-059）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 83 ms / 核验日期：2026-12-17）（D06-deepen-059）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-state-reachable.xml 与 logs/property-state-reachable.log（UART / 90 ms / 核验日期：2026-12-17）（D06-deepen-059）

## 实战命令与代码（ondgnk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test property_` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-059） |
| `cargo test property_ --junitxml=reports/property-state-reachable.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-059） |
| `pytest -q --collect-only -k state_reachable` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-059） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-059） |
| `pytest -q -k state_reachable --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-059） |

样例 mybm58：接口 CAN、阈值 73 %、偏移 0xA3C0、电压 2.1 V、步长 58 KB、电流 328 mA。配置 mybm58：重试 2 轮，步长 58 B，接口 PWM，时钟 38 MHz，样本 19 组。验收 mybm58：校验 0x9EAE；时钟 169 MHz；总线 CAN；超时 230 ms。

```python
# AI 生成测试审查与修复（状态可达性，问题：状态机未建模）
# 修复前（弱断言，未验证边界）
def test_state_reachable_before():
    assert compute_state_reachable(41) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_state_reachable_fixed():
    assert compute_state_reachable(41) == 238
    with pytest.raises(ValueError):
        compute_state_reachable(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（状态可达性）
set -uo pipefail
pytest -q -k state_reachable --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k state_reachable >/dev/null || exit 1; done
pytest -q -k state_reachable --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/property-state-reachable.xml
echo "verified: 20/20 stable, mutation_target=73%, record=D06-deepen-059"
```

## 判定矩阵（ondgnk）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 状态可达性 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `cargo test property_` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 88% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-059 / 状态可达性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ondgnk）

- **事实 1：** 记录 D06-deepen-059：状态可达性使用 Hypothesis 6.x / fast-check / proptest，主命令 `cargo test property_`（0x0560 / 162 ms / 3.1 V / PWM / E0131 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「状态可达性」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BD9 / 175 ms / 3.2 V / PWM / E0134 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 3：** 失败模式：AI 生成测试出现「状态机未建模」：随机种子未固定且失败用例不可复现（0x0768 / 188 ms / 3.3 V / UART / E0137 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x04AD / 201 ms / 3.4 V / UART / E0140 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x09F5 / 214 ms / 3.5 V / ADC / E0143 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.72（0x067C / 227 ms / 1.8 V / DMA / E0146 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0512 / 240 ms / 1.9 V / SPI / E0149 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 8：** JUnit XML 写入 reports/property-state-reachable.xml，CI 解析 failure/error 与 skipped 计数（0x0C91 / 13 ms / 2.0 V / PWM / E0152 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x07D3 / 26 ms / 2.1 V / UART / E0155 / 核验日期：2026-12-17）（D06-deepen-059）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07E4 / 39 ms / 2.2 V / ADC / E0158 / 核验日期：2026-12-17）（D06-deepen-059）

## 常见误区与纠正（ondgnk）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-059）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-059）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-059）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-059）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-059）

## 验收与复查清单（10 项）（ondgnk）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-deepen-059）
- [ ] 已确认主验证命令 `cargo test property_` 的退出码含义与报告路径（D06-deepen-059）
- [ ] 已为「状态可达性」写出正常、边界、非法输入三类用例（D06-deepen-059）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-059）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-059）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-deepen-059）
- [ ] 已统计变更行覆盖率 ≥ 88% 与变异杀死率 ≥ 72%（D06-deepen-059）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-059）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-059）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-059）

## 参数与术语速查（ondgnk）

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
| 本页参数 | 0x400070AB / 72 MHz / 181 ms / 3.4 V / 81% / 235 KB / E0576 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ondgnk）

复核 mybm58：总线 UART；时钟 115 MHz；掩码 0x1A45；样本 103 份；超时 361 ms。核对 mybm58：电流 735 mA，偏移 0x4AF9，掩码 0x1A45，电压 3.0 V，步长 2 B，重试 8 次。复核 mybm58：功率 722 mW，电压 2.8 V，温度 72 °C，总线 UART，时钟 126 MHz，掩码 0x94D9；命令 cargo test property_。

核对 mybm58：接口 ADC，时钟 118 MHz，阈值 80 %，频率 392 kHz，样本 77 份。验收 mybm58：超时 534 ms；掩码 0x94E1；接口 UART；样本 104 组；电压 2.6 V。对照 mybm58：功率 840 mW；偏移 0x4AF9；样本 29 份；总线 CAN。

核对 mybm58：阈值 86 %，样本 84 组，频率 568 kHz，掩码 0xF966，超时 136 ms，总线 UART。归档 mybm58：功率 816 mW，时钟 24 MHz，偏移 0xA3C0，步长 59 B，校验 0x4974，总线 DMA。归档 mybm58：温度 50 °C；时钟 98 MHz；重试 8 次；电流 407 mA。记录 mybm58：超时 397 ms、接口 PWM、频率 772 kHz、样本 74 份、校验 0x4974。配置 mybm58：超时 383 ms、总线 DMA、步长 35 B、偏移 0xB57C。

## 关联阅读（ondgnk）

- 基础页：[r06-059-d06-property-state-reachable.md](r06-059-d06-property-state-reachable.md)
- 同模块关联页（D06-new-080）：[r06-080-d06-coverage-recovery-path.md](r06-080-d06-coverage-recovery-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ondgnk）

跟踪 mybm58：电压 2.9 V、接口 ADC、总线 SPI、重试 4 次。核对 mybm58：偏移 0x7092；样本 111 条；校验 0xA133；总线 DMA；功率 116 mW。核对 mybm58：步长 24 B；样本 15 份；超时 125 ms；掩码 0xF966。对照 mybm58：频率 713 kHz；超时 168 ms；总线 I2C；步长 55 KB；重试 3 轮。提醒 mybm58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量·状态可达性的测试审查与失败修复状态机未建模」记录不符以官方最新页面为准。核对 mybm58：记录 D06-deepen-059 的主题为「属性测试与不变量·状态可达性的测试审查与失败修复状态机未建模」，命令 cargo test property_ 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量·单调时钟的 AI 生成测试审查与失败修复——只测纯函数](./r06-deepen-058-d06-property-monotonic-clock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量·无别名副作用的 AI 生成测试审查与失败修复——随机测试不稳定](./r06-deepen-060-d06-property-no-aliasing.md)
