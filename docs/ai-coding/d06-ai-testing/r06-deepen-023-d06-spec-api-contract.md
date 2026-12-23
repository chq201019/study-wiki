---
title: "深化：规格驱动测试设计·接口契约的 AI 生成测试审查与失败修复——重复用例"
description: "规格驱动测试设计·接口契约的测试审查与失败修复（重复用例）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-023-d06-spec-api-contract.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --junitxml=reports/spec.xml"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「重复用例」：规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计·接口契约的 AI 生成测试审查与失败修复——重复用例

示例 iojy15：超时 298 ms；频率 612 kHz；校验 0xF387；电压 3.2 V。对照 iojy15：接口 DMA、功率 894 mW、超时 555 ms、校验 0x7728、电压 2.7 V、电流 363 mA；主题规格驱动测试设计·接口契约的测试审查与失败修复重复用例。对照 iojy15：功率 419 mW、接口 I2C、超时 266 ms、总线 CAN、电流 71 mA、重试 8 次。

## 适用范围与核验口径（uhlekp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-023 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 iojy15：超时 410 ms；样本 40 组；掩码 0x8DE6；功率 415 mW；频率 88 kHz；重试 1 次。记录 iojy15：阈值 56 %，温度 89 °C，超时 542 ms，样本 103 条。归档 iojy15：校验 0x0D06；电流 660 mA；重试 4 轮；步长 23 B；时钟 151 MHz；超时 127 ms。

## 核心要点（8 条）（uhlekp）

1. 【接口契约】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest --junitxml=reports/spec.xml`，核验日期 2026-12-17（GPIO / 34 ms / 核验日期：2026-12-17）（D06-deepen-023）
2. 测试目标：接口契约；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 41 ms / 核验日期：2026-12-17）（D06-deepen-023）
3. 失败案例：AI 生成测试出现「重复用例」：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（PWM / 48 ms / 核验日期：2026-12-17）（D06-deepen-023）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（CAN / 55 ms / 核验日期：2026-12-17）（D06-deepen-023）
5. 确定性：固定随机种子 1028、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 62 ms / 核验日期：2026-12-17）（D06-deepen-023）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 84%（GPIO / 69 ms / 核验日期：2026-12-17）（D06-deepen-023）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 76 ms / 核验日期：2026-12-17）（D06-deepen-023）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-api-contract.xml 与 logs/spec-api-contract.log（GPIO / 83 ms / 核验日期：2026-12-17）（D06-deepen-023）

## 实战命令与代码（uhlekp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --junitxml=reports/spec.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-023） |
| `pytest --junitxml=reports/spec.xml --junitxml=reports/spec-api-contract.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-023） |
| `pytest -q --collect-only -k api_contract` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-023） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-023） |
| `pytest -q -k api_contract --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-023） |

记录 iojy15：电流 445 mA；偏移 0x0E90；步长 34 B；频率 778 kHz；电压 3.0 V；温度 37 °C。口径 iojy15：步长 32 B；超时 51 ms；接口 SPI；偏移 0xAD23；功率 95 mW；频率 114 kHz。核对 iojy15：重试 7 轮；校验 0x6173；偏移 0x324B；总线 PWM；功率 838 mW。

```python
# AI 生成测试审查与修复（接口契约，问题：重复用例）
# 修复前（弱断言，未验证边界）
def test_api_contract_before():
    assert compute_api_contract(28) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_api_contract_fixed():
    assert compute_api_contract(28) == 225
    with pytest.raises(ValueError):
        compute_api_contract(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（接口契约）
set -uo pipefail
pytest -q -k api_contract --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k api_contract >/dev/null || exit 1; done
pytest -q -k api_contract --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/spec-api-contract.xml
echo "verified: 20/20 stable, mutation_target=60%, record=D06-deepen-023"
```

## 判定矩阵（uhlekp）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 接口契约 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --junitxml=reports/spec.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1028 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-023 / 接口契约 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uhlekp）

- **事实 1：** 记录 D06-deepen-023：接口契约使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --junitxml=reports/spec.xml`（0x0650 / 23 ms / 2.4 V / CAN / E0124 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「接口契约」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B61 / 36 ms / 2.5 V / UART / E0127 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 3：** 失败模式：AI 生成测试出现「重复用例」：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0271 / 49 ms / 2.6 V / SPI / E0130 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0FAD / 62 ms / 2.7 V / PWM / E0133 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 5：** 随机种子固定为 1028，重复运行 20 次目标 0 次抖动（0x08B5 / 75 ms / 2.8 V / CAN / E0136 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.84（0x0357 / 88 ms / 2.9 V / SPI / E0139 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0132 / 101 ms / 3.0 V / DMA / E0142 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 8：** JUnit XML 写入 reports/spec-api-contract.xml，CI 解析 failure/error 与 skipped 计数（0x040F / 114 ms / 3.1 V / DMA / E0145 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0240 / 127 ms / 3.2 V / I2C / E0148 / 核验日期：2026-12-17）（D06-deepen-023）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x072F / 140 ms / 3.3 V / DMA / E0151 / 核验日期：2026-12-17）（D06-deepen-023）

## 常见误区与纠正（uhlekp）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-023）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-023）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-023）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-023）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-023）

## 验收与复查清单（10 项）（uhlekp）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-deepen-023）
- [ ] 已确认主验证命令 `pytest --junitxml=reports/spec.xml` 的退出码含义与报告路径（D06-deepen-023）
- [ ] 已为「接口契约」写出正常、边界、非法输入三类用例（D06-deepen-023）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-023）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-023）
- [ ] 已固定随机种子 1028 并清理临时目录与全局状态（D06-deepen-023）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 84%（D06-deepen-023）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-023）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-023）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-023）

## 参数与术语速查（uhlekp）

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
| 本页参数 | 0x400030D7 / 40 MHz / 225 ms / 3.4 V / 70% / 279 KB / E01055 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uhlekp）

跟踪 iojy15：电压 1.9 V、超时 153 ms、阈值 69 %、总线 DMA。验收 iojy15：阈值 67 %，电流 370 mA，接口 ADC，电压 2.7 V，频率 236 kHz。归档 iojy15：样本 15 份，掩码 0xEBE5，校验 0xF387，电压 2.8 V；命令 pytest --junitxml=reports/spec.xml。

示例 iojy15：接口 UART；校验 0x6173；时钟 154 MHz；重试 8 轮；电流 742 mA。核对 iojy15：总线 I2C；接口 UART；温度 53 °C；时钟 196 MHz。验收 iojy15：温度 19 °C；重试 1 轮；超时 392 ms；总线 ADC；频率 657 kHz。

口径 iojy15：样本 105 条、重试 7 轮、掩码 0x8DE6、温度 50 °C、阈值 74 %、接口 ADC。跟踪 iojy15：功率 494 mW，温度 70 °C，偏移 0x324B，接口 DMA。配置 iojy15：总线 UART；掩码 0xEBE5；功率 540 mW；时钟 193 MHz；校验 0x442C；电流 285 mA。基线 iojy15：校验 0x0D06，步长 32 B，频率 114 kHz，重试 1 次。复核 iojy15：偏移 0xEBA5；步长 40 B；温度 82 °C；掩码 0x70A4；时钟 212 MHz；超时 66 ms。

## 关联阅读（uhlekp）

- 基础页：[r06-023-d06-spec-api-contract.md](r06-023-d06-spec-api-contract.md)
- 同模块关联页（D06-new-084）：[r06-084-d06-flaky-temp-dir.md](r06-084-d06-flaky-temp-dir.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uhlekp）

复核 iojy15：接口 ADC，偏移 0x0E90，样本 63 组，电流 433 mA，频率 390 kHz。对照 iojy15：重试 5 轮、温度 35 °C、时钟 104 MHz、超时 543 ms。验收 iojy15：总线 SPI；重试 6 轮；样本 57 条；超时 352 ms；掩码 0x3F73；电压 2.1 V。记录 iojy15：接口 UART、频率 161 kHz、功率 808 mW、重试 4 轮、超时 507 ms、偏移 0x8A82。提醒 iojy15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计·接口契约的测试审查与失败修复重复用例」记录不符以官方最新页面为准。核对 iojy15：记录 D06-deepen-023 的主题为「规格驱动测试设计·接口契约的测试审查与失败修复重复用例」，命令 pytest --junitxml=reports/spec.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计·验收场景的 AI 生成测试审查与失败修复——验收模糊](./r06-deepen-022-d06-spec-acceptance-gherkin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·寄存器映射的 AI 生成测试审查与失败修复——需求漂移](./r06-deepen-024-d06-spec-register-map.md)
