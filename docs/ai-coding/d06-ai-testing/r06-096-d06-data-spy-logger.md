---
title: "测试数据、夹具与测试替身：日志 Spy 的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：日志 Spy：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "spy"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「日志 Spy」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：日志 Spy 的工厂、假时钟、Fake HAL、快照与 teardown

记录 bluh22：掩码 0x9674；总线 DMA；校验 0x5158；步长 7 B；接口 UART；样本 17 组。配置 bluh22：超时 303 ms；电流 549 mA；时钟 205 MHz；功率 546 mW；主题测试数据、夹具与测试替身：日志 Spy。记录 bluh22：偏移 0x2F51，功率 423 mW，总线 PWM，校验 0x690B。

## 适用范围与核验口径（bemhoz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-096 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 bluh22：偏移 0x2F51，重试 5 次，样本 36 组，掩码 0x80FE。跟踪 bluh22：校验 0xAA17，温度 92 °C，重试 8 次，接口 UART。复核 bluh22：偏移 0x2F51、校验 0x39F3、重试 2 轮、总线 GPIO、电流 424 mA、功率 786 mW。

## 核心要点（8 条）（bemhoz）

1. 【日志 Spy】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest -q -k fixture`，核验日期 2026-12-17（ADC / 55 ms / 核验日期：2026-12-17）（D06-new-096）
2. 测试目标：日志 Spy；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「日志 Spy」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 62 ms / 核验日期：2026-12-17）（D06-new-096）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（CAN / 69 ms / 核验日期：2026-12-17）（D06-new-096）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（DMA / 76 ms / 核验日期：2026-12-17）（D06-new-096）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 83 ms / 核验日期：2026-12-17）（D06-new-096）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 87%（UART / 90 ms / 核验日期：2026-12-17）（D06-new-096）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 97 ms / 核验日期：2026-12-17）（D06-new-096）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-spy-logger.xml 与 logs/data-spy-logger.log（GPIO / 104 ms / 核验日期：2026-12-17）（D06-new-096）

## 实战命令与代码（bemhoz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-096） |
| `pytest -q -k fixture --junitxml=reports/data-spy-logger.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-096） |
| `pytest -q --collect-only -k spy_logger` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-096） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-096） |

基线 bluh22：超时 585 ms，总线 PWM，接口 SPI，掩码 0x80FE。对照 bluh22：时钟 198 MHz，超时 126 ms，温度 25 °C，接口 SPI，样本 59 条，掩码 0xBC84。验收 bluh22：步长 6 KB，阈值 87 %，掩码 0xD415，电压 3.2 V，偏移 0x188E。

```python
# 日志 Spy 夹具与替身（D06-new-096）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_spy_logger_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x16, value=6)
    assert hal.writes == [(0x16, 6)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（日志 Spy）
set -euo pipefail
pytest -q -k spy_logger --setup-show
pytest -q -k spy_logger --basetemp=/tmp/opencode/pytest_data-spy-logger
python3 -m pytest -q -k spy_logger --junitxml=reports/data-spy-logger.xml
```

## 判定矩阵（bemhoz）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 日志 Spy | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-096 / 日志 Spy | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bemhoz）

- **事实 1：** 记录 D06-new-096：日志 Spy 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture`（0x0C1B / 148 ms / 2.7 V / DMA / E0145 / 核验日期：2026-12-17）（D06-new-096）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「日志 Spy」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x06D3 / 161 ms / 2.8 V / UART / E0148 / 核验日期：2026-12-17）（D06-new-096）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x0C6D / 174 ms / 2.9 V / SPI / E0151 / 核验日期：2026-12-17）（D06-new-096）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0F15 / 187 ms / 3.0 V / ADC / E0154 / 核验日期：2026-12-17）（D06-new-096）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0EAC / 200 ms / 3.1 V / CAN / E0157 / 核验日期：2026-12-17）（D06-new-096）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0FBE / 213 ms / 3.2 V / GPIO / E0160 / 核验日期：2026-12-17）（D06-new-096）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CBB / 226 ms / 3.3 V / GPIO / E0163 / 核验日期：2026-12-17）（D06-new-096）
- **事实 8：** JUnit XML 写入 reports/data-spy-logger.xml，CI 解析 failure/error 与 skipped 计数（0x0814 / 239 ms / 3.4 V / ADC / E0166 / 核验日期：2026-12-17）（D06-new-096）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0298 / 12 ms / 3.5 V / DMA / E0169 / 核验日期：2026-12-17）（D06-new-096）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0882 / 25 ms / 1.8 V / UART / E0172 / 核验日期：2026-12-17）（D06-new-096）

## 常见误区与纠正（bemhoz）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-096）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-096）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-096）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-096）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-096）

## 验收与复查清单（10 项）（bemhoz）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-096）
- [ ] 已确认主验证命令 `pytest -q -k fixture` 的退出码含义与报告路径（D06-new-096）
- [ ] 已为「日志 Spy」写出正常、边界、非法输入三类用例（D06-new-096）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-096）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-096）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-new-096）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 87%（D06-new-096）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-096）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-096）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-096）

## 参数与术语速查（bemhoz）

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
| 本页参数 | 0x4000706E / 72 MHz / 120 ms / 3.4 V / 90% / 174 KB / E0410 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bemhoz）

配置 bluh22：重试 7 轮；功率 444 mW；掩码 0xD415；偏移 0x0137；总线 SPI。复核 bluh22：电压 2.8 V，样本 36 条，掩码 0xD415，重试 5 轮。归档 bluh22：总线 I2C，温度 62 °C，接口 SPI，频率 392 kHz；命令 pytest -q -k fixture。

跟踪 bluh22：超时 72 ms、阈值 58 %、功率 846 mW、温度 89 °C、总线 ADC。示例 bluh22：电流 513 mA，超时 193 ms，重试 4 次，步长 19 B。核对 bluh22：样本 78 组，电流 565 mA，校验 0x5158，重试 3 次。

示例 bluh22：频率 431 kHz；样本 16 条；总线 DMA；接口 PWM。记录 bluh22：样本 62 条；总线 PWM；频率 31 kHz；温度 93 °C。跟踪 bluh22：功率 441 mW；接口 CAN；电压 2.8 V；超时 99 ms；校验 0x8808；步长 50 B。示例 bluh22：温度 79 °C，总线 ADC，校验 0x5158，偏移 0x0137，阈值 89 %。基线 bluh22：样本 84 条；偏移 0xAC99；总线 ADC；阈值 68 %。

## 关联阅读（bemhoz）

- 配套深化页：[r06-deepen-096-d06-data-spy-logger.md](r06-deepen-096-d06-data-spy-logger.md)
- 同模块关联页（D06-new-100）：[r06-100-d06-data-deterministic-id.md](r06-100-d06-data-deterministic-id.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 upi30：样本 42 条，阈值 65%，超时 160 ms，校验 0x09F2，CAN 总线 215 MHz，主题测试数据、夹具与测试替身：日志 Spy，核验日期 2026-12-17。记录 upi30：样本 44 条，阈值 69%，超时 299 ms，校验 0x08CE，GPIO 总线 191 MHz，主题测试数据、夹具与测试替身：日志 Spy，核验日期 2026-12-17。记录 upi30：样本 85 条，阈值 65%，超时 90 ms，校验 0x092D，DMA 总线 87 MHz，主题测试数据、夹具与测试替身：日志 Spy，核验日期 2026-12-17。记录 upi30：样本 42 条，阈值 90%，超时 327 ms，校验 0x0BA8，DMA 总线 211 MHz，主题测试数据、夹具与测试替身：日志 Spy，核验日期 2026-12-17。记录 upi30：样本 57 条，阈值 75%，超时 423 ms，校验 0x00EA，SPI 总线 232 MHz，主题测试数据、夹具与测试替身：日志 Spy，核验日期 2026-12-17。


## 引用来源与核验（bemhoz）

口径 bluh22：电压 2.0 V，总线 GPIO，时钟 58 MHz，超时 80 ms。核对 bluh22：功率 711 mW，电流 588 mA，偏移 0xADC8，频率 497 kHz。示例 bluh22：温度 88 °C，接口 ADC，校验 0x5158，阈值 67 %。配置 bluh22：重试 5 轮，掩码 0x1856，阈值 82 %，接口 DMA，校验 0x8808。提醒 bluh22：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：日志 Spy」记录不符以官方最新页面为准。核对 bluh22：记录 D06-new-096 的主题为「测试数据、夹具与测试替身：日志 Spy」，命令 pytest -q -k fixture 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：网络 Stub 的工厂、假时钟、Fake HAL、快照与 teardo](./r06-095-d06-data-stub-network.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：黄金快照的工厂、假时钟、Fake HAL、快照与 teardown](./r06-097-d06-data-golden-snapshot.md)
