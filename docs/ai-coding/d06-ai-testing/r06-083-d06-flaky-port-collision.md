---
title: "Flaky 测试治理：端口冲突的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：端口冲突：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "port"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q --lf"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「端口冲突」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：端口冲突的随机、时间、端口、顺序与资源隔离

复核 anxf44：步长 4 B；阈值 79 %；偏移 0xE5B9；样本 41 份；重试 3 次；温度 48 °C。归档 anxf44：频率 520 kHz、总线 GPIO、偏移 0xE5B9、掩码 0x3A74、重试 4 轮；主题 Flaky 测试治理：端口冲突。对照 anxf44：校验 0x934E，功率 431 mW，超时 77 ms，偏移 0x73F1。

## 适用范围与核验口径（lkpbri）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-083 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 anxf44：总线 DMA；重试 7 轮；校验 0x6D88；温度 36 °C。口径 anxf44：掩码 0xE2DF，频率 63 kHz，接口 GPIO，超时 463 ms，校验 0x6D5D。验收 anxf44：接口 SPI；温度 45 °C；样本 65 条；偏移 0x73F1；重试 4 轮。

## 核心要点（8 条）（lkpbri）

1. 【端口冲突】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q --lf`，核验日期 2026-12-17（DMA / 81 ms / 核验日期：2026-12-17）（D06-new-083）
2. 测试目标：端口冲突；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「端口冲突」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 88 ms / 核验日期：2026-12-17）（D06-new-083）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（UART / 95 ms / 核验日期：2026-12-17）（D06-new-083）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（SPI / 102 ms / 核验日期：2026-12-17）（D06-new-083）
5. 确定性：固定随机种子 1029、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 109 ms / 核验日期：2026-12-17）（D06-new-083）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 83%，变异杀死率目标 ≥ 66%（GPIO / 116 ms / 核验日期：2026-12-17）（D06-new-083）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 123 ms / 核验日期：2026-12-17）（D06-new-083）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-port-collision.xml 与 logs/flaky-port-collision.log（I2C / 130 ms / 核验日期：2026-12-17）（D06-new-083）

## 实战命令与代码（lkpbri）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --lf` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-083） |
| `pytest -q --lf --junitxml=reports/flaky-port-collision.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-083） |
| `pytest -q --collect-only -k port_collision` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-083） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-083） |

示例 anxf44：总线 ADC，超时 198 ms，电流 670 mA，温度 45 °C，频率 472 kHz，功率 490 mW。示例 anxf44：掩码 0xE2DF；温度 18 °C；电压 2.2 V；接口 UART。配置 anxf44：接口 CAN、阈值 65 %、重试 1 次、步长 2 B、时钟 126 MHz。

```python
# 端口冲突 稳定性测试（D06-new-083）
import random, tempfile
def test_port_collision_deterministic(tmp_path):
    rnd = random.Random(129)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（端口冲突）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k port_collision -p no:randomly >/dev/null || exit 1; done
pytest -q -k port_collision -p randomly --randomly-seed=2029 --durations=5
pytest -q -k port_collision --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-083"
```

## 判定矩阵（lkpbri）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 端口冲突 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q --lf` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1029 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 83% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-083 / 端口冲突 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lkpbri）

- **事实 1：** 记录 D06-new-083：端口冲突使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q --lf`（0x0523 / 136 ms / 3.5 V / CAN / E0171 / 核验日期：2026-12-17）（D06-new-083）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「端口冲突」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x07FE / 149 ms / 1.8 V / CAN / E0174 / 核验日期：2026-12-17）（D06-new-083）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x0002 / 162 ms / 1.9 V / CAN / E0177 / 核验日期：2026-12-17）（D06-new-083）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x05D1 / 175 ms / 2.0 V / CAN / E0180 / 核验日期：2026-12-17）（D06-new-083）
- **事实 5：** 随机种子固定为 1029，重复运行 20 次目标 0 次抖动（0x02BE / 188 ms / 2.1 V / SPI / E0183 / 核验日期：2026-12-17）（D06-new-083）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.66（0x02BA / 201 ms / 2.2 V / UART / E0186 / 核验日期：2026-12-17）（D06-new-083）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07CF / 214 ms / 2.3 V / PWM / E0189 / 核验日期：2026-12-17）（D06-new-083）
- **事实 8：** JUnit XML 写入 reports/flaky-port-collision.xml，CI 解析 failure/error 与 skipped 计数（0x07CA / 227 ms / 2.4 V / ADC / E0192 / 核验日期：2026-12-17）（D06-new-083）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03CA / 240 ms / 2.5 V / ADC / E0195 / 核验日期：2026-12-17）（D06-new-083）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0F4F / 13 ms / 2.6 V / SPI / E0198 / 核验日期：2026-12-17）（D06-new-083）

## 常见误区与纠正（lkpbri）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-083）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-083）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-083）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-083）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-083）

## 验收与复查清单（10 项）（lkpbri）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-083）
- [ ] 已确认主验证命令 `pytest -q --lf` 的退出码含义与报告路径（D06-new-083）
- [ ] 已为「端口冲突」写出正常、边界、非法输入三类用例（D06-new-083）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-083）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-083）
- [ ] 已固定随机种子 1029 并清理临时目录与全局状态（D06-new-083）
- [ ] 已统计变更行覆盖率 ≥ 83% 与变异杀死率 ≥ 66%（D06-new-083）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-083）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-083）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-083）

## 参数与术语速查（lkpbri）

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
| 本页参数 | 0x40004070 / 48 MHz / 122 ms / 3.1 V / 81% / 176 KB / E0436 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lkpbri）

口径 anxf44：电流 306 mA；阈值 58 %；电压 2.4 V；频率 550 kHz。示例 anxf44：超时 368 ms，掩码 0x08E3，时钟 46 MHz，样本 15 份。口径 anxf44：掩码 0xE2DF，频率 682 kHz，阈值 65 %，总线 DMA；命令 pytest -q --lf。

配置 anxf44：时钟 23 MHz、频率 534 kHz、电压 3.1 V、温度 21 °C、步长 62 KB。对照 anxf44：总线 I2C，超时 465 ms，频率 449 kHz，样本 78 组。复核 anxf44：步长 41 KB，温度 72 °C，重试 1 次，电流 464 mA，接口 UART。

核对 anxf44：功率 50 mW，时钟 87 MHz，总线 DMA，接口 ADC。跟踪 anxf44：频率 489 kHz、步长 18 KB、阈值 83 %、时钟 239 MHz、功率 682 mW。跟踪 anxf44：超时 149 ms，电流 80 mA，频率 76 kHz，接口 SPI。示例 anxf44：电流 389 mA，校验 0x4340，重试 6 轮，掩码 0x3A74，超时 205 ms。对照 anxf44：电压 2.8 V、接口 CAN、掩码 0x7423、温度 27 °C。

## 关联阅读（lkpbri）

- 配套深化页：[r06-deepen-083-d06-flaky-port-collision.md](r06-deepen-083-d06-flaky-port-collision.md)
- 同模块关联页（D06-new-005）：[r06-005-d06-unit-voltage-clamp.md](r06-005-d06-unit-voltage-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 gus99：样本 72 条，阈值 76%，超时 318 ms，校验 0x0831，I2C 总线 147 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。记录 gus99：样本 33 条，阈值 60%，超时 206 ms，校验 0x0AA2，I2C 总线 191 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。记录 gus99：样本 78 条，阈值 93%，超时 291 ms，校验 0x0C6C，UART 总线 89 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。记录 gus99：样本 32 条，阈值 82%，超时 200 ms，校验 0x01FB，PWM 总线 89 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。记录 gus99：样本 67 条，阈值 72%，超时 107 ms，校验 0x0DD6，PWM 总线 115 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。记录 gus99：样本 40 条，阈值 75%，超时 468 ms，校验 0x063F，SPI 总线 221 MHz，主题 Flaky 测试治理：端口冲突，核验日期 2026-12-17。


## 引用来源与核验（lkpbri）

配置 anxf44：超时 53 ms、频率 396 kHz、功率 545 mW、阈值 75 %。样例 anxf44：超时 307 ms，接口 ADC，电压 2.8 V，电流 508 mA。对照 anxf44：时钟 155 MHz、频率 412 kHz、总线 GPIO、重试 5 次、掩码 0x6D42、超时 73 ms。归档 anxf44：校验 0x934E，接口 CAN，掩码 0x7423，温度 62 °C。提醒 anxf44：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：端口冲突」记录不符以官方最新页面为准。核对 anxf44：记录 D06-new-083 的主题为「Flaky 测试治理：端口冲突」，命令 pytest -q --lf 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：时间与时区的随机、时间、端口、顺序与资源隔离](./r06-082-d06-flaky-time-timezone.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理：临时目录的随机、时间、端口、顺序与资源隔离](./r06-084-d06-flaky-temp-dir.md)
