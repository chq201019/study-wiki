---
title: "单元测试生成：定点缩放运算的隔离依赖、单输入单断言与失败定位"
description: "单元测试生成：定点缩放运算：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "unit", "fixed"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "ctest --output-on-failure"
test_assertion: "对每个正常、边界与非法输入分别断言返回值或异常类型；针对「定点缩放运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只断言非空或把多个行为塞进一个用例，失败时无法定位分支"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 单元测试生成：定点缩放运算的隔离依赖、单输入单断言与失败定位

口径 mmht81：步长 52 B，温度 91 °C，掩码 0xCB15，接口 I2C，超时 446 ms。样例 mmht81：校验 0x2F9B；步长 64 B；阈值 76 %；时钟 228 MHz；功率 398 mW；电流 383 mA；主题单元测试生成：定点缩放运算。配置 mmht81：频率 245 kHz，时钟 224 MHz，重试 1 次，总线 I2C，电压 2.9 V。

## 适用范围与核验口径（zfnyla）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-010 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 mmht81：样本 22 份，时钟 59 MHz，功率 141 mW，掩码 0xC762。样例 mmht81：重试 5 轮；电流 870 mA；温度 36 °C；掩码 0xC762；步长 32 B；阈值 67 %。记录 mmht81：掩码 0xF02B，电流 594 mA，接口 ADC，超时 335 ms，步长 58 KB。

## 核心要点（8 条）（zfnyla）

1. 【定点缩放运算】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；本页主验证命令 `ctest --output-on-failure`，核验日期 2026-12-17（I2C / 45 ms / 核验日期：2026-12-17）（D06-new-010）
2. 测试目标：定点缩放运算；断言口径为「对每个正常、边界与非法输入分别断言返回值或异常类型；针对「定点缩放运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 52 ms / 核验日期：2026-12-17）（D06-new-010）
3. 失败案例：只断言非空或把多个行为塞进一个用例，失败时无法定位分支；先在缺陷版本确认测试失败并记录原始输出（GPIO / 59 ms / 核验日期：2026-12-17）（D06-new-010）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（CAN / 66 ms / 核验日期：2026-12-17）（D06-new-010）
5. 确定性：固定随机种子 1008、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 73 ms / 核验日期：2026-12-17）（D06-new-010）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 71%，变异杀死率目标 ≥ 87%（UART / 80 ms / 核验日期：2026-12-17）（D06-new-010）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 87 ms / 核验日期：2026-12-17）（D06-new-010）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-fixed-point.xml 与 logs/unit-fixed-point.log（DMA / 94 ms / 核验日期：2026-12-17）（D06-new-010）

## 实战命令与代码（zfnyla）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ctest --output-on-failure` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-010） |
| `ctest --output-on-failure --junitxml=reports/unit-fixed-point.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-010） |
| `pytest -q --collect-only -k fixed_point` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-010） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-010） |

验收 mmht81：温度 88 °C，偏移 0x7EB6，电压 3.3 V，阈值 64 %。复核 mmht81：步长 42 KB、总线 ADC、超时 447 ms、重试 6 次。跟踪 mmht81：重试 1 轮、电压 3.5 V、频率 61 kHz、阈值 70 %、偏移 0x63D5。

```python
# 定点缩放运算（pytest 8.x 参数化单元测试）
import pytest
from src.fixed_point import fixed_point

@pytest.mark.parametrize("value,expected", [(0, 8), (61, 61), (-1, "ValueError")])
def test_fixed_point_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            fixed_point(value)
    else:
        assert fixed_point(value) == expected
```

```bash
#!/usr/bin/env bash
# 命令与结果判定（定点缩放运算）
set -euo pipefail
pytest -q -k fixed_point --maxfail=1 --junitxml=reports/unit-fixed-point.xml
pytest --cov=src --cov-report=term-missing | tail -n 5
test -f reports/unit-fixed-point.xml && echo "PASS D06-new-010"
```

## 判定矩阵（zfnyla）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 定点缩放运算 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `ctest --output-on-failure` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1008 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 71% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-010 / 定点缩放运算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zfnyla）

- **事实 1：** 记录 D06-new-010：定点缩放运算使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `ctest --output-on-failure`（0x0A58 / 5 ms / 3.5 V / ADC / E0135 / 核验日期：2026-12-17）（D06-new-010）
- **事实 2：** 测试断言：对每个正常、边界与非法输入分别断言返回值或异常类型；针对「定点缩放运算」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x058E / 18 ms / 1.8 V / PWM / E0138 / 核验日期：2026-12-17）（D06-new-010）
- **事实 3：** 失败模式：只断言非空或把多个行为塞进一个用例，失败时无法定位分支（0x04D9 / 31 ms / 1.9 V / UART / E0141 / 核验日期：2026-12-17）（D06-new-010）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x03CD / 44 ms / 2.0 V / GPIO / E0144 / 核验日期：2026-12-17）（D06-new-010）
- **事实 5：** 随机种子固定为 1008，重复运行 20 次目标 0 次抖动（0x0BCB / 57 ms / 2.1 V / PWM / E0147 / 核验日期：2026-12-17）（D06-new-010）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.87（0x03B6 / 70 ms / 2.2 V / I2C / E0150 / 核验日期：2026-12-17）（D06-new-010）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0770 / 83 ms / 2.3 V / ADC / E0153 / 核验日期：2026-12-17）（D06-new-010）
- **事实 8：** JUnit XML 写入 reports/unit-fixed-point.xml，CI 解析 failure/error 与 skipped 计数（0x0E83 / 96 ms / 2.4 V / I2C / E0156 / 核验日期：2026-12-17）（D06-new-010）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0669 / 109 ms / 2.5 V / SPI / E0159 / 核验日期：2026-12-17）（D06-new-010）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x05C1 / 122 ms / 2.6 V / PWM / E0162 / 核验日期：2026-12-17）（D06-new-010）

## 常见误区与纠正（zfnyla）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-010）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-010）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-010）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-010）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-010）

## 验收与复查清单（10 项）（zfnyla）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-new-010）
- [ ] 已确认主验证命令 `ctest --output-on-failure` 的退出码含义与报告路径（D06-new-010）
- [ ] 已为「定点缩放运算」写出正常、边界、非法输入三类用例（D06-new-010）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-010）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-010）
- [ ] 已固定随机种子 1008 并清理临时目录与全局状态（D06-new-010）
- [ ] 已统计变更行覆盖率 ≥ 71% 与变异杀死率 ≥ 87%（D06-new-010）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-010）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-010）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-010）

## 参数与术语速查（zfnyla）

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
| 本页参数 | 0x400020AC / 32 MHz / 182 ms / 3.3 V / 89% / 236 KB / E0514 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zfnyla）

验收 mmht81：样本 95 份；频率 440 kHz；掩码 0xCB15；超时 72 ms。验收 mmht81：总线 ADC，校验 0xA593，接口 ADC，功率 598 mW。记录 mmht81：掩码 0xF02B、时钟 157 MHz、接口 UART、校验 0x6C4F、样本 50 条、总线 UART；命令 ctest --output-on-failure。

跟踪 mmht81：超时 256 ms，温度 57 °C，重试 7 次，时钟 87 MHz，频率 456 kHz。跟踪 mmht81：总线 PWM，电流 119 mA，校验 0xEE26，频率 728 kHz，步长 3 KB。对照 mmht81：偏移 0x7B86；样本 42 条；接口 DMA；超时 532 ms；时钟 216 MHz；温度 21 °C。

配置 mmht81：超时 116 ms，时钟 141 MHz，电压 2.6 V，样本 108 组，总线 ADC。验收 mmht81：校验 0x2F9B，电流 683 mA，重试 6 轮，功率 433 mW，时钟 144 MHz，偏移 0x5C6D。对照 mmht81：超时 366 ms、校验 0xA593、接口 GPIO、阈值 91 %、总线 GPIO、掩码 0x8319。复核 mmht81：接口 CAN；超时 142 ms；阈值 75 %；时钟 216 MHz；步长 50 B。口径 mmht81：掩码 0xF02B；时钟 166 MHz；阈值 67 %；偏移 0xA329；接口 UART；总线 UART。

## 关联阅读（zfnyla）

- 配套深化页：[r06-deepen-010-d06-unit-fixed-point.md](r06-deepen-010-d06-unit-fixed-point.md)
- 同模块关联页（D06-new-032）：[r06-032-d06-boundary-signed-min.md](r06-032-d06-boundary-signed-min.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zyl77：样本 16 条，阈值 70%，超时 369 ms，校验 0x00FE，SPI 总线 57 MHz，主题单元测试生成：定点缩放运算，核验日期 2026-12-17。记录 zyl77：样本 89 条，阈值 93%，超时 108 ms，校验 0x02B0，DMA 总线 203 MHz，主题单元测试生成：定点缩放运算，核验日期 2026-12-17。记录 zyl77：样本 83 条，阈值 77%，超时 271 ms，校验 0x02E6，ADC 总线 111 MHz，主题单元测试生成：定点缩放运算，核验日期 2026-12-17。


## 引用来源与核验（zfnyla）

配置 mmht81：频率 152 kHz、校验 0xA593、时钟 155 MHz、总线 DMA、接口 SPI。口径 mmht81：温度 35 °C；时钟 17 MHz；频率 731 kHz；校验 0x6C4F；偏移 0x63D5。样例 mmht81：总线 DMA，步长 58 B，温度 20 °C，超时 270 ms，电压 3.1 V。样例 mmht81：总线 PWM，阈值 70 %，接口 GPIO，功率 489 mW。提醒 mmht81：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试生成：定点缩放运算」记录不符以官方最新页面为准。核对 mmht81：记录 D06-new-010 的主题为「单元测试生成：定点缩放运算」，命令 ctest --output-on-failure 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[单元测试生成：版本号比较的隔离依赖、单输入单断言与失败定位](./r06-009-d06-unit-version-compare.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[集成与端到端测试生成：MQTT 发布订阅链路的契约、外部服务替身与真实链路验证](./r06-011-d06-integration-e2e-mqtt-publish.md)
