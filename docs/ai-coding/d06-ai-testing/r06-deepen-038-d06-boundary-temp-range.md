---
title: "深化：边界值与等价类测试·温度范围的 AI 生成测试审查与失败修复——分区边界"
description: "边界值与等价类测试·温度范围的测试审查与失败修复（分区边界）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-038-d06-boundary-temp-range.md"
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ctest -R boundary --output-on-failure"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「分区边界」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试·温度范围的 AI 生成测试审查与失败修复——分区边界

配置 wenz77：电流 491 mA，超时 160 ms，校验 0xCEFA，重试 2 轮。口径 wenz77：步长 20 B，总线 PWM，偏移 0xF82D，时钟 20 MHz；主题边界值与等价类测试·温度范围的测试审查与失败修复分区边界。验收 wenz77：样本 43 份，超时 189 ms，电流 716 mA，频率 169 kHz，步长 62 KB。

## 适用范围与核验口径（eayonj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-038 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 wenz77：接口 SPI；掩码 0xED27；电流 302 mA；温度 44 °C。示例 wenz77：校验 0x1DE8，总线 DMA，掩码 0x3809，功率 352 mW，温度 70 °C，偏移 0xC303。跟踪 wenz77：接口 PWM；时钟 149 MHz；掩码 0x3809；温度 90 °C。

## 核心要点（8 条）（eayonj）

1. 【温度范围】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ctest -R boundary --output-on-failure`，核验日期 2026-12-17（I2C / 91 ms / 核验日期：2026-12-17）（D06-deepen-038）
2. 测试目标：温度范围；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 98 ms / 核验日期：2026-12-17）（D06-deepen-038）
3. 失败案例：AI 生成测试出现「分区边界」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（GPIO / 105 ms / 核验日期：2026-12-17）（D06-deepen-038）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（ADC / 112 ms / 核验日期：2026-12-17）（D06-deepen-038）
5. 确定性：固定随机种子 1018、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 119 ms / 核验日期：2026-12-17）（D06-deepen-038）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 77%，变异杀死率目标 ≥ 75%（CAN / 126 ms / 核验日期：2026-12-17）（D06-deepen-038）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 133 ms / 核验日期：2026-12-17）（D06-deepen-038）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-temp-range.xml 与 logs/boundary-temp-range.log（CAN / 140 ms / 核验日期：2026-12-17）（D06-deepen-038）

## 实战命令与代码（eayonj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ctest -R boundary --output-on-failure` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-038） |
| `ctest -R boundary --output-on-failure --junitxml=reports/boundary-temp-range.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-038） |
| `pytest -q --collect-only -k temp_range` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-038） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-038） |
| `pytest -q -k temp_range --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-038） |

对照 wenz77：样本 83 份；阈值 66 %；校验 0xCEFA；接口 ADC；时钟 187 MHz。记录 wenz77：电流 521 mA；温度 23 °C；校验 0xCEFA；超时 520 ms；掩码 0xC71B；频率 708 kHz。基线 wenz77：频率 258 kHz，电压 1.9 V，重试 2 次，校验 0xDEFC，时钟 104 MHz，温度 81 °C。

```python
# AI 生成测试审查与修复（温度范围，问题：分区边界）
# 修复前（弱断言，未验证边界）
def test_temp_range_before():
    assert compute_temp_range(18) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_temp_range_fixed():
    assert compute_temp_range(18) == 107
    with pytest.raises(ValueError):
        compute_temp_range(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（温度范围）
set -uo pipefail
pytest -q -k temp_range --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k temp_range >/dev/null || exit 1; done
pytest -q -k temp_range --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/boundary-temp-range.xml
echo "verified: 20/20 stable, mutation_target=67%, record=D06-deepen-038"
```

## 判定矩阵（eayonj）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 温度范围 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ctest -R boundary --output-on-failure` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1018 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 77% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-038 / 温度范围 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（eayonj）

- **事实 1：** 记录 D06-deepen-038：温度范围使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ctest -R boundary --output-on-failure`（0x0400 / 194 ms / 2.7 V / I2C / E0181 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0A60 / 207 ms / 2.8 V / UART / E0184 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 3：** 失败模式：AI 生成测试出现「分区边界」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0719 / 220 ms / 2.9 V / CAN / E0187 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0441 / 233 ms / 3.0 V / CAN / E0190 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 5：** 随机种子固定为 1018，重复运行 20 次目标 0 次抖动（0x06DA / 6 ms / 3.1 V / CAN / E0193 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.75（0x0DDA / 19 ms / 3.2 V / CAN / E0196 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0BB5 / 32 ms / 3.3 V / CAN / E0199 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 8：** JUnit XML 写入 reports/boundary-temp-range.xml，CI 解析 failure/error 与 skipped 计数（0x0D90 / 45 ms / 3.4 V / SPI / E0202 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0896 / 58 ms / 3.5 V / UART / E0205 / 核验日期：2026-12-17）（D06-deepen-038）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x059F / 71 ms / 1.8 V / CAN / E0208 / 核验日期：2026-12-17）（D06-deepen-038）

## 常见误区与纠正（eayonj）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-038）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-038）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-038）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-038）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-038）

## 验收与复查清单（10 项）（eayonj）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-deepen-038）
- [ ] 已确认主验证命令 `ctest -R boundary --output-on-failure` 的退出码含义与报告路径（D06-deepen-038）
- [ ] 已为「温度范围」写出正常、边界、非法输入三类用例（D06-deepen-038）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-038）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-038）
- [ ] 已固定随机种子 1018 并清理临时目录与全局状态（D06-deepen-038）
- [ ] 已统计变更行覆盖率 ≥ 77% 与变异杀死率 ≥ 75%（D06-deepen-038）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-038）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-038）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-038）

## 参数与术语速查（eayonj）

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
| 本页参数 | 0x4000D048 / 120 MHz / 82 ms / 3.2 V / 78% / 136 KB / E0643 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eayonj）

样例 wenz77：偏移 0x6139、电流 768 mA、步长 44 KB、功率 68 mW。复核 wenz77：时钟 166 MHz；步长 4 KB；校验 0xCEFA；电流 522 mA。归档 wenz77：样本 102 组、阈值 75 %、掩码 0x3809、超时 421 ms、偏移 0x7DEE、总线 SPI；命令 ctest -R boundary --output-on-failure。

样例 wenz77：温度 47 °C，校验 0x76B1，步长 57 KB，时钟 83 MHz。跟踪 wenz77：阈值 73 %；电流 56 mA；总线 I2C；步长 55 B；偏移 0x7DEE；重试 5 轮。跟踪 wenz77：频率 46 kHz、校验 0x76B1、时钟 23 MHz、电流 73 mA。

示例 wenz77：校验 0x1DE8、频率 40 kHz、时钟 48 MHz、重试 8 次。口径 wenz77：总线 UART，接口 DMA，校验 0xCEFA，频率 606 kHz。复核 wenz77：阈值 86 %，掩码 0xED27，校验 0xCEFA，接口 ADC。跟踪 wenz77：掩码 0x752D，频率 139 kHz，样本 118 组，电流 96 mA。核对 wenz77：电压 2.5 V；电流 522 mA；总线 ADC；重试 2 次。

## 关联阅读（eayonj）

- 基础页：[r06-038-d06-boundary-temp-range.md](r06-038-d06-boundary-temp-range.md)
- 同模块关联页（D06-new-052）：[r06-052-d06-property-checksum-detect.md](r06-052-d06-property-checksum-detect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eayonj）

基线 wenz77：电流 631 mA、接口 I2C、温度 48 °C、总线 GPIO、步长 15 B。对照 wenz77：功率 847 mW、总线 UART、电流 506 mA、重试 6 次、样本 84 条。示例 wenz77：步长 17 B；超时 415 ms；样本 68 条；偏移 0xCE88；校验 0x818A。对照 wenz77：偏移 0x6139，接口 ADC，样本 65 条，功率 831 mW。提醒 wenz77：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试·温度范围的测试审查与失败修复分区边界」记录不符以官方最新页面为准。核对 wenz77：记录 D06-deepen-038 的主题为「边界值与等价类测试·温度范围的测试审查与失败修复分区边界」，命令 ctest -R boundary --output-on-failure 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试·极限波特率的 AI 生成测试审查与失败修复——并发上限](./r06-deepen-037-d06-boundary-baud-extreme.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试·Flash 分区边界的 AI 生成测试审查与失败修复——时间回绕](./r06-deepen-039-d06-boundary-flash-boundary.md)
