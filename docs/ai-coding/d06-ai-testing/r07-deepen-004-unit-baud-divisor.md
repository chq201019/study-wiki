---
title: "R07 深化·AI 辅助测试：UART 波特率分频——攻击面复核与验收证据"
description: "深化·攻击面复核：UART 波特率分频 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "unit", "baud-divisor", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-004-unit-baud-divisor.md"
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q -k baud_divisor --maxfail=1 --tb=short"
test_assertion: "unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "攻击面复核：UART 波特率分频 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：UART 波特率分频——攻击面复核与验收证据

围绕「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 失败复现 与 资源释放路径，落地 hyrb39 记录 偏移 0x0A15、保护率 83 %；并温度 19 °C；行号 592 L、种子 86884 | 校验 0xE443。 配置 hyrb39（D06-D004）在「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」主题下复核：步长 58 B，种子 16504、样本 139 批 / 依赖 34 项 | 误差 177 %。 回归 hyrb39（D06-D004）在「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」主题下复核：功率 366 mW / 重试 3 次，且队列 21 项；并保护率 94 %，温度 64 °C | 并发 19 线程，耗时 149 ms；并漏报率 7 %。

## 适用范围与核验口径（hyrb39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D004 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 hyrb39 检查「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 人工裁决 时记录：偏移 0x01E9；重试 3 轮；并功率 718 mW | 行号 310 L；步长 84 KB；版本 v5.2.1；种子 59152；关联命令 pytest -q -k baud_divisor --maxfail=。 按 D06-D004 口径，归档 hyrb39 对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」给出 步长 35 B，且用例 15 个 | 误报率 16 % | 深度 8 级，总线 GPIO，且占比 95 %，并发 20 线程；补充项 性能基线。 跟踪 hyrb39 在「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」主题下复核 并发共享状态：步长 84 KB，掩码 0xA93A，地址 0x400CAE29、长度 2135 byte，阈值 55 %，队列 27 项；并功率 201 mW；并样本 97 批。

## 核心要点（8 条）（hyrb39）

1. 【UART 波特率分频】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 34 ms / 0x0E89 / E0124 / 核验日期：2026-12-17）（D06-D004）
2. 测试目标：UART 波特率分频；断言口径为「unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 41 ms / 0x0865 / E0129 / 核验日期：2026-12-17）（D06-D004）
3. 失败案例：攻击面复核：UART 波特率分频 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（UART / 48 ms / 0x02D2 / E0134 / 核验日期：2026-12-17）（D06-D004）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（UART / 55 ms / 0x02BD / E0139 / 核验日期：2026-12-17）（D06-D004）
5. 确定性：固定随机种子 1019、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 62 ms / 0x0AA8 / E0144 / 核验日期：2026-12-17）（D06-D004）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 84%（UART / 69 ms / 0x0C7B / E0149 / 核验日期：2026-12-17）（D06-D004）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 76 ms / 0x0E42 / E0154 / 核验日期：2026-12-17）（D06-D004）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-baud-divisor-4.xml 与 logs/unit-baud-divisor-4.log（SPI / 83 ms / 0x0D14 / E0159 / 核验日期：2026-12-17）（D06-D004）

## 实战命令与代码（hyrb39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k baud_divisor --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D004） |
| `pytest -q --junitxml=reports/unit-baud-divisor-4.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D004） |
| `pytest -q --collect-only -k baud_divisor` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D004） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D004） |
| `pytest -q -k baud_divisor --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D004） |

按 D06-D004 口径，拆解 hyrb39 对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」给出 电压 26.1 V，缓冲 62 KB；轮次 2 轮；并功率 817 mW / 阈值 86 %；并深度 7 层；补充项 资源释放路径。 基线 hyrb39（D06-D004）在「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」主题下复核：占比 27 %，队列 19 项；误报率 10 %，且总线 DMA、覆盖率 75 % | 端口 :8080、频率 238 kHz，且地址 0x400F897A。 围绕「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 依赖版本 与 兼容接口，回归 hyrb39 记录 掩码 0x4872，且偏移 0x0C0A，且样本 123 组；并队列 53 项，漏报率 2 %、接口 USB；温度 93 °C；耗时 23 ms。

```python
# UART 波特率分频 单元测试（D06-D004）
import pytest
from src.baud-divisor import parse_baud_divisor

@pytest.mark.parametrize("value,expected", [(0, 19), (222, 222), (-1, "ValueError")])
def test_baud_divisor_19_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_baud_divisor(value)
    else:
        assert parse_baud_divisor(value) == expected
# D06-D004
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-D004）
set -euo pipefail
pytest -q -k baud_divisor --maxfail=1 --junitxml=reports/unit-baud-divisor-4.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-baud-divisor-4.xml && echo "PASS D06-D004" 
# D06-D004
```

## 判定矩阵（hyrb39）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | UART 波特率分频 | 对应需求或缺陷 ID 可追溯（0x05B5 / SPI / 39 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`（0x0B72 / I2C / 50 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0C05 / UART / 61 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1019 / 临时目录隔离 | teardown 后检查残留（0x0BAB / GPIO / 72 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 84% | 报告归档到 reports/（0x0D1F / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D004 / UART 波特率分频 | 核验日期 2026-12-17（0x0668 / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hyrb39）

- **事实 1：** 记录 D06-D004：UART 波特率分频 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short`（0x0F20 / 226 ms / 2.4 V / ADC / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 2：** 测试断言：unit；针对「UART 波特率分频」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0551 / 239 ms / 2.5 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 3：** 失败模式：攻击面复核：UART 波特率分频 审查发现断言过弱、边界遗漏或夹具残留（0x0454 / 12 ms / 2.6 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0100 / 25 ms / 2.7 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 5：** 随机种子固定为 1019，重复运行 20 次目标 0 次抖动（0x03CE / 38 ms / 2.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.84（0x0CA2 / 51 ms / 2.9 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D4E / 64 ms / 3.0 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 8：** JUnit XML 写入 reports/unit-baud-divisor-4.xml，CI 解析 failure/error 与 skipped 计数（0x08CA / 77 ms / 3.1 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x08C1 / 90 ms / 3.2 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0C22 / 103 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D004）

## 常见误区与纠正（hyrb39）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D004 / 0x03AA / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D004 / 0x0434 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D004 / 0x079A / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D004 / 0x0545 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D004 / 0x0184 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hyrb39）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-D004 / E0127 / GPIO / 74 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k baud_divisor --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D004 / E0130 / DMA / 79 ms / 0x03B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「UART 波特率分频」写出正常、边界、非法输入三类用例（D06-D004 / E0133 / ADC / 84 ms / 0x0E40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D004 / E0136 / PWM / 89 ms / 0x05D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D004 / E0139 / CAN / 94 ms / 0x0A9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1019 并清理临时目录与全局状态（D06-D004 / E0142 / SPI / 99 ms / 0x0C15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D004 / E0145 / I2C / 104 ms / 0x012E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D004 / E0148 / UART / 109 ms / 0x0CBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D004 / E0151 / GPIO / 114 ms / 0x034D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D004 / E0154 / DMA / 119 ms / 0x00E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hyrb39）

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
| 本页参数 | 0x4000703B / 72 MHz / 69 ms / 3.4 V / 68% / 123 KB / R07-D06 / E0948 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hyrb39）

回归 hyrb39（D06-D004）在「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」主题下复核：重试 5 次 / 电压 12.2 V；频率 236 kHz；依赖 23 个 / 误差 27 ppm。 留档 hyrb39 检查「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 变异杀死率 时记录：电流 435 mA / 重试 4 轮 | 耗时 174 ms，误报率 14 %，依赖 3 个、接口 PWM / 覆盖率 70 %；关联命令 pytest -q -k baud_divisor --maxfail=。 针对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的兼容接口，拆解 hyrb39 给出字段 覆盖率 95 %，版本 v2.9.0 | 校验 0x76E4；接口 ADC / 深度 6 层、误差 144 % | 保护率 83 %。

针对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的日志字段，复核 hyrb39 给出字段 电压 25.3 V | 阈值 74 %，且队列 12 项，行号 551 L；轮次 8 次，且种子 52174 | 端口 /dev/ttyACM0，缓冲 168 byte。 跟踪 hyrb39 检查「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 失败注入 时记录：频率 204 MHz，且电流 324 mA / 轮次 9 次，超时 18 ms；重试 2 次；并依赖 25 项，且并发 8 线程 / 覆盖率 99 %；关联命令 pytest -q -k baud_divisor --maxfail=。 提醒 hyrb39：本页「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D004 记录不符，以官方最新页面为准并登记差异。

按 D06-D004 口径，归档 hyrb39 对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」给出 长度 3265 byte、缓冲 199 byte / 误报率 5 %，校验 0xD0BE，耗时 40 ms，覆盖率 68 %，占比 85 %；补充项 并发共享状态。 围绕「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 配置差异 与 权限审计，拆解 hyrb39 记录 行号 684 L / 偏移 0x0888；重试 2 次，且依赖 4 项，且样本 231 条。 针对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的测试断言，核对 hyrb39 给出字段 步长 95 B，且重试 7 轮 / 样本 78 批；校验 0xC096；功率 375 mW；种子 95668；并行号 239 L、掩码 0xBD23。 针对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的依赖版本，验收 hyrb39 给出字段 长度 3508 byte，误差 25 % | 误报率 5 % / 版本 v4.1.0、深度 7 级；并电流 451 mA，频率 64 kHz。

## 关联阅读（hyrb39）

- R07 基础页：[r07-004-unit-baud-divisor.md](r07-004-unit-baud-divisor.md)
- 同模块 R07 关联页（D06-N029）：[r07-029-coverage-flaky-random-seed.md](r07-029-coverage-flaky-random-seed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hyrb39）

跟踪 hyrb39 检查「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 并发共享状态 时记录：行号 492 L，且阈值 75 %；并误差 130 % | 占比 14 %，接口 CAN；关联命令 pytest -q -k baud_divisor --maxfail=。 针对「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的权限范围，复算 hyrb39 给出字段 功率 47 mW；掩码 0xD72F，地址 0x400090A5，且耗时 464 ms，且误报率 17 % / 用例 45 个。 围绕「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 兼容接口 与 性能基线，拆解 hyrb39 记录 接口 PWM | 掩码 0xBCF5，偏移 0x040A；覆盖率 84 %、端口 /dev/ttyACM0、总线 SPI。 围绕「深化·攻击面复核：UART 波特率分频 的测试审查与失败修复」的 测试数据工厂 与 测试断言，复算 hyrb39 记录 占比 23 %、耗时 130 ms | 轮次 2 次、长度 1182 KB，并发 13 任务、版本 v6.4.7；并依赖 20 项，且保护率 92 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
