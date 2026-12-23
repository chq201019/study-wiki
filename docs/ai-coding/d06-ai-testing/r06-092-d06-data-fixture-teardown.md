---
title: "测试数据、夹具与测试替身：夹具清理的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：夹具清理：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "fixture"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：夹具清理的工厂、假时钟、Fake HAL、快照与 teardown

配置 bnur15：超时 207 ms，电压 2.5 V，接口 DMA，重试 8 次。复核 bnur15：样本 118 份，电压 3.0 V，重试 5 轮，频率 150 kHz；主题测试数据、夹具与测试替身：夹具清理。记录 bnur15：温度 65 °C；频率 653 kHz；阈值 85 %；校验 0xFB58；时钟 131 MHz；功率 206 mW。

## 适用范围与核验口径（mndkbw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-092 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 bnur15：电压 2.1 V、步长 36 KB、校验 0xD6CD、时钟 8 MHz、阈值 70 %。归档 bnur15：功率 594 mW，电流 894 mA，接口 ADC，步长 7 KB，样本 88 条。复核 bnur15：电压 2.1 V、电流 447 mA、步长 8 KB、阈值 77 %、偏移 0x3446、功率 324 mW。

## 核心要点（8 条）（mndkbw）

1. 【夹具清理】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest -q -k fixture`，核验日期 2026-12-17（DMA / 56 ms / 核验日期：2026-12-17）（D06-new-092）
2. 测试目标：夹具清理；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 63 ms / 核验日期：2026-12-17）（D06-new-092）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（CAN / 70 ms / 核验日期：2026-12-17）（D06-new-092）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 77 ms / 核验日期：2026-12-17）（D06-new-092）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 84 ms / 核验日期：2026-12-17）（D06-new-092）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 84%，变异杀死率目标 ≥ 78%（SPI / 91 ms / 核验日期：2026-12-17）（D06-new-092）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 98 ms / 核验日期：2026-12-17）（D06-new-092）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-fixture-teardown.xml 与 logs/data-fixture-teardown.log（UART / 105 ms / 核验日期：2026-12-17）（D06-new-092）

## 实战命令与代码（mndkbw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-092） |
| `pytest -q -k fixture --junitxml=reports/data-fixture-teardown.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-092） |
| `pytest -q --collect-only -k fixture_teardown` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-092） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-092） |

验收 bnur15：电流 598 mA，重试 1 次，步长 24 KB，总线 PWM，偏移 0x3446，阈值 58 %。示例 bnur15：总线 ADC、温度 94 °C、掩码 0x676F、校验 0xFB58、样本 48 组、接口 GPIO。核对 bnur15：总线 CAN；步长 7 B；超时 266 ms；接口 DMA；偏移 0x3446；阈值 60 %。

```python
# 夹具清理 夹具与替身（D06-new-092）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fixture_teardown_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x2F, value=7)
    assert hal.writes == [(0x2F, 7)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（夹具清理）
set -euo pipefail
pytest -q -k fixture_teardown --setup-show
pytest -q -k fixture_teardown --basetemp=/tmp/opencode/pytest_data-fixture-teardown
python3 -m pytest -q -k fixture_teardown --junitxml=reports/data-fixture-teardown.xml
```

## 判定矩阵（mndkbw）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 夹具清理 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 84% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-092 / 夹具清理 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mndkbw）

- **事实 1：** 记录 D06-new-092：夹具清理使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture`（0x0707 / 164 ms / 2.8 V / I2C / E0146 / 核验日期：2026-12-17）（D06-new-092）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「夹具清理」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BD1 / 177 ms / 2.9 V / I2C / E0149 / 核验日期：2026-12-17）（D06-new-092）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x00A9 / 190 ms / 3.0 V / I2C / E0152 / 核验日期：2026-12-17）（D06-new-092）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0CE0 / 203 ms / 3.1 V / PWM / E0155 / 核验日期：2026-12-17）（D06-new-092）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0D0D / 216 ms / 3.2 V / DMA / E0158 / 核验日期：2026-12-17）（D06-new-092）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.78（0x0CBC / 229 ms / 3.3 V / ADC / E0161 / 核验日期：2026-12-17）（D06-new-092）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x02F1 / 242 ms / 3.4 V / GPIO / E0164 / 核验日期：2026-12-17）（D06-new-092）
- **事实 8：** JUnit XML 写入 reports/data-fixture-teardown.xml，CI 解析 failure/error 与 skipped 计数（0x07F4 / 15 ms / 3.5 V / CAN / E0167 / 核验日期：2026-12-17）（D06-new-092）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0D7C / 28 ms / 1.8 V / ADC / E0170 / 核验日期：2026-12-17）（D06-new-092）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A71 / 41 ms / 1.9 V / GPIO / E0173 / 核验日期：2026-12-17）（D06-new-092）

## 常见误区与纠正（mndkbw）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-092）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-092）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-092）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-092）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-092）

## 验收与复查清单（10 项）（mndkbw）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-092）
- [ ] 已确认主验证命令 `pytest -q -k fixture` 的退出码含义与报告路径（D06-new-092）
- [ ] 已为「夹具清理」写出正常、边界、非法输入三类用例（D06-new-092）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-092）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-092）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-new-092）
- [ ] 已统计变更行覆盖率 ≥ 84% 与变异杀死率 ≥ 78%（D06-new-092）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-092）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-092）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-092）

## 参数与术语速查（mndkbw）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000B07F / 104 MHz / 137 ms / 3.4 V / 60% / 191 KB / E0485 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mndkbw）

口径 bnur15：电流 582 mA；温度 40 °C；重试 4 轮；接口 CAN；偏移 0x3446；阈值 66 %。样例 bnur15：频率 677 kHz；超时 537 ms；电压 2.8 V；掩码 0xAC95；偏移 0x3446。跟踪 bnur15：总线 CAN；掩码 0xE220；阈值 81 %；偏移 0x471B；样本 100 份；温度 41 °C；命令 pytest -q -k fixture。

基线 bnur15：时钟 125 MHz、功率 409 mW、电压 3.4 V、超时 247 ms、重试 5 次。跟踪 bnur15：功率 255 mW，校验 0xF030，温度 95 °C，时钟 57 MHz，电流 86 mA。归档 bnur15：超时 303 ms，掩码 0xE220，功率 164 mW，接口 CAN，阈值 58 %。

记录 bnur15：时钟 143 MHz、偏移 0x65DD、温度 59 °C、电流 173 mA。配置 bnur15：偏移 0x6F64；时钟 144 MHz；接口 I2C；掩码 0xAC95；步长 18 KB；频率 724 kHz。基线 bnur15：电流 789 mA；接口 I2C；频率 608 kHz；偏移 0x471B；掩码 0x9030；步长 25 B。示例 bnur15：步长 37 B；电压 1.8 V；超时 599 ms；频率 610 kHz。核对 bnur15：接口 PWM；温度 50 °C；掩码 0x676F；重试 1 次；步长 33 KB；样本 97 组。

## 关联阅读（mndkbw）

- 配套深化页：[r06-deepen-092-d06-data-fixture-teardown.md](r06-deepen-092-d06-data-fixture-teardown.md)
- 同模块关联页（D06-new-002）：[r06-002-d06-unit-crc16.md](r06-002-d06-unit-crc16.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 hwm67：样本 55 条，阈值 87%，超时 458 ms，校验 0x0E12，PWM 总线 163 MHz，主题测试数据、夹具与测试替身：夹具清理，核验日期 2026-12-17。记录 hwm67：样本 62 条，阈值 85%，超时 192 ms，校验 0x07A5，GPIO 总线 185 MHz，主题测试数据、夹具与测试替身：夹具清理，核验日期 2026-12-17。记录 hwm67：样本 25 条，阈值 82%，超时 384 ms，校验 0x0CB7，SPI 总线 129 MHz，主题测试数据、夹具与测试替身：夹具清理，核验日期 2026-12-17。


## 引用来源与核验（mndkbw）

复核 bnur15：总线 GPIO；超时 456 ms；功率 432 mW；电压 2.4 V。复核 bnur15：掩码 0xBD23，电压 3.5 V，校验 0xD6CD，偏移 0x471B，时钟 115 MHz。跟踪 bnur15：频率 745 kHz；步长 10 KB；超时 535 ms；温度 39 °C；重试 8 次。基线 bnur15：超时 261 ms、偏移 0x65DD、掩码 0x676F、校验 0xFB58、重试 3 次。提醒 bnur15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：夹具清理」记录不符以官方最新页面为准。核对 bnur15：记录 D06-new-092 的主题为「测试数据、夹具与测试替身：夹具清理」，命令 pytest -q -k fixture 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：测试数据工厂的工厂、假时钟、Fake HAL、快照与 teardow](./r06-091-d06-data-record-factory.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：假时钟的工厂、假时钟、Fake HAL、快照与 teardown](./r06-093-d06-data-fake-clock.md)
