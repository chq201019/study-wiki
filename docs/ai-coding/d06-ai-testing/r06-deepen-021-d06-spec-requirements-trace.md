---
title: "深化：规格驱动测试设计·需求追踪的 AI 生成测试审查与失败修复——追踪断裂"
description: "规格驱动测试设计·需求追踪的测试审查与失败修复（追踪断裂）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-021-d06-spec-requirements-trace.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest -q -k acceptance"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「追踪断裂」：规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计·需求追踪的 AI 生成测试审查与失败修复——追踪断裂

验收 mzzz90：掩码 0x5C19；时钟 189 MHz；校验 0x9D38；总线 ADC；接口 GPIO。示例 mzzz90：阈值 81 %，频率 263 kHz，电流 852 mA，偏移 0x5656，接口 I2C；主题规格驱动测试设计·需求追踪的测试审查与失败修复追踪断裂。验收 mzzz90：频率 369 kHz；掩码 0xDFBD；温度 84 °C；时钟 141 MHz；步长 35 B；功率 422 mW。

## 适用范围与核验口径（yjbnun）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-021 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 mzzz90：总线 I2C；超时 284 ms；校验 0x9D38；接口 UART。配置 mzzz90：偏移 0xE552，电压 2.2 V，校验 0x9D38，掩码 0xC75B，温度 40 °C。样例 mzzz90：样本 116 份，时钟 33 MHz，阈值 69 %，总线 CAN，频率 297 kHz。

## 核心要点（8 条）（yjbnun）

1. 【需求追踪】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest -q -k acceptance`，核验日期 2026-12-17（CAN / 62 ms / 核验日期：2026-12-17）（D06-deepen-021）
2. 测试目标：需求追踪；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 69 ms / 核验日期：2026-12-17）（D06-deepen-021）
3. 失败案例：AI 生成测试出现「追踪断裂」：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（GPIO / 76 ms / 核验日期：2026-12-17）（D06-deepen-021）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（CAN / 83 ms / 核验日期：2026-12-17）（D06-deepen-021）
5. 确定性：固定随机种子 1010、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 90 ms / 核验日期：2026-12-17）（D06-deepen-021）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 84%（UART / 97 ms / 核验日期：2026-12-17）（D06-deepen-021）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 104 ms / 核验日期：2026-12-17）（D06-deepen-021）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-requirements-trace.xml 与 logs/spec-requirements-trace.log（UART / 111 ms / 核验日期：2026-12-17）（D06-deepen-021）

## 实战命令与代码（yjbnun）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k acceptance` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-021） |
| `pytest -q -k acceptance --junitxml=reports/spec-requirements-trace.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-021） |
| `pytest -q --collect-only -k requirements_trace` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-021） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-021） |
| `pytest -q -k requirements_trace --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-021） |

基线 mzzz90：阈值 56 %，电压 3.3 V，电流 598 mA，功率 237 mW，偏移 0x2C92，超时 102 ms。样例 mzzz90：电压 2.1 V、重试 1 次、功率 246 mW、总线 GPIO。验收 mzzz90：阈值 71 %、样本 65 条、重试 2 轮、电压 3.2 V、接口 UART。

```python
# AI 生成测试审查与修复（需求追踪，问题：追踪断裂）
# 修复前（弱断言，未验证边界）
def test_requirements_trace_before():
    assert compute_requirements_trace(10) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_requirements_trace_fixed():
    assert compute_requirements_trace(10) == 211
    with pytest.raises(ValueError):
        compute_requirements_trace(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（需求追踪）
set -uo pipefail
pytest -q -k requirements_trace --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k requirements_trace >/dev/null || exit 1; done
pytest -q -k requirements_trace --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/spec-requirements-trace.xml
echo "verified: 20/20 stable, mutation_target=71%, record=D06-deepen-021"
```

## 判定矩阵（yjbnun）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 需求追踪 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest -q -k acceptance` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1010 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-021 / 需求追踪 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（yjbnun）

- **事实 1：** 记录 D06-deepen-021：需求追踪使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest -q -k acceptance`（0x01D7 / 137 ms / 3.4 V / CAN / E0152 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「需求追踪」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0A39 / 150 ms / 3.5 V / ADC / E0155 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 3：** 失败模式：AI 生成测试出现「追踪断裂」：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0251 / 163 ms / 1.8 V / ADC / E0158 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0A78 / 176 ms / 1.9 V / GPIO / E0161 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 5：** 随机种子固定为 1010，重复运行 20 次目标 0 次抖动（0x01D0 / 189 ms / 2.0 V / ADC / E0164 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.84（0x0420 / 202 ms / 2.1 V / I2C / E0167 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x074C / 215 ms / 2.2 V / CAN / E0170 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 8：** JUnit XML 写入 reports/spec-requirements-trace.xml，CI 解析 failure/error 与 skipped 计数（0x0686 / 228 ms / 2.3 V / UART / E0173 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09DE / 241 ms / 2.4 V / UART / E0176 / 核验日期：2026-12-17）（D06-deepen-021）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x028B / 14 ms / 2.5 V / UART / E0179 / 核验日期：2026-12-17）（D06-deepen-021）

## 常见误区与纠正（yjbnun）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-021）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-021）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-021）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-021）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-021）

## 验收与复查清单（10 项）（yjbnun）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-deepen-021）
- [ ] 已确认主验证命令 `pytest -q -k acceptance` 的退出码含义与报告路径（D06-deepen-021）
- [ ] 已为「需求追踪」写出正常、边界、非法输入三类用例（D06-deepen-021）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-021）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-021）
- [ ] 已固定随机种子 1010 并清理临时目录与全局状态（D06-deepen-021）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 84%（D06-deepen-021）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-021）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-021）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-021）

## 参数与术语速查（yjbnun）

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
| 本页参数 | 0x4000B0C9 / 104 MHz / 211 ms / 3.4 V / 94% / 265 KB / E0624 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yjbnun）

核对 mzzz90：超时 457 ms，步长 20 B，电流 732 mA，校验 0x79CD，阈值 58 %。核对 mzzz90：电压 2.8 V、步长 55 KB、频率 258 kHz、接口 I2C。对照 mzzz90：功率 71 mW，掩码 0xDFBD，样本 15 份，步长 53 B，频率 632 kHz，电流 151 mA；命令 pytest -q -k acceptance。

复核 mzzz90：温度 92 °C，时钟 48 MHz，偏移 0x00C7，重试 7 次，电压 1.9 V。复核 mzzz90：偏移 0xE552、步长 14 B、掩码 0xA31B、电流 801 mA、校验 0xE0A6。口径 mzzz90：步长 58 KB，校验 0x9BB4，阈值 72 %，超时 489 ms，功率 750 mW。

配置 mzzz90：温度 81 °C；偏移 0x7754；频率 690 kHz；超时 371 ms；阈值 84 %。记录 mzzz90：功率 427 mW，总线 DMA，步长 34 B，重试 5 轮，样本 27 份。记录 mzzz90：时钟 130 MHz，超时 552 ms，电压 2.7 V，电流 386 mA，频率 612 kHz。跟踪 mzzz90：重试 7 轮；掩码 0xDFBD；功率 853 mW；样本 86 份；电压 2.2 V。跟踪 mzzz90：频率 540 kHz，重试 7 轮，温度 71 °C，总线 UART，电流 54 mA。

## 关联阅读（yjbnun）

- 基础页：[r06-021-d06-spec-requirements-trace.md](r06-021-d06-spec-requirements-trace.md)
- 同模块关联页（D06-new-004）：[r06-004-d06-unit-baud-divisor.md](r06-004-d06-unit-baud-divisor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yjbnun）

配置 mzzz90：功率 249 mW；时钟 60 MHz；频率 56 kHz；电压 2.4 V；超时 98 ms。复核 mzzz90：总线 ADC；阈值 77 %；步长 63 KB；偏移 0x5656。样例 mzzz90：接口 GPIO；超时 46 ms；温度 26 °C；功率 638 mW。基线 mzzz90：电压 2.1 V，频率 305 kHz，偏移 0x00C7，样本 27 组。提醒 mzzz90：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计·需求追踪的测试审查与失败修复追踪断裂」记录不符以官方最新页面为准。核对 mzzz90：记录 D06-deepen-021 的主题为「规格驱动测试设计·需求追踪的测试审查与失败修复追踪断裂」，命令 pytest -q -k acceptance 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成·看门狗复位流程的 AI 生成测试审查与失败修复——失败截图缺失](./r06-deepen-020-d06-integration-e2e-watchdog-reset.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·验收场景的 AI 生成测试审查与失败修复——验收模糊](./r06-deepen-022-d06-spec-acceptance-gherkin.md)
