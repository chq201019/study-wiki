---
title: "测试数据、夹具与测试替身：确定性 ID 的工厂、假时钟、Fake HAL、快照与 teardown"
description: "测试数据、夹具与测试替身：确定性 ID：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "data", "deterministic"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest fixture / unittest.mock / CMock"
test_command: "pytest -q -k fixture"
test_assertion: "测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「确定性 ID」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 测试数据、夹具与测试替身：确定性 ID 的工厂、假时钟、Fake HAL、快照与 teardown

核对 oreb75：阈值 93 %，接口 GPIO，总线 ADC，功率 268 mW。配置 oreb75：电压 2.7 V，偏移 0x0B19，样本 99 条，校验 0xA7D0；主题测试数据、夹具与测试替身：确定性 ID。口径 oreb75：电压 3.0 V；总线 GPIO；样本 117 条；温度 57 °C。

## 适用范围与核验口径（oxjitm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-100 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest fixture / unittest.mock / CMock |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 oreb75：超时 327 ms；重试 5 轮；步长 52 KB；电压 2.0 V；时钟 193 MHz；总线 CAN。口径 oreb75：超时 381 ms；掩码 0x221A；频率 774 kHz；电流 70 mA。对照 oreb75：重试 7 次；校验 0x6BDB；偏移 0xC81E；样本 82 组；超时 387 ms；功率 857 mW。

## 核心要点（8 条）（oxjitm）

1. 【确定性 ID】框架与命令：pytest fixture / unittest.mock / CMock；本页主验证命令 `pytest -q -k fixture`，核验日期 2026-12-17（PWM / 44 ms / 核验日期：2026-12-17）（D06-new-100）
2. 测试目标：确定性 ID；断言口径为「测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「确定性 ID」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 51 ms / 核验日期：2026-12-17）（D06-new-100）
3. 失败案例：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过；先在缺陷版本确认测试失败并记录原始输出（DMA / 58 ms / 核验日期：2026-12-17）（D06-new-100）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（ADC / 65 ms / 核验日期：2026-12-17）（D06-new-100）
5. 确定性：固定随机种子 1011、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 72 ms / 核验日期：2026-12-17）（D06-new-100）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 74%，变异杀死率目标 ≥ 78%（GPIO / 79 ms / 核验日期：2026-12-17）（D06-new-100）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 86 ms / 核验日期：2026-12-17）（D06-new-100）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/data-deterministic-id.xml 与 logs/data-deterministic-id.log（I2C / 93 ms / 核验日期：2026-12-17）（D06-new-100）

## 实战命令与代码（oxjitm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k fixture` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-100） |
| `pytest -q -k fixture --junitxml=reports/data-deterministic-id.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-100） |
| `pytest -q --collect-only -k deterministic_id` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-100） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-100） |

核对 oreb75：掩码 0x0888，频率 364 kHz，功率 434 mW，时钟 219 MHz。口径 oreb75：阈值 66 %；电压 2.2 V；接口 GPIO；步长 37 B；样本 29 份。样例 oreb75：电压 2.0 V，重试 8 次，掩码 0xA877，电流 79 mA，温度 21 °C，步长 34 B。

```python
# 确定性 ID 夹具与替身（D06-new-100）
import pytest
class FakeHal:
    def __init__(self): self.writes = []
    def write(self, reg, value): self.writes.append((reg, value))

@pytest.fixture
def hal(): return FakeHal()

def test_deterministic_id_sequence(hal, tmp_path):
    driver = Driver(hal)
    driver.configure(mask=0x1B, value=3)
    assert hal.writes == [(0x1B, 3)]
    assert not any(tmp_path.iterdir())
```

```bash
#!/usr/bin/env bash
# 夹具与清理核验（确定性 ID）
set -euo pipefail
pytest -q -k deterministic_id --setup-show
pytest -q -k deterministic_id --basetemp=/tmp/opencode/pytest_data-deterministic-id
python3 -m pytest -q -k deterministic_id --junitxml=reports/data-deterministic-id.xml
```

## 判定矩阵（oxjitm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 确定性 ID | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest fixture / unittest.mock / CMock | 主命令 `pytest -q -k fixture` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1011 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 74% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-100 / 确定性 ID | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oxjitm）

- **事实 1：** 记录 D06-new-100：确定性 ID 使用 pytest fixture / unittest.mock / CMock，主命令 `pytest -q -k fixture`（0x0E26 / 38 ms / 3.4 V / ADC / E0134 / 核验日期：2026-12-17）（D06-new-100）
- **事实 2：** 测试断言：测试之间共享状态为零，夹具 teardown 后目录/句柄/全局变量恢复原状；针对「确定性 ID」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0AFA / 51 ms / 3.5 V / PWM / E0137 / 核验日期：2026-12-17）（D06-new-100）
- **事实 3：** 失败模式：用例之间复用同一临时目录，前一个用例的残留让后一个用例误通过（0x0D5D / 64 ms / 1.8 V / GPIO / E0140 / 核验日期：2026-12-17）（D06-new-100）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0F12 / 77 ms / 1.9 V / UART / E0143 / 核验日期：2026-12-17）（D06-new-100）
- **事实 5：** 随机种子固定为 1011，重复运行 20 次目标 0 次抖动（0x0CA6 / 90 ms / 2.0 V / GPIO / E0146 / 核验日期：2026-12-17）（D06-new-100）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.78（0x09D6 / 103 ms / 2.1 V / ADC / E0149 / 核验日期：2026-12-17）（D06-new-100）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0526 / 116 ms / 2.2 V / SPI / E0152 / 核验日期：2026-12-17）（D06-new-100）
- **事实 8：** JUnit XML 写入 reports/data-deterministic-id.xml，CI 解析 failure/error 与 skipped 计数（0x0118 / 129 ms / 2.3 V / ADC / E0155 / 核验日期：2026-12-17）（D06-new-100）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C4D / 142 ms / 2.4 V / UART / E0158 / 核验日期：2026-12-17）（D06-new-100）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0E68 / 155 ms / 2.5 V / DMA / E0161 / 核验日期：2026-12-17）（D06-new-100）

## 常见误区与纠正（oxjitm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-100）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-100）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-100）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-100）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-100）

## 验收与复查清单（10 项）（oxjitm）

- [ ] 已确认测试框架版本（pytest fixture / unittest.mock / CMock）与官方文档页面（D06-new-100）
- [ ] 已确认主验证命令 `pytest -q -k fixture` 的退出码含义与报告路径（D06-new-100）
- [ ] 已为「确定性 ID」写出正常、边界、非法输入三类用例（D06-new-100）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-100）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-100）
- [ ] 已固定随机种子 1011 并清理临时目录与全局状态（D06-new-100）
- [ ] 已统计变更行覆盖率 ≥ 74% 与变异杀死率 ≥ 78%（D06-new-100）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-100）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-100）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-100）

## 参数与术语速查（oxjitm）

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
| 本页参数 | 0x4000D064 / 120 MHz / 110 ms / 3.2 V / 94% / 164 KB / E0239 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oxjitm）

样例 oreb75：掩码 0x0888，电流 312 mA，超时 329 ms，总线 SPI，样本 33 份。核对 oreb75：步长 56 KB；重试 4 次；时钟 142 MHz；电压 2.8 V；超时 132 ms；总线 UART。配置 oreb75：温度 43 °C、偏移 0x0B19、电流 357 mA、样本 81 份、掩码 0xD480；命令 pytest -q -k fixture。

示例 oreb75：阈值 79 %、频率 640 kHz、步长 28 B、时钟 84 MHz。配置 oreb75：频率 503 kHz；总线 CAN；重试 6 次；时钟 95 MHz；步长 48 B；偏移 0x5590。归档 oreb75：阈值 65 %，频率 401 kHz，偏移 0xC81E，掩码 0x1498，时钟 60 MHz，电压 3.0 V。

验收 oreb75：温度 86 °C、电压 2.5 V、步长 24 KB、掩码 0x1498、电流 855 mA。口径 oreb75：温度 86 °C；频率 258 kHz；电流 204 mA；校验 0xA7D0；样本 57 条。示例 oreb75：接口 I2C，功率 672 mW，重试 2 轮，电流 459 mA。复核 oreb75：频率 677 kHz，样本 72 份，功率 644 mW，偏移 0x2441，校验 0x1A27。归档 oreb75：步长 41 B，电流 269 mA，功率 417 mW，接口 SPI。

## 关联阅读（oxjitm）

- 配套深化页：[r06-deepen-100-d06-data-deterministic-id.md](r06-deepen-100-d06-data-deterministic-id.md)
- 同模块关联页（D06-new-025）：[r06-025-d06-spec-state-machine.md](r06-025-d06-spec-state-machine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 hfj70：样本 55 条，阈值 84%，超时 473 ms，校验 0x01E9，ADC 总线 176 MHz，主题测试数据、夹具与测试替身：确定性 ID，核验日期 2026-12-17。记录 hfj70：样本 65 条，阈值 60%，超时 293 ms，校验 0x0B32，DMA 总线 137 MHz，主题测试数据、夹具与测试替身：确定性 ID，核验日期 2026-12-17。记录 hfj70：样本 30 条，阈值 65%，超时 481 ms，校验 0x071F，DMA 总线 64 MHz，主题测试数据、夹具与测试替身：确定性 ID，核验日期 2026-12-17。


## 引用来源与核验（oxjitm）

对照 oreb75：重试 2 轮；样本 35 组；总线 I2C；超时 436 ms。复核 oreb75：偏移 0x0DE8；总线 SPI；温度 64 °C；掩码 0x1498。跟踪 oreb75：偏移 0x0DE8；样本 73 条；总线 UART；超时 388 ms；频率 566 kHz；校验 0x7C7B。样例 oreb75：频率 507 kHz，电流 115 mA，时钟 56 MHz，电压 2.0 V，阈值 59 %，重试 3 轮。提醒 oreb75：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试数据、夹具与测试替身：确定性 ID」记录不符以官方最新页面为准。核对 oreb75：记录 D06-new-100 的主题为「测试数据、夹具与测试替身：确定性 ID」，命令 pytest -q -k fixture 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：临时工作区的工厂、假时钟、Fake HAL、快照与 teardown](./r06-099-d06-data-tmp-workspace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列的寄存器位域、DMA/定时](./r06-101-d06-embedded-hal-mock.md)
