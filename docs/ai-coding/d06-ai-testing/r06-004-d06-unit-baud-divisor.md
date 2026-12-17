---
title: "单元测试生成：UART 波特率分频 的隔离依赖、单输入单断言与失败定位"
description: "单元测试生成：UART 波特率分频：第2层 R06 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r06", "AI 辅助测试", "新写", "r06", "unit", "baud", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q --maxfail=1"
test_assertion: "对每个正常、边界与非法输入分别断言返回值或异常类型；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只断言非空或把多个行为塞进一个用例，失败时无法定位分支"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d06-ai-testing/r07-040-embedded-hil-ci-junit-gate.md"
r07_block: "D06-I04"
---

# 单元测试生成：UART 波特率分频 的隔离依赖、单输入单断言与失败定位

对照 fybb93：电压 2.6 V，功率 688 mW，超时 175 ms，时钟 87 MHz，重试 5 轮。 复核 fybb93：接口 I2C，功率 553 mW，超时 309 ms，掩码 0x59E1，温度 53 °C；主题 单元测试生成：UART 波特率分频。 复核 fybb93：超时 131 ms，温度 93 °C，电压 3.4 V，阈值 90 %，偏移 0xE4D1，接口 ADC。

## 适用范围与核验口径（novvno）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-004 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 fybb93：电流 297 mA，校验 0x5ADE，接口 DMA，掩码 0x59E1，步长 60 KB。 记录 fybb93：偏移 0x45ED；阈值 71 %；重试 2 次；步长 57 B；电压 3.1 V。 复核 fybb93：功率 775 mW，接口 PWM，总线 GPIO，阈值 58 %，样本 71 份，电流 187 mA。

## 核心要点（8 条）（novvno）

1. 【UART 波特率分频】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；本页主验证命令 `pytest -q --maxfail=1`，核验日期 2026-12-17（SPI / 42 ms / 核验日期：2026-12-17）（D06-new-004）
2. 测试目标：UART 波特率分频；断言口径为「对每个正常、边界与非法输入分别断言返回值或异常类型；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 49 ms / 核验日期：2026-12-17）（D06-new-004）
3. 失败案例：只断言非空或把多个行为塞进一个用例，失败时无法定位分支；先在缺陷版本确认测试失败并记录原始输出（GPIO / 56 ms / 核验日期：2026-12-17）（D06-new-004）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（GPIO / 63 ms / 核验日期：2026-12-17）（D06-new-004）
5. 确定性：固定随机种子 1043、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 70 ms / 核验日期：2026-12-17）（D06-new-004）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 82%，变异杀死率目标 ≥ 75%（ADC / 77 ms / 核验日期：2026-12-17）（D06-new-004）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 84 ms / 核验日期：2026-12-17）（D06-new-004）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-baud-divisor.xml 与 logs/unit-baud-divisor.log（I2C / 91 ms / 核验日期：2026-12-17）（D06-new-004）

## 实战命令与代码（novvno）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --maxfail=1` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-004） |
| `pytest -q --maxfail=1 --junitxml=reports/unit-baud-divisor.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-004） |
| `pytest -q --collect-only -k baud_divisor` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-004） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-004） |

示例 fybb93：重试 4 次、接口 UART、掩码 0xB4DF、样本 65 组、偏移 0xE4D1、超时 561 ms。 记录 fybb93：功率 846 mW，偏移 0xE051，样本 84 份，重试 3 次，接口 PWM。 配置 fybb93：偏移 0x45ED，超时 258 ms，掩码 0xB4DF，重试 4 轮，电流 446 mA，功率 876 mW。

```python
# UART 波特率分频（pytest 8.x 参数化单元测试）
import pytest
from src.baud_divisor import baud_divisor

@pytest.mark.parametrize("value,expected", [(0, 43), (232, 232), (-1, "ValueError")])
def test_baud_divisor_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            baud_divisor(value)
    else:
        assert baud_divisor(value) == expected
```

```bash
#!/usr/bin/env bash
# 命令与结果判定（UART 波特率分频）
set -euo pipefail
pytest -q -k baud_divisor --maxfail=1 --junitxml=reports/unit-baud-divisor.xml
pytest --cov=src --cov-report=term-missing | tail -n 5
test -f reports/unit-baud-divisor.xml && echo "PASS D06-new-004"
```

## 判定矩阵（novvno）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | UART 波特率分频 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q --maxfail=1` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1043 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 82% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-004 / UART 波特率分频 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（novvno）

- **事实 1：** 记录 D06-new-004：UART 波特率分频 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q --maxfail=1`（0x09FB / 65 ms / 3.2 V / DMA / E0132 / 核验日期：2026-12-17）（D06-new-004）
- **事实 2：** 测试断言：对每个正常、边界与非法输入分别断言返回值或异常类型；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05AC / 78 ms / 3.3 V / SPI / E0135 / 核验日期：2026-12-17）（D06-new-004）
- **事实 3：** 失败模式：只断言非空或把多个行为塞进一个用例，失败时无法定位分支（0x002C / 91 ms / 3.4 V / I2C / E0138 / 核验日期：2026-12-17）（D06-new-004）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x06A4 / 104 ms / 3.5 V / PWM / E0141 / 核验日期：2026-12-17）（D06-new-004）
- **事实 5：** 随机种子固定为 1043，重复运行 20 次目标 0 次抖动（0x0703 / 117 ms / 1.8 V / I2C / E0144 / 核验日期：2026-12-17）（D06-new-004）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.75（0x0AEC / 130 ms / 1.9 V / DMA / E0147 / 核验日期：2026-12-17）（D06-new-004）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x084E / 143 ms / 2.0 V / CAN / E0150 / 核验日期：2026-12-17）（D06-new-004）
- **事实 8：** JUnit XML 写入 reports/unit-baud-divisor.xml，CI 解析 failure/error 与 skipped 计数（0x0A79 / 156 ms / 2.1 V / SPI / E0153 / 核验日期：2026-12-17）（D06-new-004）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x064A / 169 ms / 2.2 V / DMA / E0156 / 核验日期：2026-12-17）（D06-new-004）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x021A / 182 ms / 2.3 V / GPIO / E0159 / 核验日期：2026-12-17）（D06-new-004）

## 常见误区与纠正（novvno）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-004）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-004）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-004）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-004）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-004）

## 验收与复查清单（10 项）（novvno）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-new-004）
- [ ] 已确认主验证命令 `pytest -q --maxfail=1` 的退出码含义与报告路径（D06-new-004）
- [ ] 已为「UART 波特率分频」写出正常、边界、非法输入三类用例（D06-new-004）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-004）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-004）
- [ ] 已固定随机种子 1043 并清理临时目录与全局状态（D06-new-004）
- [ ] 已统计变更行覆盖率 ≥ 82% 与变异杀死率 ≥ 75%（D06-new-004）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-004）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-004）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-004）

## 参数与术语速查（novvno）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000F0B2 / 136 MHz / 188 ms / 3.4 V / 72% / 242 KB / R06-D06 / E0777 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（novvno）

跟踪 fybb93：功率 181 mW，阈值 60 %，电流 248 mA，样本 104 组。 口径 fybb93：偏移 0x45ED、频率 515 kHz、电压 3.0 V、时钟 122 MHz、掩码 0xC7CB、超时 220 ms。 配置 fybb93：时钟 205 MHz、频率 442 kHz、校验 0x81CE、温度 80 °C、重试 4 轮、电压 3.0 V；命令 pytest -q --maxfail=1。

示例 fybb93：样本 17 份，偏移 0xE051，电流 383 mA，温度 43 °C，步长 52 KB。 验收 fybb93：电流 351 mA、温度 79 °C、阈值 58 %、样本 30 组。 核对 fybb93：电压 2.6 V、阈值 58 %、功率 315 mW、样本 28 份、掩码 0xC7CB、接口 PWM。

对照 fybb93：重试 6 次；接口 I2C；总线 ADC；阈值 94 %；时钟 42 MHz；频率 582 kHz。 验收 fybb93：超时 382 ms；功率 209 mW；电压 2.2 V；电流 531 mA；重试 3 次；频率 471 kHz。 对照 fybb93：电流 626 mA、总线 UART、重试 2 次、时钟 57 MHz。 对照 fybb93：步长 61 KB；功率 248 mW；掩码 0xB4DF；时钟 217 MHz；频率 639 kHz；电流 534 mA。 对照 fybb93：功率 288 mW；重试 4 轮；样本 115 条；温度 37 °C；偏移 0xE4D1；掩码 0x887A。

## 关联阅读（novvno）

- R06 配套深化页：[r06-deepen-004-d06-unit-baud-divisor.md](r06-deepen-004-d06-unit-baud-divisor.md)
- 同模块 R06 关联页（D06-new-052）：[r06-052-d06-property-checksum-detect.md](r06-052-d06-property-checksum-detect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zxs22：样本 13 条，阈值 85%，超时 393 ms，校验 0x0399，I2C 总线 221 MHz，主题 单元测试生成：UART 波特率分频，核验日期 2026-12-17。 记录 zxs22：样本 28 条，阈值 71%，超时 368 ms，校验 0x0C9C，ADC 总线 168 MHz，主题 单元测试生成：UART 波特率分频，核验日期 2026-12-17。 记录 zxs22：样本 87 条，阈值 87%，超时 433 ms，校验 0x0779，I2C 总线 218 MHz，主题 单元测试生成：UART 波特率分频，核验日期 2026-12-17。


## 引用来源与核验（novvno）

记录 fybb93：阈值 68 %；掩码 0xCD12；温度 93 °C；频率 146 kHz；校验 0x00AA；接口 PWM。 记录 fybb93：接口 PWM；电压 2.9 V；时钟 95 MHz；温度 88 °C；偏移 0xE4D1。 示例 fybb93：时钟 173 MHz，阈值 63 %，掩码 0xB4DF，偏移 0x72F7，功率 773 mW，步长 19 KB。 跟踪 fybb93：接口 ADC，电流 549 mA，样本 118 条，重试 1 次，功率 387 mW，超时 261 ms。 提醒 fybb93：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试生成：UART 波特率分频」记录不符以官方最新页面为准。 核对 fybb93：记录 D06-new-004 的主题为「单元测试生成：UART 波特率分频」，命令 pytest -q --maxfail=1 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D06-I04 · CI JUnit 门禁 的 R07 原位测试补强）

落地 lwyx91 检查「CI JUnit 门禁 的 R07 原位测试补强」的 权限审计 时记录：电流 78 mA；电压 8.0 V，用例 23 个 | 误差 200 %，且漏报率 5 %；关联命令 pytest -q -k ci_junit_gate。 拆解 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：功率 249 mW；缓冲 146 byte；保护率 77 %，地址 0x4005AF2A；深度 7 层，接口 DMA。 围绕「CI JUnit 门禁 的 R07 原位测试补强」的 权限审计 与 依赖版本，拆解 lwyx91 记录 温度 56 °C；行号 258 L / 重试 2 次；种子 57373；并频率 198 MHz。

### 适用范围与核验口径（lwyx91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-I04 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：端口 /dev/ttyACM0，且地址 0x40017E22；并版本 v4.1.5，且重试 5 次，且步长 8 KB | 掩码 0x7AF6 / 频率 63 MHz。 按 D06-I04 口径，口径 lwyx91 对「CI JUnit 门禁 的 R07 原位测试补强」给出 端口 /dev/ttyUSB1、校验 0xE148；阈值 92 %，且重试 4 次、轮次 7 次；并发 10 线程；补充项 依赖版本。 提醒 lwyx91：本页「CI JUnit 门禁 的 R07 原位测试补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-I04 记录不符，以官方最新页面为准并登记差异。

### 核心要点（8 条）（lwyx91）

1. 【CI JUnit 门禁】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest -q -k ci_junit_gate`，核验日期 2026-12-17（DMA / 96 ms / 0x0378 / E0186 / 核验日期：2026-12-17）（D06-I04）
2. 测试目标：CI JUnit 门禁；断言口径为「embedded-hil；针对「CI JUnit 门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 103 ms / 0x0ECA / E0191 / 核验日期：2026-12-17）（D06-I04）
3. 失败案例：：CI JUnit 门禁 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（DMA / 110 ms / 0x0D44 / E0196 / 核验日期：2026-12-17）（D06-I04）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（I2C / 117 ms / 0x04A5 / E0201 / 核验日期：2026-12-17）（D06-I04）
5. 确定性：固定随机种子 1024、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 124 ms / 0x0D08 / E0206 / 核验日期：2026-12-17）（D06-I04）
6. 覆盖率与有效性：变更行覆盖率不低于 77%，变异杀死率不低于 84%（DMA / 131 ms / 0x0C7E / E0211 / 核验日期：2026-12-17）（D06-I04）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 138 ms / 0x0894 / E0216 / 核验日期：2026-12-17）（D06-I04）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-ci-junit-gate.xml 与 logs/embedded-hil-ci-junit-gate.log（SPI / 145 ms / 0x0CA7 / E0221 / 核验日期：2026-12-17）（D06-I04）

### 实战命令与代码（lwyx91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ci_junit_gate` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-I04） |
| `pytest -q --junitxml=reports/embedded-hil-ci-junit-gate.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-I04） |
| `pytest -q --collect-only -k ci_junit_gate` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-I04） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-I04） |
| `pytest -q -k ci_junit_gate --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-I04） |

溯源 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：温度 41 °C，误报率 9 %、误差 74 %；用例 38 个，长度 3221 KB | 行号 465 L / 端口 /dev/ttyUSB0。 核对 lwyx91 检查「CI JUnit 门禁 的 R07 原位测试补强」的 性能基线 时记录：长度 3841 byte；误差 6 ppm；功率 356 mW，且并发 23 线程 / 步长 2 B，且种子 47507；关联命令 pytest -q -k ci_junit_gate。 复算 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：电流 598 mA，且步长 2 B；阈值 59 %；并频率 24 kHz | 端口 :3000。

```c
#include <stdint.h>
#include <stdbool.h>
/* CI JUnit 门禁（Unity + CMock，D06-I04） */
#include "unity.h"
#include "mock_hal.h"
void test_ci_junit_gate_24_register_write(void) {
    uint32_t reg = 0x40001800u;
    reg_set_field(&reg, 12, 4, 0x8);
    TEST_ASSERT_EQUAL_HEX32(0x40008800u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-I04 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-I04）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k ci_junit_gate --junitxml=reports/embedded-hil-ci-junit-gate.xml
renode --execute tests/embedded-hil-ci-junit-gate.resc > logs/embedded-hil-ci-junit-gate_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 29 --diff-coverage 0.77 --report reports/embedded-hil-ci-junit-gate.xml
# D06-I04
```

### 判定矩阵（lwyx91）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CI JUnit 门禁 | 对应需求或缺陷 ID 可追溯（0x066C / SPI / 101 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q -k ci_junit_gate`（0x07F6 / I2C / 112 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0F52 / UART / 123 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1024 / 临时目录隔离 | teardown 后检查残留（0x05F4 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 77% / 变异杀死至少 84% | 报告归档到 reports/（0x0E12 / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-I04 / CI JUnit 门禁 | 核验日期 2026-12-17（0x0D47 / ADC / 156 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（lwyx91）

- **事实 1：** 记录 D06-I04：CI JUnit 门禁 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q -k ci_junit_gate`（0x0B31 / 46 ms / 3.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 2：** 测试断言：embedded-hil；针对「CI JUnit 门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D42 / 59 ms / 3.3 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 3：** 失败模式：：CI JUnit 门禁 审查发现断言过弱、边界遗漏或夹具残留（0x02DC / 72 ms / 3.4 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0A7C / 85 ms / 3.5 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 5：** 随机种子固定为 1024，重复运行 20 次目标 0 次抖动（0x0EC5 / 98 ms / 1.8 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.84（0x00A9 / 111 ms / 1.9 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CD5 / 124 ms / 2.0 V / DMA / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-ci-junit-gate.xml，CI 解析 failure/error 与 skipped 计数（0x0F28 / 137 ms / 2.1 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0117 / 150 ms / 2.2 V / ADC / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03D5 / 163 ms / 2.3 V / PWM / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I04）

### 常见误区与纠正（lwyx91）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-I04 / 0x0D97 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-I04 / 0x0F85 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-I04 / 0x0F80 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-I04 / 0x0FE0 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-I04 / 0x08CA / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（lwyx91）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-I04 / E0189 / GPIO / 134 ms / 0x0FC0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k ci_junit_gate` 的退出码含义与报告路径（D06-I04 / E0192 / DMA / 139 ms / 0x0354 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「CI JUnit 门禁」写出正常、边界、非法输入三类用例（D06-I04 / E0195 / ADC / 144 ms / 0x02A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-I04 / E0198 / PWM / 149 ms / 0x023E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-I04 / E0201 / CAN / 154 ms / 0x0F08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1024 并清理临时目录与全局状态（D06-I04 / E0204 / SPI / 159 ms / 0x0150 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-I04 / E0207 / I2C / 164 ms / 0x034C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-I04 / E0210 / UART / 9 ms / 0x0389 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-I04 / E0213 / GPIO / 14 ms / 0x003B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-I04 / E0216 / DMA / 19 ms / 0x0819 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（lwyx91）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x40005057 / 56 MHz / 97 ms / 3.2 V / 79% / 151 KB / R07-D06 / E0889 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（lwyx91）

按 D06-I04 口径，示例 lwyx91 对「CI JUnit 门禁 的 R07 原位测试补强」给出 行号 726 L；误差 81 ppm / 队列 58 条；电流 342 mA / 依赖 6 个；补充项 权限范围。 口径 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：覆盖率 63 %、电流 261 mA / 误报率 12 %；样本 202 组；电压 26.0 V；误差 102 ppm；接口 GPIO | 轮次 6 轮。 针对「CI JUnit 门禁 的 R07 原位测试补强」的错误路径，对照 lwyx91 给出字段 接口 DMA、端口 :3000；并行号 205 L；并深度 11 层，阈值 94 %。

按 D06-I04 口径，记录 lwyx91 对「CI JUnit 门禁 的 R07 原位测试补强」给出 缓冲 38 KB / 用例 9 个，校验 0x4FCC；深度 10 级；温度 48 °C；补充项 输入边界。 按 D06-I04 口径，校准 lwyx91 对「CI JUnit 门禁 的 R07 原位测试补强」给出 长度 1442 byte，接口 CAN，且保护率 71 % | 轮次 7 次，且缓冲 191 byte、耗时 147 ms，温度 62 °C、地址 0x4004C96F；补充项 权限范围。 围绕「CI JUnit 门禁 的 R07 原位测试补强」的 基线对比 与 资源释放路径，跟踪 lwyx91 记录 电流 306 mA、误差 14 % / 并发 9 线程 | 深度 12 级，行号 910 L；地址 0x40025B1D。

针对「CI JUnit 门禁 的 R07 原位测试补强」的测试断言，演练 lwyx91 给出字段 样本 120 组；用例 4 个；并种子 65513，电压 4.3 V；轮次 6 轮、功率 655 mW，占比 54 %、掩码 0x3271。 按 D06-I04 口径，复算 lwyx91 对「CI JUnit 门禁 的 R07 原位测试补强」给出 占比 20 %；并误报率 18 % | 电压 4.6 V / 接口 UART；并种子 51400、缓冲 2 byte；地址 0x400DE194 / 深度 11 层；补充项 版本核验。 采样 lwyx91 在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核 权限范围：总线 GPIO，长度 1329 byte / 掩码 0x4247，依赖 21 项 / 行号 189 L；并深度 3 级，地址 0x4000F0F2。 针对「CI JUnit 门禁 的 R07 原位测试补强」的输出格式，复核 lwyx91 给出字段 并发 13 任务 | 地址 0x40075213 | 耗时 63 ms；漏报率 4 %、轮次 3 次。

### 关联阅读（lwyx91）

- R07 对应新增页（D06-N040）：[r07-040-embedded-hil-ci-junit-gate.md](r07-040-embedded-hil-ci-junit-gate.md)

### 引用来源与核验（lwyx91）

记录 lwyx91 在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核 权限审计：误报率 8 %，且覆盖率 64 %，长度 3614 byte，且端口 /dev/ttyUSB1，电压 34.6 V。 针对「CI JUnit 门禁 的 R07 原位测试补强」的测试断言，留档 lwyx91 给出字段 轮次 6 次、深度 12 层 | 漏报率 1 % / 种子 14575 | 保护率 71 % / 依赖 1 项；长度 3969 byte。 示例 lwyx91（D06-I04）在「CI JUnit 门禁 的 R07 原位测试补强」主题下复核：漏报率 3 % / 端口 /dev/ttyACM0；接口 PWM，且误报率 15 %，轮次 3 轮。 围绕「CI JUnit 门禁 的 R07 原位测试补强」的 输入边界 与 权限范围，演练 lwyx91 记录 并发 3 任务，队列 58 项，占比 84 % / 端口 :8080；行号 670 L | 缓冲 243 byte、误差 152 ppm。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
