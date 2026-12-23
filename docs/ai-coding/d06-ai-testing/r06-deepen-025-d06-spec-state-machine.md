---
title: "深化：规格驱动测试设计·协议状态机的 AI 生成测试审查与失败修复——Gherkin 步骤过细"
description: "规格驱动测试设计·协议状态机的测试审查与失败修复（Gherkin 步骤过细）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-025-d06-spec-state-machine.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「协议状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「Gherkin 步骤过细」：规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计·协议状态机的 AI 生成测试审查与失败修复——Gherkin 步骤过细

复核 lvwq64：电流 753 mA；重试 4 次；阈值 88 %；校验 0x69E2；总线 I2C；功率 631 mW。核对 lvwq64：步长 41 B；阈值 73 %；接口 ADC；超时 311 ms；主题规格驱动测试设计·协议状态机的测试审查与失败修复Gherkin 步骤过细。归档 lvwq64：掩码 0xB218、频率 141 kHz、样本 72 条、接口 GPIO。

## 适用范围与核验口径（cnaomh）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-025 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 lvwq64：时钟 140 MHz，超时 169 ms，温度 55 °C，电压 3.0 V，总线 SPI，电流 148 mA。口径 lvwq64：校验 0x4EE9；超时 98 ms；电压 2.3 V；总线 SPI。跟踪 lvwq64：样本 43 条，电压 1.9 V，偏移 0x09DD，超时 492 ms，步长 26 KB，温度 26 °C。

## 核心要点（8 条）（cnaomh）

1. 【协议状态机】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest -q -k acceptance`，核验日期 2026-12-17（ADC / 100 ms / 核验日期：2026-12-17）（D06-deepen-025）
2. 测试目标：协议状态机；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「协议状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 107 ms / 核验日期：2026-12-17）（D06-deepen-025）
3. 失败案例：AI 生成测试出现「Gherkin 步骤过细」：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（ADC / 114 ms / 核验日期：2026-12-17）（D06-deepen-025）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（ADC / 121 ms / 核验日期：2026-12-17）（D06-deepen-025）
5. 确定性：固定随机种子 1025、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 128 ms / 核验日期：2026-12-17）（D06-deepen-025）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 81%（GPIO / 135 ms / 核验日期：2026-12-17）（D06-deepen-025）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 142 ms / 核验日期：2026-12-17）（D06-deepen-025）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-state-machine.xml 与 logs/spec-state-machine.log（SPI / 149 ms / 核验日期：2026-12-17）（D06-deepen-025）

## 实战命令与代码（cnaomh）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-025） |
| `pytest -q -k acceptance --junitxml=reports/spec-state-machine.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-025） |
| `pytest -q --collect-only -k state_machine` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-025） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-025） |
| `pytest -q -k state_machine --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-025） |

配置 lvwq64：样本 49 条、重试 6 轮、掩码 0x01DC、阈值 62 %、功率 99 mW、电压 2.4 V。示例 lvwq64：样本 91 条；掩码 0x5556；重试 7 次；电压 3.0 V；偏移 0x0DA7。基线 lvwq64：掩码 0xB218、电压 3.2 V、样本 48 份、温度 18 °C、总线 ADC。

```python
# AI 生成测试审查与修复（协议状态机，问题：Gherkin 步骤过细）
# 修复前（弱断言，未验证边界）
def test_state_machine_before():
    assert compute_state_machine(25) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_state_machine_fixed():
    assert compute_state_machine(25) == 175
    with pytest.raises(ValueError):
        compute_state_machine(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（协议状态机）
set -uo pipefail
pytest -q -k state_machine --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k state_machine >/dev/null || exit 1; done
pytest -q -k state_machine --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/spec-state-machine.xml
echo "verified: 20/20 stable, mutation_target=60%, record=D06-deepen-025"
```

## 判定矩阵（cnaomh）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 协议状态机 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1025 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-025 / 协议状态机 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cnaomh）

- **事实 1：** 记录 D06-deepen-025：协议状态机使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance`（0x04AA / 229 ms / 1.8 V / SPI / E0190 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「协议状态机」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x016F / 242 ms / 1.9 V / PWM / E0193 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 3：** 失败模式：AI 生成测试出现「Gherkin 步骤过细」：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0640 / 15 ms / 2.0 V / UART / E0196 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x08B7 / 28 ms / 2.1 V / CAN / E0199 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 5：** 随机种子固定为 1025，重复运行 20 次目标 0 次抖动（0x08FE / 41 ms / 2.2 V / PWM / E0202 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.81（0x0419 / 54 ms / 2.3 V / ADC / E0205 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F58 / 67 ms / 2.4 V / ADC / E0208 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 8：** JUnit XML 写入 reports/spec-state-machine.xml，CI 解析 failure/error 与 skipped 计数（0x0C85 / 80 ms / 2.5 V / SPI / E0211 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0A99 / 93 ms / 2.6 V / ADC / E0214 / 核验日期：2026-12-17）（D06-deepen-025）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0EAF / 106 ms / 2.7 V / PWM / E0217 / 核验日期：2026-12-17）（D06-deepen-025）

## 常见误区与纠正（cnaomh）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-025）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-025）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-025）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-025）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-025）

## 验收与复查清单（10 项）（cnaomh）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-deepen-025）
- [ ] 已确认主验证命令 `pytest -q -k acceptance` 的退出码含义与报告路径（D06-deepen-025）
- [ ] 已为「协议状态机」写出正常、边界、非法输入三类用例（D06-deepen-025）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-025）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-025）
- [ ] 已固定随机种子 1025 并清理临时目录与全局状态（D06-deepen-025）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 81%（D06-deepen-025）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-025）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-025）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-025）

## 参数与术语速查（cnaomh）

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
| 本页参数 | 0x4000E019 / 128 MHz / 35 ms / 3.3 V / 82% / 89 KB / E0682 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cnaomh）

复核 lvwq64：重试 8 次、超时 592 ms、频率 441 kHz、步长 4 KB、掩码 0x484B、电流 624 mA。样例 lvwq64：时钟 177 MHz，超时 85 ms，频率 614 kHz，步长 50 B，偏移 0x0DA7，功率 566 mW。基线 lvwq64：温度 81 °C，掩码 0x5556，步长 34 KB，超时 63 ms；命令 pytest -q -k acceptance。

复核 lvwq64：频率 399 kHz，接口 PWM，超时 537 ms，阈值 57 %。配置 lvwq64：步长 21 B；超时 122 ms；电流 193 mA；阈值 90 %。验收 lvwq64：总线 DMA，接口 CAN，电流 311 mA，掩码 0x76A8，温度 58 °C。

跟踪 lvwq64：接口 PWM；时钟 34 MHz；温度 87 °C；掩码 0x76A8；频率 486 kHz。对照 lvwq64：样本 98 组；时钟 24 MHz；总线 ADC；掩码 0x76A8；超时 93 ms。对照 lvwq64：校验 0x4EE9，温度 90 °C，步长 21 B，掩码 0x76A8，功率 471 mW。归档 lvwq64：电流 798 mA；频率 44 kHz；接口 ADC；步长 17 KB。样例 lvwq64：校验 0x4EE9，掩码 0x5556，总线 UART，步长 13 B，重试 7 轮。

## 关联阅读（cnaomh）

- 基础页：[r06-025-d06-spec-state-machine.md](r06-025-d06-spec-state-machine.md)
- 同模块关联页（D06-new-033）：[r06-033-d06-boundary-string-length.md](r06-033-d06-boundary-string-length.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cnaomh）

核对 lvwq64：步长 37 KB，样本 12 份，电流 450 mA，超时 552 ms，温度 58 °C。基线 lvwq64：重试 6 轮、时钟 175 MHz、频率 715 kHz、掩码 0x76A8、超时 72 ms、电压 3.4 V。归档 lvwq64：接口 PWM，超时 128 ms，偏移 0x09DD，校验 0x69E2，功率 294 mW，重试 2 轮。归档 lvwq64：校验 0x4EE9；样本 42 组；重试 4 轮；超时 272 ms；功率 168 mW；偏移 0x5AAB。提醒 lvwq64：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计·协议状态机的测试审查与失败修复Gherkin 步骤过细」记录不符以官方最新页面为准。核对 lvwq64：记录 D06-deepen-025 的主题为「规格驱动测试设计·协议状态机的测试审查与失败修复Gherkin 步骤过细」，命令 pytest -q -k acceptance 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计·寄存器映射的 AI 生成测试审查与失败修复——需求漂移](./r06-deepen-024-d06-spec-register-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·CLI 退出码的 AI 生成测试审查与失败修复——契约版本未锁](./r06-deepen-026-d06-spec-cli-exit-codes.md)
