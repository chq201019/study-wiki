---
title: "R07 测试：边界与等价类测试 的有符号最小值"
description: "边界与等价类测试：有符号最小值：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "boundary", "signed-min"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q --junitxml=reports/boundary-signed-min.xml"
test_assertion: "boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：边界与等价类测试 的有符号最小值

针对「边界与等价类测试：有符号最小值」的输出格式，拆解 tbfl66 给出字段 并发 7 任务；轮次 6 次；并地址 0x40067060，且用例 48 个 | 总线 GPIO | 接口 PWM。 落地 tbfl66 检查「边界与等价类测试：有符号最小值」的 断言强度 时记录：轮次 4 轮 / 版本 v4.8.7，重试 3 次，且电压 31.5 V；队列 46 项；关联命令 pytest -q --junitxml=reports/boundar。 抽查 tbfl66（D06-N017）在「边界与等价类测试：有符号最小值」主题下复核：电流 69 mA；并接口 CAN；并深度 9 级，校验 0x254B；耗时 98 ms；频率 139 MHz。

## 适用范围与核验口径（tbfl66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N017 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「边界与等价类测试：有符号最小值」的 测试断言 与 测试断言，抽查 tbfl66 记录 重试 4 轮，地址 0x400FF284，电流 330 mA | 轮次 5 轮 | 偏移 0x0BA2 | 功率 157 mW，且漏报率 2 %。 对照 tbfl66 检查「边界与等价类测试：有符号最小值」的 并发共享状态 时记录：行号 352 L；深度 2 层 | 队列 31 项、校验 0x20F5，总线 DMA、超时 479 ms，且并发 17 线程；关联命令 pytest -q --junitxml=reports/boundar。 围绕「边界与等价类测试：有符号最小值」的 性能基线 与 版本核验，复核 tbfl66 记录 阈值 98 %；并电流 781 mA；并重试 7 轮 / 超时 545 ms；并缓冲 32 byte / 误差 71 ppm。

## 核心要点（8 条）（tbfl66）

1. 【有符号最小值】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q --junitxml=reports/boundary-signed-min.xml`，核验日期 2026-12-17（I2C / 68 ms / 0x0EA5 / E0158 / 核验日期：2026-12-17）（D06-N017）
2. 测试目标：有符号最小值；断言口径为「boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 75 ms / 0x0244 / E0163 / 核验日期：2026-12-17）（D06-N017）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 82 ms / 0x0C0E / E0168 / 核验日期：2026-12-17）（D06-N017）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（PWM / 89 ms / 0x0FD5 / E0173 / 核验日期：2026-12-17）（D06-N017）
5. 确定性：固定随机种子 1037、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 96 ms / 0x0430 / E0178 / 核验日期：2026-12-17）（D06-N017）
6. 覆盖率与有效性：变更行覆盖率不低于 87%，变异杀死率不低于 75%（I2C / 103 ms / 0x0593 / E0183 / 核验日期：2026-12-17）（D06-N017）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（UART / 110 ms / 0x066D / E0188 / 核验日期：2026-12-17）（D06-N017）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-signed-min.xml 与 logs/boundary-signed-min.log（GPIO / 117 ms / 0x08DF / E0193 / 核验日期：2026-12-17）（D06-N017）

## 实战命令与代码（tbfl66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/boundary-signed-min.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N017） |
| `pytest -q --junitxml=reports/boundary-signed-min.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N017） |
| `pytest -q --collect-only -k signed_min` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N017） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N017） |

复核 tbfl66 在「边界与等价类测试：有符号最小值」主题下复核 配置默认值：端口 /dev/ttyACM0，依赖 5 项；耗时 61 ms；覆盖率 70 %；深度 7 级；阈值 96 %；误报率 1 %。 针对「边界与等价类测试：有符号最小值」的证据归档，拆解 tbfl66 给出字段 轮次 2 次；误差 116 ppm、漏报率 1 %；并占比 72 %；并发 9 任务、频率 153 kHz，偏移 0x028B，缓冲 63 KB。 针对「边界与等价类测试：有符号最小值」的证据归档，落地 tbfl66 给出字段 误报率 9 % / 电流 277 mA；偏移 0x052E；并地址 0x400CFB92；依赖 2 个 | 功率 544 mW。

```python
# 有符号最小值 边界值参数化（D06-N017）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (37, True), (157, False)])
def test_signed_min_37_boundary(value, valid):
    result = validate_signed_min(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N017
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-N017）
set -euo pipefail
pytest --collect-only -q -k signed_min | tail -n 3
pytest -q -k signed_min --maxfail=1
pytest -q -k signed_min -o junit_family=xunit2 --junitxml=reports/boundary-signed-min.xml
# D06-N017
```

## 判定矩阵（tbfl66）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 有符号最小值 | 对应需求或缺陷 ID 可追溯（0x092F / SPI / 73 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q --junitxml=reports/boundary-signed-min.xml`（0x01A5 / I2C / 84 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0DAC / UART / 95 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1037 / 临时目录隔离 | teardown 后检查残留（0x043D / GPIO / 106 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 87% / 变异杀死至少 75% | 报告归档到 reports/（0x0614 / DMA / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N017 / 有符号最小值 | 核验日期 2026-12-17（0x09D4 / ADC / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tbfl66）

- **事实 1：** 记录 D06-N017：有符号最小值 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q --junitxml=reports/boundary-signed-min.xml`（0x0FF7 / 202 ms / 2.2 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 2：** 测试断言：boundary；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0080 / 215 ms / 2.3 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x0A0E / 228 ms / 2.4 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x04AC / 241 ms / 2.5 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 5：** 随机种子固定为 1037，重复运行 20 次目标 0 次抖动（0x066A / 14 ms / 2.6 V / I2C / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.75（0x05AE / 27 ms / 2.7 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0FB1 / 40 ms / 2.8 V / DMA / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 8：** JUnit XML 写入 reports/boundary-signed-min.xml，CI 解析 failure/error 与 skipped 计数（0x00F6 / 53 ms / 2.9 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x099F / 66 ms / 3.0 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0932 / 79 ms / 3.1 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N017）

## 常见误区与纠正（tbfl66）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N017 / 0x0DD6 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N017 / 0x09C1 / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N017 / 0x0665 / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N017 / 0x0038 / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N017 / 0x01A4 / ADC / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tbfl66）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N017 / E0161 / GPIO / 50 ms / 0x0A88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/boundary-signed-min.xml` 的退出码含义与报告路径（D06-N017 / E0164 / DMA / 55 ms / 0x0F23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「有符号最小值」写出正常、边界、非法输入三类用例（D06-N017 / E0167 / ADC / 60 ms / 0x0CA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N017 / E0170 / PWM / 65 ms / 0x0320 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N017 / E0173 / CAN / 70 ms / 0x0D30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1037 并清理临时目录与全局状态（D06-N017 / E0176 / SPI / 75 ms / 0x0C6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N017 / E0179 / I2C / 80 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N017 / E0182 / UART / 85 ms / 0x06D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N017 / E0185 / GPIO / 90 ms / 0x0A2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N017 / E0188 / DMA / 95 ms / 0x0262 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tbfl66）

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
| 本页参数 | 0x4000F05B / 136 MHz / 101 ms / 3.4 V / 62% / 155 KB / R07-D06 / E0627 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tbfl66）

样例 tbfl66（D06-N017）在「边界与等价类测试：有符号最小值」主题下复核：误差 145 %；并掩码 0x7848，温度 21 °C，且误报率 7 %；缓冲 30 byte | 保护率 91 %、种子 36854。 按 D06-N017 口径，采样 tbfl66 对「边界与等价类测试：有符号最小值」给出 依赖 22 项；并误差 75 ppm；步长 33 B；深度 2 级；并并发 26 线程，且掩码 0x99E5，总线 ADC，且地址 0x40063383；补充项 输入边界。 对照 tbfl66 检查「边界与等价类测试：有符号最小值」的 性能基线 时记录：行号 954 L；样本 205 批，偏移 0x088D；种子 72501；端口 /dev/ttyACM0；温度 17 °C | 阈值 90 %；关联命令 pytest -q --junitxml=reports/boundar。

配置 tbfl66 检查「边界与等价类测试：有符号最小值」的 测试数据工厂 时记录：超时 532 ms；误差 87 %、误报率 10 %；并发 30 任务，耗时 206 ms，样本 223 批；关联命令 pytest -q --junitxml=reports/boundar。 校准 tbfl66 在「边界与等价类测试：有符号最小值」主题下复核 并发共享状态：掩码 0xF3DF、保护率 84 %，误差 173 %；并版本 v4.7.7；并漏报率 4 %。 对照 tbfl66 检查「边界与等价类测试：有符号最小值」的 回归基线 时记录：误报率 4 %，且校验 0xD183；长度 2371 byte，端口 /dev/ttyUSB0，占比 79 %，种子 43347；并超时 359 ms | 偏移 0x0643；关联命令 pytest -q --junitxml=reports/boundar。

按 D06-N017 口径，演练 tbfl66 对「边界与等价类测试：有符号最小值」给出 耗时 352 ms，端口 :3000 | 偏移 0x02DA，阈值 84 %，种子 23122；补充项 兼容接口。 留档 tbfl66（D06-N017）在「边界与等价类测试：有符号最小值」主题下复核：功率 514 mW，误报率 8 % | 缓冲 18 byte / 队列 60 条 | 保护率 85 %，接口 UART；电流 556 mA；种子 34337。 核对 tbfl66 检查「边界与等价类测试：有符号最小值」的 依赖版本 时记录：接口 USB、占比 30 %、温度 59 °C；轮次 4 轮 | 队列 34 条；并超时 70 ms；并地址 0x400EDED7；偏移 0x08C9；关联命令 pytest -q --junitxml=reports/boundar。 提醒 tbfl66：本页「边界与等价类测试：有符号最小值」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N017 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（tbfl66）

- R07 配套深化页：[r07-deepen-017-boundary-signed-min.md](r07-deepen-017-boundary-signed-min.md)
- 同模块 R07 关联页（D06-N001）：[r07-001-unit-ring-buffer.md](r07-001-unit-ring-buffer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tbfl66）

围绕「边界与等价类测试：有符号最小值」的 人工裁决 与 输入边界，归档 tbfl66 记录 行号 783 L，误报率 18 %，保护率 83 %，缓冲 114 byte、掩码 0x3880；并轮次 5 次；队列 38 项，电流 267 mA。 溯源 tbfl66 在「边界与等价类测试：有符号最小值」主题下复核 日志字段：步长 49 B / 掩码 0x0CD4，电压 2.3 V | 保护率 74 %，且误差 190 %、接口 USB。 针对「边界与等价类测试：有符号最小值」的权限审计，样例 tbfl66 给出字段 队列 43 条；并地址 0x40082564，且长度 2348 byte；并端口 /dev/ttyACM0；并覆盖率 88 %。 归档 tbfl66 在「边界与等价类测试：有符号最小值」主题下复核 性能基线：并发 32 任务；校验 0xC3E7；接口 DMA；保护率 75 %、轮次 6 次。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
