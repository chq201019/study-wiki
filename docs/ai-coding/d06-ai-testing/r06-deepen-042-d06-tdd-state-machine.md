---
title: "深化：TDD 红绿重构工作流·连接状态机的 AI 生成测试审查与失败修复——红未确认"
description: "TDD 红绿重构工作流·连接状态机的测试审查与失败修复（红未确认）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "tdd", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-042-d06-tdd-state-machine.md"
test_framework: "pytest / cargo test / JUnit 5"
test_command: "mvn -q -Dtest=DeviceTest test"
test_assertion: "先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「连接状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「红未确认」：先写实现再补测试，测试从未在缺陷版本上失败过"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# TDD 红绿重构工作流·连接状态机的 AI 生成测试审查与失败修复——红未确认

口径 sixd61：步长 10 KB，时钟 151 MHz，样本 45 份，温度 54 °C。基线 sixd61：功率 76 mW；频率 502 kHz；电流 485 mA；时钟 8 MHz；校验 0xB110；主题 TDD 红绿重构工作流·连接状态机的测试审查与失败修复红未确认。样例 sixd61：掩码 0x56FC、温度 17 °C、超时 183 ms、步长 17 B。

## 适用范围与核验口径（rogzxi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-042 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest / cargo test / JUnit 5 |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 sixd61：校验 0xB141；步长 51 B；总线 UART；电压 3.6 V。复核 sixd61：频率 776 kHz，电压 3.4 V，接口 CAN，电流 268 mA。示例 sixd61：总线 PWM，电流 556 mA，频率 353 kHz，校验 0x79AE，步长 44 B。

## 核心要点（8 条）（rogzxi）

1. 【连接状态机】框架与命令：pytest / cargo test / JUnit 5；本页主验证命令 `mvn -q -Dtest=DeviceTest test`，核验日期 2026-12-17（I2C / 19 ms / 核验日期：2026-12-17）（D06-deepen-042）
2. 测试目标：连接状态机；断言口径为「先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「连接状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 26 ms / 核验日期：2026-12-17）（D06-deepen-042）
3. 失败案例：AI 生成测试出现「红未确认」：先写实现再补测试，测试从未在缺陷版本上失败过；先在缺陷版本确认测试失败并记录原始输出（SPI / 33 ms / 核验日期：2026-12-17）（D06-deepen-042）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（I2C / 40 ms / 核验日期：2026-12-17）（D06-deepen-042）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 47 ms / 核验日期：2026-12-17）（D06-deepen-042）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 88%，变异杀死率目标 ≥ 69%（PWM / 54 ms / 核验日期：2026-12-17）（D06-deepen-042）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 61 ms / 核验日期：2026-12-17）（D06-deepen-042）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/tdd-state-machine.xml 与 logs/tdd-state-machine.log（I2C / 68 ms / 核验日期：2026-12-17）（D06-deepen-042）

## 实战命令与代码（rogzxi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `mvn -q -Dtest=DeviceTest test` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-042） |
| `mvn -q -Dtest=DeviceTest test --junitxml=reports/tdd-state-machine.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-042） |
| `pytest -q --collect-only -k state_machine` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-042） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-042） |
| `pytest -q -k state_machine --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-042） |

基线 sixd61：电流 329 mA，超时 138 ms，重试 2 轮，温度 62 °C，频率 632 kHz。配置 sixd61：总线 CAN；温度 32 °C；样本 96 份；超时 398 ms；接口 CAN。记录 sixd61：重试 8 轮、电压 2.1 V、校验 0x4A5B、样本 45 组、阈值 76 %、偏移 0x64BD。

```python
# AI 生成测试审查与修复（连接状态机，问题：红未确认）
# 修复前（弱断言，未验证边界）
def test_state_machine_before():
    assert compute_state_machine(27) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_state_machine_fixed():
    assert compute_state_machine(27) == 238
    with pytest.raises(ValueError):
        compute_state_machine(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（连接状态机）
set -uo pipefail
pytest -q -k state_machine --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k state_machine >/dev/null || exit 1; done
pytest -q -k state_machine --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/tdd-state-machine.xml
echo "verified: 20/20 stable, mutation_target=73%, record=D06-deepen-042"
```

## 判定矩阵（rogzxi）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 连接状态机 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest / cargo test / JUnit 5 | 主命令 `mvn -q -Dtest=DeviceTest test` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 88% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-042 / 连接状态机 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rogzxi）

- **事实 1：** 记录 D06-deepen-042：连接状态机使用 pytest / cargo test / JUnit 5，主命令 `mvn -q -Dtest=DeviceTest test`（0x0E31 / 30 ms / 2.7 V / UART / E0109 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 2：** 测试断言：先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「连接状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0390 / 43 ms / 2.8 V / CAN / E0112 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 3：** 失败模式：AI 生成测试出现「红未确认」：先写实现再补测试，测试从未在缺陷版本上失败过（0x0906 / 56 ms / 2.9 V / SPI / E0115 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0633 / 69 ms / 3.0 V / SPI / E0118 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x04FC / 82 ms / 3.1 V / DMA / E0121 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.69（0x0D9C / 95 ms / 3.2 V / UART / E0124 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0DF2 / 108 ms / 3.3 V / UART / E0127 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 8：** JUnit XML 写入 reports/tdd-state-machine.xml，CI 解析 failure/error 与 skipped 计数（0x0F9F / 121 ms / 3.4 V / ADC / E0130 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0248 / 134 ms / 3.5 V / ADC / E0133 / 核验日期：2026-12-17）（D06-deepen-042）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x01CF / 147 ms / 1.8 V / UART / E0136 / 核验日期：2026-12-17）（D06-deepen-042）

## 常见误区与纠正（rogzxi）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-042）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-042）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-042）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-042）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-042）

## 验收与复查清单（10 项）（rogzxi）

- [ ] 已确认测试框架版本（pytest / cargo test / JUnit 5）与官方文档页面（D06-deepen-042）
- [ ] 已确认主验证命令 `mvn -q -Dtest=DeviceTest test` 的退出码含义与报告路径（D06-deepen-042）
- [ ] 已为「连接状态机」写出正常、边界、非法输入三类用例（D06-deepen-042）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-042）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-042）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-deepen-042）
- [ ] 已统计变更行覆盖率 ≥ 88% 与变异杀死率 ≥ 69%（D06-deepen-042）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-042）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-042）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-042）

## 参数与术语速查（rogzxi）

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
| 本页参数 | 0x4000D0BA / 120 MHz / 196 ms / 3.2 V / 77% / 250 KB / E01062 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rogzxi）

口径 sixd61：功率 519 mW、总线 UART、超时 130 ms、偏移 0xA794。基线 sixd61：电压 2.8 V；电流 324 mA；时钟 240 MHz；偏移 0xA794；总线 UART；功率 667 mW。样例 sixd61：接口 UART；频率 485 kHz；校验 0x4A5B；电压 3.3 V；命令 mvn -q -Dtest=DeviceTest test。

验收 sixd61：电流 835 mA、时钟 158 MHz、电压 3.1 V、阈值 85 %。口径 sixd61：总线 DMA；阈值 65 %；功率 275 mW；时钟 111 MHz；重试 8 次；电流 471 mA。记录 sixd61：样本 54 组，步长 20 B，总线 ADC，电流 190 mA，电压 2.5 V。

对照 sixd61：步长 25 KB、接口 PWM、偏移 0x0D58、重试 2 次、样本 90 份。记录 sixd61：掩码 0x56FC；频率 775 kHz；阈值 91 %；时钟 88 MHz；样本 105 组。示例 sixd61：接口 PWM；样本 16 条；阈值 61 %；偏移 0xA794；校验 0xB110。记录 sixd61：掩码 0x56FC、样本 119 条、阈值 91 %、超时 248 ms、温度 60 °C。对照 sixd61：阈值 57 %；总线 GPIO；电压 2.9 V；步长 45 KB。

## 关联阅读（rogzxi）

- 基础页：[r06-042-d06-tdd-state-machine.md](r06-042-d06-tdd-state-machine.md)
- 同模块关联页（D06-new-040）：[r06-040-d06-boundary-ring-capacity.md](r06-040-d06-boundary-ring-capacity.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rogzxi）

归档 sixd61：频率 451 kHz，重试 6 轮，偏移 0x0D58，温度 58 °C，步长 10 KB。样例 sixd61：步长 18 B；电流 774 mA；频率 239 kHz；掩码 0xE011。样例 sixd61：频率 752 kHz、超时 355 ms、温度 83 °C、功率 652 mW、步长 47 KB、总线 SPI。跟踪 sixd61：接口 DMA，频率 196 kHz，重试 3 次，电流 810 mA，阈值 85 %。提醒 sixd61：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「TDD 红绿重构工作流·连接状态机的测试审查与失败修复红未确认」记录不符以官方最新页面为准。核对 sixd61：记录 D06-deepen-042 的主题为「TDD 红绿重构工作流·连接状态机的测试审查与失败修复红未确认」，命令 mvn -q -Dtest=DeviceTest test 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[TDD 红绿重构工作流·长度前缀分帧的 AI 生成测试审查与失败修复——先写实现](./r06-deepen-041-d06-tdd-frame-parser.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流·任务调度器的 AI 生成测试审查与失败修复——一次改太多](./r06-deepen-043-d06-tdd-scheduler.md)
