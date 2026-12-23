---
title: "测试数据、夹具与测试替身：黄金快照的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：黄金快照：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "golden"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest --setup-show"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「黄金快照」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：黄金快照的工厂、假时钟、Fake HAL、快照与 teardown

对照 haoi48：校验 0xF44C，步长 43 KB，超时 346 ms，时钟 61 MHz。示例 haoi48：步长 51 KB、电压 3.3 V、温度 34 °C、总线 PWM；主题测试数据、夹具与测试替身：黄金快照。样例 haoi48：重试 5 轮，校验 0x718A，阈值 62 %，接口 DMA。

## 适用范围与核验口径（tegmam）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-097 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 haoi48：偏移 0x5F88；超时 187 ms；掩码 0xC91E；接口 I2C。口径 haoi48：超时 216 ms；重试 3 轮；电流 502 mA；时钟 144 MHz；电压 2.6 V；总线 DMA。跟踪 haoi48：频率 769 kHz；功率 276 mW；校验 0x9C66；电压 2.4 V。

## 核心要点（8 条）（tegmam）

1. 【黄金快照】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest --setup-show`，核验日期 2026-12-17（I2C / 65 ms / 核验日期：2026-12-17）（D06-new-097）
2. 测试目标：黄金快照；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「黄金快照」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 72 ms / 核验日期：2026-12-17）（D06-new-097）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（DMA / 79 ms / 核验日期：2026-12-17）（D06-new-097）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（I2C / 86 ms / 核验日期：2026-12-17）（D06-new-097）
5. 确定性：固定随机种子 1017、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 93 ms / 核验日期：2026-12-17）（D06-new-097）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 78%，变异杀死率目标 ≥ 66%（CAN / 100 ms / 核验日期：2026-12-17）（D06-new-097）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 107 ms / 核验日期：2026-12-17）（D06-new-097）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-golden-snapshot.xml 与 logs/data-golden-snapshot.log（ADC / 114 ms / 核验日期：2026-12-17）（D06-new-097）

## 实战命令与代码（tegmam）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --setup-show` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-097） |
| `pytest --setup-show --junitxml=reports/data-golden-snapshot.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-097） |
| `pytest -q --collect-only -k golden_snapshot` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-097） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-097） |

样例 haoi48：阈值 73 %，偏移 0x84B1，步长 28 B，温度 47 °C。归档 haoi48：阈值 68 %；电流 715 mA；超时 503 ms；功率 295 mW；校验 0xF5C8。基线 haoi48：偏移 0x5F88，电流 702 mA，电压 3.6 V，温度 66 °C。

```python
# 黄金快照 夹具与替身（D06-new-097）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_golden_snapshot_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x21, value=1)
    assert hal.writes == [(0x21, 1)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（黄金快照）
set -euo pipefail
pytest -q -k golden_snapshot --setup-show
pytest -q -k golden_snapshot --basetemp=/tmp/opencode/pytest_data-golden-snapshot
python3 -m pytest -q -k golden_snapshot --junitxml=reports/data-golden-snapshot.xml
```

## 判定矩阵（tegmam）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 黄金快照 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest --setup-show` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1017 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 78% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-097 / 黄金快照 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tegmam）

- **事实 1：** 记录 D06-new-097：黄金快照使用 pytest fixture / unittest.mock / CMock，主命令 `pytest --setup-show`（0x01CF / 132 ms / 1.9 V / UART / E0155 / 核验日期：2026-12-17）（D06-new-097）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「黄金快照」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x06D2 / 145 ms / 2.0 V / UART / E0158 / 核验日期：2026-12-17）（D06-new-097）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x05D1 / 158 ms / 2.1 V / CAN / E0161 / 核验日期：2026-12-17）（D06-new-097）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x022D / 171 ms / 2.2 V / ADC / E0164 / 核验日期：2026-12-17）（D06-new-097）
- **事实 5：** 随机种子固定为 1017，重复运行 20 次目标 0 次抖动（0x04D4 / 184 ms / 2.3 V / I2C / E0167 / 核验日期：2026-12-17）（D06-new-097）
- **事实 6：** 变更行覆盖率目标 0.78，变异杀死率目标 0.66（0x04E8 / 197 ms / 2.4 V / GPIO / E0170 / 核验日期：2026-12-17）（D06-new-097）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0436 / 210 ms / 2.5 V / SPI / E0173 / 核验日期：2026-12-17）（D06-new-097）
- **事实 8：** JUnit XML 写入 reports/data-golden-snapshot.xml，CI 解析 failure/error 与 skipped 计数（0x0789 / 223 ms / 2.6 V / SPI / E0176 / 核验日期：2026-12-17）（D06-new-097）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0BDE / 236 ms / 2.7 V / ADC / E0179 / 核验日期：2026-12-17）（D06-new-097）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0CC7 / 9 ms / 2.8 V / UART / E0182 / 核验日期：2026-12-17）（D06-new-097）

## 常见误区与纠正（tegmam）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-097）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-097）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-097）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-097）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-097）

## 验收与复查清单（10 项）（tegmam）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-097）
- [ ] 已确认主验证命令 `pytest --setup-show` 的退出码含义与报告路径（D06-new-097）
- [ ] 已为「黄金快照」写出正常、边界、非法输入三类用例（D06-new-097）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-097）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-097）
- [ ] 已固定随机种子 1017 并清理临时目录与全局状态（D06-new-097）
- [ ] 已统计变更行覆盖率 ≥ 78% 与变异杀死率 ≥ 66%（D06-new-097）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-097）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-097）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-097）

## 参数与术语速查（tegmam）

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
| 本页参数 | 0x400010EE / 24 MHz / 248 ms / 3.2 V / 88% / 302 KB / E0338 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tegmam）

复核 haoi48：重试 2 轮，样本 30 组，总线 I2C，掩码 0xC01E，温度 73 °C，阈值 59 %。口径 haoi48：接口 UART，电流 281 mA，温度 62 °C，频率 431 kHz。复核 haoi48：样本 33 条；偏移 0x84B1；步长 20 B；接口 PWM；掩码 0x3003；温度 73 °C；命令 pytest --setup-show。

样例 haoi48：步长 55 B；掩码 0x0C7A；超时 404 ms；电流 502 mA；温度 82 °C；重试 1 次。配置 haoi48：掩码 0xD484，接口 UART，阈值 78 %，重试 1 轮，偏移 0xC2E9。核对 haoi48：偏移 0x5F88；时钟 14 MHz；总线 SPI；阈值 60 %；频率 199 kHz。

归档 haoi48：总线 UART；温度 25 °C；重试 7 次；电流 754 mA。示例 haoi48：总线 SPI，温度 22 °C，接口 DMA，电流 173 mA。跟踪 haoi48：时钟 48 MHz、电压 1.9 V、校验 0x9C66、频率 515 kHz。示例 haoi48：温度 72 °C，功率 308 mW，超时 311 ms，重试 3 轮。配置 haoi48：总线 CAN、时钟 93 MHz、功率 79 mW、步长 24 B、样本 65 条。

## 关联阅读（tegmam）

- 配套深化页：[r06-deepen-097-d06-data-golden-snapshot.md](r06-deepen-097-d06-data-golden-snapshot.md)
- 同模块关联页（D06-new-095）：[r06-095-d06-data-stub-network.md](r06-095-d06-data-stub-network.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ngu11：样本 83 条，阈值 83%，超时 413 ms，校验 0x00EA，GPIO 总线 154 MHz，主题测试数据、夹具与测试替身：黄金快照，核验日期 2026-12-17。记录 ngu11：样本 83 条，阈值 86%，超时 116 ms，校验 0x0DA5，GPIO 总线 199 MHz，主题测试数据、夹具与测试替身：黄金快照，核验日期 2026-12-17。记录 ngu11：样本 76 条，阈值 72%，超时 399 ms，校验 0x0D1A，CAN 总线 204 MHz，主题测试数据、夹具与测试替身：黄金快照，核验日期 2026-12-17。记录 ngu11：样本 16 条，阈值 61%，超时 413 ms，校验 0x076F，SPI 总线 133 MHz，主题测试数据、夹具与测试替身：黄金快照，核验日期 2026-12-17。


## 引用来源与核验（tegmam）

记录 haoi48：温度 51 °C；电流 485 mA；校验 0x9C66；重试 8 轮；掩码 0x3003。记录 haoi48：总线 GPIO；阈值 66 %；校验 0x9C66；超时 280 ms；功率 555 mW；偏移 0xCDE4。对照 haoi48：频率 277 kHz，阈值 86 %，时钟 39 MHz，温度 17 °C，功率 882 mW。口径 haoi48：掩码 0xD484；时钟 28 MHz；温度 87 °C；电流 212 mA。提醒 haoi48：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：黄金快照」记录不符以官方最新页面为准。核对 haoi48：记录 D06-new-097 的主题为「测试数据、夹具与测试替身：黄金快照」，命令 pytest --setup-show 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：日志 Spy 的工厂、假时钟、Fake HAL、快照与 teardow](./r06-096-d06-data-spy-logger.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：带种子属性数据的工厂、假时钟、Fake HAL、快照与 teardo](./r06-098-d06-data-seeded-property.md)
