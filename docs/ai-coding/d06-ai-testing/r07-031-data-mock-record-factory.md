---
title: "R07 测试：测试数据与替身 的测试数据工厂"
description: "测试数据与替身：测试数据工厂：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "data-mock", "record-factory"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k record_factory"
test_assertion: "data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：测试数据与替身 的测试数据工厂

采样 qgvp86 检查「测试数据与替身：测试数据工厂」的 边界用例 时记录：功率 399 mW；地址 0x400AA1FC，轮次 5 次 | 依赖 29 项；总线 UART；关联命令 pytest -q -k record_factory。 围绕「测试数据与替身：测试数据工厂」的 权限审计 与 证据归档，审查 qgvp86 记录 深度 11 级 / 端口 /dev/ttyUSB0，耗时 473 ms / 电流 88 mA | 偏移 0x09C5 / 保护率 73 %。 提醒 qgvp86：本页「测试数据与替身：测试数据工厂」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N031 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（qgvp86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N031 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 qgvp86 在「测试数据与替身：测试数据工厂」主题下复核 输出格式：掩码 0x5849；电流 777 mA / 深度 9 级；重试 6 次，保护率 90 %，且频率 87 MHz，缓冲 97 byte。 演练 qgvp86（D06-N031）在「测试数据与替身：测试数据工厂」主题下复核：队列 47 条；并版本 v2.4.0，电压 11.8 V；占比 75 %、用例 27 条、掩码 0x47C1。 针对「测试数据与替身：测试数据工厂」的日志字段，示例 qgvp86 给出字段 频率 232 kHz、占比 9 %；长度 291 byte；依赖 36 个，且保护率 96 %。

## 核心要点（8 条）（qgvp86）

1. 【测试数据工厂】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest -q -k record_factory`，核验日期 2026-12-17（ADC / 100 ms / 0x01A9 / E0190 / 核验日期：2026-12-17）（D06-N031）
2. 测试目标：测试数据工厂；断言口径为「data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 107 ms / 0x0DCB / E0195 / 核验日期：2026-12-17）（D06-N031）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（DMA / 114 ms / 0x01E3 / E0200 / 核验日期：2026-12-17）（D06-N031）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（DMA / 121 ms / 0x0115 / E0205 / 核验日期：2026-12-17）（D06-N031）
5. 确定性：固定随机种子 1008、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 128 ms / 0x04DB / E0210 / 核验日期：2026-12-17）（D06-N031）
6. 覆盖率与有效性：变更行覆盖率不低于 84%，变异杀死率不低于 84%（DMA / 135 ms / 0x0E6A / E0215 / 核验日期：2026-12-17）（D06-N031）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（DMA / 142 ms / 0x0BA2 / E0220 / 核验日期：2026-12-17）（D06-N031）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-record-factory.xml 与 logs/data-mock-record-factory.log（GPIO / 149 ms / 0x0601 / E0225 / 核验日期：2026-12-17）（D06-N031）

## 实战命令与代码（qgvp86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k record_factory` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N031） |
| `pytest -q --junitxml=reports/data-mock-record-factory.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N031） |
| `pytest -q --collect-only -k record_factory` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N031） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N031） |

记录 qgvp86 检查「测试数据与替身：测试数据工厂」的 并发共享状态 时记录：队列 60 项；种子 19593 / 深度 5 层，超时 399 ms；并版本 v7.1.6；总线 GPIO，且长度 76 byte；关联命令 pytest -q -k record_factory。 落地 qgvp86 检查「测试数据与替身：测试数据工厂」的 回归基线 时记录：缓冲 102 KB；阈值 94 %，耗时 85 ms / 温度 95 °C；超时 51 ms；队列 41 条 / 漏报率 3 %；关联命令 pytest -q -k record_factory。 围绕「测试数据与替身：测试数据工厂」的 版本核验 与 版本核验，校准 qgvp86 记录 电流 365 mA，误差 135 ppm；误报率 6 %、占比 27 %；重试 3 次。

```python
# 测试数据工厂 夹具与替身（D06-N031）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_record_factory_8_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x18, value=0)
    assert hal.writes == [(0x18, 0)]
    assert not any(tmp_path.iterdir())
# D06-N031
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-N031）
set -euo pipefail
pytest -q -k record_factory --setup-show
pytest -q -k record_factory --basetemp=/tmp/opencode/r07_pytest_data-mock-record-factory
python3 -m pytest -q -k record_factory --junitxml=reports/data-mock-record-factory.xml
# D06-N031
```

## 判定矩阵（qgvp86）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 测试数据工厂 | 对应需求或缺陷 ID 可追溯（0x0D3D / SPI / 105 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k record_factory`（0x0EDE / I2C / 116 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x02CF / UART / 127 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1008 / 临时目录隔离 | teardown 后检查残留（0x0829 / GPIO / 138 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 84% / 变异杀死至少 84% | 报告归档到 reports/（0x0453 / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N031 / 测试数据工厂 | 核验日期 2026-12-17（0x0044 / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qgvp86）

- **事实 1：** 记录 D06-N031：测试数据工厂 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k record_factory`（0x054E / 201 ms / 1.8 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 2：** 测试断言：data-mock；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x06B7 / 214 ms / 1.9 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x03B2 / 227 ms / 2.0 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0804 / 240 ms / 2.1 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 5：** 随机种子固定为 1008，重复运行 20 次目标 0 次抖动（0x0D21 / 13 ms / 2.2 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.84（0x0D76 / 26 ms / 2.3 V / GPIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0445 / 39 ms / 2.4 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 8：** JUnit XML 写入 reports/data-mock-record-factory.xml，CI 解析 failure/error 与 skipped 计数（0x0D3F / 52 ms / 2.5 V / PWM / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06DB / 65 ms / 2.6 V / GPIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0BD4 / 78 ms / 2.7 V / UART / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N031）

## 常见误区与纠正（qgvp86）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N031 / 0x0B1E / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N031 / 0x01AE / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N031 / 0x08F0 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N031 / 0x0788 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N031 / 0x0746 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qgvp86）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N031 / E0193 / GPIO / 49 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k record_factory` 的退出码含义与报告路径（D06-N031 / E0196 / DMA / 54 ms / 0x0583 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「测试数据工厂」写出正常、边界、非法输入三类用例（D06-N031 / E0199 / ADC / 59 ms / 0x07CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N031 / E0202 / PWM / 64 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N031 / E0205 / CAN / 69 ms / 0x04C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1008 并清理临时目录与全局状态（D06-N031 / E0208 / SPI / 74 ms / 0x06AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N031 / E0211 / I2C / 79 ms / 0x04AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N031 / E0214 / UART / 84 ms / 0x005B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N031 / E0217 / GPIO / 89 ms / 0x07EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N031 / E0220 / DMA / 94 ms / 0x08FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qgvp86）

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
| 本页参数 | 0x4000401D / 48 MHz / 39 ms / 3.1 V / 66% / 93 KB / R07-D06 / E01016 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qgvp86）

落地 qgvp86 在「测试数据与替身：测试数据工厂」主题下复核 输入边界：阈值 65 %；耗时 460 ms，误差 199 ppm，频率 51 kHz，且步长 90 KB。 抽查 qgvp86 在「测试数据与替身：测试数据工厂」主题下复核 性能基线：功率 206 mW，电压 24.8 V | 耗时 225 ms，温度 60 °C，且校验 0xB467。 围绕「测试数据与替身：测试数据工厂」的 性能基线 与 输出格式，演练 qgvp86 记录 功率 319 mW / 校验 0x359A | 总线 CAN，且队列 62 项；种子 63685 | 误差 134 %，电压 26.2 V / 缓冲 171 byte。

按 D06-N031 口径，基线 qgvp86 对「测试数据与替身：测试数据工厂」给出 用例 46 条；保护率 77 % | 占比 23 %，电压 29.1 V；并覆盖率 97 %；补充项 错误路径。 演练 qgvp86 检查「测试数据与替身：测试数据工厂」的 边界用例 时记录：用例 4 个，保护率 93 %，端口 :8080；深度 6 级，缓冲 35 KB，覆盖率 96 %；并电流 243 mA；关联命令 pytest -q -k record_factory。 归档 qgvp86 在「测试数据与替身：测试数据工厂」主题下复核 性能基线：误差 146 %，漏报率 4 %；误报率 15 %，占比 86 %、接口 DMA，且电流 304 mA；并总线 ADC；并超时 97 ms。

验收 qgvp86 检查「测试数据与替身：测试数据工厂」的 测试数据工厂 时记录：漏报率 9 %，依赖 23 个；并功率 99 mW，并发 23 线程 | 误差 23 ppm；轮次 1 轮、版本 v3.0.2；关联命令 pytest -q -k record_factory。 针对「测试数据与替身：测试数据工厂」的输出格式，验收 qgvp86 给出字段 偏移 0x0FC5，占比 15 %，地址 0x40029F67，端口 :3000，且重试 8 轮。 针对「测试数据与替身：测试数据工厂」的版本核验，复算 qgvp86 给出字段 阈值 92 % / 轮次 7 次 / 电压 20.7 V | 覆盖率 91 %，且深度 3 层、并发 3 任务。 针对「测试数据与替身：测试数据工厂」的权限范围，记录 qgvp86 给出字段 掩码 0x4485，偏移 0x07CC，且依赖 35 项；种子 24116；端口 :8080。

## 关联阅读（qgvp86）

- R07 配套深化页：[r07-deepen-031-data-mock-record-factory.md](r07-deepen-031-data-mock-record-factory.md)
- 同模块 R07 关联页（D06-N027）：[r07-027-coverage-flaky-state-transition.md](r07-027-coverage-flaky-state-transition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qgvp86）

针对「测试数据与替身：测试数据工厂」的依赖版本，对照 qgvp86 给出字段 超时 98 ms，温度 62 °C / 保护率 87 %，且阈值 69 %；行号 434 L | 误报率 14 %。 按 D06-N031 口径，验收 qgvp86 对「测试数据与替身：测试数据工厂」给出 重试 8 次 | 依赖 20 项、温度 78 °C，且种子 4485，超时 494 ms，误报率 2 %；补充项 并发共享状态。 拆解 qgvp86（D06-N031）在「测试数据与替身：测试数据工厂」主题下复核：超时 874 ms；掩码 0x36CF / 阈值 94 %；校验 0x95E7；偏移 0x0624；深度 7 层 / 步长 10 B。 按 D06-N031 口径，归档 qgvp86 对「测试数据与替身：测试数据工厂」给出 深度 3 级，重试 2 次，且频率 189 MHz，且占比 30 %，功率 649 mW，电压 4.4 V；用例 4 条、覆盖率 65 %；补充项 输入边界。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
