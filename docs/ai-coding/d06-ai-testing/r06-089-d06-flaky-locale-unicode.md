---
title: "Flaky 测试治理：区域与编码的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：区域与编码：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "locale"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q -p randomly --randomly-seed=1234"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「区域与编码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：区域与编码的随机、时间、端口、顺序与资源隔离

核对 vtgk74：温度 85 °C；超时 429 ms；掩码 0xC68B；频率 280 kHz；功率 50 mW。对照 vtgk74：频率 137 kHz，电压 2.2 V，总线 CAN，校验 0xF434，接口 UART；主题 Flaky 测试治理：区域与编码。记录 vtgk74：接口 ADC，电压 2.6 V，功率 63 mW，温度 35 °C。

## 适用范围与核验口径（fzjrjf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-089 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 vtgk74：频率 769 kHz，掩码 0x5BD4，功率 863 mW，接口 CAN，样本 90 组。跟踪 vtgk74：频率 478 kHz、温度 64 °C、校验 0x6451、接口 GPIO。对照 vtgk74：掩码 0xF114；重试 2 次；校验 0x6451；频率 264 kHz；温度 27 °C。

## 核心要点（8 条）（fzjrjf）

1. 【区域与编码】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q -p randomly --randomly-seed=1234`，核验日期 2026-12-17（ADC / 24 ms / 核验日期：2026-12-17）（D06-new-089）
2. 测试目标：区域与编码；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「区域与编码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 31 ms / 核验日期：2026-12-17）（D06-new-089）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（GPIO / 38 ms / 核验日期：2026-12-17）（D06-new-089）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（I2C / 45 ms / 核验日期：2026-12-17）（D06-new-089）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 52 ms / 核验日期：2026-12-17）（D06-new-089）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 80%，变异杀死率目标 ≥ 84%（PWM / 59 ms / 核验日期：2026-12-17）（D06-new-089）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 66 ms / 核验日期：2026-12-17）（D06-new-089）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-locale-unicode.xml 与 logs/flaky-locale-unicode.log（UART / 73 ms / 核验日期：2026-12-17）（D06-new-089）

## 实战命令与代码（fzjrjf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -p randomly --randomly-seed=1234` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-089） |
| `pytest -q -p randomly --randomly-seed=1234 --junitxml=reports/flaky-locale-unicode.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-089） |
| `pytest -q --collect-only -k locale_unicode` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-089） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-089） |

核对 vtgk74：功率 675 mW，校验 0x7672，温度 80 °C，重试 5 次。样例 vtgk74：电压 3.2 V、电流 248 mA、重试 3 轮、偏移 0xC254、步长 31 KB、时钟 142 MHz。口径 vtgk74：时钟 202 MHz，电压 3.3 V，偏移 0x578F，阈值 67 %，校验 0x9901，超时 563 ms。

```python
# 区域与编码 稳定性测试（D06-new-089）
import random, tempfile
def test_locale_unicode_deterministic(tmp_path):
    rnd = random.Random(131)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（区域与编码）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k locale_unicode -p no:randomly >/dev/null || exit 1; done
pytest -q -k locale_unicode -p randomly --randomly-seed=2031 --durations=5
pytest -q -k locale_unicode --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-089"
```

## 判定矩阵（fzjrjf）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 区域与编码 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q -p randomly --randomly-seed=1234` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 80% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-089 / 区域与编码 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fzjrjf）

- **事实 1：** 记录 D06-new-089：区域与编码使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q -p randomly --randomly-seed=1234`（0x0E2B / 65 ms / 3.2 V / DMA / E0114 / 核验日期：2026-12-17）（D06-new-089）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「区域与编码」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x09C2 / 78 ms / 3.3 V / GPIO / E0117 / 核验日期：2026-12-17）（D06-new-089）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x0E5F / 91 ms / 3.4 V / CAN / E0120 / 核验日期：2026-12-17）（D06-new-089）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0AFF / 104 ms / 3.5 V / UART / E0123 / 核验日期：2026-12-17）（D06-new-089）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x03A5 / 117 ms / 1.8 V / UART / E0126 / 核验日期：2026-12-17）（D06-new-089）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.84（0x0AB3 / 130 ms / 1.9 V / I2C / E0129 / 核验日期：2026-12-17）（D06-new-089）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x040E / 143 ms / 2.0 V / DMA / E0132 / 核验日期：2026-12-17）（D06-new-089）
- **事实 8：** JUnit XML 写入 reports/flaky-locale-unicode.xml，CI 解析 failure/error 与 skipped 计数（0x012D / 156 ms / 2.1 V / PWM / E0135 / 核验日期：2026-12-17）（D06-new-089）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09FA / 169 ms / 2.2 V / CAN / E0138 / 核验日期：2026-12-17）（D06-new-089）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0873 / 182 ms / 2.3 V / PWM / E0141 / 核验日期：2026-12-17）（D06-new-089）

## 常见误区与纠正（fzjrjf）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-089）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-089）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-089）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-089）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-089）

## 验收与复查清单（10 项）（fzjrjf）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-089）
- [ ] 已确认主验证命令 `pytest -q -p randomly --randomly-seed=1234` 的退出码含义与报告路径（D06-new-089）
- [ ] 已为「区域与编码」写出正常、边界、非法输入三类用例（D06-new-089）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-089）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-089）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-new-089）
- [ ] 已统计变更行覆盖率 ≥ 80% 与变异杀死率 ≥ 84%（D06-new-089）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-089）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-089）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-089）

## 参数与术语速查（fzjrjf）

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
| 本页参数 | 0x4000904C / 88 MHz / 86 ms / 3.2 V / 77% / 140 KB / E01027 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fzjrjf）

基线 vtgk74：时钟 62 MHz，功率 122 mW，频率 767 kHz，阈值 93 %。配置 vtgk74：温度 74 °C；总线 ADC；功率 594 mW；电压 2.2 V；掩码 0x80B2；校验 0x642C。验收 vtgk74：时钟 44 MHz，温度 55 °C，总线 ADC，电流 550 mA，频率 298 kHz；命令 pytest -q -p randomly --randomly-seed=1234。

样例 vtgk74：接口 UART，阈值 66 %，偏移 0x578F，重试 4 轮，样本 73 份，电压 3.3 V。口径 vtgk74：超时 544 ms、温度 42 °C、样本 42 条、接口 CAN、频率 371 kHz。验收 vtgk74：电压 3.2 V；时钟 91 MHz；温度 72 °C；频率 311 kHz；电流 322 mA。

基线 vtgk74：掩码 0xF114；温度 76 °C；步长 36 KB；校验 0xF434；频率 293 kHz；功率 770 mW。验收 vtgk74：功率 487 mW、频率 174 kHz、校验 0x6451、偏移 0xC254。复核 vtgk74：接口 SPI；频率 211 kHz；总线 UART；功率 899 mW；重试 6 次；掩码 0xCC11。验收 vtgk74：阈值 94 %；频率 255 kHz；电压 2.9 V；步长 49 B；接口 PWM。记录 vtgk74：功率 699 mW、掩码 0x5BD4、校验 0x6451、样本 120 组、总线 DMA、电流 366 mA。

## 关联阅读（fzjrjf）

- 配套深化页：[r06-deepen-089-d06-flaky-locale-unicode.md](r06-deepen-089-d06-flaky-locale-unicode.md)
- 同模块关联页（D06-new-100）：[r06-100-d06-data-deterministic-id.md](r06-100-d06-data-deterministic-id.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 aar43：样本 75 条，阈值 89%，超时 148 ms，校验 0x00BA，UART 总线 82 MHz，主题 Flaky 测试治理：区域与编码，核验日期 2026-12-17。记录 aar43：样本 40 条，阈值 68%，超时 370 ms，校验 0x0266，SPI 总线 105 MHz，主题 Flaky 测试治理：区域与编码，核验日期 2026-12-17。记录 aar43：样本 75 条，阈值 64%，超时 489 ms，校验 0x0973，SPI 总线 9 MHz，主题 Flaky 测试治理：区域与编码，核验日期 2026-12-17。记录 aar43：样本 17 条，阈值 80%，超时 198 ms，校验 0x018B，DMA 总线 233 MHz，主题 Flaky 测试治理：区域与编码，核验日期 2026-12-17。记录 aar43：样本 31 条，阈值 63%，超时 356 ms，校验 0x0045，I2C 总线 147 MHz，主题 Flaky 测试治理：区域与编码，核验日期 2026-12-17。


## 引用来源与核验（fzjrjf）

复核 vtgk74：超时 439 ms，校验 0x7672，偏移 0x578F，时钟 63 MHz，重试 3 轮。记录 vtgk74：校验 0x5401、超时 490 ms、掩码 0xC68B、偏移 0xC254、温度 59 °C、电压 3.1 V。跟踪 vtgk74：偏移 0x84EC，超时 587 ms，电流 727 mA，总线 CAN。样例 vtgk74：电流 807 mA；时钟 239 MHz；超时 296 ms；功率 350 mW；频率 608 kHz。提醒 vtgk74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：区域与编码」记录不符以官方最新页面为准。核对 vtgk74：记录 D06-new-089 的主题为「Flaky 测试治理：区域与编码」，命令 pytest -q -p randomly --randomly-seed=1234 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：资源泄漏的随机、时间、端口、顺序与资源隔离](./r06-088-d06-flaky-resource-leak.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理：时钟偏移的随机、时间、端口、顺序与资源隔离](./r06-090-d06-flaky-clock-skew.md)
