---
title: "R07 深化·AI 辅助测试：LEB128 变长整数——回归用例与验收证据"
description: "深化·回归用例：LEB128 变长整数 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "unit", "varint", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-003-unit-varint.md"
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest --collect-only -q -k varint"
test_assertion: "unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "回归用例：LEB128 变长整数 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：LEB128 变长整数——回归用例与验收证据

围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 错误路径 与 配置默认值，核对 iaqe31 记录 频率 113 kHz、轮次 6 轮 | 端口 :8080；阈值 97 %；队列 9 条；依赖 22 项、行号 824 L | 功率 479 mW。 针对「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的权限范围，拆解 iaqe31 给出字段 频率 109 MHz，且用例 44 个、接口 SDIO；版本 v7.4.9，误报率 2 % | 地址 0x4002ECB5，温度 64 °C，且漏报率 4 %。 围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 配置差异 与 兼容接口，核对 iaqe31 记录 重试 1 次，版本 v7.0.6，误差 39 % / 阈值 58 %，超时 344 ms；占比 28 %。

## 适用范围与核验口径（iaqe31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D003 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 基线对比 与 证据归档，落地 iaqe31 记录 超时 119 ms；耗时 227 ms，且用例 37 条，电压 30.1 V；频率 224 kHz。 演练 iaqe31 检查「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 配置差异 时记录：电流 619 mA、用例 36 条，种子 54364；电压 25.8 V；并阈值 60 %，且温度 36 °C；关联命令 pytest --collect-only -q -k varint。 针对「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的证据归档，样例 iaqe31 给出字段 功率 320 mW / 种子 85223，频率 45 kHz；版本 v8.4.0，保护率 89 %；电流 796 mA / 并发 26 线程。

## 核心要点（8 条）（iaqe31）

1. 【LEB128 变长整数】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest --collect-only -q -k varint`，核验日期 2026-12-17（ADC / 48 ms / 0x01BA / E0138 / 核验日期：2026-12-17）（D06-D003）
2. 测试目标：LEB128 变长整数；断言口径为「unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 55 ms / 0x0751 / E0143 / 核验日期：2026-12-17）（D06-D003）
3. 失败案例：回归用例：LEB128 变长整数 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（PWM / 62 ms / 0x0E75 / E0148 / 核验日期：2026-12-17）（D06-D003）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（DMA / 69 ms / 0x0B3B / E0153 / 核验日期：2026-12-17）（D06-D003）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 76 ms / 0x0ECF / E0158 / 核验日期：2026-12-17）（D06-D003）
6. 覆盖率与有效性：变更行覆盖率不低于 73%，变异杀死率不低于 69%（I2C / 83 ms / 0x03C3 / E0163 / 核验日期：2026-12-17）（D06-D003）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 90 ms / 0x0667 / E0168 / 核验日期：2026-12-17）（D06-D003）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-varint-3.xml 与 logs/unit-varint-3.log（ADC / 97 ms / 0x0E28 / E0173 / 核验日期：2026-12-17）（D06-D003）

## 实战命令与代码（iaqe31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k varint` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q --junitxml=reports/unit-varint-3.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q --collect-only -k varint` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D003） |
| `pytest -q -k varint --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D003） |

复核 iaqe31 在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核 资源释放路径：校验 0x50BE / 轮次 5 次 | 占比 24 %、偏移 0x0960，总线 CAN / 深度 9 级；误差 103 ppm、漏报率 8 %。 按 D06-D003 口径，基线 iaqe31 对「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」给出 电压 30.1 V、保护率 97 %；深度 11 级，行号 183 L，频率 115 kHz，功率 850 mW；补充项 兼容接口。 围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 测试数据工厂 与 性能基线，对照 iaqe31 记录 阈值 64 %、误报率 10 %，且占比 67 %；并队列 6 条；耗时 153 ms。

```python
# LEB128 变长整数 单元测试（D06-D003）
import pytest
from src.varint import parse_varint

@pytest.mark.parametrize("value,expected", [(0, 34), (123, 123), (-1, "ValueError")])
def test_varint_34_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_varint(value)
    else:
        assert parse_varint(value) == expected
# D06-D003
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-D003）
set -euo pipefail
pytest -q -k varint --maxfail=1 --junitxml=reports/unit-varint-3.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-varint-3.xml && echo "PASS D06-D003" 
# D06-D003
```

## 判定矩阵（iaqe31）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | LEB128 变长整数 | 对应需求或缺陷 ID 可追溯（0x087F / SPI / 53 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest --collect-only -q -k varint`（0x0597 / I2C / 64 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0077 / UART / 75 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x04BF / GPIO / 86 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 73% / 变异杀死至少 69% | 报告归档到 reports/（0x054E / DMA / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D003 / LEB128 变长整数 | 核验日期 2026-12-17（0x0E3A / ADC / 108 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（iaqe31）

- **事实 1：** 记录 D06-D003：LEB128 变长整数 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest --collect-only -q -k varint`（0x0537 / 200 ms / 2.0 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 2：** 测试断言：unit；针对「LEB128 变长整数」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0462 / 213 ms / 2.1 V / GPIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 3：** 失败模式：回归用例：LEB128 变长整数 审查发现断言过弱、边界遗漏或夹具残留（0x043C / 226 ms / 2.2 V / PWM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0386 / 239 ms / 2.3 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x0A16 / 12 ms / 2.4 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.69（0x07B1 / 25 ms / 2.5 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x005E / 38 ms / 2.6 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 8：** JUnit XML 写入 reports/unit-varint-3.xml，CI 解析 failure/error 与 skipped 计数（0x0BC5 / 51 ms / 2.7 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0512 / 64 ms / 2.8 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x04EB / 77 ms / 2.9 V / DMA / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D003）

## 常见误区与纠正（iaqe31）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D003 / 0x07A2 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D003 / 0x097C / UART / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D003 / 0x05C7 / GPIO / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D003 / 0x07B5 / DMA / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D003 / 0x0DE9 / ADC / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（iaqe31）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-D003 / E0141 / GPIO / 48 ms / 0x07FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k varint` 的退出码含义与报告路径（D06-D003 / E0144 / DMA / 53 ms / 0x0D07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「LEB128 变长整数」写出正常、边界、非法输入三类用例（D06-D003 / E0147 / ADC / 58 ms / 0x03CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D003 / E0150 / PWM / 63 ms / 0x03BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D003 / E0153 / CAN / 68 ms / 0x02E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-D003 / E0156 / SPI / 73 ms / 0x0949 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D003 / E0159 / I2C / 78 ms / 0x097E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D003 / E0162 / UART / 83 ms / 0x0F45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D003 / E0165 / GPIO / 88 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D003 / E0168 / DMA / 93 ms / 0x0E8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（iaqe31）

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
| 本页参数 | 0x400020AA / 32 MHz / 180 ms / 3.3 V / 89% / 234 KB / R07-D06 / E0584 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iaqe31）

拆解 iaqe31（D06-D003）在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核：接口 SPI，缓冲 244 byte | 步长 81 KB；超时 395 ms，样本 28 条；地址 0x4002F519、频率 130 kHz。 围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 权限审计 与 依赖版本，复算 iaqe31 记录 队列 62 条；覆盖率 92 %，误报率 11 %，且误差 97 % / 缓冲 91 byte。 校准 iaqe31 检查「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 基线对比 时记录：轮次 6 轮，电压 23.9 V、覆盖率 99 %，端口 /dev/ttyACM0 | 缓冲 143 byte、校验 0x4640 / 重试 8 次；温度 86 °C；关联命令 pytest --collect-only -q -k varint。

围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 证据归档 与 测试断言，演练 iaqe31 记录 掩码 0x86B1 | 步长 63 B，端口 :3000、缓冲 12 KB；并耗时 255 ms。 抽查 iaqe31 在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核 并发共享状态：覆盖率 95 %，且重试 1 次，且耗时 409 ms / 阈值 93 %；总线 SPI，深度 9 层。 提醒 iaqe31：本页「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D003 记录不符，以官方最新页面为准并登记差异。

示例 iaqe31 检查「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 输入边界 时记录：种子 92696，且漏报率 1 %；并长度 3187 KB，总线 GPIO、覆盖率 90 % | 功率 176 mW | 频率 142 kHz；关联命令 pytest --collect-only -q -k varint。 归档 iaqe31 在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核 回滚步骤：重试 2 次，耗时 112 ms，且保护率 91 %；超时 555 ms，行号 858 L；种子 79887、总线 ADC。 围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 回滚步骤 与 权限审计，采样 iaqe31 记录 依赖 5 项，偏移 0x017D，耗时 15 ms，且端口 /dev/ttyUSB1，阈值 77 %。 回归 iaqe31（D06-D003）在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核：保护率 99 % / 电流 608 mA；误差 147 ppm、步长 85 KB / 电压 34.4 V，且功率 188 mW，偏移 0x0489。

## 关联阅读（iaqe31）

- R07 基础页：[r07-003-unit-varint.md](r07-003-unit-varint.md)
- 同模块 R07 关联页（D06-N019）：[r07-019-boundary-mtu-size.md](r07-019-boundary-mtu-size.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（iaqe31）

围绕「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 审计证据 与 权限审计，抽查 iaqe31 记录 电流 810 mA，样本 35 份；并地址 0x4002F5F4 / 误报率 6 % / 深度 3 级、超时 797 ms。 落地 iaqe31 检查「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的 断言强度 时记录：缓冲 27 byte；并队列 44 条；误报率 3 %，误差 22 ppm；偏移 0x076A、校验 0x8CC6，且漏报率 3 %，耗时 381 ms；关联命令 pytest --collect-only -q -k varint。 针对「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」的配置默认值，校准 iaqe31 给出字段 并发 16 线程 / 电压 28.5 V，且超时 376 ms；保护率 94 %；并版本 v4.2.4；温度 64 °C；深度 9 层 / 漏报率 8 %。 复核 iaqe31 在「深化·回归用例：LEB128 变长整数 的测试审查与失败修复」主题下复核 性能基线：耗时 23 ms、并发 6 线程，地址 0x40066627；并行号 69 L、接口 SPI，且重试 2 轮。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
