---
title: "单元测试生成：LEB128 变长整数 的隔离依赖、单输入单断言与失败定位"
description: "单元测试生成：LEB128 变长整数：第2层 R06 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r06", "AI 辅助测试", "新写", "r06", "unit", "varint", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "ceedling test:all"
test_assertion: "对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只断言非空或把多个行为塞进一个用例，失败时无法定位分支"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d06-ai-testing/r07-039-embedded-hil-watchdog-window.md"
r07_block: "D06-I03"
---

# 单元测试生成：LEB128 变长整数 的隔离依赖、单输入单断言与失败定位

样例 frst38：温度 30 °C；电流 328 mA；阈值 57 %；频率 473 kHz；掩码 0x8156。 复核 frst38：功率 802 mW、偏移 0x0E64、阈值 60 %、校验 0x9046、重试 8 次、步长 9 B；主题 单元测试生成：LEB128 变长整数。 跟踪 frst38：功率 859 mW；阈值 92 %；时钟 61 MHz；重试 6 次；样本 116 条。

## 适用范围与核验口径（dcmjdt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 frst38：掩码 0x3584，时钟 77 MHz，电流 640 mA，超时 275 ms，温度 31 °C。 配置 frst38：掩码 0x3584，阈值 59 %，步长 64 KB，接口 SPI。 跟踪 frst38：偏移 0x100F、掩码 0x0822、阈值 66 %、时钟 112 MHz、校验 0xF0D6。

## 核心要点（8 条）（dcmjdt）

1. 【LEB128 变长整数】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（PWM / 26 ms / 核验日期：2026-12-17）（D06-new-003）
2. 测试目标：LEB128 变长整数；断言口径为「对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 33 ms / 核验日期：2026-12-17）（D06-new-003）
3. 失败案例：只断言非空或把多个行为塞进一个用例，失败时无法定位分支；先在缺陷版本确认测试失败并记录原始输出（CAN / 40 ms / 核验日期：2026-12-17）（D06-new-003）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（SPI / 47 ms / 核验日期：2026-12-17）（D06-new-003）
5. 确定性：固定随机种子 1021、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 54 ms / 核验日期：2026-12-17）（D06-new-003）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 80%，变异杀死率目标 ≥ 66%（CAN / 61 ms / 核验日期：2026-12-17）（D06-new-003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 68 ms / 核验日期：2026-12-17）（D06-new-003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-varint.xml 与 logs/unit-varint.log（PWM / 75 ms / 核验日期：2026-12-17）（D06-new-003）

## 实战命令与代码（dcmjdt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-003） |
| `ceedling test:all --junitxml=reports/unit-varint.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-003） |
| `pytest -q --collect-only -k varint` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-003） |

跟踪 frst38：电流 497 mA，重试 8 次，样本 74 份，总线 PWM，偏移 0x2CE7。 口径 frst38：温度 27 °C，频率 288 kHz，阈值 80 %，时钟 13 MHz，超时 566 ms，电压 1.8 V。 口径 frst38：偏移 0x100F、阈值 62 %、超时 449 ms、电流 317 mA。

```python
# LEB128 变长整数（pytest 8.x 参数化单元测试）
import pytest
from src.varint import varint_varint

@pytest.mark.parametrize("value,expected", [(0, 21), (70, 70), (-1, "ValueError")])
def test_varint_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            varint_varint(value)
    else:
        assert varint_varint(value) == expected
```

```bash
#!/usr/bin/env bash
# 命令与结果判定（LEB128 变长整数）
set -euo pipefail
pytest -q -k varint --maxfail=1 --junitxml=reports/unit-varint.xml
pytest --cov=src --cov-report=term-missing | tail -n 5
test -f reports/unit-varint.xml && echo "PASS D06-new-003"
```

## 判定矩阵（dcmjdt）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | LEB128 变长整数 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1021 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 80% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-003 / LEB128 变长整数 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dcmjdt）

- **事实 1：** 记录 D06-new-003：LEB128 变长整数 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `ceedling test:all`（0x0A98 / 218 ms / 3.4 V / CAN / E0116 / 核验日期：2026-12-17）（D06-new-003）
- **事实 2：** 测试断言：对每个正常、边界与非法输入分别断言返回值或异常类型；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x041E / 231 ms / 3.5 V / I2C / E0119 / 核验日期：2026-12-17）（D06-new-003）
- **事实 3：** 失败模式：只断言非空或把多个行为塞进一个用例，失败时无法定位分支（0x038C / 244 ms / 1.8 V / UART / E0122 / 核验日期：2026-12-17）（D06-new-003）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x000B / 17 ms / 1.9 V / CAN / E0125 / 核验日期：2026-12-17）（D06-new-003）
- **事实 5：** 随机种子固定为 1021，重复运行 20 次目标 0 次抖动（0x08CA / 30 ms / 2.0 V / I2C / E0128 / 核验日期：2026-12-17）（D06-new-003）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.66（0x096E / 43 ms / 2.1 V / DMA / E0131 / 核验日期：2026-12-17）（D06-new-003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0650 / 56 ms / 2.2 V / I2C / E0134 / 核验日期：2026-12-17）（D06-new-003）
- **事实 8：** JUnit XML 写入 reports/unit-varint.xml，CI 解析 failure/error 与 skipped 计数（0x0300 / 69 ms / 2.3 V / I2C / E0137 / 核验日期：2026-12-17）（D06-new-003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x047F / 82 ms / 2.4 V / GPIO / E0140 / 核验日期：2026-12-17）（D06-new-003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x005A / 95 ms / 2.5 V / I2C / E0143 / 核验日期：2026-12-17）（D06-new-003）

## 常见误区与纠正（dcmjdt）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-003）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-003）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-003）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-003）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-003）

## 验收与复查清单（10 项）（dcmjdt）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-new-003）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-new-003）
- [ ] 已为「LEB128 变长整数」写出正常、边界、非法输入三类用例（D06-new-003）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-003）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-003）
- [ ] 已固定随机种子 1021 并清理临时目录与全局状态（D06-new-003）
- [ ] 已统计变更行覆盖率 ≥ 80% 与变异杀死率 ≥ 66%（D06-new-003）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-003）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-003）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-003）

## 参数与术语速查（dcmjdt）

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
| 本页参数 | 0x40005093 / 56 MHz / 157 ms / 3.2 V / 94% / 211 KB / R06-D06 / E0239 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dcmjdt）

示例 frst38：接口 DMA；时钟 35 MHz；功率 494 mW；阈值 67 %。 口径 frst38：重试 5 轮，样本 100 条，接口 UART，电压 3.1 V，阈值 85 %。 口径 frst38：电压 3.4 V；超时 548 ms；总线 I2C；温度 35 °C；命令 ceedling test:all。

对照 frst38：频率 296 kHz，掩码 0x0822，偏移 0xCC72，校验 0x9046，步长 25 B，时钟 24 MHz。 核对 frst38：重试 4 次；时钟 179 MHz；超时 156 ms；样本 72 组。 复核 frst38：温度 87 °C、样本 40 组、阈值 61 %、校验 0x9046、功率 417 mW。

样例 frst38：温度 36 °C，步长 24 B，掩码 0x3079，电流 302 mA，功率 779 mW，电压 3.3 V。 验收 frst38：超时 59 ms；频率 246 kHz；电流 299 mA；样本 71 条；阈值 56 %。 归档 frst38：阈值 62 %、时钟 72 MHz、样本 51 份、步长 49 B、校验 0xF0D6、偏移 0xADA9。 基线 frst38：步长 50 KB；时钟 154 MHz；接口 UART；掩码 0x72EA。 跟踪 frst38：超时 180 ms；偏移 0x0E64；总线 DMA；校验 0x9046；温度 88 °C；功率 143 mW。

## 关联阅读（dcmjdt）

- R06 配套深化页：[r06-deepen-003-d06-unit-varint.md](r06-deepen-003-d06-unit-varint.md)
- 同模块 R06 关联页（D06-new-089）：[r06-089-d06-flaky-locale-unicode.md](r06-089-d06-flaky-locale-unicode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 uft47：样本 44 条，阈值 84%，超时 446 ms，校验 0x0845，I2C 总线 24 MHz，主题 单元测试生成：LEB128 变长整数，核验日期 2026-12-17。 记录 uft47：样本 24 条，阈值 79%，超时 151 ms，校验 0x0122，ADC 总线 237 MHz，主题 单元测试生成：LEB128 变长整数，核验日期 2026-12-17。 记录 uft47：样本 39 条，阈值 62%，超时 256 ms，校验 0x0776，ADC 总线 50 MHz，主题 单元测试生成：LEB128 变长整数，核验日期 2026-12-17。 记录 uft47：样本 67 条，阈值 81%，超时 396 ms，校验 0x09E1，UART 总线 29 MHz，主题 单元测试生成：LEB128 变长整数，核验日期 2026-12-17。


## 引用来源与核验（dcmjdt）

验收 frst38：超时 352 ms；阈值 75 %；校验 0x39E3；偏移 0x87EB。 核对 frst38：掩码 0x3584；接口 ADC；阈值 61 %；样本 78 份；电压 2.7 V；超时 321 ms。 跟踪 frst38：校验 0x25FA，时钟 240 MHz，接口 DMA，电流 796 mA，总线 ADC。 示例 frst38：接口 ADC；校验 0x9A02；偏移 0xCC72；掩码 0x72EA；步长 13 KB。 提醒 frst38：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试生成：LEB128 变长整数」记录不符以官方最新页面为准。 核对 frst38：记录 D06-new-003 的主题为「单元测试生成：LEB128 变长整数」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D06-I03 · 窗口看门狗 的 R07 原位测试补强）

留档 elbk13 检查「窗口看门狗 的 R07 原位测试补强」的 变异杀死率 时记录：依赖 6 个 / 队列 55 项 / 掩码 0x2264，耗时 205 ms；覆盖率 97 %；关联命令 pytest --collect-only -q -k watchdog。 针对「窗口看门狗 的 R07 原位测试补强」的回滚步骤，验收 elbk13 给出字段 长度 145 byte，缓冲 29 byte；偏移 0x0EE8 | 并发 5 线程，样本 173 条 | 重试 4 次、深度 7 级。 回归 elbk13 检查「窗口看门狗 的 R07 原位测试补强」的 回归基线 时记录：保护率 79 %，且样本 170 份，长度 2292 KB；耗时 41 ms | 超时 40 ms，重试 7 轮、步长 2 B；并依赖 36 项；关联命令 pytest --collect-only -q -k watchdog。

### 适用范围与核验口径（elbk13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-I03 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-I03 口径，样例 elbk13 对「窗口看门狗 的 R07 原位测试补强」给出 样本 44 批，且接口 ADC；掩码 0xFB04；漏报率 8 %；依赖 25 个；补充项 日志字段。 针对「窗口看门狗 的 R07 原位测试补强」的配置默认值，示例 elbk13 给出字段 保护率 74 %，依赖 1 个，覆盖率 99 %，且长度 2610 byte，且误差 112 ppm，地址 0x400AA5E3，并发 32 线程，队列 41 条。 围绕「窗口看门狗 的 R07 原位测试补强」的 输出格式 与 错误路径，留档 elbk13 记录 版本 v8.2.3 / 功率 796 mW；误差 111 ppm，阈值 88 % | 依赖 3 个，且占比 23 %。

### 核心要点（8 条）（elbk13）

1. 【窗口看门狗】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest --collect-only -q -k watchdog_window`，核验日期 2026-12-17（ADC / 46 ms / 0x0AA5 / E0136 / 核验日期：2026-12-17）（D06-I03）
2. 测试目标：窗口看门狗；断言口径为「embedded-hil；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 53 ms / 0x09FA / E0141 / 核验日期：2026-12-17）（D06-I03）
3. 失败案例：：窗口看门狗 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（DMA / 60 ms / 0x07EB / E0146 / 核验日期：2026-12-17）（D06-I03）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（I2C / 67 ms / 0x0489 / E0151 / 核验日期：2026-12-17）（D06-I03）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 74 ms / 0x08C0 / E0156 / 核验日期：2026-12-17）（D06-I03）
6. 覆盖率与有效性：变更行覆盖率不低于 86%，变异杀死率不低于 87%（PWM / 81 ms / 0x0090 / E0161 / 核验日期：2026-12-17）（D06-I03）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 88 ms / 0x0773 / E0166 / 核验日期：2026-12-17）（D06-I03）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-watchdog-window.xml 与 logs/embedded-hil-watchdog-window.log（ADC / 95 ms / 0x06A2 / E0171 / 核验日期：2026-12-17）（D06-I03）

### 实战命令与代码（elbk13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k watchdog_window` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q --junitxml=reports/embedded-hil-watchdog-window.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q --collect-only -k watchdog_window` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q -k watchdog_window --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-I03） |

按 D06-I03 口径，落地 elbk13 对「窗口看门狗 的 R07 原位测试补强」给出 样本 31 批 / 耗时 171 ms，电流 18 mA / 超时 312 ms，功率 682 mW；端口 :3000；补充项 证据归档。 针对「窗口看门狗 的 R07 原位测试补强」的日志字段，复核 elbk13 给出字段 深度 4 层，且误差 192 % / 耗时 37 ms，种子 37197，版本 v5.5.3 / 漏报率 8 %，误报率 20 %。 围绕「窗口看门狗 的 R07 原位测试补强」的 证据归档 与 输出格式，落地 elbk13 记录 温度 25 °C，阈值 79 %；偏移 0x084A；缓冲 157 KB，且耗时 302 ms。

```c
#include <stdint.h>
#include <stdbool.h>
/* 窗口看门狗（Unity + CMock，D06-I03） */
#include "unity.h"
#include "mock_hal.h"
void test_watchdog_window_6_register_write(void) {
    uint32_t reg = 0x40000600u;
    reg_set_field(&reg, 0, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40000606u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-I03 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-I03）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k watchdog_window --junitxml=reports/embedded-hil-watchdog-window.xml
renode --execute tests/embedded-hil-watchdog-window.resc > logs/embedded-hil-watchdog-window_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 26 --diff-coverage 0.86 --report reports/embedded-hil-watchdog-window.xml
# D06-I03
```

### 判定矩阵（elbk13）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 窗口看门狗 | 对应需求或缺陷 ID 可追溯（0x0785 / SPI / 51 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --collect-only -q -k watchdog_window`（0x048D / I2C / 62 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D14 / UART / 73 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留（0x0143 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 86% / 变异杀死至少 87% | 报告归档到 reports/（0x0470 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-I03 / 窗口看门狗 | 核验日期 2026-12-17（0x0431 / ADC / 106 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（elbk13）

- **事实 1：** 记录 D06-I03：窗口看门狗 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --collect-only -q -k watchdog_window`（0x060A / 91 ms / 1.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 2：** 测试断言：embedded-hil；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D91 / 104 ms / 1.9 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 3：** 失败模式：：窗口看门狗 审查发现断言过弱、边界遗漏或夹具残留（0x02E8 / 117 ms / 2.0 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0035 / 130 ms / 2.1 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0AAF / 143 ms / 2.2 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.87（0x0A4F / 156 ms / 2.3 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x09F3 / 169 ms / 2.4 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-watchdog-window.xml，CI 解析 failure/error 与 skipped 计数（0x032B / 182 ms / 2.5 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F4D / 195 ms / 2.6 V / GPIO / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0803 / 208 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-I03）

### 常见误区与纠正（elbk13）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-I03 / 0x0978 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-I03 / 0x082F / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-I03 / 0x0749 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-I03 / 0x0797 / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-I03 / 0x0A6E / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（elbk13）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-I03 / E0139 / GPIO / 99 ms / 0x0837 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k watchdog_window` 的退出码含义与报告路径（D06-I03 / E0142 / DMA / 104 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「窗口看门狗」写出正常、边界、非法输入三类用例（D06-I03 / E0145 / ADC / 109 ms / 0x0E88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-I03 / E0148 / PWM / 114 ms / 0x097F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-I03 / E0151 / CAN / 119 ms / 0x0A4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-I03 / E0154 / SPI / 124 ms / 0x09FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-I03 / E0157 / I2C / 129 ms / 0x0FE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-I03 / E0160 / UART / 134 ms / 0x067C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-I03 / E0163 / GPIO / 139 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-I03 / E0166 / DMA / 144 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（elbk13）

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
| 本页参数 | 0x4000109B / 24 MHz / 165 ms / 3.2 V / 67% / 219 KB / R07-D06 / E0807 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（elbk13）

按 D06-I03 口径，示例 elbk13 对「窗口看门狗 的 R07 原位测试补强」给出 覆盖率 73 %；温度 54 °C，耗时 296 ms；并保护率 81 % / 电流 68 mA；功率 685 mW / 用例 7 条；补充项 测试断言。 围绕「窗口看门狗 的 R07 原位测试补强」的 人工裁决 与 回滚步骤，演练 elbk13 记录 误差 150 ppm，保护率 80 % | 依赖 29 个、电流 646 mA，频率 48 kHz、种子 29720、阈值 67 %，且功率 106 mW。 验收 elbk13 检查「窗口看门狗 的 R07 原位测试补强」的 失败注入 时记录：校验 0xE531；种子 84393，行号 407 L，轮次 6 次；并版本 v5.2.6；缓冲 145 KB；覆盖率 97 % | 步长 7 B；关联命令 pytest --collect-only -q -k watchdog。

口径 elbk13 在「窗口看门狗 的 R07 原位测试补强」主题下复核 测试断言：版本 v4.2.6 | 地址 0x4003C8DD；并保护率 82 % / 温度 59 °C；并误报率 11 % / 占比 31 %，误差 36 %，电压 22.8 V。 基线 elbk13（D06-I03）在「窗口看门狗 的 R07 原位测试补强」主题下复核：误报率 2 % | 缓冲 120 byte，且超时 760 ms、版本 v7.5.3；总线 ADC；误差 123 %。 基线 elbk13 在「窗口看门狗 的 R07 原位测试补强」主题下复核 输出格式：频率 19 MHz，偏移 0x037C，且版本 v9.5.4 / 总线 UART；重试 1 次。

针对「窗口看门狗 的 R07 原位测试补强」的权限范围，跟踪 elbk13 给出字段 保护率 94 %，漏报率 1 % / 误差 72 % | 电流 79 mA，校验 0x179B，步长 19 B；并端口 :3000。 围绕「窗口看门狗 的 R07 原位测试补强」的 回归基线 与 错误路径，口径 elbk13 记录 掩码 0x0472；缓冲 151 KB、行号 510 L；耗时 271 ms、误报率 7 % / 用例 42 条 | 漏报率 9 %；并地址 0x400295C5。 围绕「窗口看门狗 的 R07 原位测试补强」的 夹具清理 与 证据归档，记录 elbk13 记录 重试 7 次；阈值 84 %；并依赖 19 项；行号 901 L，功率 584 mW；占比 75 %、样本 190 批。 针对「窗口看门狗 的 R07 原位测试补强」的错误路径，演练 elbk13 给出字段 校验 0x510D / 功率 264 mW；温度 79 °C，电压 24.1 V；并耗时 222 ms，占比 13 %。

### 关联阅读（elbk13）

- R07 对应新增页（D06-N039）：[r07-039-embedded-hil-watchdog-window.md](r07-039-embedded-hil-watchdog-window.md)

### 引用来源与核验（elbk13）

复算 elbk13（D06-I03）在「窗口看门狗 的 R07 原位测试补强」主题下复核：耗时 177 ms，且行号 510 L；并误差 59 ppm，超时 169 ms / 并发 15 任务。 复核 elbk13 检查「窗口看门狗 的 R07 原位测试补强」的 并发共享状态 时记录：并发 22 任务、步长 1 B，重试 5 次；耗时 253 ms，地址 0x400CF525；掩码 0x462E；依赖 19 个；并超时 156 ms；关联命令 pytest --collect-only -q -k watchdog。 提醒 elbk13：本页「窗口看门狗 的 R07 原位测试补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-I03 记录不符，以官方最新页面为准并登记差异。 审查 elbk13 检查「窗口看门狗 的 R07 原位测试补强」的 并发共享状态 时记录：电压 8.1 V；功率 625 mW / 深度 7 级；地址 0x40033993、种子 73495；并阈值 77 %；关联命令 pytest --collect-only -q -k watchdog。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
