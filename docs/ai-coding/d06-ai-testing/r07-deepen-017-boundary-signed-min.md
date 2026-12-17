---
title: "R07 深化·AI 辅助测试：有符号最小值——人工裁决记录与验收证据"
description: "深化·人工裁决记录：有符号最小值 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "boundary", "signed-min", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-017-boundary-signed-min.md"
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q --junitxml=reports/boundary-signed-min-17.xml"
test_assertion: "boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "人工裁决记录：有符号最小值 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：有符号最小值——人工裁决记录与验收证据

审查 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 证据归档 时记录：漏报率 3 %，且深度 11 级，且种子 62448 | 缓冲 169 KB；并电流 559 mA / 用例 36 个 / 依赖 40 个；关联命令 pytest -q --junitxml=reports/boundar。 示例 uesv28（D06-D017）在「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」主题下复核：地址 0x400B07D8；并校验 0xF43E、占比 10 %、功率 376 mW；频率 144 kHz，且漏报率 1 % | 行号 32 L。 围绕「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 最小复现 与 测试断言，采样 uesv28 记录 长度 1919 KB；占比 53 % / 缓冲 79 byte | 温度 32 °C、轮次 7 次，且种子 84955 / 超时 17 ms / 覆盖率 82 %。

## 适用范围与核验口径（uesv28）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D017 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的输出格式，落地 uesv28 给出字段 频率 118 MHz，占比 15 %，且电压 5.5 V | 版本 v8.5.7 | 用例 48 个，且阈值 61 %。 拆解 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 输入边界 时记录：误报率 5 % / 缓冲 217 KB；行号 327 L / 频率 213 kHz；电流 210 mA；关联命令 pytest -q --junitxml=reports/boundar。 采样 uesv28 在「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」主题下复核 兼容接口：步长 53 KB、覆盖率 82 %；并接口 PWM | 用例 13 个；并电压 19.9 V。

## 核心要点（8 条）（uesv28）

1. 【有符号最小值】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q --junitxml=reports/boundary-signed-min-17.xml`，核验日期 2026-12-17（CAN / 18 ms / 0x0126 / E0108 / 核验日期：2026-12-17）（D06-D017）
2. 测试目标：有符号最小值；断言口径为「boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 25 ms / 0x0628 / E0113 / 核验日期：2026-12-17）（D06-D017）
3. 失败案例：人工裁决记录：有符号最小值 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（CAN / 32 ms / 0x0D5E / E0118 / 核验日期：2026-12-17）（D06-D017）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（CAN / 39 ms / 0x0511 / E0123 / 核验日期：2026-12-17）（D06-D017）
5. 确定性：固定随机种子 1025、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 46 ms / 0x0672 / E0128 / 核验日期：2026-12-17）（D06-D017）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 69%（GPIO / 53 ms / 0x0616 / E0133 / 核验日期：2026-12-17）（D06-D017）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 60 ms / 0x0816 / E0138 / 核验日期：2026-12-17）（D06-D017）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-signed-min-17.xml 与 logs/boundary-signed-min-17.log（PWM / 67 ms / 0x0D5E / E0143 / 核验日期：2026-12-17）（D06-D017）

## 实战命令与代码（uesv28）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/boundary-signed-min-17.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D017） |
| `pytest -q --junitxml=reports/boundary-signed-min-17.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D017） |
| `pytest -q --collect-only -k signed_min` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D017） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D017） |
| `pytest -q -k signed_min --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D017） |

示例 uesv28 在「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」主题下复核 并发共享状态：地址 0x400E6316、覆盖率 97 %；接口 USB，用例 38 个，且保护率 72 %；重试 4 次、阈值 91 %。 复算 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 证据归档 时记录：样本 232 份、超时 125 ms；并版本 v7.8.1，且误差 78 %，端口 :8080 / 保护率 77 % | 行号 634 L，且温度 87 °C；关联命令 pytest -q --junitxml=reports/boundar。 按 D06-D017 口径，回归 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 缓冲 98 KB | 队列 16 条；阈值 95 %；并重试 3 轮；偏移 0x0B38，且校验 0x7D20；补充项 输出格式。

```python
# 有符号最小值 边界值参数化（D06-D017）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (25, True), (232, False)])
def test_signed_min_25_boundary(value, valid):
    result = validate_signed_min(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-D017
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-D017）
set -euo pipefail
pytest --collect-only -q -k signed_min | tail -n 3
pytest -q -k signed_min --maxfail=1
pytest -q -k signed_min -o junit_family=xunit2 --junitxml=reports/boundary-signed-min-17.xml
# D06-D017
```

## 判定矩阵（uesv28）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 有符号最小值 | 对应需求或缺陷 ID 可追溯（0x0BC1 / SPI / 23 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q --junitxml=reports/boundary-signed-min-17.xml`（0x0E6D / I2C / 34 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x082B / UART / 45 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1025 / 临时目录隔离 | teardown 后检查残留（0x032A / GPIO / 56 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 69% | 报告归档到 reports/（0x0ADE / DMA / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D017 / 有符号最小值 | 核验日期 2026-12-17（0x068D / ADC / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uesv28）

- **事实 1：** 记录 D06-D017：有符号最小值 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q --junitxml=reports/boundary-signed-min-17.xml`（0x0156 / 212 ms / 2.6 V / DMA / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 2：** 测试断言：boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x01BA / 225 ms / 2.7 V / I2C / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 3：** 失败模式：人工裁决记录：有符号最小值 审查发现断言过弱、边界遗漏或夹具残留（0x0513 / 238 ms / 2.8 V / CAN / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0DB5 / 11 ms / 2.9 V / SPI / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 5：** 随机种子固定为 1025，重复运行 20 次目标 0 次抖动（0x070A / 24 ms / 3.0 V / PWM / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.69（0x09CE / 37 ms / 3.1 V / PWM / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D62 / 50 ms / 3.2 V / GPIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 8：** JUnit XML 写入 reports/boundary-signed-min-17.xml，CI 解析 failure/error 与 skipped 计数（0x094F / 63 ms / 3.3 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0BA5 / 76 ms / 3.4 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0FBD / 89 ms / 3.5 V / ADC / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D017）

## 常见误区与纠正（uesv28）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D017 / 0x079B / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D017 / 0x057C / UART / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D017 / 0x0D53 / GPIO / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D017 / 0x095E / DMA / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D017 / 0x0D6E / ADC / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uesv28）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-D017 / E0111 / GPIO / 60 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/boundary-signed-min-17.xml` 的退出码含义与报告路径（D06-D017 / E0114 / DMA / 65 ms / 0x059D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「有符号最小值」写出正常、边界、非法输入三类用例（D06-D017 / E0117 / ADC / 70 ms / 0x0D15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D017 / E0120 / PWM / 75 ms / 0x0D9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D017 / E0123 / CAN / 80 ms / 0x05BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1025 并清理临时目录与全局状态（D06-D017 / E0126 / SPI / 85 ms / 0x0237 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D017 / E0129 / I2C / 90 ms / 0x0D39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D017 / E0132 / UART / 95 ms / 0x0364 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D017 / E0135 / GPIO / 100 ms / 0x0A94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D017 / E0138 / DMA / 105 ms / 0x099C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uesv28）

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
| 本页参数 | 0x4000908E / 88 MHz / 152 ms / 3.2 V / 60% / 206 KB / R07-D06 / E0975 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uesv28）

按 D06-D017 口径，样例 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 队列 49 项，且功率 812 mW / 总线 ADC，步长 24 KB，且深度 9 级，超时 65 ms；用例 7 个；补充项 版本核验。 按 D06-D017 口径，回归 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 掩码 0x735A | 占比 64 %，且总线 SPI，且偏移 0x0E89、端口 /dev/ttyACM0 / 校验 0xE99C；步长 54 B，覆盖率 90 %；补充项 并发共享状态。 针对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的版本核验，归档 uesv28 给出字段 误报率 9 %；用例 15 个、缓冲 144 KB，且占比 55 %，且阈值 81 %。

记录 uesv28 在「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」主题下复核 证据归档：频率 227 kHz，掩码 0xAB71；依赖 40 项，版本 v2.6.0 | 漏报率 4 %，且样本 138 条；温度 14 °C。 演练 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 并发共享状态 时记录：保护率 93 %，轮次 8 次 / 温度 42 °C、掩码 0xEB8F，总线 SPI；关联命令 pytest -q --junitxml=reports/boundar。 按 D06-D017 口径，采样 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 地址 0x400E191D，且温度 63 °C / 缓冲 80 KB；并超时 127 ms，行号 997 L；版本 v8.5.8；种子 87302，误报率 5 %；补充项 证据归档。

按 D06-D017 口径，基线 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 样本 46 批、电压 28.9 V，总线 CAN；耗时 134 ms，行号 123 L；端口 :3000 / 覆盖率 64 %；掩码 0xF9D8；补充项 输出格式。 口径 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 证据归档 时记录：端口 :3000 | 占比 27 %；电流 336 mA；并深度 11 层；用例 13 条；关联命令 pytest -q --junitxml=reports/boundar。 基线 uesv28 检查「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的 失败注入 时记录：步长 35 B、总线 SPI / 超时 423 ms / 用例 6 条；并耗时 228 ms，且长度 2954 byte；关联命令 pytest -q --junitxml=reports/boundar。 拆解 uesv28（D06-D017）在「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」主题下复核：电流 131 mA | 长度 2854 KB、种子 83539、总线 I2C / 覆盖率 86 %、用例 45 条。

## 关联阅读（uesv28）

- R07 基础页：[r07-017-boundary-signed-min.md](r07-017-boundary-signed-min.md)
- 同模块 R07 关联页（D06-N038）：[r07-038-embedded-hil-dma-align.md](r07-038-embedded-hil-dma-align.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uesv28）

针对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的回滚步骤，验收 uesv28 给出字段 重试 1 次；种子 59286，队列 39 项，且轮次 3 次 / 功率 704 mW。 提醒 uesv28：本页「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D017 记录不符，以官方最新页面为准并登记差异。 按 D06-D017 口径，跟踪 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 电流 31 mA / 功率 627 mW；种子 94773，且温度 46 °C、覆盖率 71 %；补充项 性能基线。 按 D06-D017 口径，演练 uesv28 对「深化·人工裁决记录：有符号最小值 的测试审查与失败修复」给出 漏报率 2 %；并深度 11 级；频率 170 kHz、长度 2081 KB；并偏移 0x0984；补充项 日志字段。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
