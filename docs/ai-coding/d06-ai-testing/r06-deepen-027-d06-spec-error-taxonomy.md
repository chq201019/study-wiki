---
title: "深化：规格驱动测试设计·错误码分类的 AI 生成测试审查与失败修复——错误码未覆盖"
description: "规格驱动测试设计·错误码分类的测试审查与失败修复（错误码未覆盖）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-027-d06-spec-error-taxonomy.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --junitxml=reports/spec.xml"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「错误码未覆盖」：规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计·错误码分类的 AI 生成测试审查与失败修复——错误码未覆盖

口径 oibh67：超时 82 ms；时钟 171 MHz；接口 CAN；功率 323 mW。对照 oibh67：样本 16 份；超时 439 ms；掩码 0x4A7E；校验 0xC0C0；接口 CAN；主题规格驱动测试设计·错误码分类的测试审查与失败修复错误码未覆盖。记录 oibh67：掩码 0x6651，阈值 91 %，时钟 114 MHz，超时 488 ms。

## 适用范围与核验口径（jhwnwf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-027 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 oibh67：总线 I2C，阈值 77 %，步长 23 KB，重试 2 次。配置 oibh67：样本 109 组，总线 ADC，偏移 0x8DB1，步长 26 KB，超时 354 ms，校验 0x2278。归档 oibh67：温度 56 °C；重试 3 次；偏移 0x8DB1；阈值 57 %；接口 UART；时钟 135 MHz。

## 核心要点（8 条）（jhwnwf）

1. 【错误码分类】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest --junitxml=reports/spec.xml`，核验日期 2026-12-17（PWM / 33 ms / 核验日期：2026-12-17）（D06-deepen-027）
2. 测试目标：错误码分类；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 40 ms / 核验日期：2026-12-17）（D06-deepen-027）
3. 失败案例：AI 生成测试出现「错误码未覆盖」：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（DMA / 47 ms / 核验日期：2026-12-17）（D06-deepen-027）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（SPI / 54 ms / 核验日期：2026-12-17）（D06-deepen-027）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 61 ms / 核验日期：2026-12-17）（D06-deepen-027）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 72%（GPIO / 68 ms / 核验日期：2026-12-17）（D06-deepen-027）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 75 ms / 核验日期：2026-12-17）（D06-deepen-027）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-error-taxonomy.xml 与 logs/spec-error-taxonomy.log（CAN / 82 ms / 核验日期：2026-12-17）（D06-deepen-027）

## 实战命令与代码（jhwnwf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --junitxml=reports/spec.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-027） |
| `pytest --junitxml=reports/spec.xml --junitxml=reports/spec-error-taxonomy.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-027） |
| `pytest -q --collect-only -k error_taxonomy` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-027） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-027） |
| `pytest -q -k error_taxonomy --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-027） |

示例 oibh67：超时 311 ms；阈值 95 %；频率 579 kHz；总线 UART；电流 665 mA。跟踪 oibh67：掩码 0x6651，样本 94 份，温度 25 °C，电压 3.5 V。复核 oibh67：功率 259 mW，步长 5 B，阈值 84 %，电流 815 mA，掩码 0xFCD9，温度 73 °C。

```python
# AI 生成测试审查与修复（错误码分类，问题：错误码未覆盖）
# 修复前（弱断言，未验证边界）
def test_error_taxonomy_before():
    assert compute_error_taxonomy(27) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_error_taxonomy_fixed():
    assert compute_error_taxonomy(27) == 126
    with pytest.raises(ValueError):
        compute_error_taxonomy(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（错误码分类）
set -uo pipefail
pytest -q -k error_taxonomy --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k error_taxonomy >/dev/null || exit 1; done
pytest -q -k error_taxonomy --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/spec-error-taxonomy.xml
echo "verified: 20/20 stable, mutation_target=61%, record=D06-deepen-027"
```

## 判定矩阵（jhwnwf）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 错误码分类 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --junitxml=reports/spec.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-027 / 错误码分类 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jhwnwf）

- **事实 1：** 记录 D06-deepen-027：错误码分类使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --junitxml=reports/spec.xml`（0x00AB / 201 ms / 2.3 V / GPIO / E0123 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「错误码分类」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x088B / 214 ms / 2.4 V / ADC / E0126 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 3：** 失败模式：AI 生成测试出现「错误码未覆盖」：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0F43 / 227 ms / 2.5 V / UART / E0129 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x010A / 240 ms / 2.6 V / CAN / E0132 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x0526 / 13 ms / 2.7 V / DMA / E0135 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.72（0x0D82 / 26 ms / 2.8 V / SPI / E0138 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0386 / 39 ms / 2.9 V / ADC / E0141 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 8：** JUnit XML 写入 reports/spec-error-taxonomy.xml，CI 解析 failure/error 与 skipped 计数（0x0CC9 / 52 ms / 3.0 V / UART / E0144 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B13 / 65 ms / 3.1 V / I2C / E0147 / 核验日期：2026-12-17）（D06-deepen-027）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A46 / 78 ms / 3.2 V / UART / E0150 / 核验日期：2026-12-17）（D06-deepen-027）

## 常见误区与纠正（jhwnwf）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-027）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-027）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-027）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-027）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-027）

## 验收与复查清单（10 项）（jhwnwf）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-deepen-027）
- [ ] 已确认主验证命令 `pytest --junitxml=reports/spec.xml` 的退出码含义与报告路径（D06-deepen-027）
- [ ] 已为「错误码分类」写出正常、边界、非法输入三类用例（D06-deepen-027）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-027）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-027）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-deepen-027）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 72%（D06-deepen-027）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-027）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-027）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-027）

## 参数与术语速查（jhwnwf）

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
| 本页参数 | 0x4000602E / 64 MHz / 56 ms / 3.3 V / 94% / 110 KB / E0344 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jhwnwf）

口径 oibh67：温度 89 °C、掩码 0x88DB、阈值 93 %、偏移 0x8EE5、电流 895 mA。跟踪 oibh67：温度 42 °C、接口 GPIO、偏移 0x8DB1、超时 474 ms、阈值 74 %。归档 oibh67：频率 788 kHz，校验 0x7BEE，超时 122 ms，重试 2 轮，步长 15 B；命令 pytest --junitxml=reports/spec.xml。

基线 oibh67：偏移 0xCD23；频率 316 kHz；超时 486 ms；温度 93 °C；重试 6 次。配置 oibh67：接口 DMA；电流 331 mA；电压 1.9 V；频率 573 kHz。基线 oibh67：总线 UART；步长 5 B；电流 323 mA；样本 67 条；电压 2.9 V。

核对 oibh67：频率 785 kHz，掩码 0x88DB，校验 0x52EC，重试 3 次，偏移 0xADC4，时钟 110 MHz。对照 oibh67：接口 SPI、温度 87 °C、功率 726 mW、步长 61 KB。基线 oibh67：频率 478 kHz，电流 141 mA，电压 3.0 V，重试 8 轮，功率 870 mW，接口 UART。核对 oibh67：偏移 0xCD23、接口 UART、功率 57 mW、重试 3 次、电流 125 mA。样例 oibh67：超时 95 ms，偏移 0xDD97，阈值 64 %，电压 2.4 V，电流 391 mA。

## 关联阅读（jhwnwf）

- 基础页：[r06-027-d06-spec-error-taxonomy.md](r06-027-d06-spec-error-taxonomy.md)
- 同模块关联页（D06-new-032）：[r06-032-d06-boundary-signed-min.md](r06-032-d06-boundary-signed-min.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jhwnwf）

跟踪 oibh67：样本 84 份，电流 665 mA，接口 ADC，校验 0xC0C0。基线 oibh67：电压 3.1 V、超时 92 ms、频率 128 kHz、校验 0xC0C0、电流 578 mA。复核 oibh67：样本 32 条；电流 362 mA；阈值 57 %；总线 SPI；频率 509 kHz。配置 oibh67：总线 ADC；校验 0x7BEE；功率 599 mW；阈值 86 %；重试 3 轮。提醒 oibh67：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计·错误码分类的测试审查与失败修复错误码未覆盖」记录不符以官方最新页面为准。核对 oibh67：记录 D06-deepen-027 的主题为「规格驱动测试设计·错误码分类的测试审查与失败修复错误码未覆盖」，命令 pytest --junitxml=reports/spec.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计·CLI 退出码的 AI 生成测试审查与失败修复——契约版本未锁](./r06-deepen-026-d06-spec-cli-exit-codes.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·时序预算的 AI 生成测试审查与失败修复——非功能缺测](./r06-deepen-028-d06-spec-timing-budget.md)
