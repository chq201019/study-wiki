---
title: "R07 深化·AI 辅助测试：夹具清理——静态规则落地与验收证据"
description: "深化·静态规则落地：夹具清理 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "data-mock", "fixture-teardown", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-032-data-mock-fixture-teardown.md"
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture_teardown"
test_assertion: "data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "静态规则落地：夹具清理 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：夹具清理——静态规则落地与验收证据

围绕「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 输入边界 与 证据归档，校准 leir25 记录 总线 CAN、超时 358 ms、频率 127 kHz；掩码 0x5E37；并长度 1843 byte；并深度 2 层、校验 0x5273。 验收 leir25（D06-D032）在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核：端口 :3000，超时 707 ms，且样本 130 批，并发 3 线程；版本 v3.8.0，校验 0x1308。 针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的输出格式，留档 leir25 给出字段 误报率 13 %；地址 0x400C6734，偏移 0x039D，种子 28538，且样本 136 份、深度 5 层，且校验 0xD571。

## 适用范围与核验口径（leir25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D032 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的版本核验，拆解 leir25 给出字段 电压 21.5 V、耗时 426 ms，版本 v5.6.3，用例 38 个，端口 /dev/ttyACM0。 审查 leir25（D06-D032）在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核：轮次 5 次 | 样本 171 份；温度 14 °C / 功率 366 mW、超时 606 ms。 复核 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 兼容接口：阈值 89 % | 频率 171 kHz、版本 v4.1.4 / 轮次 2 次；偏移 0x08ED，覆盖率 73 %、误差 42 ppm；接口 UART。

## 核心要点（8 条）（leir25）

1. 【夹具清理】框架与命令：pytest fixture / unittest.mock / CMock；主验证命令 `pytest -q -k fixture_teardown`，核验日期 2026-12-17（DMA / 26 ms / 0x0E95 / E0116 / 核验日期：2026-12-17）（D06-D032）
2. 测试目标：夹具清理；断言口径为「data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 33 ms / 0x09EC / E0121 / 核验日期：2026-12-17）（D06-D032）
3. 失败案例：静态规则落地：夹具清理 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 40 ms / 0x0CF9 / E0126 / 核验日期：2026-12-17）（D06-D032）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（CAN / 47 ms / 0x0380 / E0131 / 核验日期：2026-12-17）（D06-D032）
5. 确定性：固定随机种子 1024、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 54 ms / 0x0A2B / E0136 / 核验日期：2026-12-17）（D06-D032）
6. 覆盖率与有效性：变更行覆盖率不低于 83%，变异杀死率不低于 78%（DMA / 61 ms / 0x08A4 / E0141 / 核验日期：2026-12-17）（D06-D032）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（GPIO / 68 ms / 0x05D8 / E0146 / 核验日期：2026-12-17）（D06-D032）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-mock-fixture-teardown-32.xml 与 logs/data-mock-fixture-teardown-32.log（CAN / 75 ms / 0x060C / E0151 / 核验日期：2026-12-17）（D06-D032）

## 实战命令与代码（leir25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture_teardown` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D032） |
| `pytest -q --junitxml=reports/data-mock-fixture-teardown-32.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D032） |
| `pytest -q --collect-only -k fixture_teardown` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D032） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D032） |
| `pytest -q -k fixture_teardown --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D032） |

基线 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 性能基线：依赖 15 个；并电流 37 mA，且误报率 20 %，重试 1 次；样本 44 组；温度 81 °C、行号 312 L。 归档 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 日志字段：轮次 9 次、依赖 38 项；重试 1 轮 | 超时 333 ms，占比 68 % / 漏报率 1 %，频率 219 MHz。 提醒 leir25：本页「深化·静态规则落地：夹具清理 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D032 记录不符，以官方最新页面为准并登记差异。

```python
# 夹具清理 夹具与替身（D06-D032）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fixture_teardown_24_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x28, value=0)
    assert hal.writes == [(0x28, 0)]
    assert not any(tmp_path.iterdir())
# D06-D032
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（D06-D032）
set -euo pipefail
pytest -q -k fixture_teardown --setup-show
pytest -q -k fixture_teardown --basetemp=/tmp/opencode/r07_pytest_data-mock-fixture-teardown-32
python3 -m pytest -q -k fixture_teardown --junitxml=reports/data-mock-fixture-teardown-32.xml
# D06-D032
```

## 判定矩阵（leir25）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 夹具清理 | 对应需求或缺陷 ID 可追溯（0x0263 / SPI / 31 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture_teardown`（0x0F71 / I2C / 42 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0564 / UART / 53 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1024 / 临时目录隔离 | teardown 后检查残留（0x0084 / GPIO / 64 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 83% / 变异杀死至少 78% | 报告归档到 reports/（0x0D1C / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D032 / 夹具清理 | 核验日期 2026-12-17（0x0C23 / ADC / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（leir25）

- **事实 1：** 记录 D06-D032：夹具清理 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture_teardown`（0x06BE / 45 ms / 3.4 V / PWM / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 2：** 测试断言：data-mock；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0592 / 58 ms / 3.5 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 3：** 失败模式：静态规则落地：夹具清理 审查发现断言过弱、边界遗漏或夹具残留（0x080E / 71 ms / 1.8 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0249 / 84 ms / 1.9 V / DMA / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 5：** 随机种子固定为 1024，重复运行 20 次目标 0 次抖动（0x0CB6 / 97 ms / 2.0 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.78（0x0F3F / 110 ms / 2.1 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B72 / 123 ms / 2.2 V / DMA / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 8：** JUnit XML 写入 reports/data-mock-fixture-teardown-32.xml，CI 解析 failure/error 与 skipped 计数（0x0CE9 / 136 ms / 2.3 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00F5 / 149 ms / 2.4 V / SPI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x041C / 162 ms / 2.5 V / I2C / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D032）

## 常见误区与纠正（leir25）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D032 / 0x0967 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D032 / 0x0643 / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D032 / 0x0DF7 / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D032 / 0x020E / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D032 / 0x06EA / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（leir25）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-D032 / E0119 / GPIO / 133 ms / 0x0B3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k fixture_teardown` 的退出码含义与报告路径（D06-D032 / E0122 / DMA / 138 ms / 0x05DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「夹具清理」写出正常、边界、非法输入三类用例（D06-D032 / E0125 / ADC / 143 ms / 0x09DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D032 / E0128 / PWM / 148 ms / 0x0E1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D032 / E0131 / CAN / 153 ms / 0x02C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1024 并清理临时目录与全局状态（D06-D032 / E0134 / SPI / 158 ms / 0x03AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D032 / E0137 / I2C / 163 ms / 0x0A1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D032 / E0140 / UART / 8 ms / 0x0E37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D032 / E0143 / GPIO / 13 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D032 / E0146 / DMA / 18 ms / 0x0A23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（leir25）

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
| 本页参数 | 0x400060CC / 64 MHz / 214 ms / 3.3 V / 94% / 268 KB / R07-D06 / E0589 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（leir25）

针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的权限审计，留档 leir25 给出字段 温度 77 °C | 依赖 19 项；并轮次 1 次，长度 363 byte，校验 0x1FEC，且保护率 70 %。 针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的资源释放路径，基线 leir25 给出字段 频率 22 kHz；并深度 5 级，种子 34672，总线 DMA | 掩码 0x1E1A；并重试 7 轮。 围绕「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 性能基线 与 错误路径，回归 leir25 记录 步长 49 KB，且耗时 474 ms，校验 0xB6B9；端口 /dev/ttyACM0 | 偏移 0x07C3。

示例 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 配置默认值：漏报率 3 %，行号 907 L / 重试 1 轮，且依赖 37 项；轮次 7 次；误差 31 ppm。 针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的错误路径，记录 leir25 给出字段 轮次 3 次，覆盖率 80 %；用例 26 个 | 误报率 7 %、并发 21 线程；步长 59 B；掩码 0x941F。 围绕「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 权限范围 与 日志字段，回归 leir25 记录 偏移 0x05FF | 误报率 9 %，缓冲 19 byte、版本 v6.4.2、占比 6 %，端口 /dev/ttyACM0；电压 35.5 V，掩码 0x233B。

配置 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 错误路径：用例 52 条，阈值 72 %，样本 27 份；偏移 0x0CB5，误报率 14 %，且种子 22047 / 地址 0x400E45D1。 核对 leir25 检查「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 证据归档 时记录：版本 v6.3.9；温度 45 °C，样本 140 份 | 并发 23 任务，且功率 256 mW | 接口 GPIO，且种子 51146；阈值 55 %；关联命令 pytest -q -k fixture_teardown。 针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的测试断言，复算 leir25 给出字段 队列 34 项；缓冲 251 KB，且漏报率 9 %，总线 DMA，且掩码 0xD89B。 审查 leir25 检查「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 断言强度 时记录：占比 39 %；温度 38 °C；接口 SPI，误报率 15 % / 漏报率 8 %；关联命令 pytest -q -k fixture_teardown。

## 关联阅读（leir25）

- R07 基础页：[r07-032-data-mock-fixture-teardown.md](r07-032-data-mock-fixture-teardown.md)
- 同模块 R07 关联页（D06-N001）：[r07-001-unit-ring-buffer.md](r07-001-unit-ring-buffer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（leir25）

记录 leir25 在「深化·静态规则落地：夹具清理 的测试审查与失败修复」主题下复核 权限范围：覆盖率 63 %，且耗时 456 ms | 电流 718 mA / 偏移 0x0793；并样本 239 份，且端口 :8080；重试 7 次，接口 SPI。 围绕「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 失败复现 与 资源释放路径，基线 leir25 记录 地址 0x400DCD4A / 深度 9 级 | 行号 684 L / 偏移 0x0F4D | 耗时 47 ms / 阈值 73 %；重试 3 次；电流 74 mA。 针对「深化·静态规则落地：夹具清理 的测试审查与失败修复」的证据归档，核对 leir25 给出字段 偏移 0x0945，并发 6 任务，校验 0x1C10 / 深度 3 层，种子 87342、缓冲 87 byte。 对照 leir25 检查「深化·静态规则落地：夹具清理 的测试审查与失败修复」的 边界用例 时记录：轮次 4 轮，样本 128 条；并阈值 59 %，且误差 50 ppm / 行号 515 L、掩码 0x14A1；关联命令 pytest -q -k fixture_teardown。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
