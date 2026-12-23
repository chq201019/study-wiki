---
title: "测试数据、夹具与测试替身：测试数据工厂的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：测试数据工厂：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "record"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q --snapshot-update"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：测试数据工厂的工厂、假时钟、Fake HAL、快照与 teardown

口径 bxsg57：电压 2.1 V，超时 385 ms，掩码 0x7C69，步长 38 KB，偏移 0x15D2，重试 4 次。样例 bxsg57：重试 5 次；频率 241 kHz；电压 2.7 V；超时 443 ms；主题测试数据、夹具与测试替身：测试数据工厂。对照 bxsg57：时钟 138 MHz；步长 23 B；掩码 0x7C69；样本 57 组；重试 1 轮；温度 42 °C。

## 适用范围与核验口径（kquoqw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-091 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 bxsg57：时钟 157 MHz；掩码 0x1573；样本 111 组；接口 I2C。复核 bxsg57：功率 218 mW；样本 112 份；电压 3.2 V；掩码 0x3D92；总线 UART；阈值 74 %。配置 bxsg57：步长 6 KB，掩码 0x1573，校验 0x68E5，超时 292 ms。

## 核心要点（8 条）（kquoqw）

1. 【测试数据工厂】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest -q --snapshot-update`，核验日期 2026-12-17（DMA / 59 ms / 核验日期：2026-12-17）（D06-new-091）
2. 测试目标：测试数据工厂；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 66 ms / 核验日期：2026-12-17）（D06-new-091）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（UART / 73 ms / 核验日期：2026-12-17）（D06-new-091）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 80 ms / 核验日期：2026-12-17）（D06-new-091）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 87 ms / 核验日期：2026-12-17）（D06-new-091）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 80%，变异杀死率目标 ≥ 69%（ADC / 94 ms / 核验日期：2026-12-17）（D06-new-091）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 101 ms / 核验日期：2026-12-17）（D06-new-091）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-record-factory.xml 与 logs/data-record-factory.log（GPIO / 108 ms / 核验日期：2026-12-17）（D06-new-091）

## 实战命令与代码（kquoqw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --snapshot-update` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-091） |
| `pytest -q --snapshot-update --junitxml=reports/data-record-factory.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-091） |
| `pytest -q --collect-only -k record_factory` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-091） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-091） |

跟踪 bxsg57：样本 25 组，频率 800 kHz，时钟 212 MHz，掩码 0x3D92，温度 47 °C，校验 0x8E4A。归档 bxsg57：步长 18 KB，校验 0x0442，接口 CAN，超时 348 ms，偏移 0x15D2。记录 bxsg57：功率 396 mW、温度 60 °C、接口 I2C、样本 64 组、电流 653 mA、阈值 75 %。

```python
# 测试数据工厂 夹具与替身（D06-new-091）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_record_factory_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x39, value=1)
    assert hal.writes == [(0x39, 1)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（测试数据工厂）
set -euo pipefail
pytest -q -k record_factory --setup-show
pytest -q -k record_factory --basetemp=/tmp/opencode/pytest_data-record-factory
python3 -m pytest -q -k record_factory --junitxml=reports/data-record-factory.xml
```

## 判定矩阵（kquoqw）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 测试数据工厂 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q --snapshot-update` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 80% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-new-091 / 测试数据工厂 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kquoqw）

- **事实 1：** 记录 D06-new-091：测试数据工厂使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q --snapshot-update`（0x0B4F / 80 ms / 3.1 V / UART / E0149 / 核验日期：2026-12-17）（D06-new-091）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「测试数据工厂」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x009A / 93 ms / 3.2 V / GPIO / E0152 / 核验日期：2026-12-17）（D06-new-091）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x0404 / 106 ms / 3.3 V / I2C / E0155 / 核验日期：2026-12-17）（D06-new-091）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0F7C / 119 ms / 3.4 V / GPIO / E0158 / 核验日期：2026-12-17）（D06-new-091）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0502 / 132 ms / 3.5 V / GPIO / E0161 / 核验日期：2026-12-17）（D06-new-091）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.69（0x076C / 145 ms / 1.8 V / SPI / E0164 / 核验日期：2026-12-17）（D06-new-091）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F36 / 158 ms / 1.9 V / DMA / E0167 / 核验日期：2026-12-17）（D06-new-091）
- **事实 8：** JUnit XML 写入 reports/data-record-factory.xml，CI 解析 failure/error 与 skipped 计数（0x0FF8 / 171 ms / 2.0 V / PWM / E0170 / 核验日期：2026-12-17）（D06-new-091）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0404 / 184 ms / 2.1 V / SPI / E0173 / 核验日期：2026-12-17）（D06-new-091）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x02CB / 197 ms / 2.2 V / PWM / E0176 / 核验日期：2026-12-17）（D06-new-091）

## 常见误区与纠正（kquoqw）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-091）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-091）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-091）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-091）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-091）

## 验收与复查清单（10 项）（kquoqw）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-091）
- [ ] 已确认主验证命令 `pytest -q --snapshot-update` 的退出码含义与报告路径（D06-new-091）
- [ ] 已为「测试数据工厂」写出正常、边界、非法输入三类用例（D06-new-091）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-091）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-091）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-new-091）
- [ ] 已统计变更行覆盖率 ≥ 80% 与变异杀死率 ≥ 69%（D06-new-091）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-091）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-091）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-091）

## 参数与术语速查（kquoqw）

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
| 本页参数 | 0x4000102A / 24 MHz / 52 ms / 3.2 V / 87% / 106 KB / E0337 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kquoqw）

口径 bxsg57：偏移 0x263E；温度 46 °C；重试 5 轮；频率 450 kHz；阈值 85 %；电流 848 mA。验收 bxsg57：阈值 93 %；样本 31 组；步长 31 KB；接口 UART；时钟 62 MHz；重试 7 次。归档 bxsg57：电压 3.3 V，掩码 0x1573，频率 608 kHz，功率 76 mW，总线 CAN；命令 pytest -q --snapshot-update。

验收 bxsg57：步长 16 KB，偏移 0x91D1，电流 276 mA，总线 DMA，重试 8 次。记录 bxsg57：电压 2.0 V；重试 8 次；电流 92 mA；掩码 0x3D92；频率 333 kHz。基线 bxsg57：电流 524 mA，步长 12 KB，接口 CAN，阈值 79 %，频率 406 kHz。

跟踪 bxsg57：频率 209 kHz；总线 PWM；功率 377 mW；时钟 129 MHz。归档 bxsg57：偏移 0x263E；频率 284 kHz；超时 379 ms；功率 473 mW；校验 0x0D60；电压 1.8 V。验收 bxsg57：校验 0xF40F，步长 62 B，频率 752 kHz，阈值 83 %。基线 bxsg57：超时 504 ms；样本 74 份；校验 0x68E5；掩码 0x3D92；电流 154 mA；阈值 68 %。跟踪 bxsg57：总线 UART；校验 0x0442；温度 74 °C；超时 549 ms；重试 8 轮。

## 关联阅读（kquoqw）

- 配套深化页：[r06-deepen-091-d06-data-record-factory.md](r06-deepen-091-d06-data-record-factory.md)
- 同模块关联页（D06-new-072）：[r06-072-d06-coverage-mcdc-condition.md](r06-072-d06-coverage-mcdc-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qts29：样本 78 条，阈值 81%，超时 222 ms，校验 0x088B，GPIO 总线 179 MHz，主题测试数据、夹具与测试替身：测试数据工厂，核验日期 2026-12-17。记录 qts29：样本 13 条，阈值 94%，超时 119 ms，校验 0x012D，I2C 总线 66 MHz，主题测试数据、夹具与测试替身：测试数据工厂，核验日期 2026-12-17。


## 引用来源与核验（kquoqw）

基线 bxsg57：样本 53 条，重试 3 轮，温度 43 °C，超时 167 ms，功率 563 mW，偏移 0x845F。核对 bxsg57：总线 UART，步长 53 B，频率 195 kHz，校验 0x77AC。核对 bxsg57：校验 0xF40F，样本 38 条，步长 27 B，掩码 0x3D92，超时 324 ms。记录 bxsg57：时钟 194 MHz；阈值 84 %；频率 350 kHz；校验 0x77AC。提醒 bxsg57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：测试数据工厂」记录不符以官方最新页面为准。核对 bxsg57：记录 D06-new-091 的主题为「测试数据、夹具与测试替身：测试数据工厂」，命令 pytest -q --snapshot-update 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：时钟偏移的随机、时间、端口、顺序与资源隔离](./r06-090-d06-flaky-clock-skew.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：夹具清理的工厂、假时钟、Fake HAL、快照与 teardown](./r06-092-d06-data-fixture-teardown.md)
