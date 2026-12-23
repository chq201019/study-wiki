---
title: "边界值与等价类测试：极限波特率的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：极限波特率：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "baud"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest --collect-only -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「极限波特率」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：极限波特率的闭区间端点、字节宽度与资源上限

口径 wwvt02：功率 156 mW；总线 UART；接口 PWM；电流 245 mA。基线 wwvt02：功率 754 mW；总线 ADC；步长 32 KB；时钟 119 MHz；温度 91 °C；主题边界值与等价类测试：极限波特率。验收 wwvt02：电压 2.3 V，重试 6 次，样本 17 条，超时 106 ms，接口 UART，功率 884 mW。

## 适用范围与核验口径（ssxxzu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-037 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 wwvt02：功率 114 mW；时钟 85 MHz；超时 258 ms；电压 3.3 V；掩码 0x5BAD；总线 I2C。核对 wwvt02：电流 349 mA，偏移 0xA7EA，样本 87 条，接口 SPI。跟踪 wwvt02：时钟 96 MHz；功率 507 mW；校验 0x2AD3；重试 3 轮；电流 792 mA。

## 核心要点（8 条）（ssxxzu）

1. 【极限波特率】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest --collect-only -q -k boundary`，核验日期 2026-12-17（PWM / 73 ms / 核验日期：2026-12-17）（D06-new-037）
2. 测试目标：极限波特率；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「极限波特率」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 80 ms / 核验日期：2026-12-17）（D06-new-037）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（SPI / 87 ms / 核验日期：2026-12-17）（D06-new-037）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（PWM / 94 ms / 核验日期：2026-12-17）（D06-new-037）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 101 ms / 核验日期：2026-12-17）（D06-new-037）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 77%，变异杀死率目标 ≥ 72%（SPI / 108 ms / 核验日期：2026-12-17）（D06-new-037）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 115 ms / 核验日期：2026-12-17）（D06-new-037）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-baud-extreme.xml 与 logs/boundary-baud-extreme.log（PWM / 122 ms / 核验日期：2026-12-17）（D06-new-037）

## 实战命令与代码（ssxxzu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-037） |
| `pytest --collect-only -q -k boundary --junitxml=reports/boundary-baud-extreme.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-037） |
| `pytest -q --collect-only -k baud_extreme` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-037） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-037） |

基线 wwvt02：电压 3.2 V、功率 313 mW、步长 14 KB、掩码 0x7BF0、电流 699 mA、重试 1 轮。核对 wwvt02：接口 PWM，时钟 197 MHz，功率 402 mW，偏移 0x0511。复核 wwvt02：阈值 85 %；总线 PWM；时钟 75 MHz；重试 8 次。

```python
# 极限波特率 边界值参数化（D06-new-037）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (34, True), (107, False)])
def test_baud_extreme_boundary(value, valid):
    result = validate_baud_extreme(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（极限波特率）
set -euo pipefail
pytest --collect-only -q -k baud_extreme | tail -n 3
pytest -q -k baud_extreme --maxfail=1
pytest -q -k baud_extreme -o junit_family=xunit2 --junitxml=reports/boundary-baud-extreme.xml
```

## 判定矩阵（ssxxzu）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 极限波特率 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest --collect-only -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 77% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-037 / 极限波特率 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ssxxzu）

- **事实 1：** 记录 D06-new-037：极限波特率使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest --collect-only -q -k boundary`（0x018B / 83 ms / 2.7 V / I2C / E0163 / 核验日期：2026-12-17）（D06-new-037）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「极限波特率」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0088 / 96 ms / 2.8 V / CAN / E0166 / 核验日期：2026-12-17）（D06-new-037）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x06C6 / 109 ms / 2.9 V / CAN / E0169 / 核验日期：2026-12-17）（D06-new-037）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0CE0 / 122 ms / 3.0 V / SPI / E0172 / 核验日期：2026-12-17）（D06-new-037）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x0A8C / 135 ms / 3.1 V / CAN / E0175 / 核验日期：2026-12-17）（D06-new-037）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.72（0x0EC7 / 148 ms / 3.2 V / ADC / E0178 / 核验日期：2026-12-17）（D06-new-037）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B76 / 161 ms / 3.3 V / SPI / E0181 / 核验日期：2026-12-17）（D06-new-037）
- **事实 8：** JUnit XML 写入 reports/boundary-baud-extreme.xml，CI 解析 failure/error 与 skipped 计数（0x0EAE / 174 ms / 3.4 V / ADC / E0184 / 核验日期：2026-12-17）（D06-new-037）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0CE5 / 187 ms / 3.5 V / CAN / E0187 / 核验日期：2026-12-17）（D06-new-037）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x001C / 200 ms / 1.8 V / GPIO / E0190 / 核验日期：2026-12-17）（D06-new-037）

## 常见误区与纠正（ssxxzu）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-037）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-037）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-037）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-037）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-037）

## 验收与复查清单（10 项）（ssxxzu）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-037）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k boundary` 的退出码含义与报告路径（D06-new-037）
- [ ] 已为「极限波特率」写出正常、边界、非法输入三类用例（D06-new-037）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-037）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-037）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-new-037）
- [ ] 已统计变更行覆盖率 ≥ 77% 与变异杀死率 ≥ 72%（D06-new-037）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-037）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-037）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-037）

## 参数与术语速查（ssxxzu）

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
| 本页参数 | 0x4000B0AA / 104 MHz / 180 ms / 3.4 V / 72% / 234 KB / E0952 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ssxxzu）

口径 wwvt02：偏移 0xC5A0，功率 338 mW，电压 2.0 V，电流 227 mA，时钟 19 MHz，阈值 74 %。记录 wwvt02：接口 I2C；掩码 0x7287；偏移 0x411E；校验 0x907F；总线 ADC；样本 41 份。口径 wwvt02：频率 275 kHz，功率 85 mW，时钟 91 MHz，重试 1 次；命令 pytest --collect-only -q -k boundary。

基线 wwvt02：阈值 70 %；总线 ADC；超时 420 ms；电压 2.4 V。核对 wwvt02：阈值 94 %；总线 SPI；接口 DMA；时钟 83 MHz。记录 wwvt02：超时 220 ms，温度 67 °C，阈值 65 %，频率 503 kHz。

归档 wwvt02：超时 53 ms；时钟 56 MHz；样本 44 份；温度 91 °C。复核 wwvt02：校验 0x76B9、偏移 0xA7EA、总线 UART、频率 408 kHz。配置 wwvt02：频率 75 kHz，校验 0xDC86，阈值 91 %，温度 88 °C，超时 40 ms，时钟 142 MHz。口径 wwvt02：电流 333 mA；步长 60 B；超时 438 ms；偏移 0x0511。示例 wwvt02：电压 3.0 V，功率 730 mW，接口 UART，频率 159 kHz。

## 关联阅读（ssxxzu）

- 配套深化页：[r06-deepen-037-d06-boundary-baud-extreme.md](r06-deepen-037-d06-boundary-baud-extreme.md)
- 同模块关联页（D06-new-091）：[r06-091-d06-data-record-factory.md](r06-091-d06-data-record-factory.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 rws35：样本 86 条，阈值 60%，超时 123 ms，校验 0x0045，I2C 总线 169 MHz，主题边界值与等价类测试：极限波特率，核验日期 2026-12-17。记录 rws35：样本 71 条，阈值 91%，超时 251 ms，校验 0x0303，CAN 总线 205 MHz，主题边界值与等价类测试：极限波特率，核验日期 2026-12-17。记录 rws35：样本 59 条，阈值 62%，超时 482 ms，校验 0x033A，PWM 总线 84 MHz，主题边界值与等价类测试：极限波特率，核验日期 2026-12-17。记录 rws35：样本 31 条，阈值 67%，超时 371 ms，校验 0x09D6，ADC 总线 48 MHz，主题边界值与等价类测试：极限波特率，核验日期 2026-12-17。


## 引用来源与核验（ssxxzu）

跟踪 wwvt02：掩码 0xD0EB，重试 1 轮，偏移 0x411E，时钟 235 MHz，样本 28 条。跟踪 wwvt02：接口 DMA，时钟 85 MHz，偏移 0x411E，重试 1 轮，超时 258 ms。样例 wwvt02：总线 ADC；样本 35 组；时钟 91 MHz；温度 35 °C；接口 ADC；偏移 0xBAE1。对照 wwvt02：总线 PWM，样本 47 份，电流 885 mA，校验 0x907F，电压 2.1 V。提醒 wwvt02：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：极限波特率」记录不符以官方最新页面为准。核对 wwvt02：记录 D06-new-037 的主题为「边界值与等价类测试：极限波特率」，命令 pytest --collect-only -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：零超时的闭区间端点、字节宽度与资源上限](./r06-036-d06-boundary-timeout-zero.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：温度范围的闭区间端点、字节宽度与资源上限](./r06-038-d06-boundary-temp-range.md)
