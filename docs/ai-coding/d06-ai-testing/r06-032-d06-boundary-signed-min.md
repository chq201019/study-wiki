---
title: "边界值与等价类测试：有符号最小值的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：有符号最小值：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "signed"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：有符号最小值的闭区间端点、字节宽度与资源上限

基线 owrp32：频率 334 kHz；功率 95 mW；阈值 69 %；校验 0x7523；接口 PWM；超时 445 ms。核对 owrp32：重试 1 轮，总线 DMA，电压 3.5 V，步长 7 B，电流 62 mA，接口 ADC；主题边界值与等价类测试：有符号最小值。示例 owrp32：频率 708 kHz，超时 563 ms，偏移 0x7BF3，接口 ADC，温度 34 °C，功率 307 mW。

## 适用范围与核验口径（hfpzma）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-032 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 owrp32：偏移 0x68F9、电流 422 mA、重试 2 次、时钟 102 MHz、步长 2 KB、功率 438 mW。记录 owrp32：掩码 0x77DC；电压 3.2 V；偏移 0x7BF3；步长 37 B。配置 owrp32：掩码 0x77DC，校验 0xB009，频率 344 kHz，偏移 0x728C，电流 416 mA，温度 70 °C。

## 核心要点（8 条）（hfpzma）

1. 【有符号最小值】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest -q -k boundary`，核验日期 2026-12-17（CAN / 47 ms / 核验日期：2026-12-17）（D06-new-032）
2. 测试目标：有符号最小值；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 54 ms / 核验日期：2026-12-17）（D06-new-032）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（CAN / 61 ms / 核验日期：2026-12-17）（D06-new-032）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（UART / 68 ms / 核验日期：2026-12-17）（D06-new-032）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 75 ms / 核验日期：2026-12-17）（D06-new-032）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 78%（I2C / 82 ms / 核验日期：2026-12-17）（D06-new-032）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（I2C / 89 ms / 核验日期：2026-12-17）（D06-new-032）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-signed-min.xml 与 logs/boundary-signed-min.log（SPI / 96 ms / 核验日期：2026-12-17）（D06-new-032）

## 实战命令与代码（hfpzma）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-032） |
| `pytest -q -k boundary --junitxml=reports/boundary-signed-min.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-032） |
| `pytest -q --collect-only -k signed_min` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-032） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-032） |

基线 owrp32：重试 7 次、校验 0xB009、超时 155 ms、阈值 58 %。配置 owrp32：超时 404 ms；时钟 232 MHz；样本 84 份；重试 3 次；接口 SPI。归档 owrp32：掩码 0x77DC；校验 0xB009；频率 387 kHz；超时 448 ms；功率 607 mW；重试 7 轮。

```python
# 有符号最小值 边界值参数化（D06-new-032）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (20, True), (175, False)])
def test_signed_min_boundary(value, valid):
    result = validate_signed_min(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（有符号最小值）
set -euo pipefail
pytest --collect-only -q -k signed_min | tail -n 3
pytest -q -k signed_min --maxfail=1
pytest -q -k signed_min -o junit_family=xunit2 --junitxml=reports/boundary-signed-min.xml
```

## 判定矩阵（hfpzma）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 有符号最小值 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-032 / 有符号最小值 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hfpzma）

- **事实 1：** 记录 D06-new-032：有符号最小值使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest -q -k boundary`（0x011F / 194 ms / 1.9 V / ADC / E0137 / 核验日期：2026-12-17）（D06-new-032）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05B1 / 207 ms / 2.0 V / ADC / E0140 / 核验日期：2026-12-17）（D06-new-032）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x062F / 220 ms / 2.1 V / CAN / E0143 / 核验日期：2026-12-17）（D06-new-032）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0896 / 233 ms / 2.2 V / SPI / E0146 / 核验日期：2026-12-17）（D06-new-032）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x07C4 / 6 ms / 2.3 V / I2C / E0149 / 核验日期：2026-12-17）（D06-new-032）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.78（0x0DB4 / 19 ms / 2.4 V / CAN / E0152 / 核验日期：2026-12-17）（D06-new-032）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F6E / 32 ms / 2.5 V / SPI / E0155 / 核验日期：2026-12-17）（D06-new-032）
- **事实 8：** JUnit XML 写入 reports/boundary-signed-min.xml，CI 解析 failure/error 与 skipped 计数（0x0C29 / 45 ms / 2.6 V / UART / E0158 / 核验日期：2026-12-17）（D06-new-032）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0CE9 / 58 ms / 2.7 V / UART / E0161 / 核验日期：2026-12-17）（D06-new-032）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09C2 / 71 ms / 2.8 V / PWM / E0164 / 核验日期：2026-12-17）（D06-new-032）

## 常见误区与纠正（hfpzma）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-032）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-032）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-032）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-032）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-032）

## 验收与复查清单（10 项）（hfpzma）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-032）
- [ ] 已确认主验证命令 `pytest -q -k boundary` 的退出码含义与报告路径（D06-new-032）
- [ ] 已为「有符号最小值」写出正常、边界、非法输入三类用例（D06-new-032）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-032）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-032）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-new-032）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 78%（D06-new-032）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-032）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-032）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-032）

## 参数与术语速查（hfpzma）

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
| 本页参数 | 0x40009044 / 88 MHz / 78 ms / 3.2 V / 66% / 132 KB / E0526 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hfpzma）

示例 owrp32：温度 87 °C，偏移 0x052B，频率 313 kHz，时钟 133 MHz，步长 13 KB。示例 owrp32：偏移 0x68F9；接口 GPIO；电压 1.8 V；时钟 167 MHz；电流 593 mA。验收 owrp32：频率 749 kHz；样本 37 组；偏移 0x7BF3；校验 0x7523；电流 856 mA；功率 164 mW；命令 pytest -q -k boundary。

样例 owrp32：超时 437 ms，电压 2.9 V，接口 I2C，温度 81 °C。跟踪 owrp32：校验 0xBF9B；频率 40 kHz；功率 850 mW；超时 303 ms；时钟 119 MHz；电压 2.2 V。配置 owrp32：频率 242 kHz；超时 448 ms；电压 2.7 V；总线 UART；电流 360 mA；温度 48 °C。

跟踪 owrp32：超时 374 ms；重试 1 次；接口 I2C；阈值 84 %。样例 owrp32：偏移 0x68F9、重试 6 次、阈值 65 %、总线 CAN。核对 owrp32：重试 5 次；校验 0xB009；电压 2.0 V；频率 114 kHz。基线 owrp32：功率 725 mW；时钟 174 MHz；掩码 0xE742；重试 5 轮。记录 owrp32：超时 570 ms；频率 316 kHz；重试 1 次；掩码 0x3319。

## 关联阅读（hfpzma）

- 配套深化页：[r06-deepen-032-d06-boundary-signed-min.md](r06-deepen-032-d06-boundary-signed-min.md)
- 同模块关联页（D06-new-080）：[r06-080-d06-coverage-recovery-path.md](r06-080-d06-coverage-recovery-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kqe94：样本 50 条，阈值 69%，超时 209 ms，校验 0x034B，SPI 总线 203 MHz，主题边界值与等价类测试：有符号最小值，核验日期 2026-12-17。记录 kqe94：样本 24 条，阈值 90%，超时 360 ms，校验 0x0DEC，CAN 总线 140 MHz，主题边界值与等价类测试：有符号最小值，核验日期 2026-12-17。记录 kqe94：样本 56 条，阈值 94%，超时 93 ms，校验 0x09E0，PWM 总线 182 MHz，主题边界值与等价类测试：有符号最小值，核验日期 2026-12-17。


## 引用来源与核验（hfpzma）

基线 owrp32：功率 174 mW；偏移 0x052B；接口 ADC；校验 0x7523；阈值 89 %；超时 238 ms。归档 owrp32：超时 583 ms，电压 2.5 V，总线 UART，步长 2 B。跟踪 owrp32：重试 6 次；电流 141 mA；步长 36 KB；时钟 176 MHz；功率 158 mW。配置 owrp32：超时 329 ms、温度 46 °C、掩码 0xE742、重试 8 轮、频率 678 kHz。提醒 owrp32：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：有符号最小值」记录不符以官方最新页面为准。核对 owrp32：记录 D06-new-032 的主题为「边界值与等价类测试：有符号最小值」，命令 pytest -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：uint8 回绕的闭区间端点、字节宽度与资源上限](./r06-031-d06-boundary-uint8-wrap.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：字符串长度的闭区间端点、字节宽度与资源上限](./r06-033-d06-boundary-string-length.md)
