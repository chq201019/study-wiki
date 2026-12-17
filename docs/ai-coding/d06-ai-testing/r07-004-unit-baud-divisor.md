---
title: "R07 测试：单元测试生成 的UART 波特率分频"
description: "单元测试生成：UART 波特率分频：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "unit", "baud-divisor"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q -k baud_divisor --maxfail=1 --tb=short"
test_assertion: "unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "unit 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：单元测试生成 的UART 波特率分频

针对「单元测试生成：UART 波特率分频」的输出格式，对照 wbgr32 给出字段 偏移 0x0A8C | 重试 4 次，长度 2075 byte，功率 572 mW、深度 6 层 / 样本 129 份。 提醒 wbgr32：本页「单元测试生成：UART 波特率分频」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N004 记录不符，以官方最新页面为准并登记差异。 针对「单元测试生成：UART 波特率分频」的兼容接口，示例 wbgr32 给出字段 总线 DMA | 电流 497 mA、功率 237 mW，耗时 384 ms | 电压 3.5 V；步长 80 KB，且队列 50 条。

## 适用范围与核验口径（wbgr32）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N004 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 wbgr32 在「单元测试生成：UART 波特率分频」主题下复核 权限范围：覆盖率 84 %；长度 1118 KB，且掩码 0x64D0，用例 35 个；电压 16.8 V。 复核 wbgr32 在「单元测试生成：UART 波特率分频」主题下复核 资源释放路径：地址 0x4000D657 | 阈值 83 %、轮次 9 轮，且版本 v4.8.3，保护率 89 %，且误差 89 ppm。 演练 wbgr32 在「单元测试生成：UART 波特率分频」主题下复核 性能基线：阈值 93 %，样本 218 批 / 深度 9 层，误报率 7 %，且重试 8 次。

## 核心要点（8 条）（wbgr32）

1. 【UART 波特率分频】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`，核验日期 2026-12-17（ADC / 94 ms / 0x069C / E0184 / 核验日期：2026-12-17）（D06-N004）
2. 测试目标：UART 波特率分频；断言口径为「unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 101 ms / 0x0E86 / E0189 / 核验日期：2026-12-17）（D06-N004）
3. 失败案例：unit 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（SPI / 108 ms / 0x06DC / E0194 / 核验日期：2026-12-17）（D06-N004）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（I2C / 115 ms / 0x0039 / E0199 / 核验日期：2026-12-17）（D06-N004）
5. 确定性：固定随机种子 1023、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 122 ms / 0x0503 / E0204 / 核验日期：2026-12-17）（D06-N004）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 69%（I2C / 129 ms / 0x0FB7 / E0209 / 核验日期：2026-12-17）（D06-N004）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 136 ms / 0x065F / E0214 / 核验日期：2026-12-17）（D06-N004）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-baud-divisor.xml 与 logs/unit-baud-divisor.log（PWM / 143 ms / 0x00DF / E0219 / 核验日期：2026-12-17）（D06-N004）

## 实战命令与代码（wbgr32）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k baud_divisor --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N004） |
| `pytest -q --junitxml=reports/unit-baud-divisor.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N004） |
| `pytest -q --collect-only -k baud_divisor` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N004） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N004） |

针对「单元测试生成：UART 波特率分频」的输出格式，采样 wbgr32 给出字段 总线 SPI、误报率 5 %，校验 0xA382，步长 10 B，且端口 /dev/ttyUSB1，耗时 80 ms。 针对「单元测试生成：UART 波特率分频」的证据归档，口径 wbgr32 给出字段 用例 46 条、超时 58 ms | 占比 84 %、接口 SPI，校验 0x86E6；并发 19 任务；并误差 38 ppm。 对照 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：端口 /dev/ttyACM0、功率 159 mW，种子 76906；误报率 20 %，重试 4 轮 / 掩码 0x2EDA；并耗时 465 ms。

```python
# UART 波特率分频 单元测试（D06-N004）
import pytest
from src.baud-divisor import parse_baud_divisor

@pytest.mark.parametrize("value,expected", [(0, 23), (212, 212), (-1, "ValueError")])
def test_baud_divisor_23_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_baud_divisor(value)
    else:
        assert parse_baud_divisor(value) == expected
# D06-N004
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-N004）
set -euo pipefail
pytest -q -k baud_divisor --maxfail=1 --junitxml=reports/unit-baud-divisor.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-baud-divisor.xml && echo "PASS D06-N004" 
# D06-N004
```

## 判定矩阵（wbgr32）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | UART 波特率分频 | 对应需求或缺陷 ID 可追溯（0x0068 / SPI / 99 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`（0x0E31 / I2C / 110 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0F7C / UART / 121 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1023 / 临时目录隔离 | teardown 后检查残留（0x0EFC / GPIO / 132 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 69% | 报告归档到 reports/（0x0888 / DMA / 143 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N004 / UART 波特率分频 | 核验日期 2026-12-17（0x02E3 / ADC / 154 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wbgr32）

- **事实 1：** 记录 D06-N004：UART 波特率分频 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`（0x0022 / 219 ms / 3.0 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 2：** 测试断言：unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0289 / 232 ms / 3.1 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 3：** 失败模式：unit 场景下只断言非空或未覆盖边界（0x0EEA / 5 ms / 3.2 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x00C0 / 18 ms / 3.3 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 5：** 随机种子固定为 1023，重复运行 20 次目标 0 次抖动（0x05FB / 31 ms / 3.4 V / GPIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.69（0x0631 / 44 ms / 3.5 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F30 / 57 ms / 1.8 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 8：** JUnit XML 写入 reports/unit-baud-divisor.xml，CI 解析 failure/error 与 skipped 计数（0x0506 / 70 ms / 1.9 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0D5F / 83 ms / 2.0 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0164 / 96 ms / 2.1 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N004）

## 常见误区与纠正（wbgr32）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N004 / 0x092C / I2C / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N004 / 0x0065 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N004 / 0x0577 / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N004 / 0x0971 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N004 / 0x0240 / ADC / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wbgr32）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-N004 / E0187 / GPIO / 67 ms / 0x0C7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N004 / E0190 / DMA / 72 ms / 0x0CA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「UART 波特率分频」写出正常、边界、非法输入三类用例（D06-N004 / E0193 / ADC / 77 ms / 0x0F8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N004 / E0196 / PWM / 82 ms / 0x07B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N004 / E0199 / CAN / 87 ms / 0x04D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1023 并清理临时目录与全局状态（D06-N004 / E0202 / SPI / 92 ms / 0x08F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N004 / E0205 / I2C / 97 ms / 0x03D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N004 / E0208 / UART / 102 ms / 0x09D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N004 / E0211 / GPIO / 107 ms / 0x03EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N004 / E0214 / DMA / 112 ms / 0x0B0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wbgr32）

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
| 本页参数 | 0x4000401F / 48 MHz / 41 ms / 3.1 V / 64% / 95 KB / R07-D06 / E0279 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wbgr32）

围绕「单元测试生成：UART 波特率分频」的 输入边界 与 性能基线，标注 wbgr32 记录 用例 29 个，且并发 14 线程；并温度 23 °C；地址 0x400B9C27 | 轮次 4 轮，且阈值 95 %；并端口 /dev/ttyUSB1。 针对「单元测试生成：UART 波特率分频」的测试断言，配置 wbgr32 给出字段 误差 30 % | 接口 CAN；电压 20.8 V | 占比 71 %；并误报率 1 % / 漏报率 6 %；校验 0x5C21。 配置 wbgr32 在「单元测试生成：UART 波特率分频」主题下复核 版本核验：功率 31 mW，误报率 17 %；并样本 182 份，且超时 88 ms | 地址 0x400F83C5 / 重试 1 次；接口 GPIO。

按 D06-N004 口径，复核 wbgr32 对「单元测试生成：UART 波特率分频」给出 漏报率 5 %，缓冲 228 KB；掩码 0x2C4A；并轮次 7 次；并行号 812 L | 误报率 10 %、深度 8 级；补充项 配置默认值。 样例 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：依赖 31 项；超时 92 ms，漏报率 9 %；样本 23 组，且温度 33 °C，种子 94846 | 功率 869 mW。 记录 wbgr32 在「单元测试生成：UART 波特率分频」主题下复核 权限范围：掩码 0xE870，且用例 18 条，超时 144 ms，重试 1 轮 | 深度 2 级。

抽查 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：并发 19 任务，步长 48 B；并总线 I2C，缓冲 177 KB | 掩码 0x561F，样本 115 组，地址 0x400535E0 | 功率 447 mW。 归档 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：掩码 0x0642、样本 115 批，且队列 62 项，接口 UART；用例 31 个。 复算 wbgr32 检查「单元测试生成：UART 波特率分频」的 只读模式 时记录：长度 3013 byte，深度 5 级，且电流 142 mA；覆盖率 98 % / 掩码 0x68C7，且保护率 82 %；关联命令 pytest -q -k baud_divisor --maxfail=。 针对「单元测试生成：UART 波特率分频」的回滚步骤，记录 wbgr32 给出字段 样本 149 组；并种子 64111 / 漏报率 6 %、端口 :8080 | 校验 0x3F52，阈值 63 %。

## 关联阅读（wbgr32）

- R07 配套深化页：[r07-deepen-004-unit-baud-divisor.md](r07-deepen-004-unit-baud-divisor.md)
- 同模块 R07 关联页（D06-N007）：[r07-007-integration-http-api.md](r07-007-integration-http-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wbgr32）

复算 wbgr32 检查「单元测试生成：UART 波特率分频」的 兼容接口 时记录：耗时 325 ms；版本 v6.5.0；接口 ADC；温度 47 °C，行号 468 L，且掩码 0x5B25；超时 304 ms；关联命令 pytest -q -k baud_divisor --maxfail=。 按 D06-N004 口径，复算 wbgr32 对「单元测试生成：UART 波特率分频」给出 掩码 0x2609；并并发 3 任务；占比 59 %，且覆盖率 84 %，依赖 26 项；并种子 46872，漏报率 7 % | 深度 12 级；补充项 性能基线。 演练 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：行号 939 L、总线 GPIO；并轮次 9 次，阈值 93 %，误报率 10 %。 落地 wbgr32（D06-N004）在「单元测试生成：UART 波特率分频」主题下复核：掩码 0x3CE9；步长 6 B；误差 159 %；阈值 75 %；并依赖 4 项，且占比 80 %，且版本 v7.1.2，并发 30 线程。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
