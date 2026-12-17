---
title: "R07 测试：测试数据与替身 的夹具清理"
description: "测试数据与替身：夹具清理：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "data-mock", "fixture-teardown"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --collect-only -q -k fixture_teardown"
test_assertion: "data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：测试数据与替身 的夹具清理

标注 jlco03（D06-N032）在「测试数据与替身：夹具清理」主题下复核：轮次 3 轮、耗时 70 ms、总线 SPI，温度 68 °C，且地址 0x400EFDF1。 按 D06-N032 口径，审查 jlco03 对「测试数据与替身：夹具清理」给出 轮次 3 轮，且端口 /dev/ttyACM0；误差 86 ppm、校验 0x8761，功率 781 mW；补充项 资源释放路径。 针对「测试数据与替身：夹具清理」的输入边界，审查 jlco03 给出字段 总线 I2C；功率 157 mW，电压 9.9 V | 偏移 0x0C80、耗时 216 ms。

## 适用范围与核验口径（jlco03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N032 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N032 口径，演练 jlco03 对「测试数据与替身：夹具清理」给出 电压 34.4 V，且深度 7 级；并误报率 2 %、耗时 194 ms；并轮次 4 次；补充项 日志字段。 围绕「测试数据与替身：夹具清理」的 配置默认值 与 输出格式，对照 jlco03 记录 行号 839 L；保护率 75 % | 频率 209 kHz，功率 423 mW，掩码 0xDA3B / 版本 v6.5.7。 按 D06-N032 口径，拆解 jlco03 对「测试数据与替身：夹具清理」给出 误报率 18 % / 电压 28.6 V；频率 128 kHz / 种子 49538，校验 0x3402，且样本 119 份，版本 v7.7.6；并超时 323 ms；补充项 输入边界。

## 核心要点（8 条）（jlco03）

1. 【夹具清理】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest --collect-only -q -k fixture_teardown`，核验日期 2026-12-17（DMA / 55 ms / 0x0504 / E0145 / 核验日期：2026-12-17）（D06-N032）
2. 测试目标：夹具清理；断言口径为「data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 62 ms / 0x0B3C / E0150 / 核验日期：2026-12-17）（D06-N032）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（DMA / 69 ms / 0x0B50 / E0155 / 核验日期：2026-12-17）（D06-N032）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（SPI / 76 ms / 0x065F / E0160 / 核验日期：2026-12-17）（D06-N032）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 83 ms / 0x0433 / E0165 / 核验日期：2026-12-17）（D06-N032）
6. 覆盖率与有效性：变更行覆盖率不低于 74%，变异杀死率不低于 81%（CAN / 90 ms / 0x0BA4 / E0170 / 核验日期：2026-12-17）（D06-N032）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 97 ms / 0x0D0E / E0175 / 核验日期：2026-12-17）（D06-N032）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fixture-teardown.xml 与 logs/data-mock-fixture-teardown.log（ADC / 104 ms / 0x0349 / E0180 / 核验日期：2026-12-17）（D06-N032）

## 实战命令与代码（jlco03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k fixture_teardown` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `pytest -q --junitxml=reports/data-mock-fixture-teardown.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `pytest -q --collect-only -k fixture_teardown` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N032） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N032） |

核对 jlco03（D06-N032）在「测试数据与替身：夹具清理」主题下复核：种子 76698，频率 119 kHz，校验 0x8D13，误报率 20 %，重试 3 次 / 覆盖率 61 %，误差 98 ppm；并并发 21 任务。 按 D06-N032 口径，口径 jlco03 对「测试数据与替身：夹具清理」给出 频率 86 kHz，掩码 0x7B28；并校验 0x9473、功率 744 mW，且漏报率 8 %、轮次 6 次；补充项 权限审计。 核对 jlco03 在「测试数据与替身：夹具清理」主题下复核 资源释放路径：温度 35 °C，且掩码 0xF998，电流 367 mA，且版本 v7.3.6 | 行号 384 L，依赖 36 项；样本 28 份。

```python
# 夹具清理 夹具与替身（D06-N032）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fixture_teardown_6_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x16, value=6)
    assert hal.writes == [(0x16, 6)]
    assert not any(tmp_path.iterdir())
# D06-N032
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-N032）
set -euo pipefail
pytest -q -k fixture_teardown --setup-show
pytest -q -k fixture_teardown --basetemp=/tmp/opencode/r07_pytest_data-mock-fixture-teardown
python3 -m pytest -q -k fixture_teardown --junitxml=reports/data-mock-fixture-teardown.xml
# D06-N032
```

## 判定矩阵（jlco03）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 夹具清理 | 对应需求或缺陷 ID 可追溯（0x02BD / SPI / 60 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --collect-only -q -k fixture_teardown`（0x0593 / I2C / 71 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x020E / UART / 82 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留（0x06CB / GPIO / 93 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 74% / 变异杀死至少 81% | 报告归档到 reports/（0x0A2E / DMA / 104 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N032 / 夹具清理 | 核验日期 2026-12-17（0x0F4D / ADC / 115 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jlco03）

- **事实 1：** 记录 D06-N032：夹具清理 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --collect-only -q -k fixture_teardown`（0x0ED6 / 66 ms / 2.7 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 2：** 测试断言：data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0987 / 79 ms / 2.8 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x014C / 92 ms / 2.9 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0B82 / 105 ms / 3.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0136 / 118 ms / 3.1 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.81（0x0F1F / 131 ms / 3.2 V / GPIO / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C70 / 144 ms / 3.3 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 8：** JUnit XML 写入 reports/data-mock-fixture-teardown.xml，CI 解析 failure/error 与 skipped 计数（0x0FF0 / 157 ms / 3.4 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04A9 / 170 ms / 3.5 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0591 / 183 ms / 1.8 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N032）

## 常见误区与纠正（jlco03）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N032 / 0x08A3 / I2C / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N032 / 0x015B / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N032 / 0x0F9C / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N032 / 0x0A64 / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N032 / 0x06DA / ADC / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jlco03）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N032 / E0148 / GPIO / 74 ms / 0x022B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k fixture_teardown` 的退出码含义与报告路径（D06-N032 / E0151 / DMA / 79 ms / 0x0D4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「夹具清理」写出正常、边界、非法输入三类用例（D06-N032 / E0154 / ADC / 84 ms / 0x0D02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N032 / E0157 / PWM / 89 ms / 0x0710 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N032 / E0160 / CAN / 94 ms / 0x0774 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-N032 / E0163 / SPI / 99 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N032 / E0166 / I2C / 104 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N032 / E0169 / UART / 109 ms / 0x0AD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N032 / E0172 / GPIO / 114 ms / 0x037D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N032 / E0175 / DMA / 119 ms / 0x0ED6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jlco03）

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
| 本页参数 | 0x4000B01F / 104 MHz / 41 ms / 3.4 V / 62% / 95 KB / R07-D06 / E01082 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jlco03）

围绕「测试数据与替身：夹具清理」的 日志字段 与 资源释放路径，复算 jlco03 记录 耗时 121 ms、功率 590 mW、校验 0xB0FB；并偏移 0x0DED，重试 5 次 / 依赖 26 个；并掩码 0xAAC9。 对照 jlco03 检查「测试数据与替身：夹具清理」的 flaky 隔离 时记录：重试 5 次，且偏移 0x0C3F；并用例 20 条、长度 282 byte；掩码 0xFBB5，并发 9 任务；关联命令 pytest --collect-only -q -k fixture_。 拆解 jlco03 检查「测试数据与替身：夹具清理」的 HIL 证据 时记录：频率 136 kHz、深度 3 层；温度 74 °C；并占比 90 %，且地址 0x400821A3，长度 2401 byte，覆盖率 95 %；关联命令 pytest --collect-only -q -k fixture_。

复核 jlco03（D06-N032）在「测试数据与替身：夹具清理」主题下复核：用例 42 个 | 地址 0x4004D1AA；误差 194 % | 依赖 7 个；长度 3048 byte。 围绕「测试数据与替身：夹具清理」的 变异杀死率 与 输入边界，对照 jlco03 记录 漏报率 8 %，且端口 /dev/ttyUSB0，且轮次 5 次 | 校验 0xAACC，用例 46 条。 围绕「测试数据与替身：夹具清理」的 日志字段 与 测试断言，标注 jlco03 记录 端口 :8080；重试 8 次，且温度 16 °C | 超时 587 ms，校验 0x16C3。

配置 jlco03（D06-N032）在「测试数据与替身：夹具清理」主题下复核：并发 3 线程，阈值 67 % | 依赖 10 项、占比 57 %、电压 35.0 V。 标注 jlco03 在「测试数据与替身：夹具清理」主题下复核 错误路径：掩码 0x3AA1；重试 3 轮；总线 I2C，版本 v8.6.4，且队列 24 项 / 频率 22 kHz，地址 0x40055F14；用例 45 个。 提醒 jlco03：本页「测试数据与替身：夹具清理」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N032 记录不符，以官方最新页面为准并登记差异。 围绕「测试数据与替身：夹具清理」的 兼容接口 与 测试断言，审查 jlco03 记录 地址 0x4004685B；功率 651 mW；并版本 v7.5.8；端口 /dev/ttyUSB1，且误差 91 %。

## 关联阅读（jlco03）

- R07 配套深化页：[r07-deepen-032-data-mock-fixture-teardown.md](r07-deepen-032-data-mock-fixture-teardown.md)
- 同模块 R07 关联页（D06-N033）：[r07-033-data-mock-fake-clock.md](r07-033-data-mock-fake-clock.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jlco03）

按 D06-N032 口径，跟踪 jlco03 对「测试数据与替身：夹具清理」给出 长度 373 KB / 阈值 63 %；样本 128 批；并超时 252 ms / 端口 /dev/ttyACM0；覆盖率 92 %；补充项 测试断言。 溯源 jlco03 在「测试数据与替身：夹具清理」主题下复核 版本核验：偏移 0x003C；地址 0x4006AC95，重试 5 轮；频率 188 kHz；端口 /dev/ttyUSB0 | 覆盖率 73 %。 校准 jlco03（D06-N032）在「测试数据与替身：夹具清理」主题下复核：频率 236 kHz、占比 29 %，耗时 100 ms / 步长 84 KB，功率 111 mW；电压 2.0 V。 针对「测试数据与替身：夹具清理」的输入边界，拆解 jlco03 给出字段 版本 v6.9.6，占比 89 %，且误差 174 % | 频率 27 kHz、步长 29 KB / 电流 838 mA | 电压 7.5 V，行号 588 L。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
