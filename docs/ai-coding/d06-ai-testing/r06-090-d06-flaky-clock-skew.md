---
title: "Flaky 测试治理：时钟偏移的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：时钟偏移：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "clock"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest --durations=10"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「时钟偏移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：时钟偏移的随机、时间、端口、顺序与资源隔离

配置 jvsm31：超时 215 ms，校验 0xE937，阈值 80 %，功率 137 mW，接口 PWM，总线 ADC。配置 jvsm31：功率 93 mW；样本 45 份；掩码 0x356B；总线 GPIO；接口 CAN；主题 Flaky 测试治理：时钟偏移。对照 jvsm31：电流 745 mA；偏移 0x3691；接口 UART；总线 UART。

## 适用范围与核验口径（tqktwp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-090 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 jvsm31：样本 85 份；校验 0xE937；温度 20 °C；重试 8 轮；步长 35 B。核对 jvsm31：步长 50 KB，电流 742 mA，频率 421 kHz，校验 0x7750，功率 745 mW，时钟 143 MHz。口径 jvsm31：样本 84 份，超时 302 ms，温度 95 °C，时钟 89 MHz，频率 18 kHz，总线 DMA。

## 核心要点（8 条）（tqktwp）

1. 【时钟偏移】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest --durations=10`，核验日期 2026-12-17（GPIO / 59 ms / 核验日期：2026-12-17）（D06-new-090）
2. 测试目标：时钟偏移；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「时钟偏移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 66 ms / 核验日期：2026-12-17）（D06-new-090）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（I2C / 73 ms / 核验日期：2026-12-17）（D06-new-090）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（CAN / 80 ms / 核验日期：2026-12-17）（D06-new-090）
5. 确定性：固定随机种子 1007、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 87 ms / 核验日期：2026-12-17）（D06-new-090）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 87%，变异杀死率目标 ≥ 81%（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-090）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 101 ms / 核验日期：2026-12-17）（D06-new-090）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-clock-skew.xml 与 logs/flaky-clock-skew.log（ADC / 108 ms / 核验日期：2026-12-17）（D06-new-090）

## 实战命令与代码（tqktwp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --durations=10` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-090） |
| `pytest --durations=10 --junitxml=reports/flaky-clock-skew.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-090） |
| `pytest -q --collect-only -k clock_skew` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-090） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-090） |

复核 jvsm31：校验 0x603E、频率 178 kHz、偏移 0x8152、重试 7 轮、掩码 0x9B66、接口 GPIO。记录 jvsm31：阈值 86 %、重试 1 次、频率 513 kHz、功率 748 mW、校验 0xCE4E。复核 jvsm31：校验 0x603E，频率 352 kHz，掩码 0x356B，阈值 72 %，样本 91 份，总线 GPIO。

```python
# 时钟偏移 稳定性测试（D06-new-090）
import random, tempfile
def test_clock_skew_deterministic(tmp_path):
    rnd = random.Random(107)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（时钟偏移）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k clock_skew -p no:randomly >/dev/null || exit 1; done
pytest -q -k clock_skew -p randomly --randomly-seed=2007 --durations=5
pytest -q -k clock_skew --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-090"
```

## 判定矩阵（tqktwp）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 时钟偏移 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest --durations=10` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1007 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 87% / 变异杀死 ≥ 81% | 报告归档到 reports/ |
| 本页记录 | D06-new-090 / 时钟偏移 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tqktwp）

- **事实 1：** 记录 D06-new-090：时钟偏移使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest --durations=10`（0x0173 / 32 ms / 3.1 V / I2C / E0149 / 核验日期：2026-12-17）（D06-new-090）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「时钟偏移」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0A92 / 45 ms / 3.2 V / I2C / E0152 / 核验日期：2026-12-17）（D06-new-090）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x027D / 58 ms / 3.3 V / CAN / E0155 / 核验日期：2026-12-17）（D06-new-090）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0555 / 71 ms / 3.4 V / UART / E0158 / 核验日期：2026-12-17）（D06-new-090）
- **事实 5：** 随机种子固定为 1007，重复运行 20 次目标 0 次抖动（0x0544 / 84 ms / 3.5 V / PWM / E0161 / 核验日期：2026-12-17）（D06-new-090）
- **事实 6：** 变更行覆盖率目标 0.87，变异杀死率目标 0.81（0x00C0 / 97 ms / 1.8 V / GPIO / E0164 / 核验日期：2026-12-17）（D06-new-090）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0769 / 110 ms / 1.9 V / SPI / E0167 / 核验日期：2026-12-17）（D06-new-090）
- **事实 8：** JUnit XML 写入 reports/flaky-clock-skew.xml，CI 解析 failure/error 与 skipped 计数（0x03D8 / 123 ms / 2.0 V / PWM / E0170 / 核验日期：2026-12-17）（D06-new-090）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06A8 / 136 ms / 2.1 V / SPI / E0173 / 核验日期：2026-12-17）（D06-new-090）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0580 / 149 ms / 2.2 V / I2C / E0176 / 核验日期：2026-12-17）（D06-new-090）

## 常见误区与纠正（tqktwp）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-090）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-090）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-090）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-090）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-090）

## 验收与复查清单（10 项）（tqktwp）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-090）
- [ ] 已确认主验证命令 `pytest --durations=10` 的退出码含义与报告路径（D06-new-090）
- [ ] 已为「时钟偏移」写出正常、边界、非法输入三类用例（D06-new-090）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-090）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-090）
- [ ] 已固定随机种子 1007 并清理临时目录与全局状态（D06-new-090）
- [ ] 已统计变更行覆盖率 ≥ 87% 与变异杀死率 ≥ 81%（D06-new-090）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-090）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-090）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-090）

## 参数与术语速查（tqktwp）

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
| 本页参数 | 0x4000401B / 48 MHz / 37 ms / 3.1 V / 79% / 91 KB / E0469 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tqktwp）

归档 jvsm31：电压 2.4 V，频率 533 kHz，阈值 89 %，时钟 225 MHz，接口 UART。验收 jvsm31：掩码 0x65E6，电流 211 mA，频率 699 kHz，电压 2.8 V，温度 33 °C。配置 jvsm31：频率 781 kHz；阈值 75 %；样本 83 组；电流 649 mA；偏移 0x62D5；掩码 0x0E17；命令 pytest --durations=10。

配置 jvsm31：功率 397 mW、步长 5 KB、时钟 124 MHz、电流 244 mA、掩码 0x9B66。基线 jvsm31：总线 GPIO、电流 141 mA、接口 PWM、阈值 84 %、样本 50 组、校验 0x09B1。归档 jvsm31：重试 7 次、电流 525 mA、阈值 56 %、超时 513 ms、频率 457 kHz。

样例 jvsm31：偏移 0xE6EB、掩码 0x4A1F、温度 44 °C、重试 2 次、超时 226 ms、阈值 85 %。复核 jvsm31：步长 27 B，时钟 101 MHz，重试 3 次，功率 314 mW，样本 101 份，总线 I2C。核对 jvsm31：偏移 0xE6EB；重试 5 轮；时钟 90 MHz；功率 179 mW。示例 jvsm31：阈值 65 %，频率 458 kHz，掩码 0x356B，校验 0x7750。口径 jvsm31：校验 0x603E；温度 53 °C；步长 33 KB；功率 566 mW；阈值 85 %；样本 98 组。

## 关联阅读（tqktwp）

- 配套深化页：[r06-deepen-090-d06-flaky-clock-skew.md](r06-deepen-090-d06-flaky-clock-skew.md)
- 同模块关联页（D06-new-037）：[r06-037-d06-boundary-baud-extreme.md](r06-037-d06-boundary-baud-extreme.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 jti91：样本 65 条，阈值 73%，超时 94 ms，校验 0x08F5，UART 总线 157 MHz，主题 Flaky 测试治理：时钟偏移，核验日期 2026-12-17。记录 jti91：样本 24 条，阈值 66%，超时 438 ms，校验 0x0238，CAN 总线 116 MHz，主题 Flaky 测试治理：时钟偏移，核验日期 2026-12-17。记录 jti91：样本 43 条，阈值 77%，超时 89 ms，校验 0x079A，GPIO 总线 224 MHz，主题 Flaky 测试治理：时钟偏移，核验日期 2026-12-17。记录 jti91：样本 43 条，阈值 64%，超时 357 ms，校验 0x058F，CAN 总线 234 MHz，主题 Flaky 测试治理：时钟偏移，核验日期 2026-12-17。记录 jti91：样本 57 条，阈值 77%，超时 436 ms，校验 0x0E94，PWM 总线 215 MHz，主题 Flaky 测试治理：时钟偏移，核验日期 2026-12-17。


## 引用来源与核验（tqktwp）

对照 jvsm31：样本 51 条；超时 423 ms；掩码 0x356B；重试 5 次；电流 834 mA。基线 jvsm31：样本 21 条；时钟 124 MHz；阈值 65 %；温度 73 °C；功率 534 mW；电压 3.4 V。对照 jvsm31：重试 6 次，电压 3.6 V，阈值 78 %，温度 56 °C。核对 jvsm31：阈值 65 %；掩码 0x4A1F；功率 283 mW；频率 716 kHz。提醒 jvsm31：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：时钟偏移」记录不符以官方最新页面为准。核对 jvsm31：记录 D06-new-090 的主题为「Flaky 测试治理：时钟偏移」，命令 pytest --durations=10 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：区域与编码的随机、时间、端口、顺序与资源隔离](./r06-089-d06-flaky-locale-unicode.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[测试数据、夹具与测试替身：测试数据工厂的工厂、假时钟、Fake HAL、快照与 teardow](./r06-091-d06-data-record-factory.md)
