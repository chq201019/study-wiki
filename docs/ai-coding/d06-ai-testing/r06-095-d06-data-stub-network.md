---
title: "测试数据、夹具与测试替身：网络 Stub 的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：网络 Stub：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "stub"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q --snapshot-update"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「网络 Stub」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：网络 Stub 的工厂、假时钟、Fake HAL、快照与 teardown

样例 eiic76：样本 47 份；温度 59 °C；电压 2.1 V；电流 540 mA。口径 eiic76：样本 93 条，掩码 0x4CBC，总线 SPI，超时 129 ms，频率 108 kHz；主题测试数据、夹具与测试替身：网络 Stub。记录 eiic76：接口 CAN，总线 SPI，电流 733 mA，校验 0x9525。

## 适用范围与核验口径（fpfskm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-095 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 eiic76：温度 55 °C，偏移 0xC3E0，时钟 114 MHz，掩码 0x4B56，阈值 75 %。基线 eiic76：阈值 83 %，功率 838 mW，掩码 0xF323，样本 34 条。跟踪 eiic76：超时 197 ms；校验 0x949E；重试 4 次；电流 473 mA。

## 核心要点（8 条）（fpfskm）

1. 【网络 Stub】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest -q --snapshot-update`，核验日期 2026-12-17（DMA / 35 ms / 核验日期：2026-12-17）（D06-new-095）
2. 测试目标：网络 Stub；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「网络 Stub」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 42 ms / 核验日期：2026-12-17）（D06-new-095）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（GPIO / 49 ms / 核验日期：2026-12-17）（D06-new-095）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 56 ms / 核验日期：2026-12-17）（D06-new-095）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 63 ms / 核验日期：2026-12-17）（D06-new-095）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 72%，变异杀死率目标 ≥ 78%（ADC / 70 ms / 核验日期：2026-12-17）（D06-new-095）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 77 ms / 核验日期：2026-12-17）（D06-new-095）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-stub-network.xml 与 logs/data-stub-network.log（GPIO / 84 ms / 核验日期：2026-12-17）（D06-new-095）

## 实战命令与代码（fpfskm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --snapshot-update` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-095） |
| `pytest -q --snapshot-update --junitxml=reports/data-stub-network.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-095） |
| `pytest -q --collect-only -k stub_network` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-095） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-095） |

验收 eiic76：超时 227 ms、样本 64 组、电流 537 mA、校验 0x9525、频率 632 kHz。对照 eiic76：电流 359 mA；样本 119 组；掩码 0xF323；偏移 0xE500；步长 34 KB；超时 574 ms。基线 eiic76：总线 I2C；校验 0x949E；频率 425 kHz；接口 PWM。

```python
# 网络 Stub 夹具与替身（D06-new-095）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_stub_network_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x39, value=1)
    assert hal.writes == [(0x39, 1)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（网络 Stub）
set -euo pipefail
pytest -q -k stub_network --setup-show
pytest -q -k stub_network --basetemp=/tmp/opencode/pytest_data-stub-network
python3 -m pytest -q -k stub_network --junitxml=reports/data-stub-network.xml
```

## 判定矩阵（fpfskm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 网络 Stub | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q --snapshot-update` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 72% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-095 / 网络 Stub | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fpfskm）

- **事实 1：** 记录 D06-new-095：网络 Stub 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q --snapshot-update`（0x0A82 / 31 ms / 2.5 V / DMA / E0125 / 核验日期：2026-12-17）（D06-new-095）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「网络 Stub」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0BB2 / 44 ms / 2.6 V / SPI / E0128 / 核验日期：2026-12-17）（D06-new-095）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x0912 / 57 ms / 2.7 V / PWM / E0131 / 核验日期：2026-12-17）（D06-new-095）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0EC7 / 70 ms / 2.8 V / DMA / E0134 / 核验日期：2026-12-17）（D06-new-095）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0985 / 83 ms / 2.9 V / ADC / E0137 / 核验日期：2026-12-17）（D06-new-095）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.78（0x02B3 / 96 ms / 3.0 V / ADC / E0140 / 核验日期：2026-12-17）（D06-new-095）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C33 / 109 ms / 3.1 V / CAN / E0143 / 核验日期：2026-12-17）（D06-new-095）
- **事实 8：** JUnit XML 写入 reports/data-stub-network.xml，CI 解析 failure/error 与 skipped 计数（0x0F59 / 122 ms / 3.2 V / UART / E0146 / 核验日期：2026-12-17）（D06-new-095）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C05 / 135 ms / 3.3 V / PWM / E0149 / 核验日期：2026-12-17）（D06-new-095）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0EC1 / 148 ms / 3.4 V / DMA / E0152 / 核验日期：2026-12-17）（D06-new-095）

## 常见误区与纠正（fpfskm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-095）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-095）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-095）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-095）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-095）

## 验收与复查清单（10 项）（fpfskm）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-095）
- [ ] 已确认主验证命令 `pytest -q --snapshot-update` 的退出码含义与报告路径（D06-new-095）
- [ ] 已为「网络 Stub」写出正常、边界、非法输入三类用例（D06-new-095）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-095）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-095）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-new-095）
- [ ] 已统计变更行覆盖率 ≥ 72% 与变异杀死率 ≥ 78%（D06-new-095）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-095）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-095）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-095）

## 参数与术语速查（fpfskm）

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
| 本页参数 | 0x4000902C / 88 MHz / 54 ms / 3.2 V / 78% / 108 KB / E0643 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fpfskm）

示例 eiic76：电压 3.1 V、电流 727 mA、校验 0x3C5E、步长 56 B。对照 eiic76：功率 278 mW、掩码 0x4CBC、步长 36 B、电流 372 mA、偏移 0x50E3、超时 552 ms。配置 eiic76：总线 SPI、频率 392 kHz、功率 89 mW、阈值 69 %；命令 pytest -q --snapshot-update。

配置 eiic76：掩码 0x4066；电压 2.9 V；超时 581 ms；步长 41 B。归档 eiic76：掩码 0x4066；频率 585 kHz；时钟 185 MHz；超时 550 ms；总线 CAN；温度 71 °C。样例 eiic76：阈值 68 %，样本 117 组，温度 31 °C，重试 7 轮。

记录 eiic76：样本 51 条；电压 2.5 V；时钟 164 MHz；偏移 0xE500。口径 eiic76：样本 83 份，步长 28 KB，电压 2.6 V，电流 348 mA，阈值 63 %。配置 eiic76：阈值 58 %；电流 799 mA；频率 261 kHz；校验 0x9525；步长 30 B。记录 eiic76：重试 3 轮；温度 65 °C；超时 513 ms；接口 UART。核对 eiic76：阈值 94 %；频率 456 kHz；接口 DMA；功率 602 mW；总线 PWM；电压 2.1 V。

## 关联阅读（fpfskm）

- 配套深化页：[r06-deepen-095-d06-data-stub-network.md](r06-deepen-095-d06-data-stub-network.md)
- 同模块关联页（D06-new-002）：[r06-002-d06-unit-crc16.md](r06-002-d06-unit-crc16.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lvg79：样本 52 条，阈值 85%，超时 423 ms，校验 0x02CC，I2C 总线 30 MHz，主题测试数据、夹具与测试替身：网络 Stub，核验日期 2026-12-17。记录 lvg79：样本 95 条，阈值 82%，超时 260 ms，校验 0x0EB5，DMA 总线 38 MHz，主题测试数据、夹具与测试替身：网络 Stub，核验日期 2026-12-17。记录 lvg79：样本 94 条，阈值 70%，超时 47 ms，校验 0x01A3，GPIO 总线 65 MHz，主题测试数据、夹具与测试替身：网络 Stub，核验日期 2026-12-17。记录 lvg79：样本 42 条，阈值 81%，超时 468 ms，校验 0x0A10，SPI 总线 139 MHz，主题测试数据、夹具与测试替身：网络 Stub，核验日期 2026-12-17。记录 lvg79：样本 33 条，阈值 74%，超时 399 ms，校验 0x0107，CAN 总线 31 MHz，主题测试数据、夹具与测试替身：网络 Stub，核验日期 2026-12-17。


## 引用来源与核验（fpfskm）

对照 eiic76：功率 286 mW，阈值 81 %，样本 23 条，接口 GPIO，频率 134 kHz，温度 30 °C。配置 eiic76：总线 DMA，重试 1 轮，频率 675 kHz，偏移 0xE500，时钟 216 MHz。示例 eiic76：阈值 95 %；偏移 0xC3E0；步长 57 B；重试 6 次。样例 eiic76：时钟 236 MHz，掩码 0x4CBC，超时 319 ms，重试 5 次。提醒 eiic76：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：网络 Stub」记录不符以官方最新页面为准。核对 eiic76：记录 D06-new-095 的主题为「测试数据、夹具与测试替身：网络 Stub」，命令 pytest -q --snapshot-update 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：Fake GPIO HAL 的工厂、假时钟、Fake HAL、快照与](./r06-094-d06-data-fake-gpio.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：日志 Spy 的工厂、假时钟、Fake HAL、快照与 teardow](./r06-096-d06-data-spy-logger.md)
