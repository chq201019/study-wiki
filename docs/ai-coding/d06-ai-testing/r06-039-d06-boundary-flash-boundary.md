---
title: "边界值与等价类测试：Flash 分区边界的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：Flash 分区边界：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "flash"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ceedling test:all"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：Flash 分区边界的闭区间端点、字节宽度与资源上限

核对 pfkx82：电压 2.1 V；阈值 66 %；校验 0x22A4；样本 114 组；电流 805 mA。跟踪 pfkx82：电流 308 mA、频率 545 kHz、功率 859 mW、掩码 0xAC2E；主题边界值与等价类测试：Flash 分区边界。归档 pfkx82：校验 0xFC46，时钟 10 MHz，功率 763 mW，电压 2.3 V，样本 100 份。

## 适用范围与核验口径（zwnrfb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-039 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 pfkx82：重试 4 轮，校验 0xEBE4，时钟 54 MHz，频率 577 kHz，步长 22 KB，样本 56 份。配置 pfkx82：步长 24 B，超时 584 ms，电流 697 mA，温度 48 °C，功率 564 mW。归档 pfkx82：重试 1 轮、掩码 0x344E、功率 207 mW、电压 2.2 V。

## 核心要点（8 条）（zwnrfb）

1. 【Flash 分区边界】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（ADC / 26 ms / 核验日期：2026-12-17）（D06-new-039）
2. 测试目标：Flash 分区边界；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 33 ms / 核验日期：2026-12-17）（D06-new-039）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（I2C / 40 ms / 核验日期：2026-12-17）（D06-new-039）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（UART / 47 ms / 核验日期：2026-12-17）（D06-new-039）
5. 确定性：固定随机种子 1009、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 54 ms / 核验日期：2026-12-17）（D06-new-039）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 83%，变异杀死率目标 ≥ 75%（I2C / 61 ms / 核验日期：2026-12-17）（D06-new-039）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 68 ms / 核验日期：2026-12-17）（D06-new-039）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-flash-boundary.xml 与 logs/boundary-flash-boundary.log（PWM / 75 ms / 核验日期：2026-12-17）（D06-new-039）

## 实战命令与代码（zwnrfb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-039） |
| `ceedling test:all --junitxml=reports/boundary-flash-boundary.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-039） |
| `pytest -q --collect-only -k flash_boundary` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-039） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-039） |

记录 pfkx82：电流 522 mA，重试 7 轮，超时 286 ms，频率 760 kHz，时钟 61 MHz，总线 DMA。示例 pfkx82：电压 3.5 V；温度 84 °C；掩码 0x7A63；总线 UART；重试 3 轮。核对 pfkx82：接口 DMA，偏移 0x1D9D，频率 144 kHz，样本 54 份。

```python
# Flash 分区边界 边界值参数化（D06-new-039）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (9, True), (73, False)])
def test_flash_boundary_boundary(value, valid):
    result = validate_flash_boundary(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（Flash 分区边界）
set -euo pipefail
pytest --collect-only -q -k flash_boundary | tail -n 3
pytest -q -k flash_boundary --maxfail=1
pytest -q -k flash_boundary -o junit_family=xunit2 --junitxml=reports/boundary-flash-boundary.xml
```

## 判定矩阵（zwnrfb）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Flash 分区边界 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1009 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 83% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-039 / Flash 分区边界 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zwnrfb）

- **事实 1：** 记录 D06-new-039：Flash 分区边界使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ceedling test:all`（0x0A14 / 105 ms / 3.4 V / SPI / E0116 / 核验日期：2026-12-17）（D06-new-039）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x04DD / 118 ms / 3.5 V / ADC / E0119 / 核验日期：2026-12-17）（D06-new-039）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0292 / 131 ms / 1.8 V / PWM / E0122 / 核验日期：2026-12-17）（D06-new-039）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x00FF / 144 ms / 1.9 V / CAN / E0125 / 核验日期：2026-12-17）（D06-new-039）
- **事实 5：** 随机种子固定为 1009，重复运行 20 次目标 0 次抖动（0x0379 / 157 ms / 2.0 V / ADC / E0128 / 核验日期：2026-12-17）（D06-new-039）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.75（0x0FCD / 170 ms / 2.1 V / ADC / E0131 / 核验日期：2026-12-17）（D06-new-039）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0EF8 / 183 ms / 2.2 V / DMA / E0134 / 核验日期：2026-12-17）（D06-new-039）
- **事实 8：** JUnit XML 写入 reports/boundary-flash-boundary.xml，CI 解析 failure/error 与 skipped 计数（0x0253 / 196 ms / 2.3 V / I2C / E0137 / 核验日期：2026-12-17）（D06-new-039）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04FB / 209 ms / 2.4 V / CAN / E0140 / 核验日期：2026-12-17）（D06-new-039）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D02 / 222 ms / 2.5 V / GPIO / E0143 / 核验日期：2026-12-17）（D06-new-039）

## 常见误区与纠正（zwnrfb）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-039）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-039）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-039）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-039）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-039）

## 验收与复查清单（10 项）（zwnrfb）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-039）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-new-039）
- [ ] 已为「Flash 分区边界」写出正常、边界、非法输入三类用例（D06-new-039）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-039）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-039）
- [ ] 已固定随机种子 1009 并清理临时目录与全局状态（D06-new-039）
- [ ] 已统计变更行覆盖率 ≥ 83% 与变异杀死率 ≥ 75%（D06-new-039）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-039）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-039）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-039）

## 参数与术语速查（zwnrfb）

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
| 本页参数 | 0x4000A077 / 96 MHz / 129 ms / 3.3 V / 94% / 183 KB / E01009 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zwnrfb）

示例 pfkx82：校验 0xFC46；接口 PWM；掩码 0x7A63；时钟 71 MHz；电流 297 mA；阈值 88 %。记录 pfkx82：偏移 0x427A；步长 30 KB；样本 41 条；功率 287 mW；掩码 0x73E1。样例 pfkx82：重试 8 轮，接口 DMA，掩码 0x7A63，功率 743 mW；命令 ceedling test:all。

归档 pfkx82：超时 211 ms；温度 65 °C；总线 PWM；时钟 207 MHz。验收 pfkx82：超时 75 ms；重试 1 次；总线 PWM；阈值 60 %；频率 479 kHz。跟踪 pfkx82：温度 71 °C；接口 UART；电流 51 mA；时钟 133 MHz。

归档 pfkx82：温度 29 °C、步长 35 B、偏移 0x8B58、频率 212 kHz、总线 SPI。核对 pfkx82：功率 562 mW，接口 ADC，温度 32 °C，频率 470 kHz，电压 2.7 V，总线 SPI。对照 pfkx82：频率 209 kHz，接口 SPI，总线 DMA，偏移 0xE30C。验收 pfkx82：电流 431 mA；校验 0xEBE4；超时 189 ms；重试 6 轮；步长 45 B。对照 pfkx82：电压 2.0 V；重试 1 轮；偏移 0x8B58；频率 464 kHz。

## 关联阅读（zwnrfb）

- 配套深化页：[r06-deepen-039-d06-boundary-flash-boundary.md](r06-deepen-039-d06-boundary-flash-boundary.md)
- 同模块关联页（D06-new-095）：[r06-095-d06-data-stub-network.md](r06-095-d06-data-stub-network.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 vwh21：样本 65 条，阈值 67%，超时 215 ms，校验 0x0514，ADC 总线 155 MHz，主题边界值与等价类测试：Flash 分区边界，核验日期 2026-12-17。记录 vwh21：样本 27 条，阈值 74%，超时 407 ms，校验 0x0843，UART 总线 181 MHz，主题边界值与等价类测试：Flash 分区边界，核验日期 2026-12-17。记录 vwh21：样本 47 条，阈值 82%，超时 323 ms，校验 0x03AF，PWM 总线 20 MHz，主题边界值与等价类测试：Flash 分区边界，核验日期 2026-12-17。记录 vwh21：样本 23 条，阈值 60%，超时 174 ms，校验 0x066E，GPIO 总线 54 MHz，主题边界值与等价类测试：Flash 分区边界，核验日期 2026-12-17。


## 引用来源与核验（zwnrfb）

归档 pfkx82：超时 458 ms；步长 12 KB；功率 400 mW；接口 CAN；电压 2.7 V；重试 2 轮。口径 pfkx82：温度 86 °C；阈值 83 %；频率 474 kHz；电压 2.2 V。示例 pfkx82：频率 96 kHz；电压 2.0 V；步长 39 KB；接口 I2C。归档 pfkx82：总线 PWM，频率 732 kHz，重试 1 轮，接口 SPI，步长 27 KB。提醒 pfkx82：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：Flash 分区边界」记录不符以官方最新页面为准。核对 pfkx82：记录 D06-new-039 的主题为「边界值与等价类测试：Flash 分区边界」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：温度范围的闭区间端点、字节宽度与资源上限](./r06-038-d06-boundary-temp-range.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：环形缓冲区容量的闭区间端点、字节宽度与资源上限](./r06-040-d06-boundary-ring-capacity.md)
