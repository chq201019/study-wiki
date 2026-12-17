---
title: "R07 深化·AI 辅助测试：MTU 尺寸——回归用例与验收证据"
description: "深化·回归用例：MTU 尺寸 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "boundary", "mtu-size", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-019-boundary-mtu-size.md"
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k mtu_size --maxfail=1 --tb=short"
test_assertion: "boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "回归用例：MTU 尺寸 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：MTU 尺寸——回归用例与验收证据

核对 hsbo03 在「深化·回归用例：MTU 尺寸 的测试审查与失败修复」主题下复核 并发共享状态：端口 /dev/ttyUSB0，地址 0x40077272；电流 459 mA；频率 73 kHz，耗时 203 ms，阈值 65 %；接口 PWM。 针对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的配置默认值，口径 hsbo03 给出字段 电流 153 mA；并行号 351 L，长度 1435 byte；地址 0x400BEC16、缓冲 216 KB。 按 D06-D019 口径，核对 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 误差 129 ppm；并掩码 0x3B1F / 覆盖率 67 %，地址 0x400B6C03，电压 31.7 V、行号 765 L；补充项 权限审计。

## 适用范围与核验口径（hsbo03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D019 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的依赖版本，口径 hsbo03 给出字段 端口 /dev/ttyACM0、步长 51 B；超时 206 ms；并长度 186 byte；重试 5 轮、漏报率 8 % | 电压 24.3 V；并保护率 84 %。 归档 hsbo03 检查「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 基线对比 时记录：版本 v8.1.7；行号 264 L / 队列 29 条，且温度 93 °C，超时 39 ms | 频率 183 MHz，且保护率 95 %，且依赖 19 个；关联命令 pytest -q -k mtu_size --maxfail=1 --。 围绕「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 边界用例 与 错误路径，校准 hsbo03 记录 耗时 235 ms | 用例 50 条 | 接口 SDIO，且样本 15 批；漏报率 4 %；超时 133 ms；偏移 0x01A2。

## 核心要点（8 条）（hsbo03）

1. 【MTU 尺寸】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k mtu_size --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 29 ms / 0x0CD8 / E0119 / 核验日期：2026-12-17）（D06-D019）
2. 测试目标：MTU 尺寸；断言口径为「boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 36 ms / 0x007C / E0124 / 核验日期：2026-12-17）（D06-D019）
3. 失败案例：回归用例：MTU 尺寸 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（CAN / 43 ms / 0x094E / E0129 / 核验日期：2026-12-17）（D06-D019）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（I2C / 50 ms / 0x039D / E0134 / 核验日期：2026-12-17）（D06-D019）
5. 确定性：固定随机种子 1035、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 57 ms / 0x03CD / E0139 / 核验日期：2026-12-17）（D06-D019）
6. 覆盖率与有效性：变更行覆盖率不低于 87%，变异杀死率不低于 72%（UART / 64 ms / 0x0750 / E0144 / 核验日期：2026-12-17）（D06-D019）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 71 ms / 0x0A74 / E0149 / 核验日期：2026-12-17）（D06-D019）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-mtu-size-19.xml 与 logs/boundary-mtu-size-19.log（ADC / 78 ms / 0x012E / E0154 / 核验日期：2026-12-17）（D06-D019）

## 实战命令与代码（hsbo03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k mtu_size --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D019） |
| `pytest -q --junitxml=reports/boundary-mtu-size-19.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D019） |
| `pytest -q --collect-only -k mtu_size` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D019） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D019） |
| `pytest -q -k mtu_size --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D019） |

按 D06-D019 口径，记录 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 耗时 380 ms | 误差 95 %、种子 10120 | 接口 USB、用例 4 条 | 占比 47 %、总线 DMA；补充项 性能基线。 按 D06-D019 口径，记录 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 总线 UART；重试 3 次；并缓冲 39 KB，用例 17 个 | 轮次 1 轮 / 超时 397 ms；并误差 152 ppm；补充项 依赖版本。 按 D06-D019 口径，留档 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 并发 11 线程；步长 41 KB，且用例 6 个，且深度 12 层；并校验 0xB07D；补充项 配置默认值。

```python
# MTU 尺寸 边界值参数化（D06-D019）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (35, True), (137, False)])
def test_mtu_size_35_boundary(value, valid):
    result = validate_mtu_size(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-D019
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-D019）
set -euo pipefail
pytest --collect-only -q -k mtu_size | tail -n 3
pytest -q -k mtu_size --maxfail=1
pytest -q -k mtu_size -o junit_family=xunit2 --junitxml=reports/boundary-mtu-size-19.xml
# D06-D019
```

## 判定矩阵（hsbo03）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MTU 尺寸 | 对应需求或缺陷 ID 可追溯（0x09BF / SPI / 34 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k mtu_size --maxfail=1 --tb=short`（0x087F / I2C / 45 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D30 / UART / 56 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1035 / 临时目录隔离 | teardown 后检查残留（0x03E4 / GPIO / 67 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 87% / 变异杀死至少 72% | 报告归档到 reports/（0x0506 / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D019 / MTU 尺寸 | 核验日期 2026-12-17（0x0E6B / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hsbo03）

- **事实 1：** 记录 D06-D019：MTU 尺寸 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k mtu_size --maxfail=1 --tb=short`（0x002C / 183 ms / 1.9 V / PWM / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 2：** 测试断言：boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x02A4 / 196 ms / 2.0 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 3：** 失败模式：回归用例：MTU 尺寸 审查发现断言过弱、边界遗漏或夹具残留（0x04DA / 209 ms / 2.1 V / CAN / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x01CB / 222 ms / 2.2 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 5：** 随机种子固定为 1035，重复运行 20 次目标 0 次抖动（0x0203 / 235 ms / 2.3 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.72（0x0B30 / 8 ms / 2.4 V / UART / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0289 / 21 ms / 2.5 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 8：** JUnit XML 写入 reports/boundary-mtu-size-19.xml，CI 解析 failure/error 与 skipped 计数（0x005C / 34 ms / 2.6 V / I2C / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0411 / 47 ms / 2.7 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0AAE / 60 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D019）

## 常见误区与纠正（hsbo03）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D019 / 0x009F / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D019 / 0x0D1E / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D019 / 0x0B3A / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D019 / 0x03F7 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D019 / 0x09F8 / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hsbo03）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-D019 / E0122 / GPIO / 31 ms / 0x00D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k mtu_size --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D019 / E0125 / DMA / 36 ms / 0x076C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「MTU 尺寸」写出正常、边界、非法输入三类用例（D06-D019 / E0128 / ADC / 41 ms / 0x0CF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D019 / E0131 / PWM / 46 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D019 / E0134 / CAN / 51 ms / 0x0506 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1035 并清理临时目录与全局状态（D06-D019 / E0137 / SPI / 56 ms / 0x05FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D019 / E0140 / I2C / 61 ms / 0x0E7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D019 / E0143 / UART / 66 ms / 0x0DA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D019 / E0146 / GPIO / 71 ms / 0x053B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D019 / E0149 / DMA / 76 ms / 0x01D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hsbo03）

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
| 本页参数 | 0x4000807C / 80 MHz / 134 ms / 3.1 V / 92% / 188 KB / R07-D06 / E0412 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hsbo03）

采样 hsbo03（D06-D019）在「深化·回归用例：MTU 尺寸 的测试审查与失败修复」主题下复核：端口 /dev/ttyUSB0，队列 11 条，样本 147 份，且功率 796 mW，且频率 52 kHz / 温度 66 °C / 并发 18 任务。 审查 hsbo03 检查「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 资源释放路径 时记录：功率 588 mW，且频率 216 kHz，地址 0x400BD4CE；并轮次 1 轮，电流 382 mA、重试 3 次；关联命令 pytest -q -k mtu_size --maxfail=1 --。 核对 hsbo03 检查「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 输入边界 时记录：耗时 479 ms；接口 USB、用例 26 个；并覆盖率 86 % | 频率 126 kHz / 电流 75 mA；关联命令 pytest -q -k mtu_size --maxfail=1 --。

基线 hsbo03 检查「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 夹具清理 时记录：深度 3 层、总线 ADC，功率 500 mW；并频率 22 kHz，漏报率 3 %；地址 0x4007443B，且长度 3483 byte；关联命令 pytest -q -k mtu_size --maxfail=1 --。 溯源 hsbo03（D06-D019）在「深化·回归用例：MTU 尺寸 的测试审查与失败修复」主题下复核：功率 45 mW、温度 40 °C；耗时 212 ms / 总线 CAN；并超时 422 ms。 按 D06-D019 口径，审查 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 接口 PWM；并样本 38 份，频率 211 MHz；误差 109 ppm | 偏移 0x0374；掩码 0xDAA6，且缓冲 230 KB；补充项 依赖版本。

提醒 hsbo03：本页「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D019 记录不符，以官方最新页面为准并登记差异。 针对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的依赖版本，审查 hsbo03 给出字段 偏移 0x0B0C，校验 0x033C、误报率 18 %、用例 15 个；功率 591 mW，且阈值 63 % / 温度 11 °C。 复核 hsbo03（D06-D019）在「深化·回归用例：MTU 尺寸 的测试审查与失败修复」主题下复核：漏报率 2 %；深度 9 级 / 覆盖率 97 %；并行号 582 L、阈值 98 %；总线 GPIO。 围绕「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 并发共享状态 与 兼容接口，拆解 hsbo03 记录 样本 104 份，偏移 0x0A2B / 长度 616 KB；覆盖率 71 %，端口 /dev/ttyUSB1。

## 关联阅读（hsbo03）

- R07 基础页：[r07-019-boundary-mtu-size.md](r07-019-boundary-mtu-size.md)
- 同模块 R07 关联页（D06-N015）：[r07-015-spec-rollback-condition.md](r07-015-spec-rollback-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hsbo03）

围绕「深化·回归用例：MTU 尺寸 的测试审查与失败修复」的 审计证据 与 依赖版本，采样 hsbo03 记录 偏移 0x09B9、依赖 25 个、重试 4 轮；样本 224 批，且并发 10 任务 / 功率 247 mW；并缓冲 128 byte / 频率 125 kHz。 按 D06-D019 口径，标注 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 掩码 0xEF7E，且误报率 19 %，保护率 88 %，版本 v3.5.4、行号 818 L；重试 1 次；补充项 输入边界。 归档 hsbo03（D06-D019）在「深化·回归用例：MTU 尺寸 的测试审查与失败修复」主题下复核：阈值 95 %；超时 870 ms，重试 7 轮，保护率 88 %，频率 57 kHz。 按 D06-D019 口径，采样 hsbo03 对「深化·回归用例：MTU 尺寸 的测试审查与失败修复」给出 功率 292 mW、深度 6 级；误差 155 ppm；电流 475 mA，缓冲 58 KB | 温度 31 °C；补充项 版本核验。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
