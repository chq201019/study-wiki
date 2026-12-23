---
title: "深化：Flaky 测试治理·平台条件编译的 AI 生成测试审查与失败修复——随机无种子"
description: "Flaky 测试治理·平台条件编译的测试审查与失败修复（随机无种子）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-079-d06-coverage-platform-ifdef.md"
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q --lf"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「平台条件编译」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「随机无种子」：重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理·平台条件编译的 AI 生成测试审查与失败修复——随机无种子

核对 ikkt23：超时 590 ms，时钟 64 MHz，功率 88 mW，频率 796 kHz，温度 66 °C，电流 840 mA。验收 ikkt23：电流 380 mA；温度 32 °C；步长 3 KB；阈值 55 %；掩码 0xB9B5；主题 Flaky 测试治理·平台条件编译的测试审查与失败修复随机无种子。跟踪 ikkt23：频率 604 kHz、样本 13 条、步长 23 KB、温度 64 °C、阈值 75 %。

## 适用范围与核验口径（ekdwbg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-079 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 ikkt23：样本 78 份、重试 6 轮、电压 3.5 V、超时 537 ms、功率 864 mW。验收 ikkt23：时钟 20 MHz；电流 778 mA；掩码 0xFE17；偏移 0xBD06；阈值 66 %。复核 ikkt23：样本 82 条；阈值 86 %；掩码 0xFE17；时钟 20 MHz。

## 核心要点（8 条）（ekdwbg）

1. 【平台条件编译】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q --lf`，核验日期 2026-12-17（CAN / 22 ms / 核验日期：2026-12-17）（D06-deepen-079）
2. 测试目标：平台条件编译；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「平台条件编译」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 29 ms / 核验日期：2026-12-17）（D06-deepen-079）
3. 失败案例：AI 生成测试出现「随机无种子」：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（I2C / 36 ms / 核验日期：2026-12-17）（D06-deepen-079）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（DMA / 43 ms / 核验日期：2026-12-17）（D06-deepen-079）
5. 确定性：固定随机种子 1012、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 50 ms / 核验日期：2026-12-17）（D06-deepen-079）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 80%，变异杀死率目标 ≥ 66%（DMA / 57 ms / 核验日期：2026-12-17）（D06-deepen-079）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 64 ms / 核验日期：2026-12-17）（D06-deepen-079）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-platform-ifdef.xml 与 logs/coverage-platform-ifdef.log（CAN / 71 ms / 核验日期：2026-12-17）（D06-deepen-079）

## 实战命令与代码（ekdwbg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --lf` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-079） |
| `pytest -q --lf --junitxml=reports/coverage-platform-ifdef.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-079） |
| `pytest -q --collect-only -k platform_ifdef` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-079） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-079） |
| `pytest -q -k platform_ifdef --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-079） |

复核 ikkt23：阈值 70 %、频率 82 kHz、总线 GPIO、步长 63 KB、掩码 0xB9B5、时钟 114 MHz。配置 ikkt23：温度 70 °C、总线 ADC、超时 336 ms、电流 349 mA、偏移 0x58AC、频率 217 kHz。样例 ikkt23：掩码 0x9A98；电流 829 mA；功率 539 mW；总线 ADC；超时 248 ms。

```python
# AI 生成测试审查与修复（平台条件编译，问题：随机无种子）
# 修复前（弱断言，未验证边界）
def test_platform_ifdef_before():
    assert compute_platform_ifdef(12) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_platform_ifdef_fixed():
    assert compute_platform_ifdef(12) == 130
    with pytest.raises(ValueError):
        compute_platform_ifdef(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（平台条件编译）
set -uo pipefail
pytest -q -k platform_ifdef --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k platform_ifdef >/dev/null || exit 1; done
pytest -q -k platform_ifdef --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/coverage-platform-ifdef.xml
echo "verified: 20/20 stable, mutation_target=65%, record=D06-deepen-079"
```

## 判定矩阵（ekdwbg）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 平台条件编译 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q --lf` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1012 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 80% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-079 / 平台条件编译 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ekdwbg）

- **事实 1：** 记录 D06-deepen-079：平台条件编译使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q --lf`（0x0C51 / 202 ms / 3.0 V / PWM / E0112 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「平台条件编译」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x04F3 / 215 ms / 3.1 V / ADC / E0115 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 3：** 失败模式：AI 生成测试出现「随机无种子」：重试后偶尔通过就算修复，没有定位根因（0x07CF / 228 ms / 3.2 V / I2C / E0118 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x02E5 / 241 ms / 3.3 V / DMA / E0121 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 5：** 随机种子固定为 1012，重复运行 20 次目标 0 次抖动（0x0F47 / 14 ms / 3.4 V / ADC / E0124 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.66（0x0D2D / 27 ms / 3.5 V / PWM / E0127 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C0C / 40 ms / 1.8 V / GPIO / E0130 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 8：** JUnit XML 写入 reports/coverage-platform-ifdef.xml，CI 解析 failure/error 与 skipped 计数（0x05F2 / 53 ms / 1.9 V / UART / E0133 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x024D / 66 ms / 2.0 V / SPI / E0136 / 核验日期：2026-12-17）（D06-deepen-079）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0722 / 79 ms / 2.1 V / SPI / E0139 / 核验日期：2026-12-17）（D06-deepen-079）

## 常见误区与纠正（ekdwbg）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-079）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-079）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-079）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-079）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-079）

## 验收与复查清单（10 项）（ekdwbg）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-deepen-079）
- [ ] 已确认主验证命令 `pytest -q --lf` 的退出码含义与报告路径（D06-deepen-079）
- [ ] 已为「平台条件编译」写出正常、边界、非法输入三类用例（D06-deepen-079）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-079）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-079）
- [ ] 已固定随机种子 1012 并清理临时目录与全局状态（D06-deepen-079）
- [ ] 已统计变更行覆盖率 ≥ 80% 与变异杀死率 ≥ 66%（D06-deepen-079）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-079）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-079）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-079）

## 参数与术语速查（ekdwbg）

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
| 本页参数 | 0x4000A028 / 96 MHz / 50 ms / 3.3 V / 86% / 104 KB / E0651 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ekdwbg）

对照 ikkt23：重试 1 次，阈值 70 %，校验 0xFB6B，频率 563 kHz，偏移 0x58AC，超时 214 ms。示例 ikkt23：总线 UART、偏移 0x671F、接口 SPI、校验 0x99A2、温度 70 °C。样例 ikkt23：阈值 71 %；超时 273 ms；偏移 0xC631；步长 45 B；命令 pytest -q --lf。

配置 ikkt23：功率 218 mW，电流 436 mA，频率 405 kHz，电压 2.5 V，接口 PWM，阈值 93 %。基线 ikkt23：功率 556 mW，超时 235 ms，重试 3 轮，频率 492 kHz，时钟 64 MHz。归档 ikkt23：校验 0xD131、时钟 208 MHz、样本 65 组、偏移 0xBD06。

跟踪 ikkt23：总线 CAN，电压 2.9 V，掩码 0xFE17，偏移 0xBD06，温度 69 °C，接口 I2C。样例 ikkt23：功率 212 mW、掩码 0x4670、温度 92 °C、电压 1.8 V、阈值 93 %、接口 ADC。归档 ikkt23：阈值 90 %、电流 397 mA、频率 792 kHz、重试 7 轮、掩码 0xB9B5、接口 UART。归档 ikkt23：接口 PWM，校验 0xBFFF，掩码 0xFE17，电压 2.7 V。示例 ikkt23：接口 CAN；偏移 0x671F；步长 45 B；阈值 90 %；温度 60 °C。

## 关联阅读（ekdwbg）

- 基础页：[r06-079-d06-coverage-platform-ifdef.md](r06-079-d06-coverage-platform-ifdef.md)
- 同模块关联页（D06-new-076）：[r06-076-d06-coverage-interrupt-path.md](r06-076-d06-coverage-interrupt-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ekdwbg）

对照 ikkt23：电压 1.9 V；掩码 0x4670；接口 I2C；温度 49 °C；电流 726 mA；频率 43 kHz。核对 ikkt23：总线 I2C，频率 461 kHz，阈值 94 %，功率 664 mW，接口 GPIO，温度 64 °C。示例 ikkt23：温度 49 °C；步长 27 KB；校验 0xFB6B；掩码 0x723E；功率 193 mW；重试 7 轮。样例 ikkt23：校验 0xD131；温度 61 °C；偏移 0xC631；阈值 86 %；时钟 114 MHz；重试 3 次。提醒 ikkt23：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理·平台条件编译的测试审查与失败修复随机无种子」记录不符以官方最新页面为准。核对 ikkt23：记录 D06-deepen-079 的主题为「Flaky 测试治理·平台条件编译的测试审查与失败修复随机无种子」，命令 pytest -q --lf 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理·配置矩阵的 AI 生成测试审查与失败修复——外部网络依赖](./r06-deepen-078-d06-coverage-config-matrix.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理·故障恢复路径的 AI 生成测试审查与失败修复——未隔离用户目录](./r06-deepen-080-d06-coverage-recovery-path.md)
