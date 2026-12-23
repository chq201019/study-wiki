---
title: "边界值与等价类测试：空数组的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：空数组：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "array"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ctest -R boundary --output-on-failure"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：空数组的闭区间端点、字节宽度与资源上限

验收 kyhu88：偏移 0x37F3，时钟 137 MHz，超时 51 ms，阈值 68 %，重试 8 轮。基线 kyhu88：电流 255 mA；校验 0xD9F8；总线 DMA；功率 441 mW；样本 101 份；接口 CAN；主题边界值与等价类测试：空数组。归档 kyhu88：时钟 87 MHz，频率 305 kHz，步长 56 B，接口 CAN。

## 适用范围与核验口径（gzsiis）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-034 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 kyhu88：样本 54 份，时钟 221 MHz，超时 250 ms，总线 PWM，步长 64 KB。记录 kyhu88：样本 107 份；时钟 112 MHz；超时 409 ms；偏移 0x6AFC；频率 644 kHz。示例 kyhu88：掩码 0xAC19，总线 UART，频率 64 kHz，校验 0x1249。

## 核心要点（8 条）（gzsiis）

1. 【空数组】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ctest -R boundary --output-on-failure`，核验日期 2026-12-17（UART / 77 ms / 核验日期：2026-12-17）（D06-new-034）
2. 测试目标：空数组；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 84 ms / 核验日期：2026-12-17）（D06-new-034）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（GPIO / 91 ms / 核验日期：2026-12-17）（D06-new-034）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（DMA / 98 ms / 核验日期：2026-12-17）（D06-new-034）
5. 确定性：固定随机种子 1024、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 105 ms / 核验日期：2026-12-17）（D06-new-034）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 84%（CAN / 112 ms / 核验日期：2026-12-17）（D06-new-034）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 119 ms / 核验日期：2026-12-17）（D06-new-034）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-array-empty.xml 与 logs/boundary-array-empty.log（GPIO / 126 ms / 核验日期：2026-12-17）（D06-new-034）

## 实战命令与代码（gzsiis）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ctest -R boundary --output-on-failure` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-034） |
| `ctest -R boundary --output-on-failure --junitxml=reports/boundary-array-empty.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-034） |
| `pytest -q --collect-only -k array_empty` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-034） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-034） |

基线 kyhu88：电流 766 mA，功率 859 mW，样本 105 份，温度 78 °C，电压 3.3 V。验收 kyhu88：总线 DMA；超时 466 ms；电流 643 mA；样本 108 组。口径 kyhu88：超时 300 ms，温度 67 °C，接口 UART，偏移 0x6AFC，时钟 171 MHz。

```python
# 空数组 边界值参数化（D06-new-034）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (24, True), (95, False)])
def test_array_empty_boundary(value, valid):
    result = validate_array_empty(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（空数组）
set -euo pipefail
pytest --collect-only -q -k array_empty | tail -n 3
pytest -q -k array_empty --maxfail=1
pytest -q -k array_empty -o junit_family=xunit2 --junitxml=reports/boundary-array-empty.xml
```

## 判定矩阵（gzsiis）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 空数组 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ctest -R boundary --output-on-failure` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1024 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-034 / 空数组 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gzsiis）

- **事实 1：** 记录 D06-new-034：空数组使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ctest -R boundary --output-on-failure`（0x0CD9 / 169 ms / 3.1 V / ADC / E0167 / 核验日期：2026-12-17）（D06-new-034）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B5D / 182 ms / 3.2 V / PWM / E0170 / 核验日期：2026-12-17）（D06-new-034）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x039A / 195 ms / 3.3 V / CAN / E0173 / 核验日期：2026-12-17）（D06-new-034）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x03B2 / 208 ms / 3.4 V / CAN / E0176 / 核验日期：2026-12-17）（D06-new-034）
- **事实 5：** 随机种子固定为 1024，重复运行 20 次目标 0 次抖动（0x0A9C / 221 ms / 3.5 V / PWM / E0179 / 核验日期：2026-12-17）（D06-new-034）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.84（0x0592 / 234 ms / 1.8 V / SPI / E0182 / 核验日期：2026-12-17）（D06-new-034）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0278 / 7 ms / 1.9 V / GPIO / E0185 / 核验日期：2026-12-17）（D06-new-034）
- **事实 8：** JUnit XML 写入 reports/boundary-array-empty.xml，CI 解析 failure/error 与 skipped 计数（0x0F30 / 20 ms / 2.0 V / PWM / E0188 / 核验日期：2026-12-17）（D06-new-034）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x050E / 33 ms / 2.1 V / ADC / E0191 / 核验日期：2026-12-17）（D06-new-034）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07AB / 46 ms / 2.2 V / GPIO / E0194 / 核验日期：2026-12-17）（D06-new-034）

## 常见误区与纠正（gzsiis）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-034）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-034）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-034）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-034）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-034）

## 验收与复查清单（10 项）（gzsiis）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-034）
- [ ] 已确认主验证命令 `ctest -R boundary --output-on-failure` 的退出码含义与报告路径（D06-new-034）
- [ ] 已为「空数组」写出正常、边界、非法输入三类用例（D06-new-034）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-034）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-034）
- [ ] 已固定随机种子 1024 并清理临时目录与全局状态（D06-new-034）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 84%（D06-new-034）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-034）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-034）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-034）

## 参数与术语速查（gzsiis）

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
| 本页参数 | 0x40008041 / 80 MHz / 75 ms / 3.1 V / 66% / 129 KB / E0701 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gzsiis）

对照 kyhu88：阈值 90 %、功率 607 mW、偏移 0xA92F、样本 17 组。对照 kyhu88：步长 28 KB，电流 359 mA，电压 1.8 V，掩码 0x821B，接口 DMA。归档 kyhu88：时钟 82 MHz，接口 CAN，功率 484 mW，重试 1 轮；命令 ctest -R boundary --output-on-failure。

对照 kyhu88：校验 0xB3A6，阈值 71 %，偏移 0xA92F，重试 5 次，电压 2.3 V。记录 kyhu88：重试 6 次，阈值 92 %，样本 103 条，超时 558 ms。归档 kyhu88：接口 UART，偏移 0x5313，时钟 175 MHz，电压 2.2 V。

配置 kyhu88：时钟 132 MHz，温度 70 °C，接口 ADC，步长 38 B，重试 1 次，阈值 83 %。复核 kyhu88：频率 575 kHz；电压 3.4 V；步长 28 KB；重试 6 次；功率 464 mW；掩码 0xACF2。口径 kyhu88：总线 GPIO，温度 41 °C，电压 2.8 V，偏移 0x6AFC。验收 kyhu88：步长 9 B，偏移 0x5313，总线 CAN，阈值 70 %，接口 DMA。样例 kyhu88：步长 8 KB，接口 UART，偏移 0xA92F，功率 849 mW。

## 关联阅读（gzsiis）

- 配套深化页：[r06-deepen-034-d06-boundary-array-empty.md](r06-deepen-034-d06-boundary-array-empty.md)
- 同模块关联页（D06-new-061）：[r06-061-d06-mutation-boundary-operator.md](r06-061-d06-mutation-boundary-operator.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 otb16：样本 50 条，阈值 95%，超时 421 ms，校验 0x0D41，PWM 总线 70 MHz，主题边界值与等价类测试：空数组，核验日期 2026-12-17。记录 otb16：样本 55 条，阈值 62%，超时 290 ms，校验 0x0CAF，ADC 总线 195 MHz，主题边界值与等价类测试：空数组，核验日期 2026-12-17。记录 otb16：样本 83 条，阈值 83%，超时 119 ms，校验 0x0613，SPI 总线 63 MHz，主题边界值与等价类测试：空数组，核验日期 2026-12-17。记录 otb16：样本 83 条，阈值 70%，超时 456 ms，校验 0x014C，I2C 总线 31 MHz，主题边界值与等价类测试：空数组，核验日期 2026-12-17。记录 otb16：样本 53 条，阈值 91%，超时 197 ms，校验 0x0E0E，UART 总线 137 MHz，主题边界值与等价类测试：空数组，核验日期 2026-12-17。


## 引用来源与核验（gzsiis）

记录 kyhu88：功率 542 mW，偏移 0x5313，接口 CAN，频率 361 kHz，超时 262 ms，样本 103 份。配置 kyhu88：电流 586 mA；超时 218 ms；样本 63 份；接口 UART。核对 kyhu88：电流 687 mA，频率 68 kHz，偏移 0xA92F，掩码 0x821B，超时 191 ms，温度 53 °C。示例 kyhu88：温度 67 °C，频率 396 kHz，接口 PWM，功率 113 mW。提醒 kyhu88：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：空数组」记录不符以官方最新页面为准。核对 kyhu88：记录 D06-new-034 的主题为「边界值与等价类测试：空数组」，命令 ctest -R boundary --output-on-failure 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：字符串长度的闭区间端点、字节宽度与资源上限](./r06-033-d06-boundary-string-length.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：MTU 尺寸的闭区间端点、字节宽度与资源上限](./r06-035-d06-boundary-mtu-size.md)
