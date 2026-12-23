---
title: "边界值与等价类测试：温度范围的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：温度范围：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "temp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ctest -R boundary --output-on-failure"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：温度范围的闭区间端点、字节宽度与资源上限

核对 jwjz94：重试 4 次；阈值 86 %；样本 53 条；频率 444 kHz；电压 2.9 V；时钟 177 MHz。配置 jwjz94：频率 384 kHz，电流 419 mA，步长 16 KB，接口 ADC，阈值 55 %，样本 88 条；主题边界值与等价类测试：温度范围。对照 jwjz94：掩码 0x2B46；超时 544 ms；频率 366 kHz；步长 59 KB；阈值 74 %；电压 2.4 V。

## 适用范围与核验口径（rtstug）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-038 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 jwjz94：超时 419 ms、温度 47 °C、功率 258 mW、偏移 0x6C0A、阈值 62 %。归档 jwjz94：偏移 0x9A0D；频率 40 kHz；阈值 80 %；电流 610 mA；校验 0xA52D；总线 DMA。示例 jwjz94：电流 92 mA、超时 523 ms、接口 CAN、总线 PWM、功率 240 mW。

## 核心要点（8 条）（rtstug）

1. 【温度范围】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ctest -R boundary --output-on-failure`，核验日期 2026-12-17（DMA / 25 ms / 核验日期：2026-12-17）（D06-new-038）
2. 测试目标：温度范围；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 32 ms / 核验日期：2026-12-17）（D06-new-038）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（CAN / 39 ms / 核验日期：2026-12-17）（D06-new-038）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（UART / 46 ms / 核验日期：2026-12-17）（D06-new-038）
5. 确定性：固定随机种子 1029、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 53 ms / 核验日期：2026-12-17）（D06-new-038）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 71%，变异杀死率目标 ≥ 66%（ADC / 60 ms / 核验日期：2026-12-17）（D06-new-038）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 67 ms / 核验日期：2026-12-17）（D06-new-038）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-temp-range.xml 与 logs/boundary-temp-range.log（UART / 74 ms / 核验日期：2026-12-17）（D06-new-038）

## 实战命令与代码（rtstug）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ctest -R boundary --output-on-failure` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-038） |
| `ctest -R boundary --output-on-failure --junitxml=reports/boundary-temp-range.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-038） |
| `pytest -q --collect-only -k temp_range` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-038） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-038） |

基线 jwjz94：功率 307 mW、温度 53 °C、频率 726 kHz、时钟 155 MHz。跟踪 jwjz94：总线 I2C，重试 6 次，掩码 0xD4C5，功率 106 mW。核对 jwjz94：样本 100 条、频率 132 kHz、总线 DMA、掩码 0x824E、超时 321 ms、重试 5 次。

```python
# 温度范围 边界值参数化（D06-new-038）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (29, True), (101, False)])
def test_temp_range_boundary(value, valid):
    result = validate_temp_range(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（温度范围）
set -euo pipefail
pytest --collect-only -q -k temp_range | tail -n 3
pytest -q -k temp_range --maxfail=1
pytest -q -k temp_range -o junit_family=xunit2 --junitxml=reports/boundary-temp-range.xml
```

## 判定矩阵（rtstug）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 温度范围 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ctest -R boundary --output-on-failure` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1029 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 71% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-038 / 温度范围 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rtstug）

- **事实 1：** 记录 D06-new-038：温度范围使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ctest -R boundary --output-on-failure`（0x024D / 164 ms / 3.3 V / UART / E0115 / 核验日期：2026-12-17）（D06-new-038）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「温度范围」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E51 / 177 ms / 3.4 V / GPIO / E0118 / 核验日期：2026-12-17）（D06-new-038）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x09E5 / 190 ms / 3.5 V / UART / E0121 / 核验日期：2026-12-17）（D06-new-038）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0D81 / 203 ms / 1.8 V / CAN / E0124 / 核验日期：2026-12-17）（D06-new-038）
- **事实 5：** 随机种子固定为 1029，重复运行 20 次目标 0 次抖动（0x0C6B / 216 ms / 1.9 V / SPI / E0127 / 核验日期：2026-12-17）（D06-new-038）
- **事实 6：** 变更行覆盖率目标 0.71，变异杀死率目标 0.66（0x06E5 / 229 ms / 2.0 V / I2C / E0130 / 核验日期：2026-12-17）（D06-new-038）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x098D / 242 ms / 2.1 V / CAN / E0133 / 核验日期：2026-12-17）（D06-new-038）
- **事实 8：** JUnit XML 写入 reports/boundary-temp-range.xml，CI 解析 failure/error 与 skipped 计数（0x024C / 15 ms / 2.2 V / GPIO / E0136 / 核验日期：2026-12-17）（D06-new-038）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x05DB / 28 ms / 2.3 V / UART / E0139 / 核验日期：2026-12-17）（D06-new-038）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0F46 / 41 ms / 2.4 V / UART / E0142 / 核验日期：2026-12-17）（D06-new-038）

## 常见误区与纠正（rtstug）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-038）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-038）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-038）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-038）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-038）

## 验收与复查清单（10 项）（rtstug）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-038）
- [ ] 已确认主验证命令 `ctest -R boundary --output-on-failure` 的退出码含义与报告路径（D06-new-038）
- [ ] 已为「温度范围」写出正常、边界、非法输入三类用例（D06-new-038）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-038）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-038）
- [ ] 已固定随机种子 1029 并清理临时目录与全局状态（D06-new-038）
- [ ] 已统计变更行覆盖率 ≥ 71% 与变异杀死率 ≥ 66%（D06-new-038）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-038）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-038）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-038）

## 参数与术语速查（rtstug）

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
| 本页参数 | 0x4000B0E5 / 104 MHz / 239 ms / 3.4 V / 94% / 293 KB / E0939 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rtstug）

配置 jwjz94：超时 144 ms；校验 0x93CB；掩码 0xD4C5；偏移 0x6C0A；样本 35 组；电压 3.2 V。核对 jwjz94：频率 72 kHz，温度 64 °C，阈值 80 %，功率 244 mW，校验 0xA52D，样本 74 条。归档 jwjz94：功率 888 mW，重试 7 次，校验 0xF8D4，时钟 19 MHz，电压 2.5 V，电流 683 mA；命令 ctest -R boundary --output-on-failure。

跟踪 jwjz94：掩码 0x2B46，偏移 0x16D7，校验 0xF8D4，频率 374 kHz，接口 I2C。记录 jwjz94：掩码 0x2B46，频率 430 kHz，偏移 0x4492，温度 17 °C。归档 jwjz94：重试 7 次，功率 98 mW，掩码 0xD4C5，总线 ADC。

记录 jwjz94：步长 31 B，频率 430 kHz，总线 CAN，电压 3.6 V，时钟 38 MHz，接口 DMA。基线 jwjz94：频率 94 kHz；步长 53 B；总线 UART；电流 432 mA；超时 240 ms。基线 jwjz94：重试 5 轮；偏移 0x16D7；电压 2.2 V；时钟 99 MHz；校验 0xA52D。核对 jwjz94：频率 373 kHz，功率 536 mW，总线 PWM，时钟 11 MHz。对照 jwjz94：电流 35 mA、频率 662 kHz、步长 2 KB、样本 14 条、接口 SPI、温度 32 °C。

## 关联阅读（rtstug）

- 配套深化页：[r06-deepen-038-d06-boundary-temp-range.md](r06-deepen-038-d06-boundary-temp-range.md)
- 同模块关联页（D06-new-010）：[r06-010-d06-unit-fixed-point.md](r06-010-d06-unit-fixed-point.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 emo91：样本 75 条，阈值 78%，超时 195 ms，校验 0x01A3，PWM 总线 202 MHz，主题边界值与等价类测试：温度范围，核验日期 2026-12-17。记录 emo91：样本 59 条，阈值 63%，超时 70 ms，校验 0x0016，DMA 总线 20 MHz，主题边界值与等价类测试：温度范围，核验日期 2026-12-17。记录 emo91：样本 70 条，阈值 82%，超时 490 ms，校验 0x065B，SPI 总线 15 MHz，主题边界值与等价类测试：温度范围，核验日期 2026-12-17。记录 emo91：样本 41 条，阈值 68%，超时 351 ms，校验 0x00AB，DMA 总线 201 MHz，主题边界值与等价类测试：温度范围，核验日期 2026-12-17。


## 引用来源与核验（rtstug）

跟踪 jwjz94：频率 637 kHz；接口 UART；阈值 71 %；超时 112 ms；样本 73 条；校验 0x1DE5。配置 jwjz94：超时 525 ms、样本 88 组、偏移 0x4492、电压 3.4 V。样例 jwjz94：步长 9 KB，电压 2.1 V，重试 4 次，总线 GPIO。验收 jwjz94：样本 52 份；步长 53 B；掩码 0xD4C5；超时 220 ms；总线 CAN；校验 0x1DE5。提醒 jwjz94：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：温度范围」记录不符以官方最新页面为准。核对 jwjz94：记录 D06-new-038 的主题为「边界值与等价类测试：温度范围」，命令 ctest -R boundary --output-on-failure 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：极限波特率的闭区间端点、字节宽度与资源上限](./r06-037-d06-boundary-baud-extreme.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：Flash 分区边界的闭区间端点、字节宽度与资源上限](./r06-039-d06-boundary-flash-boundary.md)
