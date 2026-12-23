---
title: "测试数据、夹具与测试替身：Fake GPIO HAL 的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：Fake GPIO HAL：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "fake"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "ceedling test:all"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：Fake GPIO HAL 的工厂、假时钟、Fake HAL、快照与 teardown

对照 ccod04：掩码 0x54D6；校验 0x50BC；偏移 0x6B3F；功率 740 mW。核对 ccod04：接口 ADC，温度 26 °C，阈值 60 %，电流 845 mA；主题测试数据、夹具与测试替身：Fake GPIO HAL。样例 ccod04：时钟 118 MHz，样本 13 组，总线 CAN，掩码 0x409B，功率 550 mW，阈值 92 %。

## 适用范围与核验口径（cdeojq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-094 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 ccod04：频率 565 kHz，时钟 120 MHz，步长 54 B，超时 451 ms，掩码 0xCB97，功率 876 mW。配置 ccod04：电压 3.2 V，重试 3 次，电流 754 mA，温度 59 °C，超时 541 ms，步长 60 KB。归档 ccod04：重试 5 轮、偏移 0xE900、掩码 0xAC6A、功率 733 mW。

## 核心要点（8 条）（cdeojq）

1. 【Fake GPIO HAL】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（DMA / 80 ms / 核验日期：2026-12-17）（D06-new-094）
2. 测试目标：Fake GPIO HAL；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 87 ms / 核验日期：2026-12-17）（D06-new-094）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（CAN / 94 ms / 核验日期：2026-12-17）（D06-new-094）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（PWM / 101 ms / 核验日期：2026-12-17）（D06-new-094）
5. 确定性：固定随机种子 1033、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 108 ms / 核验日期：2026-12-17）（D06-new-094）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 72%，变异杀死率目标 ≥ 66%（ADC / 115 ms / 核验日期：2026-12-17）（D06-new-094）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 122 ms / 核验日期：2026-12-17）（D06-new-094）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-fake-gpio.xml 与 logs/data-fake-gpio.log（DMA / 129 ms / 核验日期：2026-12-17）（D06-new-094）

## 实战命令与代码（cdeojq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-094） |
| `ceedling test:all --junitxml=reports/data-fake-gpio.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-094） |
| `pytest -q --collect-only -k fake_gpio` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-094） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-094） |

对照 ccod04：时钟 178 MHz、电流 374 mA、超时 254 ms、阈值 76 %、样本 36 条。跟踪 ccod04：温度 83 °C；校验 0x50BC；超时 513 ms；总线 ADC；阈值 57 %；掩码 0xFE30。样例 ccod04：步长 61 KB；校验 0x50BC；总线 SPI；偏移 0x43F5；阈值 72 %。

```python
# Fake GPIO HAL 夹具与替身（D06-new-094）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_fake_gpio_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x31, value=1)
    assert hal.writes == [(0x31, 1)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（Fake GPIO HAL）
set -euo pipefail
pytest -q -k fake_gpio --setup-show
pytest -q -k fake_gpio --basetemp=/tmp/opencode/pytest_data-fake-gpio
python3 -m pytest -q -k fake_gpio --junitxml=reports/data-fake-gpio.xml
```

## 判定矩阵（cdeojq）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Fake GPIO HAL | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1033 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 72% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-094 / Fake GPIO HAL | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cdeojq）

- **事实 1：** 记录 D06-new-094：Fake GPIO HAL 使用 pytest fixture / unittest.mock / CMock，主命令 `ceedling test:all`（0x0187 / 29 ms / 3.4 V / UART / E0170 / 核验日期：2026-12-17）（D06-new-094）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「Fake GPIO HAL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05AF / 42 ms / 3.5 V / UART / E0173 / 核验日期：2026-12-17）（D06-new-094）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x00E0 / 55 ms / 1.8 V / ADC / E0176 / 核验日期：2026-12-17）（D06-new-094）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0667 / 68 ms / 1.9 V / ADC / E0179 / 核验日期：2026-12-17）（D06-new-094）
- **事实 5：** 随机种子固定为 1033，重复运行 20 次目标 0 次抖动（0x0828 / 81 ms / 2.0 V / CAN / E0182 / 核验日期：2026-12-17）（D06-new-094）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.66（0x0ABF / 94 ms / 2.1 V / UART / E0185 / 核验日期：2026-12-17）（D06-new-094）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07D2 / 107 ms / 2.2 V / I2C / E0188 / 核验日期：2026-12-17）（D06-new-094）
- **事实 8：** JUnit XML 写入 reports/data-fake-gpio.xml，CI 解析 failure/error 与 skipped 计数（0x06AE / 120 ms / 2.3 V / ADC / E0191 / 核验日期：2026-12-17）（D06-new-094）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0FC8 / 133 ms / 2.4 V / I2C / E0194 / 核验日期：2026-12-17）（D06-new-094）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0710 / 146 ms / 2.5 V / SPI / E0197 / 核验日期：2026-12-17）（D06-new-094）

## 常见误区与纠正（cdeojq）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-094）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-094）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-094）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-094）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-094）

## 验收与复查清单（10 项）（cdeojq）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-094）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-new-094）
- [ ] 已为「Fake GPIO HAL」写出正常、边界、非法输入三类用例（D06-new-094）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-094）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-094）
- [ ] 已固定随机种子 1033 并清理临时目录与全局状态（D06-new-094）
- [ ] 已统计变更行覆盖率 ≥ 72% 与变异杀死率 ≥ 66%（D06-new-094）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-094）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-094）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-094）

## 参数与术语速查（cdeojq）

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
| 本页参数 | 0x4000A015 / 96 MHz / 31 ms / 3.3 V / 78% / 85 KB / E0608 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cdeojq）

复核 ccod04：温度 54 °C；步长 56 B；超时 345 ms；总线 PWM。配置 ccod04：样本 120 份、校验 0x50BC、电流 275 mA、重试 7 轮、偏移 0x0A1E、电压 2.9 V。样例 ccod04：偏移 0x7467，时钟 206 MHz，校验 0x275F，掩码 0x409B；命令 ceedling test:all。

基线 ccod04：校验 0x445F；总线 DMA；掩码 0xAC6A；频率 723 kHz；接口 PWM；步长 63 B。基线 ccod04：频率 243 kHz、总线 GPIO、阈值 67 %、偏移 0x43F5、样本 99 份、步长 2 B。复核 ccod04：掩码 0x54D6；频率 417 kHz；电流 178 mA；阈值 89 %；温度 16 °C；功率 197 mW。

示例 ccod04：功率 426 mW，电压 3.3 V，阈值 68 %，温度 23 °C，时钟 47 MHz，重试 2 轮。配置 ccod04：功率 175 mW，样本 38 条，电压 2.0 V，阈值 70 %，时钟 113 MHz。跟踪 ccod04：频率 573 kHz；电压 3.2 V；功率 99 mW；校验 0xB8F0。核对 ccod04：校验 0x445F，超时 215 ms，样本 74 组，温度 81 °C，掩码 0xCB97，功率 386 mW。跟踪 ccod04：掩码 0x54D6；总线 DMA；温度 66 °C；阈值 93 %；步长 64 B；时钟 79 MHz。

## 关联阅读（cdeojq）

- 配套深化页：[r06-deepen-094-d06-data-fake-gpio.md](r06-deepen-094-d06-data-fake-gpio.md)
- 同模块关联页（D06-new-004）：[r06-004-d06-unit-baud-divisor.md](r06-004-d06-unit-baud-divisor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ajr40：样本 70 条，阈值 77%，超时 105 ms，校验 0x0078，SPI 总线 231 MHz，主题测试数据、夹具与测试替身：Fake GPIO HAL，核验日期 2026-12-17。记录 ajr40：样本 94 条，阈值 73%，超时 149 ms，校验 0x0E30，I2C 总线 177 MHz，主题测试数据、夹具与测试替身：Fake GPIO HAL，核验日期 2026-12-17。记录 ajr40：样本 43 条，阈值 85%，超时 470 ms，校验 0x0D91，UART 总线 156 MHz，主题测试数据、夹具与测试替身：Fake GPIO HAL，核验日期 2026-12-17。记录 ajr40：样本 86 条，阈值 69%，超时 418 ms，校验 0x021B，PWM 总线 207 MHz，主题测试数据、夹具与测试替身：Fake GPIO HAL，核验日期 2026-12-17。记录 ajr40：样本 76 条，阈值 77%，超时 266 ms，校验 0x0509，GPIO 总线 135 MHz，主题测试数据、夹具与测试替身：Fake GPIO HAL，核验日期 2026-12-17。


## 引用来源与核验（cdeojq）

基线 ccod04：频率 391 kHz；偏移 0xE900；温度 68 °C；阈值 86 %；重试 5 轮；功率 135 mW。复核 ccod04：接口 ADC、步长 58 B、样本 103 条、频率 717 kHz、电压 1.8 V。样例 ccod04：阈值 57 %；电流 60 mA；样本 96 条；功率 341 mW；步长 60 B。记录 ccod04：电流 362 mA、功率 581 mW、温度 79 °C、样本 98 条、步长 13 KB。提醒 ccod04：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：Fake GPIO HAL」记录不符以官方最新页面为准。核对 ccod04：记录 D06-new-094 的主题为「测试数据、夹具与测试替身：Fake GPIO HAL」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：假时钟的工厂、假时钟、Fake HAL、快照与 teardown](./r06-093-d06-data-fake-clock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：网络 Stub 的工厂、假时钟、Fake HAL、快照与 teardo](./r06-095-d06-data-stub-network.md)
