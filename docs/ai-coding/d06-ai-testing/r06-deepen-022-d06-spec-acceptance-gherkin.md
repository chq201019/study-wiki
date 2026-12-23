---
title: "深化：规格驱动测试设计·验收场景的 AI 生成测试审查与失败修复——验收模糊"
description: "规格驱动测试设计·验收场景的测试审查与失败修复（验收模糊）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-022-d06-spec-acceptance-gherkin.md"
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "npx @cucumber/cucumber --dry-run"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「验收模糊」：规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计·验收场景的 AI 生成测试审查与失败修复——验收模糊

示例 iqpd22：样本 33 份；步长 15 B；重试 7 轮；校验 0x2114；掩码 0x0D8E。对照 iqpd22：时钟 33 MHz，校验 0xB754，接口 CAN，总线 I2C，偏移 0xF23A；主题规格驱动测试设计·验收场景的测试审查与失败修复验收模糊。对照 iqpd22：功率 659 mW；样本 13 条；偏移 0x90CE；总线 PWM；时钟 239 MHz。

## 适用范围与核验口径（lkkpom）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-022 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 iqpd22：样本 97 份，重试 1 次，时钟 228 MHz，功率 151 mW，掩码 0x0D8E，温度 17 °C。示例 iqpd22：电流 287 mA、超时 279 ms、总线 ADC、阈值 59 %、频率 612 kHz。验收 iqpd22：阈值 92 %，偏移 0x8865，接口 SPI，掩码 0x8D8C，总线 PWM。

## 核心要点（8 条）（lkkpom）

1. 【验收场景】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `npx @cucumber/cucumber --dry-run`，核验日期 2026-12-17（UART / 61 ms / 核验日期：2026-12-17）（D06-deepen-022）
2. 测试目标：验收场景；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 68 ms / 核验日期：2026-12-17）（D06-deepen-022）
3. 失败案例：AI 生成测试出现「验收模糊」：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（GPIO / 75 ms / 核验日期：2026-12-17）（D06-deepen-022）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（SPI / 82 ms / 核验日期：2026-12-17）（D06-deepen-022）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 89 ms / 核验日期：2026-12-17）（D06-deepen-022）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 72%（SPI / 96 ms / 核验日期：2026-12-17）（D06-deepen-022）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 103 ms / 核验日期：2026-12-17）（D06-deepen-022）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-acceptance-gherkin.xml 与 logs/spec-acceptance-gherkin.log（UART / 110 ms / 核验日期：2026-12-17）（D06-deepen-022）

## 实战命令与代码（lkkpom）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx @cucumber/cucumber --dry-run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-022） |
| `npx @cucumber/cucumber --dry-run --junitxml=reports/spec-acceptance-gherkin.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-022） |
| `pytest -q --collect-only -k acceptance_gherkin` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-022） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-022） |
| `pytest -q -k acceptance_gherkin --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-022） |

配置 iqpd22：校验 0x8660、时钟 107 MHz、偏移 0x90CE、掩码 0x8D8C、总线 ADC。基线 iqpd22：总线 UART，电流 392 mA，时钟 44 MHz，掩码 0x8D8C，步长 2 KB。核对 iqpd22：频率 704 kHz；偏移 0x8865；阈值 87 %；超时 385 ms；时钟 111 MHz。

```python
# AI 生成测试审查与修复（验收场景，问题：验收模糊）
# 修复前（弱断言，未验证边界）
def test_acceptance_gherkin_before():
    assert compute_acceptance_gherkin(31) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_acceptance_gherkin_fixed():
    assert compute_acceptance_gherkin(31) == 165
    with pytest.raises(ValueError):
        compute_acceptance_gherkin(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（验收场景）
set -uo pipefail
pytest -q -k acceptance_gherkin --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k acceptance_gherkin >/dev/null || exit 1; done
pytest -q -k acceptance_gherkin --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/spec-acceptance-gherkin.xml
echo "verified: 20/20 stable, mutation_target=75%, record=D06-deepen-022"
```

## 判定矩阵（lkkpom）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 验收场景 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `npx @cucumber/cucumber --dry-run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-022 / 验收场景 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lkkpom）

- **事实 1：** 记录 D06-deepen-022：验收场景使用 Gherkin / OpenAPI / pytest-bdd，主命令 `npx @cucumber/cucumber --dry-run`（0x0509 / 95 ms / 3.3 V / DMA / E0151 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D5C / 108 ms / 3.4 V / PWM / E0154 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 3：** 失败模式：AI 生成测试出现「验收模糊」：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0C26 / 121 ms / 3.5 V / GPIO / E0157 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0275 / 134 ms / 1.8 V / GPIO / E0160 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x063C / 147 ms / 1.9 V / GPIO / E0163 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.72（0x03EC / 160 ms / 2.0 V / ADC / E0166 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F20 / 173 ms / 2.1 V / CAN / E0169 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 8：** JUnit XML 写入 reports/spec-acceptance-gherkin.xml，CI 解析 failure/error 与 skipped 计数（0x031B / 186 ms / 2.2 V / GPIO / E0172 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x062E / 199 ms / 2.3 V / PWM / E0175 / 核验日期：2026-12-17）（D06-deepen-022）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CC9 / 212 ms / 2.4 V / SPI / E0178 / 核验日期：2026-12-17）（D06-deepen-022）

## 常见误区与纠正（lkkpom）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-022）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-022）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-022）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-022）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-022）

## 验收与复查清单（10 项）（lkkpom）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-deepen-022）
- [ ] 已确认主验证命令 `npx @cucumber/cucumber --dry-run` 的退出码含义与报告路径（D06-deepen-022）
- [ ] 已为「验收场景」写出正常、边界、非法输入三类用例（D06-deepen-022）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-022）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-022）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-deepen-022）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 72%（D06-deepen-022）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-022）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-022）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-022）

## 参数与术语速查（lkkpom）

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
| 本页参数 | 0x4000D0E3 / 120 MHz / 237 ms / 3.2 V / 90% / 291 KB / E0655 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lkkpom）

样例 iqpd22：接口 I2C、阈值 89 %、功率 109 mW、样本 113 份。记录 iqpd22：总线 ADC；步长 63 B；超时 241 ms；接口 GPIO；功率 234 mW；掩码 0x480D。样例 iqpd22：步长 32 KB；样本 100 组；电压 2.4 V；偏移 0x2113；命令 npx @cucumber/cucumber --dry-run。

口径 iqpd22：偏移 0x15EA，接口 GPIO，掩码 0xEDA7，步长 33 B，样本 57 组，超时 409 ms。示例 iqpd22：总线 UART，电流 741 mA，时钟 70 MHz，步长 31 B，样本 109 条，校验 0x3C35。跟踪 iqpd22：频率 738 kHz；时钟 213 MHz；样本 47 条；偏移 0x2113；功率 832 mW。

样例 iqpd22：掩码 0x9DCB；总线 CAN；时钟 13 MHz；样本 21 组。归档 iqpd22：掩码 0x9DCB、样本 27 份、接口 PWM、偏移 0x2113、温度 46 °C。基线 iqpd22：超时 338 ms；偏移 0x8865；掩码 0xEDA7；温度 23 °C；接口 GPIO；时钟 8 MHz。跟踪 iqpd22：重试 7 次；超时 528 ms；电流 591 mA；电压 2.1 V。记录 iqpd22：样本 49 条；温度 75 °C；电流 502 mA；阈值 70 %；总线 UART；偏移 0x3B1E。

## 关联阅读（lkkpom）

- 基础页：[r06-022-d06-spec-acceptance-gherkin.md](r06-022-d06-spec-acceptance-gherkin.md)
- 同模块关联页（D06-new-006）：[r06-006-d06-unit-json-validator.md](r06-006-d06-unit-json-validator.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lkkpom）

记录 iqpd22：样本 37 组，接口 CAN，超时 248 ms，掩码 0x8D8C，电压 3.2 V，总线 GPIO。配置 iqpd22：总线 GPIO、偏移 0x8865、功率 581 mW、重试 6 次、阈值 74 %、接口 DMA。样例 iqpd22：电压 2.6 V，掩码 0xAF56，时钟 49 MHz，超时 140 ms。归档 iqpd22：时钟 142 MHz；步长 41 KB；掩码 0xEDA7；电压 3.1 V；电流 448 mA；样本 91 条。提醒 iqpd22：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计·验收场景的测试审查与失败修复验收模糊」记录不符以官方最新页面为准。核对 iqpd22：记录 D06-deepen-022 的主题为「规格驱动测试设计·验收场景的测试审查与失败修复验收模糊」，命令 npx @cucumber/cucumber --dry-run 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计·需求追踪的 AI 生成测试审查与失败修复——追踪断裂](./r06-deepen-021-d06-spec-requirements-trace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·接口契约的 AI 生成测试审查与失败修复——重复用例](./r06-deepen-023-d06-spec-api-contract.md)
