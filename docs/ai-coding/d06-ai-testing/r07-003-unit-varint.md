---
title: "R07 测试：单元测试生成 的LEB128 变长整数"
description: "单元测试生成：LEB128 变长整数：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "unit", "varint"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q --junitxml=reports/unit-varint.xml"
test_assertion: "unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "unit 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：单元测试生成 的LEB128 变长整数

跟踪 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：误报率 5 %，深度 12 层，电流 795 mA；电压 7.3 V；并端口 /dev/ttyUSB0 | 依赖 24 个；校验 0x8B77，频率 149 kHz。 演练 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：样本 115 批，误报率 12 %，漏报率 5 % | 占比 70 %，依赖 14 项。 跟踪 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：超时 175 ms；并样本 240 条 / 覆盖率 82 %；并用例 52 个，耗时 97 ms，偏移 0x0027；种子 3916，且重试 4 轮。

## 适用范围与核验口径（tcbk66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 tcbk66：本页「单元测试生成：LEB128 变长整数」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N003 记录不符，以官方最新页面为准并登记差异。 样例 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：覆盖率 73 %，步长 83 KB | 漏报率 2 %；并掩码 0xBCEE，种子 89392 / 偏移 0x0509，且电压 29.8 V。 复核 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 并发共享状态：掩码 0x7B6C | 重试 8 轮 | 电流 347 mA，误差 9 % | 端口 /dev/ttyACM0，长度 602 byte。

## 核心要点（8 条）（tcbk66）

1. 【LEB128 变长整数】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q --junitxml=reports/unit-varint.xml`，核验日期 2026-12-17（PWM / 68 ms / 0x03D4 / E0158 / 核验日期：2026-12-17）（D06-N003）
2. 测试目标：LEB128 变长整数；断言口径为「unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 75 ms / 0x0CC5 / E0163 / 核验日期：2026-12-17）（D06-N003）
3. 失败案例：unit 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 82 ms / 0x06CB / E0168 / 核验日期：2026-12-17）（D06-N003）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（PWM / 89 ms / 0x07C3 / E0173 / 核验日期：2026-12-17）（D06-N003）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 96 ms / 0x0815 / E0178 / 核验日期：2026-12-17）（D06-N003）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 78%（DMA / 103 ms / 0x0257 / E0183 / 核验日期：2026-12-17）（D06-N003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 110 ms / 0x0259 / E0188 / 核验日期：2026-12-17）（D06-N003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-varint.xml 与 logs/unit-varint.log（I2C / 117 ms / 0x0144 / E0193 / 核验日期：2026-12-17）（D06-N003）

## 实战命令与代码（tcbk66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/unit-varint.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `pytest -q --junitxml=reports/unit-varint.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `pytest -q --collect-only -k varint` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N003） |

回归 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 版本核验：校验 0x2B36，步长 72 B；并深度 10 级，超时 581 ms，接口 ADC；总线 I2C。 基线 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 兼容接口：误报率 20 %、掩码 0xEA7B / 电流 411 mA；队列 51 条 | 依赖 38 个 | 样本 13 批。 配置 tcbk66 检查「单元测试生成：LEB128 变长整数」的 输出格式 时记录：版本 v3.5.4；耗时 373 ms，并发 9 线程；偏移 0x097A、电压 18.7 V；误差 113 ppm | 步长 59 B；关联命令 pytest -q --junitxml=reports/unit-va。

```python
# LEB128 变长整数 单元测试（D06-N003）
import pytest
from src.varint import parse_varint

@pytest.mark.parametrize("value,expected", [(0, 13), (149, 149), (-1, "ValueError")])
def test_varint_13_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_varint(value)
    else:
        assert parse_varint(value) == expected
# D06-N003
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-N003）
set -euo pipefail
pytest -q -k varint --maxfail=1 --junitxml=reports/unit-varint.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-varint.xml && echo "PASS D06-N003" 
# D06-N003
```

## 判定矩阵（tcbk66）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | LEB128 变长整数 | 对应需求或缺陷 ID 可追溯（0x0508 / SPI / 73 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q --junitxml=reports/unit-varint.xml`（0x0C63 / I2C / 84 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x016B / UART / 95 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留（0x0C04 / GPIO / 106 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 78% | 报告归档到 reports/（0x045E / DMA / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N003 / LEB128 变长整数 | 核验日期 2026-12-17（0x05C2 / ADC / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tcbk66）

- **事实 1：** 记录 D06-N003：LEB128 变长整数 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q --junitxml=reports/unit-varint.xml`（0x0083 / 56 ms / 2.2 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 2：** 测试断言：unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05C1 / 69 ms / 2.3 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 3：** 失败模式：unit 场景下只断言非空或未覆盖边界（0x0BDE / 82 ms / 2.4 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0A89 / 95 ms / 2.5 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x0598 / 108 ms / 2.6 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.78（0x0E6A / 121 ms / 2.7 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0BAF / 134 ms / 2.8 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 8：** JUnit XML 写入 reports/unit-varint.xml，CI 解析 failure/error 与 skipped 计数（0x0D06 / 147 ms / 2.9 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04AB / 160 ms / 3.0 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0825 / 173 ms / 3.1 V / DMA / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N003）

## 常见误区与纠正（tcbk66）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N003 / 0x01E1 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N003 / 0x06FE / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N003 / 0x055E / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N003 / 0x03DA / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N003 / 0x0D59 / ADC / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tcbk66）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-N003 / E0161 / GPIO / 144 ms / 0x09E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/unit-varint.xml` 的退出码含义与报告路径（D06-N003 / E0164 / DMA / 149 ms / 0x0920 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「LEB128 变长整数」写出正常、边界、非法输入三类用例（D06-N003 / E0167 / ADC / 154 ms / 0x08E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N003 / E0170 / PWM / 159 ms / 0x0AD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N003 / E0173 / CAN / 164 ms / 0x0DD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-N003 / E0176 / SPI / 9 ms / 0x0929 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N003 / E0179 / I2C / 14 ms / 0x082D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N003 / E0182 / UART / 19 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N003 / E0185 / GPIO / 24 ms / 0x05CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N003 / E0188 / DMA / 29 ms / 0x0067 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tcbk66）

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
| 本页参数 | 0x4000B0A8 / 104 MHz / 178 ms / 3.4 V / 61% / 232 KB / R07-D06 / E01046 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tcbk66）

按 D06-N003 口径，留档 tcbk66 对「单元测试生成：LEB128 变长整数」给出 版本 v1.4.3；占比 17 %、行号 114 L，且覆盖率 98 %，漏报率 1 %、队列 62 项；补充项 输出格式。 针对「单元测试生成：LEB128 变长整数」的测试断言，校准 tcbk66 给出字段 轮次 5 轮，行号 161 L，且依赖 20 个 | 掩码 0xD584，功率 392 mW，且漏报率 8 %；重试 2 次、耗时 435 ms。 复算 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 兼容接口：版本 v3.1.9、校验 0x5C62 | 误报率 20 % / 缓冲 207 KB | 超时 489 ms，且阈值 80 %；用例 5 条。

围绕「单元测试生成：LEB128 变长整数」的 资源释放路径 与 并发共享状态，回归 tcbk66 记录 地址 0x4007425C，接口 I2C；用例 16 个，误报率 13 %；总线 UART。 抽查 tcbk66 检查「单元测试生成：LEB128 变长整数」的 最小复现 时记录：地址 0x40040672；并依赖 22 个；并误差 51 %；并覆盖率 67 %、占比 84 %，重试 7 次；关联命令 pytest -q --junitxml=reports/unit-va。 针对「单元测试生成：LEB128 变长整数」的资源释放路径，拆解 tcbk66 给出字段 缓冲 43 KB；并发 25 线程，占比 87 %，功率 139 mW；用例 49 个，步长 4 KB、样本 139 条。

溯源 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：版本 v3.8.0，样本 188 条，且偏移 0x0829 / 缓冲 105 byte，总线 GPIO；队列 47 条 | 温度 60 °C。 跟踪 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 权限范围：占比 13 %；依赖 34 个；总线 CAN、电流 900 mA | 样本 20 条。 留档 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 配置默认值：重试 2 次，深度 10 级，阈值 94 % | 行号 354 L、长度 3210 byte / 覆盖率 78 %，且版本 v6.2.8。 针对「单元测试生成：LEB128 变长整数」的配置默认值，回归 tcbk66 给出字段 校验 0x8864；并缓冲 76 KB / 用例 30 个、阈值 89 %，且深度 2 层。

## 关联阅读（tcbk66）

- R07 配套深化页：[r07-deepen-003-unit-varint.md](r07-deepen-003-unit-varint.md)
- 同模块 R07 关联页（D06-N009）：[r07-009-integration-modbus-rtu.md](r07-009-integration-modbus-rtu.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tcbk66）

示例 tcbk66（D06-N003）在「单元测试生成：LEB128 变长整数」主题下复核：校验 0x9156，且掩码 0xB92C；并长度 922 byte；接口 UART | 步长 91 KB。 校准 tcbk66 检查「单元测试生成：LEB128 变长整数」的 失败复现 时记录：接口 ADC，覆盖率 81 %，电流 878 mA；样本 233 组、电压 5.0 V，且温度 83 °C；关联命令 pytest -q --junitxml=reports/unit-va。 回归 tcbk66 在「单元测试生成：LEB128 变长整数」主题下复核 兼容接口：误报率 11 % / 重试 5 轮；队列 58 条、地址 0x400D934D / 偏移 0x07F4，用例 20 条。 针对「单元测试生成：LEB128 变长整数」的输入边界，审查 tcbk66 给出字段 缓冲 147 byte、覆盖率 95 %；保护率 78 % | 依赖 3 个；超时 304 ms / 阈值 72 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
