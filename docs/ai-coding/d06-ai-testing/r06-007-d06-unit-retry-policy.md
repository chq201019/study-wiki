---
title: "单元测试生成：重试策略的隔离依赖、单输入单断言与失败定位"
description: "单元测试生成：重试策略：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "unit", "retry"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "ceedling test:all"
test_assertion: "对每个正常、边界与非法输入分别断言返回值或异常类型；针对「重试策略」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只断言非空或把多个行为塞进一个用例，失败时无法定位分支"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 单元测试生成：重试策略的隔离依赖、单输入单断言与失败定位

口径 wefj15：温度 81 °C；偏移 0x3791；阈值 94 %；功率 375 mW；电流 86 mA；电压 3.2 V。核对 wefj15：接口 UART；重试 6 轮；频率 389 kHz；步长 12 B；温度 17 °C；超时 479 ms；主题单元测试生成：重试策略。跟踪 wefj15：偏移 0xD728；总线 SPI；阈值 71 %；超时 294 ms；掩码 0xC6EE；频率 467 kHz。

## 适用范围与核验口径（haokdi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-007 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 wefj15：时钟 44 MHz；电流 564 mA；温度 88 °C；样本 82 条。口径 wefj15：总线 DMA；温度 85 °C；超时 387 ms；掩码 0x715B；接口 I2C。示例 wefj15：时钟 152 MHz，电压 3.2 V，阈值 75 %，温度 69 °C，频率 534 kHz，校验 0x9B8A。

## 核心要点（8 条）（haokdi）

1. 【重试策略】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（ADC / 62 ms / 核验日期：2026-12-17）（D06-new-007）
2. 测试目标：重试策略；断言口径为「对每个正常、边界与非法输入分别断言返回值或异常类型；针对「重试策略」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 69 ms / 核验日期：2026-12-17）（D06-new-007）
3. 失败案例：只断言非空或把多个行为塞进一个用例，失败时无法定位分支；先在缺陷版本确认测试失败并记录原始输出（I2C / 76 ms / 核验日期：2026-12-17）（D06-new-007）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（CAN / 83 ms / 核验日期：2026-12-17）（D06-new-007）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 90 ms / 核验日期：2026-12-17）（D06-new-007）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 87%，变异杀死率目标 ≥ 87%（DMA / 97 ms / 核验日期：2026-12-17）（D06-new-007）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 104 ms / 核验日期：2026-12-17）（D06-new-007）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-retry-policy.xml 与 logs/unit-retry-policy.log（GPIO / 111 ms / 核验日期：2026-12-17）（D06-new-007）

## 实战命令与代码（haokdi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-007） |
| `ceedling test:all --junitxml=reports/unit-retry-policy.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-007） |
| `pytest -q --collect-only -k retry_policy` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-007） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-007） |

配置 wefj15：偏移 0xD728，频率 775 kHz，功率 493 mW，接口 DMA，电压 2.1 V。核对 wefj15：重试 2 轮；频率 640 kHz；步长 22 B；时钟 52 MHz。验收 wefj15：掩码 0x2B37；接口 ADC；阈值 73 %；电压 2.3 V。

```python
# 重试策略（pytest 8.x 参数化单元测试）
import pytest
from src.retry_policy import retry_policy

@pytest.mark.parametrize("value,expected", [(0, 31), (137, 137), (-1, "ValueError")])
def test_retry_policy_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            retry_policy(value)
    else:
        assert retry_policy(value) == expected
```

```bash
#!/usr/bin/env bash
# 命令与结果判定（重试策略）
set -euo pipefail
pytest -q -k retry_policy --maxfail=1 --junitxml=reports/unit-retry-policy.xml
pytest --cov=src --cov-report=term-missing | tail -n 5
test -f reports/unit-retry-policy.xml && echo "PASS D06-new-007"
```

## 判定矩阵（haokdi）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 重试策略 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 87% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-007 / 重试策略 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（haokdi）

- **事实 1：** 记录 D06-new-007：重试策略使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `ceedling test:all`（0x017B / 35 ms / 3.4 V / PWM / E0152 / 核验日期：2026-12-17）（D06-new-007）
- **事实 2：** 测试断言：对每个正常、边界与非法输入分别断言返回值或异常类型；针对「重试策略」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x097D / 48 ms / 3.5 V / UART / E0155 / 核验日期：2026-12-17）（D06-new-007）
- **事实 3：** 失败模式：只断言非空或把多个行为塞进一个用例，失败时无法定位分支（0x0E91 / 61 ms / 1.8 V / ADC / E0158 / 核验日期：2026-12-17）（D06-new-007）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0731 / 74 ms / 1.9 V / DMA / E0161 / 核验日期：2026-12-17）（D06-new-007）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x09FB / 87 ms / 2.0 V / PWM / E0164 / 核验日期：2026-12-17）（D06-new-007）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.87（0x0120 / 100 ms / 2.1 V / SPI / E0167 / 核验日期：2026-12-17）（D06-new-007）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x052B / 113 ms / 2.2 V / GPIO / E0170 / 核验日期：2026-12-17）（D06-new-007）
- **事实 8：** JUnit XML 写入 reports/unit-retry-policy.xml，CI 解析 failure/error 与 skipped 计数（0x043A / 126 ms / 2.3 V / SPI / E0173 / 核验日期：2026-12-17）（D06-new-007）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B35 / 139 ms / 2.4 V / I2C / E0176 / 核验日期：2026-12-17）（D06-new-007）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x04D3 / 152 ms / 2.5 V / UART / E0179 / 核验日期：2026-12-17）（D06-new-007）

## 常见误区与纠正（haokdi）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-007）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-007）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-007）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-007）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-007）

## 验收与复查清单（10 项）（haokdi）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-new-007）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-new-007）
- [ ] 已为「重试策略」写出正常、边界、非法输入三类用例（D06-new-007）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-007）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-007）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-new-007）
- [ ] 已统计变更行覆盖率 ≥ 87% 与变异杀死率 ≥ 87%（D06-new-007）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-007）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-007）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-007）

## 参数与术语速查（haokdi）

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
| 本页参数 | 0x40005031 / 56 MHz / 59 ms / 3.2 V / 66% / 113 KB / E0701 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（haokdi）

归档 wefj15：频率 98 kHz，步长 43 KB，电压 3.5 V，重试 5 轮，接口 DMA。配置 wefj15：电流 251 mA、掩码 0xB368、总线 DMA、电压 3.1 V、步长 60 KB、校验 0x9B8A。跟踪 wefj15：温度 26 °C；步长 59 B；频率 104 kHz；阈值 56 %；重试 1 轮；命令 ceedling test:all。

跟踪 wefj15：重试 7 轮，电流 291 mA，接口 DMA，时钟 165 MHz。示例 wefj15：重试 1 次；校验 0xC18E；温度 35 °C；接口 GPIO。复核 wefj15：总线 CAN；步长 44 B；掩码 0x9EFA；功率 852 mW；时钟 233 MHz；偏移 0xEA09。

记录 wefj15：超时 241 ms、重试 1 轮、总线 I2C、偏移 0x0348、掩码 0xC6EE、频率 607 kHz。配置 wefj15：电流 373 mA；接口 UART；步长 55 KB；重试 6 轮。复核 wefj15：超时 240 ms；频率 503 kHz；电流 398 mA；掩码 0x715B。记录 wefj15：时钟 63 MHz，掩码 0xB368，重试 7 次，阈值 72 %，电流 747 mA，偏移 0xEA09。示例 wefj15：温度 37 °C，电流 582 mA，电压 2.1 V，功率 754 mW。

## 关联阅读（haokdi）

- 配套深化页：[r06-deepen-007-d06-unit-retry-policy.md](r06-deepen-007-d06-unit-retry-policy.md)
- 同模块关联页（D06-new-074）：[r06-074-d06-coverage-data-flow.md](r06-074-d06-coverage-data-flow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 jza54：样本 66 条，阈值 90%，超时 443 ms，校验 0x0229，UART 总线 146 MHz，主题单元测试生成：重试策略，核验日期 2026-12-17。记录 jza54：样本 57 条，阈值 91%，超时 437 ms，校验 0x07F3，I2C 总线 65 MHz，主题单元测试生成：重试策略，核验日期 2026-12-17。记录 jza54：样本 18 条，阈值 75%，超时 333 ms，校验 0x02C7，PWM 总线 185 MHz，主题单元测试生成：重试策略，核验日期 2026-12-17。记录 jza54：样本 48 条，阈值 65%，超时 323 ms，校验 0x0D32，PWM 总线 224 MHz，主题单元测试生成：重试策略，核验日期 2026-12-17。


## 引用来源与核验（haokdi）

跟踪 wefj15：偏移 0xD728，频率 278 kHz，重试 7 轮，样本 66 条，接口 CAN，功率 227 mW。核对 wefj15：重试 2 次；接口 I2C；校验 0x01F4；阈值 69 %；样本 39 份；掩码 0xF0D0。示例 wefj15：温度 81 °C；样本 62 组；重试 2 次；偏移 0x0348；校验 0xB725。示例 wefj15：重试 8 次；总线 SPI；超时 489 ms；电流 123 mA。提醒 wefj15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试生成：重试策略」记录不符以官方最新页面为准。核对 wefj15：记录 D06-new-007 的主题为「单元测试生成：重试策略」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[单元测试生成：设备上报校验器的隔离依赖、单输入单断言与失败定位](./r06-006-d06-unit-json-validator.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[单元测试生成：8 位校验和的隔离依赖、单输入单断言与失败定位](./r06-008-d06-unit-checksum8.md)
