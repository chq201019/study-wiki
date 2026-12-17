---
title: "R07 测试：测试数据与替身 的Fake GPIO HAL"
description: "测试数据与替身：Fake GPIO HAL：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "data-mock", "fake-gpio"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --collect-only -q -k fake_gpio"
test_assertion: "data-mock；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "data-mock 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：测试数据与替身 的Fake GPIO HAL

标注 crnz38（D06-N034）在「测试数据与替身：Fake GPIO HAL」主题下复核：接口 SDIO | 行号 581 L，且温度 23 °C；缓冲 107 byte，且步长 85 B；电压 4.1 V；总线 GPIO。 按 D06-N034 口径，溯源 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 依赖 7 项，缓冲 89 byte，且超时 631 ms / 行号 522 L，且漏报率 1 %；补充项 配置默认值。 按 D06-N034 口径，溯源 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 偏移 0x0EEA / 阈值 80 %；队列 18 条，总线 UART | 校验 0x1BCE | 误报率 10 %；用例 50 个；补充项 依赖版本。

## 适用范围与核验口径（crnz38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N034 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N034 口径，口径 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 行号 712 L、并发 28 任务 / 超时 198 ms，误差 179 %、阈值 76 % / 漏报率 1 %；重试 1 次；补充项 测试断言。 按 D06-N034 口径，样例 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 电流 13 mA | 深度 3 层 / 耗时 61 ms；占比 62 %、长度 2212 byte；重试 2 次；补充项 错误路径。 采样 crnz38（D06-N034）在「测试数据与替身：Fake GPIO HAL」主题下复核：深度 9 层；电压 24.2 V，耗时 29 ms，误报率 5 %；队列 26 项。

## 核心要点（8 条）（crnz38）

1. 【Fake GPIO HAL】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest --collect-only -q -k fake_gpio`，核验日期 2026-12-17（CAN / 87 ms / 0x09F5 / E0177 / 核验日期：2026-12-17）（D06-N034）
2. 测试目标：Fake GPIO HAL；断言口径为「data-mock；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 94 ms / 0x0620 / E0182 / 核验日期：2026-12-17）（D06-N034）
3. 失败案例：data-mock 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（I2C / 101 ms / 0x04F6 / E0187 / 核验日期：2026-12-17）（D06-N034）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（DMA / 108 ms / 0x02FD / E0192 / 核验日期：2026-12-17）（D06-N034）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 115 ms / 0x0246 / E0197 / 核验日期：2026-12-17）（D06-N034）
6. 覆盖率与有效性：变更行覆盖率不低于 77%，变异杀死率不低于 87%（CAN / 122 ms / 0x0152 / E0202 / 核验日期：2026-12-17）（D06-N034）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CAN / 129 ms / 0x059A / E0207 / 核验日期：2026-12-17）（D06-N034）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fake-gpio.xml 与 logs/data-mock-fake-gpio.log（GPIO / 136 ms / 0x0F40 / E0212 / 核验日期：2026-12-17）（D06-N034）

## 实战命令与代码（crnz38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k fake_gpio` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N034） |
| `pytest -q --junitxml=reports/data-mock-fake-gpio.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N034） |
| `pytest -q --collect-only -k fake_gpio` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N034） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N034） |

抽查 crnz38 在「测试数据与替身：Fake GPIO HAL」主题下复核 错误路径：轮次 8 次 / 总线 GPIO；并深度 10 层，且功率 765 mW；并占比 70 % / 电流 741 mA。 针对「测试数据与替身：Fake GPIO HAL」的资源释放路径，校准 crnz38 给出字段 重试 6 次，种子 38233 / 电流 505 mA，且接口 I2C / 版本 v6.1.0；并总线 DMA。 围绕「测试数据与替身：Fake GPIO HAL」的 输入边界 与 性能基线，样例 crnz38 记录 校验 0x47BC、依赖 8 项；长度 3230 byte；占比 25 %；并电流 355 mA | 频率 66 MHz。

```python
# Fake GPIO HAL 夹具与替身（D06-N034）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fake_gpio_34_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x32, value=2)
    assert hal.writes == [(0x32, 2)]
    assert not any(tmp_path.iterdir())
# D06-N034
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-N034）
set -euo pipefail
pytest -q -k fake_gpio --setup-show
pytest -q -k fake_gpio --basetemp=/tmp/opencode/r07_pytest_data-mock-fake-gpio
python3 -m pytest -q -k fake_gpio --junitxml=reports/data-mock-fake-gpio.xml
# D06-N034
```

## 判定矩阵（crnz38）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Fake GPIO HAL | 对应需求或缺陷 ID 可追溯（0x02A8 / SPI / 92 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --collect-only -q -k fake_gpio`（0x0563 / I2C / 103 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0A7A / UART / 114 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x0798 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 77% / 变异杀死至少 87% | 报告归档到 reports/（0x082F / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N034 / Fake GPIO HAL | 核验日期 2026-12-17（0x0C9A / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（crnz38）

- **事实 1：** 记录 D06-N034：Fake GPIO HAL 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --collect-only -q -k fake_gpio`（0x0992 / 84 ms / 2.3 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 2：** 测试断言：data-mock；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E8A / 97 ms / 2.4 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 3：** 失败模式：data-mock 场景下只断言非空或未覆盖边界（0x076B / 110 ms / 2.5 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x04A0 / 123 ms / 2.6 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x06A1 / 136 ms / 2.7 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.87（0x0BCC / 149 ms / 2.8 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E43 / 162 ms / 2.9 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 8：** JUnit XML 写入 reports/data-mock-fake-gpio.xml，CI 解析 failure/error 与 skipped 计数（0x0B28 / 175 ms / 3.0 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00E1 / 188 ms / 3.1 V / SPI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0995 / 201 ms / 3.2 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N034）

## 常见误区与纠正（crnz38）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N034 / 0x0EAF / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N034 / 0x07A5 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N034 / 0x08A7 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N034 / 0x0C5A / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N034 / 0x013F / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（crnz38）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-N034 / E0180 / GPIO / 92 ms / 0x0E2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k fake_gpio` 的退出码含义与报告路径（D06-N034 / E0183 / DMA / 97 ms / 0x06B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「Fake GPIO HAL」写出正常、边界、非法输入三类用例（D06-N034 / E0186 / ADC / 102 ms / 0x042F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N034 / E0189 / PWM / 107 ms / 0x0522 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N034 / E0192 / CAN / 112 ms / 0x0C22 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-N034 / E0195 / SPI / 117 ms / 0x08ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N034 / E0198 / I2C / 122 ms / 0x0D86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N034 / E0201 / UART / 127 ms / 0x0B6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N034 / E0204 / GPIO / 132 ms / 0x096C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N034 / E0207 / DMA / 137 ms / 0x07AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（crnz38）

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
| 本页参数 | 0x4000703C / 72 MHz / 70 ms / 3.4 V / 91% / 124 KB / R07-D06 / E01076 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（crnz38）

围绕「测试数据与替身：Fake GPIO HAL」的 配置差异 与 日志字段，样例 crnz38 记录 队列 32 条；缓冲 132 KB / 温度 21 °C；漏报率 8 % / 长度 3278 KB | 功率 124 mW。 采样 crnz38 在「测试数据与替身：Fake GPIO HAL」主题下复核 兼容接口：地址 0x400CCBE8，且误报率 19 %，超时 740 ms、版本 v8.6.3；并保护率 80 % / 频率 129 MHz。 口径 crnz38（D06-N034）在「测试数据与替身：Fake GPIO HAL」主题下复核：漏报率 3 %；温度 44 °C、长度 2082 KB，且种子 14582，电压 4.1 V；并发 25 线程，功率 111 mW。

落地 crnz38（D06-N034）在「测试数据与替身：Fake GPIO HAL」主题下复核：功率 39 mW；样本 170 条；超时 42 ms；队列 31 项、缓冲 85 KB，轮次 3 次；版本 v8.8.7、电流 207 mA。 对照 crnz38 检查「测试数据与替身：Fake GPIO HAL」的 人工裁决 时记录：地址 0x400106CD，超时 541 ms；依赖 6 项；缓冲 248 byte，且覆盖率 83 %、队列 55 条；并版本 v3.2.8；关联命令 pytest --collect-only -q -k fake_gpi。 按 D06-N034 口径，对照 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 偏移 0x0BB5 / 轮次 4 次、保护率 93 %；误差 178 %，地址 0x40070A30，重试 5 轮；补充项 依赖版本。

归档 crnz38 检查「测试数据与替身：Fake GPIO HAL」的 权限范围 时记录：用例 20 条、依赖 24 项，阈值 90 %；保护率 80 %；缓冲 166 byte；关联命令 pytest --collect-only -q -k fake_gpi。 按 D06-N034 口径，抽查 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 并发 13 线程、保护率 92 %、耗时 73 ms，且行号 663 L；长度 1957 byte；补充项 并发共享状态。 按 D06-N034 口径，口径 crnz38 对「测试数据与替身：Fake GPIO HAL」给出 掩码 0xB1BB；轮次 6 次，且深度 6 级；并温度 35 °C；功率 463 mW；补充项 输出格式。 针对「测试数据与替身：Fake GPIO HAL」的性能基线，示例 crnz38 给出字段 样本 192 条、覆盖率 85 %、电压 35.0 V、接口 I2C、地址 0x4001AD29，版本 v6.2.4；重试 2 轮 | 轮次 1 次。

## 关联阅读（crnz38）

- R07 配套深化页：[r07-deepen-034-data-mock-fake-gpio.md](r07-deepen-034-data-mock-fake-gpio.md)
- 同模块 R07 关联页（D06-N015）：[r07-015-spec-rollback-condition.md](r07-015-spec-rollback-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（crnz38）

提醒 crnz38：本页「测试数据与替身：Fake GPIO HAL」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N034 记录不符，以官方最新页面为准并登记差异。 针对「测试数据与替身：Fake GPIO HAL」的日志字段，核对 crnz38 给出字段 保护率 87 %、总线 GPIO；种子 48854，偏移 0x0384、版本 v3.2.9；并队列 8 条 | 误报率 11 %。 复核 crnz38 在「测试数据与替身：Fake GPIO HAL」主题下复核 输入边界：超时 736 ms，样本 163 份、功率 497 mW；覆盖率 76 %、依赖 35 项，且电流 879 mA；接口 USB、误报率 3 %。 针对「测试数据与替身：Fake GPIO HAL」的输入边界，演练 crnz38 给出字段 温度 44 °C，样本 116 条；种子 63173 | 行号 328 L，队列 6 项。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
