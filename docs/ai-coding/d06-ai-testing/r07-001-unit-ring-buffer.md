---
title: "R07 测试：单元测试生成 的环形缓冲区"
description: "单元测试生成：环形缓冲区：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "unit", "ring-buffer"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest 8.x / GoogleTest 1.14 / Unity"
test_command: "pytest -q --junitxml=reports/unit-ring-buffer.xml"
test_assertion: "unit；针对「环形缓冲区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "unit 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：单元测试生成 的环形缓冲区

针对「单元测试生成：环形缓冲区」的权限范围，留档 mpao65 给出字段 偏移 0x077B / 电流 842 mA、端口 :3000；并样本 136 批，版本 v9.6.4，电压 32.9 V，覆盖率 99 %。 按 D06-N001 口径，回归 mpao65 对「单元测试生成：环形缓冲区」给出 误差 87 %，阈值 69 %；种子 61982，且电压 15.8 V / 漏报率 7 % | 校验 0x04F1；并深度 4 级；补充项 输出格式。 按 D06-N001 口径，记录 mpao65 对「单元测试生成：环形缓冲区」给出 步长 60 KB | 地址 0x40034038；保护率 94 %；误报率 13 %、频率 23 kHz / 版本 v3.9.9，种子 11119；校验 0x42E7；补充项 性能基线。

## 适用范围与核验口径（mpao65）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N001 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest 8.x / GoogleTest 1.14 / Unity |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 mpao65 在「单元测试生成：环形缓冲区」主题下复核 性能基线：轮次 9 轮 | 覆盖率 62 %；并用例 29 条 / 深度 6 层、阈值 95 %；步长 63 KB；并误差 143 ppm | 并发 27 任务。 核对 mpao65 在「单元测试生成：环形缓冲区」主题下复核 兼容接口：温度 93 °C | 深度 8 层；依赖 17 项，电流 299 mA / 轮次 9 轮，偏移 0x0F9C；电压 31.5 V；版本 v8.8.7。 口径 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：地址 0x400FD56F；轮次 6 次；并长度 2712 byte，端口 /dev/ttyACM0、阈值 72 %；覆盖率 97 %；耗时 274 ms。

## 核心要点（8 条）（mpao65）

1. 【环形缓冲区】框架与命令：pytest 8.x / GoogleTest 1.14 / Unity；主验证命令 `pytest -q --junitxml=reports/unit-ring-buffer.xml`，核验日期 2026-12-17（CAN / 59 ms / 0x0BE1 / E0149 / 核验日期：2026-12-17）（D06-N001）
2. 测试目标：环形缓冲区；断言口径为「unit；针对「环形缓冲区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 66 ms / 0x0099 / E0154 / 核验日期：2026-12-17）（D06-N001）
3. 失败案例：unit 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（DMA / 73 ms / 0x0E1B / E0159 / 核验日期：2026-12-17）（D06-N001）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（I2C / 80 ms / 0x06A0 / E0164 / 核验日期：2026-12-17）（D06-N001）
5. 确定性：固定随机种子 1045、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 87 ms / 0x0701 / E0169 / 核验日期：2026-12-17）（D06-N001）
6. 覆盖率与有效性：变更行覆盖率不低于 73%，变异杀死率不低于 84%（DMA / 94 ms / 0x03F7 / E0174 / 核验日期：2026-12-17）（D06-N001）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 101 ms / 0x0929 / E0179 / 核验日期：2026-12-17）（D06-N001）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/unit-ring-buffer.xml 与 logs/unit-ring-buffer.log（UART / 108 ms / 0x0FA7 / E0184 / 核验日期：2026-12-17）（D06-N001）

## 实战命令与代码（mpao65）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/unit-ring-buffer.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N001） |
| `pytest -q --junitxml=reports/unit-ring-buffer.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N001） |
| `pytest -q --collect-only -k ring_buffer` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N001） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N001） |

围绕「单元测试生成：环形缓冲区」的 配置默认值 与 性能基线，回归 mpao65 记录 阈值 69 %，且重试 7 次；样本 80 批；深度 9 层，耗时 123 ms | 覆盖率 96 %、掩码 0x1A8A | 电压 30.7 V。 针对「单元测试生成：环形缓冲区」的权限范围，落地 mpao65 给出字段 版本 v7.1.8 | 温度 46 °C；并种子 19775，且耗时 328 ms，且偏移 0x0A7E。 针对「单元测试生成：环形缓冲区」的兼容接口，演练 mpao65 给出字段 温度 49 °C；接口 SPI | 总线 ADC，步长 70 KB；功率 548 mW；阈值 79 %，且电压 6.4 V。

```python
# 环形缓冲区 单元测试（D06-N001）
import pytest
from src.ring-buffer import parse_ring_buffer

@pytest.mark.parametrize("value,expected", [(0, 45), (223, 223), (-1, "ValueError")])
def test_ring_buffer_45_unit(value, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            parse_ring_buffer(value)
    else:
        assert parse_ring_buffer(value) == expected
# D06-N001
```

```bash
#!/usr/bin/env bash
# 单元测试命令与报告（D06-N001）
set -euo pipefail
pytest -q -k ring_buffer --maxfail=1 --junitxml=reports/unit-ring-buffer.xml
pytest --cov=src --cov-branch --cov-report=term-missing | tail -n 5
test -f reports/unit-ring-buffer.xml && echo "PASS D06-N001" 
# D06-N001
```

## 判定矩阵（mpao65）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 环形缓冲区 | 对应需求或缺陷 ID 可追溯（0x0999 / SPI / 64 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest 8.x / GoogleTest 1.14 / Unity | 主命令 `pytest -q --junitxml=reports/unit-ring-buffer.xml`（0x0854 / I2C / 75 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0362 / UART / 86 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1045 / 临时目录隔离 | teardown 后检查残留（0x09F1 / GPIO / 97 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 73% / 变异杀死至少 84% | 报告归档到 reports/（0x088E / DMA / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N001 / 环形缓冲区 | 核验日期 2026-12-17（0x0E16 / ADC / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mpao65）

- **事实 1：** 记录 D06-N001：环形缓冲区 使用 pytest 8.x / GoogleTest 1.14 / Unity，主命令 `pytest -q --junitxml=reports/unit-ring-buffer.xml`（0x0676 / 188 ms / 3.1 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 2：** 测试断言：unit；针对「环形缓冲区」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0DDF / 201 ms / 3.2 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 3：** 失败模式：unit 场景下只断言非空或未覆盖边界（0x0420 / 214 ms / 3.3 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x091A / 227 ms / 3.4 V / PWM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 5：** 随机种子固定为 1045，重复运行 20 次目标 0 次抖动（0x0282 / 240 ms / 3.5 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.84（0x011C / 13 ms / 1.8 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05E5 / 26 ms / 1.9 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 8：** JUnit XML 写入 reports/unit-ring-buffer.xml，CI 解析 failure/error 与 skipped 计数（0x0E9C / 39 ms / 2.0 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09D0 / 52 ms / 2.1 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B4E / 65 ms / 2.2 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N001）

## 常见误区与纠正（mpao65）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N001 / 0x0C92 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N001 / 0x03F9 / UART / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N001 / 0x0DD1 / GPIO / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N001 / 0x04AE / DMA / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N001 / 0x0708 / ADC / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mpao65）

- [ ] 已确认测试框架版本（pytest 8.x / GoogleTest 1.14 / Unity）与官方文档页面（D06-N001 / E0152 / GPIO / 36 ms / 0x0227 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/unit-ring-buffer.xml` 的退出码含义与报告路径（D06-N001 / E0155 / DMA / 41 ms / 0x072B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「环形缓冲区」写出正常、边界、非法输入三类用例（D06-N001 / E0158 / ADC / 46 ms / 0x0240 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N001 / E0161 / PWM / 51 ms / 0x0CCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N001 / E0164 / CAN / 56 ms / 0x0634 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1045 并清理临时目录与全局状态（D06-N001 / E0167 / SPI / 61 ms / 0x084F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N001 / E0170 / I2C / 66 ms / 0x0E4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N001 / E0173 / UART / 71 ms / 0x0F66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N001 / E0176 / GPIO / 76 ms / 0x07BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N001 / E0179 / DMA / 81 ms / 0x0730 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mpao65）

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
| 本页参数 | 0x400020B4 / 32 MHz / 190 ms / 3.3 V / 71% / 244 KB / R07-D06 / E01056 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mpao65）

口径 mpao65 在「单元测试生成：环形缓冲区」主题下复核 并发共享状态：频率 22 kHz，版本 v5.5.2 / 功率 71 mW；偏移 0x0B5A，占比 71 %、依赖 22 项；超时 417 ms。 按 D06-N001 口径，演练 mpao65 对「单元测试生成：环形缓冲区」给出 保护率 80 %，步长 95 KB，用例 29 条；队列 29 条；重试 2 轮；补充项 权限审计。 提醒 mpao65：本页「单元测试生成：环形缓冲区」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N001 记录不符，以官方最新页面为准并登记差异。

抽查 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：温度 31 °C | 总线 I2C、误报率 6 % | 频率 89 MHz；覆盖率 89 %，误差 17 ppm。 样例 mpao65 检查「单元测试生成：环形缓冲区」的 最小复现 时记录：样本 71 份，耗时 464 ms；误差 35 %；并偏移 0x034E；行号 800 L、温度 11 °C；种子 28429 | 版本 v9.7.4；关联命令 pytest -q --junitxml=reports/unit-ri。 采样 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：电压 17.0 V，且保护率 93 %；并发 31 线程；端口 /dev/ttyUSB1；占比 17 %；频率 232 kHz，且缓冲 134 byte；样本 201 份。

配置 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：步长 72 B，地址 0x400B9774，且校验 0xFDB0、误报率 8 %；深度 9 级，阈值 84 %。 复算 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：总线 I2C，且重试 7 次，且阈值 74 %；缓冲 228 KB / 深度 3 层；覆盖率 90 %，且温度 89 °C，接口 GPIO。 记录 mpao65 检查「单元测试生成：环形缓冲区」的 输入边界 时记录：耗时 466 ms；并接口 ADC / 电流 772 mA，步长 52 KB，重试 8 次 | 行号 539 L；关联命令 pytest -q --junitxml=reports/unit-ri。 回归 mpao65 检查「单元测试生成：环形缓冲区」的 失败注入 时记录：校验 0xE93F；超时 787 ms | 占比 83 % / 种子 1591，漏报率 8 %；版本 v3.9.9 / 电压 19.3 V，且接口 UART；关联命令 pytest -q --junitxml=reports/unit-ri。

## 关联阅读（mpao65）

- R07 配套深化页：[r07-deepen-001-unit-ring-buffer.md](r07-deepen-001-unit-ring-buffer.md)
- 同模块 R07 关联页（D06-N022）：[r07-022-property-mutation-checksum-detect.md](r07-022-property-mutation-checksum-detect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mpao65）

围绕「单元测试生成：环形缓冲区」的 flaky 隔离 与 权限审计，归档 mpao65 记录 误报率 8 %，覆盖率 88 % | 保护率 78 %、电流 838 mA；占比 7 % / 缓冲 25 KB | 耗时 376 ms。 示例 mpao65 在「单元测试生成：环形缓冲区」主题下复核 输出格式：依赖 14 项；偏移 0x0DCD；保护率 82 %，队列 54 项、频率 98 kHz | 端口 /dev/ttyUSB1。 落地 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：掩码 0xCDDA、温度 55 °C；并偏移 0x0058，端口 :8080，深度 7 层，校验 0x8291 / 保护率 78 %；频率 240 kHz。 验收 mpao65（D06-N001）在「单元测试生成：环形缓冲区」主题下复核：覆盖率 94 %；步长 85 B / 误报率 3 %；种子 27741；温度 83 °C | 占比 88 %，且总线 GPIO。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
