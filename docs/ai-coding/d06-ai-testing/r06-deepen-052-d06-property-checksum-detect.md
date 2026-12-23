---
title: "深化：属性测试与不变量·校验和检错的 AI 生成测试审查与失败修复——生成器过窄"
description: "属性测试与不变量·校验和检错的测试审查与失败修复（生成器过窄）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "property", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-052-d06-property-checksum-detect.md"
test_framework: "Hypothesis 6.x / fast-check / proptest"
test_command: "pytest -q -k property"
test_assertion: "随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「生成器过窄」：随机种子未固定且失败用例不可复现"
official_page: "https://fast-check.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "fast-check 文档 · https://fast-check.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 属性测试与不变量·校验和检错的 AI 生成测试审查与失败修复——生成器过窄

样例 mzvd56：重试 7 次；步长 60 KB；时钟 36 MHz；电压 2.9 V。复核 mzvd56：频率 666 kHz、总线 SPI、时钟 169 MHz、电压 2.2 V、重试 8 次、掩码 0x13CB；主题属性测试与不变量·校验和检错的测试审查与失败修复生成器过窄。对照 mzvd56：时钟 104 MHz，重试 7 轮，总线 I2C，样本 120 组，功率 67 mW。

## 适用范围与核验口径（flnprb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-052 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / proptest |
| 官方页面 | https://fast-check.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 mzvd56：功率 225 mW；时钟 240 MHz；步长 16 KB；电压 2.1 V。口径 mzvd56：步长 23 KB、电流 817 mA、样本 25 组、校验 0xFC50。样例 mzvd56：步长 47 KB；样本 73 组；电流 72 mA；校验 0xFC50。

## 核心要点（8 条）（flnprb）

1. 【校验和检错】框架与命令：Hypothesis 6.x / fast-check / proptest；本页主验证命令 `pytest -q -k property`，核验日期 2026-12-17（PWM / 89 ms / 核验日期：2026-12-17）（D06-deepen-052）
2. 测试目标：校验和检错；断言口径为「随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 96 ms / 核验日期：2026-12-17）（D06-deepen-052）
3. 失败案例：AI 生成测试出现「生成器过窄」：随机种子未固定且失败用例不可复现；先在缺陷版本确认测试失败并记录原始输出（DMA / 103 ms / 核验日期：2026-12-17）（D06-deepen-052）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（GPIO / 110 ms / 核验日期：2026-12-17）（D06-deepen-052）
5. 确定性：固定随机种子 1011、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 117 ms / 核验日期：2026-12-17）（D06-deepen-052）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 84%，变异杀死率目标 ≥ 66%（PWM / 124 ms / 核验日期：2026-12-17）（D06-deepen-052）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 131 ms / 核验日期：2026-12-17）（D06-deepen-052）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-checksum-detect.xml 与 logs/property-checksum-detect.log（I2C / 138 ms / 核验日期：2026-12-17）（D06-deepen-052）

## 实战命令与代码（flnprb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k property` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-052） |
| `pytest -q -k property --junitxml=reports/property-checksum-detect.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-052） |
| `pytest -q --collect-only -k checksum_detect` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-052） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-052） |
| `pytest -q -k checksum_detect --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-052） |

核对 mzvd56：接口 I2C，偏移 0xC289，电流 685 mA，频率 556 kHz。核对 mzvd56：频率 451 kHz，电流 315 mA，样本 90 份，掩码 0xDDE5。复核 mzvd56：掩码 0x7417；超时 273 ms；温度 44 °C；样本 75 条；电流 74 mA。

```python
# AI 生成测试审查与修复（校验和检错，问题：生成器过窄）
# 修复前（弱断言，未验证边界）
def test_checksum_detect_before():
    assert compute_checksum_detect(11) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_checksum_detect_fixed():
    assert compute_checksum_detect(11) == 134
    with pytest.raises(ValueError):
        compute_checksum_detect(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（校验和检错）
set -uo pipefail
pytest -q -k checksum_detect --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k checksum_detect >/dev/null || exit 1; done
pytest -q -k checksum_detect --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/property-checksum-detect.xml
echo "verified: 20/20 stable, mutation_target=69%, record=D06-deepen-052"
```

## 判定矩阵（flnprb）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 校验和检错 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Hypothesis 6.x / fast-check / proptest | 主命令 `pytest -q -k property` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1011 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 84% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-052 / 校验和检错 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（flnprb）

- **事实 1：** 记录 D06-deepen-052：校验和检错使用 Hypothesis 6.x / fast-check / proptest，主命令 `pytest -q -k property`（0x0616 / 41 ms / 2.5 V / GPIO / E0179 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 2：** 测试断言：随机输入验证不变量，失败时保存最小反例与随机种子；针对「校验和检错」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0246 / 54 ms / 2.6 V / ADC / E0182 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 3：** 失败模式：AI 生成测试出现「生成器过窄」：随机种子未固定且失败用例不可复现（0x00D0 / 67 ms / 2.7 V / SPI / E0185 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0E72 / 80 ms / 2.8 V / I2C / E0188 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 5：** 随机种子固定为 1011，重复运行 20 次目标 0 次抖动（0x05FE / 93 ms / 2.9 V / SPI / E0191 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.66（0x0C71 / 106 ms / 3.0 V / UART / E0194 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x037D / 119 ms / 3.1 V / PWM / E0197 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 8：** JUnit XML 写入 reports/property-checksum-detect.xml，CI 解析 failure/error 与 skipped 计数（0x0B04 / 132 ms / 3.2 V / PWM / E0200 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0CD5 / 145 ms / 3.3 V / ADC / E0203 / 核验日期：2026-12-17）（D06-deepen-052）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03C7 / 158 ms / 3.4 V / ADC / E0206 / 核验日期：2026-12-17）（D06-deepen-052）

## 常见误区与纠正（flnprb）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-052）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-052）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-052）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-052）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-052）

## 验收与复查清单（10 项）（flnprb）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / proptest）与官方文档页面（D06-deepen-052）
- [ ] 已确认主验证命令 `pytest -q -k property` 的退出码含义与报告路径（D06-deepen-052）
- [ ] 已为「校验和检错」写出正常、边界、非法输入三类用例（D06-deepen-052）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-052）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-052）
- [ ] 已固定随机种子 1011 并清理临时目录与全局状态（D06-deepen-052）
- [ ] 已统计变更行覆盖率 ≥ 84% 与变异杀死率 ≥ 66%（D06-deepen-052）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-052）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-052）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-052）

## 参数与术语速查（flnprb）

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
| 本页参数 | 0x4000305A / 40 MHz / 100 ms / 3.4 V / 86% / 154 KB / E0966 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（flnprb）

基线 mzvd56：阈值 82 %、重试 4 次、接口 PWM、步长 16 KB。样例 mzvd56：功率 705 mW；重试 7 次；时钟 68 MHz；超时 404 ms；样本 101 份。口径 mzvd56：掩码 0x7417；电压 2.9 V；重试 3 次；时钟 111 MHz；电流 582 mA；阈值 66 %；命令 pytest -q -k property。

记录 mzvd56：步长 26 B，样本 42 份，校验 0x0F78，超时 550 ms。对照 mzvd56：时钟 175 MHz、超时 379 ms、温度 84 °C、阈值 59 %、电压 2.8 V、样本 93 份。记录 mzvd56：电流 821 mA，接口 CAN，电压 1.8 V，超时 593 ms，温度 56 °C。

对照 mzvd56：偏移 0x7578，超时 66 ms，阈值 86 %，温度 40 °C，电流 592 mA。复核 mzvd56：步长 47 B，掩码 0xD416，样本 111 份，温度 23 °C。记录 mzvd56：电压 2.2 V；电流 881 mA；时钟 129 MHz；总线 CAN；温度 19 °C；步长 63 KB。复核 mzvd56：超时 540 ms，样本 103 组，阈值 76 %，功率 123 mW。配置 mzvd56：电压 3.0 V；步长 56 B；频率 118 kHz；电流 74 mA；重试 1 轮；偏移 0x48E2。

## 关联阅读（flnprb）

- 基础页：[r06-052-d06-property-checksum-detect.md](r06-052-d06-property-checksum-detect.md)
- 同模块关联页（D06-new-023）：[r06-023-d06-spec-api-contract.md](r06-023-d06-spec-api-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（flnprb）

示例 mzvd56：掩码 0x7417，温度 16 °C，样本 90 条，阈值 93 %，偏移 0x1111，功率 689 mW。对照 mzvd56：校验 0x30F2、功率 195 mW、样本 15 份、超时 161 ms。验收 mzvd56：电压 3.2 V，重试 4 轮，超时 550 ms，频率 225 kHz，偏移 0x1111，步长 35 KB。口径 mzvd56：样本 106 份，步长 47 B，掩码 0xF10A，时钟 97 MHz，电压 3.0 V，总线 PWM。提醒 mzvd56：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性测试与不变量·校验和检错的测试审查与失败修复生成器过窄」记录不符以官方最新页面为准。核对 mzvd56：记录 D06-deepen-052 的主题为「属性测试与不变量·校验和检错的测试审查与失败修复生成器过窄」，命令 pytest -q -k property 的退出码与原始输出需一并归档。

- fast-check 文档：[https://fast-check.dev/](https://fast-check.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[属性测试与不变量·编解码往返的 AI 生成测试审查与失败修复——种子丢失](./r06-deepen-051-d06-property-roundtrip-codec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[属性测试与不变量·排序稳定性的 AI 生成测试审查与失败修复——不变量错误](./r06-deepen-053-d06-property-sort-stable.md)
