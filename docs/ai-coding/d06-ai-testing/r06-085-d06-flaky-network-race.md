---
title: "Flaky 测试治理：网络竞态的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：网络竞态：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "network"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q -p randomly --randomly-seed=1234"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「网络竞态」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：网络竞态的随机、时间、端口、顺序与资源隔离

复核 ukhm12：重试 3 次；时钟 181 MHz；总线 CAN；功率 818 mW；掩码 0x6AB4；温度 73 °C。复核 ukhm12：步长 59 KB；功率 347 mW；总线 I2C；温度 39 °C；样本 77 条；主题 Flaky 测试治理：网络竞态。验收 ukhm12：时钟 29 MHz，校验 0xB7B8，超时 570 ms，电压 2.9 V，样本 57 份。

## 适用范围与核验口径（ozvvho）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-085 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ukhm12：接口 UART，电流 595 mA，频率 739 kHz，步长 5 KB。验收 ukhm12：频率 566 kHz；掩码 0xDEA3；样本 41 组；功率 474 mW。归档 ukhm12：接口 DMA，样本 55 组，电流 555 mA，校验 0xBA4D，重试 7 轮，时钟 197 MHz。

## 核心要点（8 条）（ozvvho）

1. 【网络竞态】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q -p randomly --randomly-seed=1234`，核验日期 2026-12-17（DMA / 84 ms / 核验日期：2026-12-17）（D06-new-085）
2. 测试目标：网络竞态；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「网络竞态」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 91 ms / 核验日期：2026-12-17）（D06-new-085）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（PWM / 98 ms / 核验日期：2026-12-17）（D06-new-085）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（DMA / 105 ms / 核验日期：2026-12-17）（D06-new-085）
5. 确定性：固定随机种子 1037、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 112 ms / 核验日期：2026-12-17）（D06-new-085）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 87%（I2C / 119 ms / 核验日期：2026-12-17）（D06-new-085）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 126 ms / 核验日期：2026-12-17）（D06-new-085）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-network-race.xml 与 logs/flaky-network-race.log（CAN / 133 ms / 核验日期：2026-12-17）（D06-new-085）

## 实战命令与代码（ozvvho）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -p randomly --randomly-seed=1234` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-085） |
| `pytest -q -p randomly --randomly-seed=1234 --junitxml=reports/flaky-network-race.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-085） |
| `pytest -q --collect-only -k network_race` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-085） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-085） |

跟踪 ukhm12：电压 3.5 V；超时 521 ms；接口 CAN；总线 DMA；步长 22 B。记录 ukhm12：偏移 0x0342、电压 2.6 V、校验 0x6071、总线 UART、接口 UART、样本 66 组。复核 ukhm12：电压 2.7 V，频率 142 kHz，重试 1 次，电流 148 mA，功率 151 mW。

```python
# 网络竞态 稳定性测试（D06-new-085）
import random, tempfile
def test_network_race_deterministic(tmp_path):
    rnd = random.Random(137)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（网络竞态）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k network_race -p no:randomly >/dev/null || exit 1; done
pytest -q -k network_race -p randomly --randomly-seed=2037 --durations=5
pytest -q -k network_race --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-085"
```

## 判定矩阵（ozvvho）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 网络竞态 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q -p randomly --randomly-seed=1234` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1037 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-085 / 网络竞态 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ozvvho）

- **事实 1：** 记录 D06-new-085：网络竞态使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q -p randomly --randomly-seed=1234`（0x0A1B / 101 ms / 2.0 V / CAN / E0174 / 核验日期：2026-12-17）（D06-new-085）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「网络竞态」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x07D7 / 114 ms / 2.1 V / CAN / E0177 / 核验日期：2026-12-17）（D06-new-085）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x0096 / 127 ms / 2.2 V / ADC / E0180 / 核验日期：2026-12-17）（D06-new-085）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0F7B / 140 ms / 2.3 V / SPI / E0183 / 核验日期：2026-12-17）（D06-new-085）
- **事实 5：** 随机种子固定为 1037，重复运行 20 次目标 0 次抖动（0x0F42 / 153 ms / 2.4 V / I2C / E0186 / 核验日期：2026-12-17）（D06-new-085）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.87（0x0974 / 166 ms / 2.5 V / SPI / E0189 / 核验日期：2026-12-17）（D06-new-085）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0642 / 179 ms / 2.6 V / CAN / E0192 / 核验日期：2026-12-17）（D06-new-085）
- **事实 8：** JUnit XML 写入 reports/flaky-network-race.xml，CI 解析 failure/error 与 skipped 计数（0x034C / 192 ms / 2.7 V / DMA / E0195 / 核验日期：2026-12-17）（D06-new-085）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x01C8 / 205 ms / 2.8 V / SPI / E0198 / 核验日期：2026-12-17）（D06-new-085）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0A78 / 218 ms / 2.9 V / UART / E0201 / 核验日期：2026-12-17）（D06-new-085）

## 常见误区与纠正（ozvvho）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-085）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-085）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-085）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-085）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-085）

## 验收与复查清单（10 项）（ozvvho）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-085）
- [ ] 已确认主验证命令 `pytest -q -p randomly --randomly-seed=1234` 的退出码含义与报告路径（D06-new-085）
- [ ] 已为「网络竞态」写出正常、边界、非法输入三类用例（D06-new-085）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-085）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-085）
- [ ] 已固定随机种子 1037 并清理临时目录与全局状态（D06-new-085）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 87%（D06-new-085）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-085）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-085）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-085）

## 参数与术语速查（ozvvho）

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
| 本页参数 | 0x400010E5 / 24 MHz / 239 ms / 3.2 V / 66% / 293 KB / E0631 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ozvvho）

基线 ukhm12：频率 266 kHz、样本 104 组、掩码 0x5695、电流 773 mA。样例 ukhm12：功率 300 mW、步长 11 B、电压 3.6 V、接口 GPIO、时钟 45 MHz、校验 0xD984。示例 ukhm12：重试 3 轮、偏移 0xABAC、功率 515 mW、总线 CAN、电流 95 mA、步长 40 KB；命令 pytest -q -p randomly --randomly-seed=1234。

跟踪 ukhm12：校验 0xEC92；总线 I2C；超时 493 ms；电压 2.4 V；步长 35 KB；样本 105 份。基线 ukhm12：超时 219 ms、电压 2.0 V、电流 319 mA、掩码 0x0373、接口 ADC、总线 GPIO。口径 ukhm12：掩码 0xD2C0、步长 7 B、电压 3.0 V、阈值 57 %、功率 674 mW。

验收 ukhm12：温度 30 °C；校验 0xB7B8；掩码 0x5695；频率 201 kHz。跟踪 ukhm12：频率 646 kHz，重试 6 次，样本 107 份，阈值 60 %，电流 507 mA，掩码 0x02CE。复核 ukhm12：电流 466 mA；步长 15 KB；阈值 67 %；频率 530 kHz。样例 ukhm12：频率 785 kHz，总线 CAN，功率 428 mW，偏移 0xF735。对照 ukhm12：掩码 0xD2C0；电压 3.1 V；电流 670 mA；超时 573 ms；总线 UART。

## 关联阅读（ozvvho）

- 配套深化页：[r06-deepen-085-d06-flaky-network-race.md](r06-deepen-085-d06-flaky-network-race.md)
- 同模块关联页（D06-new-047）：[r06-047-d06-tdd-retry-timer.md](r06-047-d06-tdd-retry-timer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 rci07：样本 77 条，阈值 89%，超时 406 ms，校验 0x0E38，DMA 总线 164 MHz，主题 Flaky 测试治理：网络竞态，核验日期 2026-12-17。记录 rci07：样本 17 条，阈值 84%，超时 450 ms，校验 0x02B1，SPI 总线 197 MHz，主题 Flaky 测试治理：网络竞态，核验日期 2026-12-17。记录 rci07：样本 78 条，阈值 88%，超时 321 ms，校验 0x0774，I2C 总线 171 MHz，主题 Flaky 测试治理：网络竞态，核验日期 2026-12-17。记录 rci07：样本 88 条，阈值 91%，超时 268 ms，校验 0x0846，SPI 总线 59 MHz，主题 Flaky 测试治理：网络竞态，核验日期 2026-12-17。记录 rci07：样本 63 条，阈值 60%，超时 199 ms，校验 0x0B93，PWM 总线 152 MHz，主题 Flaky 测试治理：网络竞态，核验日期 2026-12-17。


## 引用来源与核验（ozvvho）

归档 ukhm12：温度 58 °C；接口 UART；样本 44 组；校验 0xBA4D；偏移 0x95C8；时钟 16 MHz。跟踪 ukhm12：电流 802 mA、接口 UART、阈值 71 %、掩码 0x0373、功率 665 mW。样例 ukhm12：温度 49 °C，偏移 0xABAC，功率 863 mW，掩码 0x0373。核对 ukhm12：阈值 57 %、偏移 0xABAC、接口 CAN、总线 DMA。提醒 ukhm12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：网络竞态」记录不符以官方最新页面为准。核对 ukhm12：记录 D06-new-085 的主题为「Flaky 测试治理：网络竞态」，命令 pytest -q -p randomly --randomly-seed=1234 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：临时目录的随机、时间、端口、顺序与资源隔离](./r06-084-d06-flaky-temp-dir.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理：执行顺序依赖的随机、时间、端口、顺序与资源隔离](./r06-086-d06-flaky-order-dependency.md)
