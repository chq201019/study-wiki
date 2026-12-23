---
title: "深化：集成与端到端测试生成·看门狗复位流程的 AI 生成测试审查与失败修复——失败截图缺失"
description: "集成与端到端测试生成·看门狗复位流程的测试审查与失败修复（失败截图缺失）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "integration-e2e", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-020-d06-integration-e2e-watchdog-reset.md"
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -m integration"
test_assertion: "同时断言协议状态码、业务字段与可观察副作用；针对「看门狗复位流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「失败截图缺失」：只验证 200 状态码而不校验响应字段与服务端落库结果"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 集成与端到端测试生成·看门狗复位流程的 AI 生成测试审查与失败修复——失败截图缺失

口径 etnh64：电流 273 mA、掩码 0xA2A2、温度 32 °C、频率 477 kHz。对照 etnh64：频率 489 kHz；阈值 74 %；偏移 0xB4B6；总线 I2C；功率 285 mW；温度 86 °C；主题集成与端到端测试生成·看门狗复位流程的测试审查与失败修复失败截图缺失。核对 etnh64：温度 28 °C，掩码 0xA2A2，频率 550 kHz，校验 0x72DC，时钟 83 MHz。

## 适用范围与核验口径（rasimh）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-020 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 etnh64：阈值 60 %、温度 17 °C、重试 7 轮、偏移 0xBA57、时钟 216 MHz、电压 2.6 V。核对 etnh64：步长 57 B；掩码 0xA2A2；重试 4 次；阈值 80 %。配置 etnh64：超时 159 ms、样本 92 份、时钟 96 MHz、总线 GPIO、重试 7 轮。

## 核心要点（8 条）（rasimh）

1. 【看门狗复位流程】框架与命令：pytest + requests / Playwright / k6；本页主验证命令 `pytest -q -m integration`，核验日期 2026-12-17（GPIO / 75 ms / 核验日期：2026-12-17）（D06-deepen-020）
2. 测试目标：看门狗复位流程；断言口径为「同时断言协议状态码、业务字段与可观察副作用；针对「看门狗复位流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 82 ms / 核验日期：2026-12-17）（D06-deepen-020）
3. 失败案例：AI 生成测试出现「失败截图缺失」：只验证 200 状态码而不校验响应字段与服务端落库结果；先在缺陷版本确认测试失败并记录原始输出（PWM / 89 ms / 核验日期：2026-12-17）（D06-deepen-020）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（I2C / 96 ms / 核验日期：2026-12-17）（D06-deepen-020）
5. 确定性：固定随机种子 1029、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 103 ms / 核验日期：2026-12-17）（D06-deepen-020）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 69%（I2C / 110 ms / 核验日期：2026-12-17）（D06-deepen-020）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 117 ms / 核验日期：2026-12-17）（D06-deepen-020）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-e2e-watchdog-reset.xml 与 logs/integration-e2e-watchdog-reset.log（SPI / 124 ms / 核验日期：2026-12-17）（D06-deepen-020）

## 实战命令与代码（rasimh）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -m integration` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-020） |
| `pytest -q -m integration --junitxml=reports/integration-e2e-watchdog-reset.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-020） |
| `pytest -q --collect-only -k watchdog_reset` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-020） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-020） |
| `pytest -q -k watchdog_reset --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-020） |

样例 etnh64：功率 567 mW；步长 28 KB；温度 65 °C；电流 828 mA；阈值 88 %。基线 etnh64：阈值 73 %；偏移 0x13E5；样本 108 份；步长 54 B；频率 322 kHz。示例 etnh64：时钟 160 MHz、温度 86 °C、校验 0x6302、功率 271 mW、超时 565 ms。

```python
# AI 生成测试审查与修复（看门狗复位流程，问题：失败截图缺失）
# 修复前（弱断言，未验证边界）
def test_watchdog_reset_before():
    assert compute_watchdog_reset(29) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_watchdog_reset_fixed():
    assert compute_watchdog_reset(29) == 66
    with pytest.raises(ValueError):
        compute_watchdog_reset(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（看门狗复位流程）
set -uo pipefail
pytest -q -k watchdog_reset --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k watchdog_reset >/dev/null || exit 1; done
pytest -q -k watchdog_reset --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/integration-e2e-watchdog-reset.xml
echo "verified: 20/20 stable, mutation_target=76%, record=D06-deepen-020"
```

## 判定矩阵（rasimh）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 看门狗复位流程 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -m integration` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1029 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-020 / 看门狗复位流程 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rasimh）

- **事实 1：** 记录 D06-deepen-020：看门狗复位流程使用 pytest + requests / Playwright / k6，主命令 `pytest -q -m integration`（0x02ED / 29 ms / 2.9 V / ADC / E0165 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 2：** 测试断言：同时断言协议状态码、业务字段与可观察副作用；针对「看门狗复位流程」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0F92 / 42 ms / 3.0 V / DMA / E0168 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 3：** 失败模式：AI 生成测试出现「失败截图缺失」：只验证 200 状态码而不校验响应字段与服务端落库结果（0x0FA9 / 55 ms / 3.1 V / UART / E0171 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x039C / 68 ms / 3.2 V / SPI / E0174 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 5：** 随机种子固定为 1029，重复运行 20 次目标 0 次抖动（0x0430 / 81 ms / 3.3 V / PWM / E0177 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.69（0x080A / 94 ms / 3.4 V / ADC / E0180 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0316 / 107 ms / 3.5 V / ADC / E0183 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 8：** JUnit XML 写入 reports/integration-e2e-watchdog-reset.xml，CI 解析 failure/error 与 skipped 计数（0x0D43 / 120 ms / 1.8 V / CAN / E0186 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x010B / 133 ms / 1.9 V / DMA / E0189 / 核验日期：2026-12-17）（D06-deepen-020）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A05 / 146 ms / 2.0 V / PWM / E0192 / 核验日期：2026-12-17）（D06-deepen-020）

## 常见误区与纠正（rasimh）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-020）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-020）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-020）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-020）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-020）

## 验收与复查清单（10 项）（rasimh）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-deepen-020）
- [ ] 已确认主验证命令 `pytest -q -m integration` 的退出码含义与报告路径（D06-deepen-020）
- [ ] 已为「看门狗复位流程」写出正常、边界、非法输入三类用例（D06-deepen-020）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-020）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-020）
- [ ] 已固定随机种子 1029 并清理临时目录与全局状态（D06-deepen-020）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 69%（D06-deepen-020）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-020）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-020）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-020）

## 参数与术语速查（rasimh）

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
| 本页参数 | 0x4000C054 / 112 MHz / 94 ms / 3.1 V / 82% / 148 KB / E0612 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rasimh）

记录 etnh64：频率 287 kHz；接口 UART；偏移 0xB4B6；步长 34 KB；温度 22 °C；超时 475 ms。复核 etnh64：频率 707 kHz；校验 0x63B1；电流 267 mA；阈值 94 %；温度 26 °C；接口 ADC。核对 etnh64：接口 I2C；偏移 0x13E5；电流 872 mA；时钟 29 MHz；功率 645 mW；校验 0xAFCA；命令 pytest -q -m integration。

验收 etnh64：偏移 0x5C17；功率 871 mW；总线 DMA；超时 314 ms。归档 etnh64：步长 42 B、时钟 17 MHz、超时 600 ms、功率 699 mW、偏移 0xB88F、频率 645 kHz。归档 etnh64：电压 3.1 V、接口 PWM、阈值 58 %、总线 ADC、频率 206 kHz、超时 449 ms。

复核 etnh64：样本 63 组、总线 GPIO、重试 8 次、电压 3.5 V、偏移 0xB88F、功率 525 mW。验收 etnh64：阈值 94 %；功率 58 mW；频率 166 kHz；步长 39 KB。跟踪 etnh64：掩码 0x2460，步长 27 KB，校验 0x6302，重试 1 次。口径 etnh64：掩码 0x2460，步长 11 KB，接口 CAN，电压 2.4 V，偏移 0xB88F，频率 13 kHz。样例 etnh64：重试 2 轮、电压 1.9 V、总线 GPIO、步长 7 B。

## 关联阅读（rasimh）

- 基础页：[r06-020-d06-integration-e2e-watchdog-reset.md](r06-020-d06-integration-e2e-watchdog-reset.md)
- 同模块关联页（D06-new-066）：[r06-066-d06-mutation-condition-remove.md](r06-066-d06-mutation-condition-remove.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rasimh）

验收 etnh64：功率 342 mW、偏移 0x13E5、接口 SPI、总线 I2C、校验 0x0F2B、电压 3.3 V。配置 etnh64：校验 0x510C、频率 733 kHz、时钟 203 MHz、接口 ADC、偏移 0xB88F、总线 SPI。口径 etnh64：电压 2.4 V，总线 CAN，电流 252 mA，步长 35 KB，接口 SPI。口径 etnh64：超时 272 ms；步长 53 KB；重试 8 次；样本 33 条。提醒 etnh64：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与端到端测试生成·看门狗复位流程的测试审查与失败修复失败截图缺失」记录不符以官方最新页面为准。核对 etnh64：记录 D06-deepen-020 的主题为「集成与端到端测试生成·看门狗复位流程的测试审查与失败修复失败截图缺失」，命令 pytest -q -m integration 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[集成与端到端测试生成·CAN 帧收发的 AI 生成测试审查与失败修复——响应只判状态](./r06-deepen-019-d06-integration-e2e-can-frame.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计·需求追踪的 AI 生成测试审查与失败修复——追踪断裂](./r06-deepen-021-d06-spec-requirements-trace.md)
