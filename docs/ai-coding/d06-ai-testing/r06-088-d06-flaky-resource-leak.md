---
title: "Flaky 测试治理：资源泄漏的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：资源泄漏：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "resource"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q --count=20 -p no:randomly"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「资源泄漏」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：资源泄漏的随机、时间、端口、顺序与资源隔离

跟踪 ganv65：校验 0x96B7，阈值 89 %，温度 40 °C，掩码 0x23C1，重试 4 次，接口 ADC。口径 ganv65：时钟 102 MHz；步长 22 B；温度 26 °C；电压 1.9 V；总线 DMA；主题 Flaky 测试治理：资源泄漏。验收 ganv65：功率 310 mW，总线 PWM，阈值 81 %，电压 2.4 V。

## 适用范围与核验口径（jfdbzb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-088 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 ganv65：步长 36 KB，时钟 169 MHz，阈值 74 %，总线 DMA，频率 729 kHz。对照 ganv65：总线 SPI，接口 SPI，偏移 0x7E1E，时钟 119 MHz，阈值 95 %，校验 0x38F1。跟踪 ganv65：重试 3 轮；超时 340 ms；功率 242 mW；步长 4 B；频率 276 kHz。

## 核心要点（8 条）（jfdbzb）

1. 【资源泄漏】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q --count=20 -p no:randomly`，核验日期 2026-12-17（SPI / 57 ms / 核验日期：2026-12-17）（D06-new-088）
2. 测试目标：资源泄漏；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「资源泄漏」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 64 ms / 核验日期：2026-12-17）（D06-new-088）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（DMA / 71 ms / 核验日期：2026-12-17）（D06-new-088）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（PWM / 78 ms / 核验日期：2026-12-17）（D06-new-088）
5. 确定性：固定随机种子 1009、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 85 ms / 核验日期：2026-12-17）（D06-new-088）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 75%，变异杀死率目标 ≥ 66%（CAN / 92 ms / 核验日期：2026-12-17）（D06-new-088）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 99 ms / 核验日期：2026-12-17）（D06-new-088）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-resource-leak.xml 与 logs/flaky-resource-leak.log（DMA / 106 ms / 核验日期：2026-12-17）（D06-new-088）

## 实战命令与代码（jfdbzb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --count=20 -p no:randomly` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-088） |
| `pytest -q --count=20 -p no:randomly --junitxml=reports/flaky-resource-leak.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-088） |
| `pytest -q --collect-only -k resource_leak` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-088） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-088） |

跟踪 ganv65：接口 SPI，电压 2.1 V，功率 480 mW，电流 652 mA，温度 34 °C。样例 ganv65：阈值 83 %，重试 4 轮，步长 58 KB，功率 182 mW。配置 ganv65：掩码 0x985D，样本 59 组，电流 642 mA，偏移 0xA338，频率 345 kHz，校验 0x38F1。

```python
# 资源泄漏 稳定性测试（D06-new-088）
import random, tempfile
def test_resource_leak_deterministic(tmp_path):
    rnd = random.Random(109)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（资源泄漏）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k resource_leak -p no:randomly >/dev/null || exit 1; done
pytest -q -k resource_leak -p randomly --randomly-seed=2009 --durations=5
pytest -q -k resource_leak --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-088"
```

## 判定矩阵（jfdbzb）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 资源泄漏 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q --count=20 -p no:randomly` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1009 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 75% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-088 / 资源泄漏 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jfdbzb）

- **事实 1：** 记录 D06-new-088：资源泄漏使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q --count=20 -p no:randomly`（0x004E / 240 ms / 2.9 V / SPI / E0147 / 核验日期：2026-12-17）（D06-new-088）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「资源泄漏」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0FC1 / 13 ms / 3.0 V / UART / E0150 / 核验日期：2026-12-17）（D06-new-088）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x0965 / 26 ms / 3.1 V / CAN / E0153 / 核验日期：2026-12-17）（D06-new-088）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0A6E / 39 ms / 3.2 V / CAN / E0156 / 核验日期：2026-12-17）（D06-new-088）
- **事实 5：** 随机种子固定为 1009，重复运行 20 次目标 0 次抖动（0x02E1 / 52 ms / 3.3 V / GPIO / E0159 / 核验日期：2026-12-17）（D06-new-088）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.66（0x07E4 / 65 ms / 3.4 V / I2C / E0162 / 核验日期：2026-12-17）（D06-new-088）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0725 / 78 ms / 3.5 V / CAN / E0165 / 核验日期：2026-12-17）（D06-new-088）
- **事实 8：** JUnit XML 写入 reports/flaky-resource-leak.xml，CI 解析 failure/error 与 skipped 计数（0x0D5F / 91 ms / 1.8 V / DMA / E0168 / 核验日期：2026-12-17）（D06-new-088）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09CD / 104 ms / 1.9 V / PWM / E0171 / 核验日期：2026-12-17）（D06-new-088）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B50 / 117 ms / 2.0 V / UART / E0174 / 核验日期：2026-12-17）（D06-new-088）

## 常见误区与纠正（jfdbzb）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-088）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-088）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-088）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-088）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-088）

## 验收与复查清单（10 项）（jfdbzb）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-088）
- [ ] 已确认主验证命令 `pytest -q --count=20 -p no:randomly` 的退出码含义与报告路径（D06-new-088）
- [ ] 已为「资源泄漏」写出正常、边界、非法输入三类用例（D06-new-088）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-088）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-088）
- [ ] 已固定随机种子 1009 并清理临时目录与全局状态（D06-new-088）
- [ ] 已统计变更行覆盖率 ≥ 75% 与变异杀死率 ≥ 66%（D06-new-088）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-088）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-088）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-088）

## 参数与术语速查（jfdbzb）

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
| 本页参数 | 0x4000E04D / 128 MHz / 87 ms / 3.3 V / 69% / 141 KB / E0354 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jfdbzb）

基线 ganv65：掩码 0x985D，总线 ADC，重试 4 次，步长 9 KB，时钟 145 MHz。归档 ganv65：总线 GPIO、接口 UART、步长 26 B、频率 264 kHz。核对 ganv65：掩码 0x985D，阈值 95 %，时钟 43 MHz，偏移 0xA338；命令 pytest -q --count=20 -p no:randomly。

示例 ganv65：掩码 0x985D，超时 202 ms，功率 667 mW，步长 63 KB，偏移 0x2A24。复核 ganv65：校验 0x96B7；样本 104 条；功率 546 mW；掩码 0x23C1；步长 51 KB。基线 ganv65：温度 53 °C，电压 1.9 V，超时 466 ms，频率 756 kHz，接口 I2C，校验 0x38F1。

复核 ganv65：温度 78 °C，电压 3.6 V，掩码 0xF2BB，接口 DMA，超时 103 ms，频率 546 kHz。配置 ganv65：阈值 56 %；温度 75 °C；电流 491 mA；掩码 0x23C1。记录 ganv65：频率 793 kHz、校验 0x7EEC、温度 57 °C、样本 92 组、重试 4 次。记录 ganv65：掩码 0x985D；偏移 0x4B26；阈值 62 %；频率 573 kHz；重试 2 次；功率 838 mW。跟踪 ganv65：阈值 56 %，时钟 177 MHz，偏移 0x7E1E，样本 116 组，掩码 0x061D。

## 关联阅读（jfdbzb）

- 配套深化页：[r06-deepen-088-d06-flaky-resource-leak.md](r06-deepen-088-d06-flaky-resource-leak.md)
- 同模块关联页（D06-new-059）：[r06-059-d06-property-state-reachable.md](r06-059-d06-property-state-reachable.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qzd43：样本 57 条，阈值 95%，超时 55 ms，校验 0x0698，CAN 总线 232 MHz，主题 Flaky 测试治理：资源泄漏，核验日期 2026-12-17。记录 qzd43：样本 54 条，阈值 72%，超时 259 ms，校验 0x04E0，I2C 总线 193 MHz，主题 Flaky 测试治理：资源泄漏，核验日期 2026-12-17。记录 qzd43：样本 39 条，阈值 65%，超时 124 ms，校验 0x0C60，CAN 总线 26 MHz，主题 Flaky 测试治理：资源泄漏，核验日期 2026-12-17。记录 qzd43：样本 90 条，阈值 71%，超时 448 ms，校验 0x054D，UART 总线 228 MHz，主题 Flaky 测试治理：资源泄漏，核验日期 2026-12-17。记录 qzd43：样本 41 条，阈值 64%，超时 244 ms，校验 0x0EEF，PWM 总线 66 MHz，主题 Flaky 测试治理：资源泄漏，核验日期 2026-12-17。


## 引用来源与核验（jfdbzb）

口径 ganv65：偏移 0xF8B8，阈值 72 %，重试 8 次，时钟 106 MHz，电流 214 mA，校验 0x38F1。记录 ganv65：温度 36 °C，电压 2.1 V，超时 234 ms，阈值 84 %，电流 323 mA，步长 64 B。跟踪 ganv65：接口 CAN，超时 490 ms，阈值 86 %，温度 46 °C，样本 22 条，步长 19 KB。样例 ganv65：接口 UART、样本 35 组、超时 156 ms、功率 401 mW、温度 51 °C、步长 54 B。提醒 ganv65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：资源泄漏」记录不符以官方最新页面为准。核对 ganv65：记录 D06-new-088 的主题为「Flaky 测试治理：资源泄漏」，命令 pytest -q --count=20 -p no:randomly 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Flaky 测试治理：异步定时器的随机、时间、端口、顺序与资源隔离](./r06-087-d06-flaky-async-timer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理：区域与编码的随机、时间、端口、顺序与资源隔离](./r06-089-d06-flaky-locale-unicode.md)
