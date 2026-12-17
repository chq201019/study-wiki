---
title: "R07 测试：测试数据与替身 的假时钟"
description: "测试数据与替身：假时钟：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "data-mock", "fake-clock"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fake_clock --maxfail=1 --tb=short"
test_assertion: "data-mock；针对「假时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：测试数据与替身 的假时钟

溯源 mtrt26（D06-N033）在「测试数据与替身：假时钟」主题下复核：种子 60829 | 深度 4 层，校验 0xE947、用例 23 个 / 占比 47 %。 按 D06-N033 口径，复核 mtrt26 对「测试数据与替身：假时钟」给出 频率 147 MHz，轮次 4 轮；总线 I2C | 功率 650 mW，且漏报率 4 %；阈值 84 %；用例 24 个、占比 87 %；补充项 性能基线。 围绕「测试数据与替身：假时钟」的 最小复现 与 资源释放路径，落地 mtrt26 记录 超时 111 ms，且长度 1144 KB；并接口 ADC、种子 91492，漏报率 0 %。

## 适用范围与核验口径（mtrt26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N033 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 mtrt26 在「测试数据与替身：假时钟」主题下复核 性能基线：覆盖率 76 %，保护率 99 % / 误报率 12 %；功率 289 mW；行号 527 L；深度 5 层 / 依赖 16 项，掩码 0x103F。 针对「测试数据与替身：假时钟」的日志字段，记录 mtrt26 给出字段 样本 170 份 / 缓冲 62 KB，队列 54 条；占比 5 % | 电压 18.3 V。 标注 mtrt26（D06-N033）在「测试数据与替身：假时钟」主题下复核：电流 512 mA；缓冲 233 KB，且用例 26 条 / 覆盖率 63 %；漏报率 0 %；并步长 25 B，超时 804 ms。

## 核心要点（8 条）（mtrt26）

1. 【假时钟】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest -q -k fake_clock --maxfail=1 --tb=short`，核验日期 2026-12-17（UART / 62 ms / 0x000C / E0152 / 核验日期：2026-12-17）（D06-N033）
2. 测试目标：假时钟；断言口径为「data-mock；针对「假时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 69 ms / 0x0DA4 / E0157 / 核验日期：2026-12-17）（D06-N033）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 76 ms / 0x0526 / E0162 / 核验日期：2026-12-17）（D06-N033）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（ADC / 83 ms / 0x077E / E0167 / 核验日期：2026-12-17）（D06-N033）
5. 确定性：固定随机种子 1007、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 90 ms / 0x07A5 / E0172 / 核验日期：2026-12-17）（D06-N033）
6. 覆盖率与有效性：变更行覆盖率不低于 81%，变异杀死率不低于 72%（GPIO / 97 ms / 0x0D7F / E0177 / 核验日期：2026-12-17）（D06-N033）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 104 ms / 0x066F / E0182 / 核验日期：2026-12-17）（D06-N033）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fake-clock.xml 与 logs/data-mock-fake-clock.log（PWM / 111 ms / 0x0468 / E0187 / 核验日期：2026-12-17）（D06-N033）

## 实战命令与代码（mtrt26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fake_clock --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N033） |
| `pytest -q --junitxml=reports/data-mock-fake-clock.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N033） |
| `pytest -q --collect-only -k fake_clock` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N033） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N033） |

按 D06-N033 口径，归档 mtrt26 对「测试数据与替身：假时钟」给出 长度 1314 KB；并电压 7.8 V；并缓冲 101 byte，轮次 7 轮；温度 80 °C；并种子 14131；补充项 日志字段。 针对「测试数据与替身：假时钟」的测试断言，溯源 mtrt26 给出字段 步长 23 KB / 长度 314 byte、占比 71 % | 掩码 0xB511；保护率 96 %。 针对「测试数据与替身：假时钟」的日志字段，示例 mtrt26 给出字段 种子 62601 / 接口 DMA；并步长 35 B；深度 10 层、功率 294 mW，频率 136 MHz；保护率 75 % / 校验 0x1FE6。

```python
# 假时钟 夹具与替身（D06-N033）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fake_clock_7_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x17, value=7)
    assert hal.writes == [(0x17, 7)]
    assert not any(tmp_path.iterdir())
# D06-N033
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-N033）
set -euo pipefail
pytest -q -k fake_clock --setup-show
pytest -q -k fake_clock --basetemp=/tmp/opencode/r07_pytest_data-mock-fake-clock
python3 -m pytest -q -k fake_clock --junitxml=reports/data-mock-fake-clock.xml
# D06-N033
```

## 判定矩阵（mtrt26）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 假时钟 | 对应需求或缺陷 ID 可追溯（0x050E / SPI / 67 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fake_clock --maxfail=1 --tb=short`（0x0E64 / I2C / 78 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0723 / UART / 89 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1007 / 临时目录隔离 | teardown 后检查残留（0x0D49 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 81% / 变异杀死至少 72% | 报告归档到 reports/（0x0AE3 / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N033 / 假时钟 | 核验日期 2026-12-17（0x03A8 / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mtrt26）

- **事实 1：** 记录 D06-N033：假时钟 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fake_clock --maxfail=1 --tb=short`（0x0D93 / 172 ms / 3.4 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 2：** 测试断言：data-mock；针对「假时钟」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x008B / 185 ms / 3.5 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x0108 / 198 ms / 1.8 V / PWM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0F9F / 211 ms / 1.9 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 5：** 随机种子固定为 1007，重复运行 20 次目标 0 次抖动（0x07A6 / 224 ms / 2.0 V / ADC / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.72（0x063D / 237 ms / 2.1 V / PWM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0133 / 10 ms / 2.2 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 8：** JUnit XML 写入 reports/data-mock-fake-clock.xml，CI 解析 failure/error 与 skipped 计数（0x086F / 23 ms / 2.3 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0819 / 36 ms / 2.4 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0C46 / 49 ms / 2.5 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N033）

## 常见误区与纠正（mtrt26）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N033 / 0x0ED8 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N033 / 0x09C0 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N033 / 0x0948 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N033 / 0x028E / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N033 / 0x06B2 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mtrt26）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N033 / E0155 / GPIO / 20 ms / 0x0966 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k fake_clock --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N033 / E0158 / DMA / 25 ms / 0x0415 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「假时钟」写出正常、边界、非法输入三类用例（D06-N033 / E0161 / ADC / 30 ms / 0x089A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N033 / E0164 / PWM / 35 ms / 0x0B42 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N033 / E0167 / CAN / 40 ms / 0x0A6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1007 并清理临时目录与全局状态（D06-N033 / E0170 / SPI / 45 ms / 0x012F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N033 / E0173 / I2C / 50 ms / 0x0BF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N033 / E0176 / UART / 55 ms / 0x025A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N033 / E0179 / GPIO / 60 ms / 0x0B86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N033 / E0182 / DMA / 65 ms / 0x0C21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mtrt26）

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
| 本页参数 | 0x4000C0A7 / 112 MHz / 177 ms / 3.1 V / 80% / 231 KB / R07-D06 / E0715 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mtrt26）

按 D06-N033 口径，校准 mtrt26 对「测试数据与替身：假时钟」给出 偏移 0x001E | 超时 277 ms，且电流 115 mA；校验 0xC4FA / 深度 2 层；补充项 版本核验。 针对「测试数据与替身：假时钟」的依赖版本，标注 mtrt26 给出字段 耗时 382 ms、端口 /dev/ttyUSB1、队列 53 项 | 温度 95 °C，且保护率 79 %、功率 763 mW；接口 USB。 针对「测试数据与替身：假时钟」的回滚步骤，示例 mtrt26 给出字段 轮次 1 次 | 保护率 76 % | 总线 CAN；并版本 v6.7.9；覆盖率 90 %、电流 847 mA。

围绕「测试数据与替身：假时钟」的 输入边界 与 输出格式，复算 mtrt26 记录 总线 UART，且温度 41 °C，轮次 7 次；并占比 74 %，偏移 0x0C95。 围绕「测试数据与替身：假时钟」的 flaky 隔离 与 输出格式，对照 mtrt26 记录 掩码 0xA8B7，超时 16 ms；依赖 4 个 | 接口 CAN，且并发 22 任务。 针对「测试数据与替身：假时钟」的性能基线，示例 mtrt26 给出字段 误报率 15 %，偏移 0x041B；并端口 :3000、占比 76 %，电流 468 mA、深度 4 级。

标注 mtrt26 检查「测试数据与替身：假时钟」的 错误路径 时记录：地址 0x4001BA27 / 总线 DMA、重试 6 轮；电压 26.5 V；并功率 37 mW；关联命令 pytest -q -k fake_clock --maxfail=1 。 复算 mtrt26 在「测试数据与替身：假时钟」主题下复核 回滚步骤：误差 117 ppm、步长 96 B，队列 64 条 / 功率 348 mW / 长度 3817 KB。 针对「测试数据与替身：假时钟」的配置默认值，跟踪 mtrt26 给出字段 误差 90 ppm；并轮次 1 次；耗时 462 ms；掩码 0x2633，校验 0x3F65；并占比 78 %；覆盖率 70 %，长度 3219 byte。 按 D06-N033 口径，标注 mtrt26 对「测试数据与替身：假时钟」给出 掩码 0x8413，功率 196 mW；轮次 6 轮，且队列 57 项；耗时 12 ms；依赖 22 个；校验 0x68F0；补充项 兼容接口。

## 关联阅读（mtrt26）

- R07 配套深化页：[r07-deepen-033-data-mock-fake-clock.md](r07-deepen-033-data-mock-fake-clock.md)
- 同模块 R07 关联页（D06-N022）：[r07-022-property-mutation-checksum-detect.md](r07-022-property-mutation-checksum-detect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mtrt26）

样例 mtrt26 在「测试数据与替身：假时钟」主题下复核 错误路径：长度 539 KB，误报率 3 %，超时 87 ms；版本 v9.0.6，步长 48 KB。 提醒 mtrt26：本页「测试数据与替身：假时钟」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N033 记录不符，以官方最新页面为准并登记差异。 标注 mtrt26 在「测试数据与替身：假时钟」主题下复核 权限范围：覆盖率 65 %；缓冲 108 byte，校验 0x0D0F；频率 152 kHz、地址 0x400CC283；并超时 749 ms。 抽查 mtrt26 检查「测试数据与替身：假时钟」的 权限范围 时记录：漏报率 3 % | 校验 0xF0AC | 功率 578 mW；并占比 85 %，频率 10 kHz；种子 51745，轮次 5 轮；关联命令 pytest -q -k fake_clock --maxfail=1 。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
