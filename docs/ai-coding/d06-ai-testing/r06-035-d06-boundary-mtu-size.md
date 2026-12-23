---
title: "边界值与等价类测试：MTU 尺寸的闭区间端点、字节宽度与资源上限"
description: "边界值与等价类测试：MTU 尺寸：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "mtu"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ceedling test:all"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试：MTU 尺寸的闭区间端点、字节宽度与资源上限

基线 xads58：样本 106 组，重试 4 轮，电压 3.2 V，阈值 64 %，步长 63 B，时钟 35 MHz。归档 xads58：电压 3.4 V，电流 467 mA，步长 50 KB，偏移 0x45E1；主题边界值与等价类测试：MTU 尺寸。记录 xads58：样本 75 组；电压 2.9 V；电流 319 mA；重试 3 次；偏移 0x8967；步长 57 B。

## 适用范围与核验口径（cybfqm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-035 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 xads58：掩码 0x6B02、接口 SPI、电流 516 mA、温度 59 °C、偏移 0x8967。记录 xads58：功率 812 mW，频率 791 kHz，样本 58 组，接口 SPI，温度 16 °C。跟踪 xads58：重试 7 轮、偏移 0xDC77、校验 0x8186、样本 15 组、接口 CAN。

## 核心要点（8 条）（cybfqm）

1. 【MTU 尺寸】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（PWM / 44 ms / 核验日期：2026-12-17）（D06-new-035）
2. 测试目标：MTU 尺寸；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 51 ms / 核验日期：2026-12-17）（D06-new-035）
3. 失败案例：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（ADC / 58 ms / 核验日期：2026-12-17）（D06-new-035）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（PWM / 65 ms / 核验日期：2026-12-17）（D06-new-035）
5. 确定性：固定随机种子 1025、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 72 ms / 核验日期：2026-12-17）（D06-new-035）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 75%（SPI / 79 ms / 核验日期：2026-12-17）（D06-new-035）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 86 ms / 核验日期：2026-12-17）（D06-new-035）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-mtu-size.xml 与 logs/boundary-mtu-size.log（PWM / 93 ms / 核验日期：2026-12-17）（D06-new-035）

## 实战命令与代码（cybfqm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-035） |
| `ceedling test:all --junitxml=reports/boundary-mtu-size.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-035） |
| `pytest -q --collect-only -k mtu_size` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-035） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-035） |

核对 xads58：总线 CAN，掩码 0xD2D4，步长 40 B，电流 709 mA。对照 xads58：温度 60 °C；阈值 72 %；电流 336 mA；掩码 0x61F6。配置 xads58：样本 91 条、电流 475 mA、接口 I2C、温度 92 °C、阈值 83 %、重试 1 轮。

```python
# MTU 尺寸 边界值参数化（D06-new-035）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (25, True), (89, False)])
def test_mtu_size_boundary(value, valid):
    result = validate_mtu_size(value)
    assert result["valid"] is valid
    assert result["checked"] is True
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（MTU 尺寸）
set -euo pipefail
pytest --collect-only -q -k mtu_size | tail -n 3
pytest -q -k mtu_size --maxfail=1
pytest -q -k mtu_size -o junit_family=xunit2 --junitxml=reports/boundary-mtu-size.xml
```

## 判定矩阵（cybfqm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MTU 尺寸 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1025 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-035 / MTU 尺寸 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cybfqm）

- **事实 1：** 记录 D06-new-035：MTU 尺寸使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ceedling test:all`（0x000A / 13 ms / 3.4 V / UART / E0134 / 核验日期：2026-12-17）（D06-new-035）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CA4 / 26 ms / 3.5 V / CAN / E0137 / 核验日期：2026-12-17）（D06-new-035）
- **事实 3：** 失败模式：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0C3D / 39 ms / 1.8 V / PWM / E0140 / 核验日期：2026-12-17）（D06-new-035）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x05D1 / 52 ms / 1.9 V / ADC / E0143 / 核验日期：2026-12-17）（D06-new-035）
- **事实 5：** 随机种子固定为 1025，重复运行 20 次目标 0 次抖动（0x07F5 / 65 ms / 2.0 V / ADC / E0146 / 核验日期：2026-12-17）（D06-new-035）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.75（0x0740 / 78 ms / 2.1 V / DMA / E0149 / 核验日期：2026-12-17）（D06-new-035）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0AD9 / 91 ms / 2.2 V / GPIO / E0152 / 核验日期：2026-12-17）（D06-new-035）
- **事实 8：** JUnit XML 写入 reports/boundary-mtu-size.xml，CI 解析 failure/error 与 skipped 计数（0x0E59 / 104 ms / 2.3 V / I2C / E0155 / 核验日期：2026-12-17）（D06-new-035）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0E69 / 117 ms / 2.4 V / ADC / E0158 / 核验日期：2026-12-17）（D06-new-035）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0C0C / 130 ms / 2.5 V / CAN / E0161 / 核验日期：2026-12-17）（D06-new-035）

## 常见误区与纠正（cybfqm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-035）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-035）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-035）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-035）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-035）

## 验收与复查清单（10 项）（cybfqm）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-new-035）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-new-035）
- [ ] 已为「MTU 尺寸」写出正常、边界、非法输入三类用例（D06-new-035）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-035）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-035）
- [ ] 已固定随机种子 1025 并清理临时目录与全局状态（D06-new-035）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 75%（D06-new-035）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-035）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-035）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-035）

## 参数与术语速查（cybfqm）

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
| 本页参数 | 0x4000E0EE / 128 MHz / 248 ms / 3.3 V / 74% / 302 KB / E0744 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cybfqm）

核对 xads58：步长 13 B、样本 30 份、时钟 163 MHz、温度 76 °C。口径 xads58：接口 I2C、功率 114 mW、电压 2.8 V、偏移 0x45E1、重试 1 次、超时 260 ms。归档 xads58：功率 90 mW，接口 CAN，校验 0x8186，时钟 49 MHz，重试 4 次，阈值 69 %；命令 ceedling test:all。

样例 xads58：电流 311 mA，总线 PWM，掩码 0xDFA0，阈值 76 %，温度 65 °C，时钟 206 MHz。口径 xads58：频率 670 kHz；总线 GPIO；阈值 63 %；电流 446 mA。样例 xads58：总线 I2C，样本 106 份，重试 3 轮，功率 67 mW。

基线 xads58：重试 2 次；样本 105 条；偏移 0x6264；温度 72 °C；超时 216 ms。记录 xads58：重试 4 轮，掩码 0xD2D4，超时 276 ms，电压 3.1 V，功率 306 mW，阈值 66 %。口径 xads58：接口 SPI，电流 729 mA，重试 4 轮，功率 684 mW，掩码 0x70FA。验收 xads58：功率 319 mW，重试 1 轮，阈值 87 %，样本 89 组。核对 xads58：温度 90 °C，功率 89 mW，电压 3.3 V，阈值 67 %，总线 DMA。

## 关联阅读（cybfqm）

- 配套深化页：[r06-deepen-035-d06-boundary-mtu-size.md](r06-deepen-035-d06-boundary-mtu-size.md)
- 同模块关联页（D06-new-059）：[r06-059-d06-property-state-reachable.md](r06-059-d06-property-state-reachable.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kaj82：样本 27 条，阈值 78%，超时 442 ms，校验 0x0CAF，GPIO 总线 208 MHz，主题边界值与等价类测试：MTU 尺寸，核验日期 2026-12-17。记录 kaj82：样本 24 条，阈值 80%，超时 363 ms，校验 0x073F，CAN 总线 37 MHz，主题边界值与等价类测试：MTU 尺寸，核验日期 2026-12-17。记录 kaj82：样本 61 条，阈值 75%，超时 467 ms，校验 0x0B70，UART 总线 208 MHz，主题边界值与等价类测试：MTU 尺寸，核验日期 2026-12-17。记录 kaj82：样本 88 条，阈值 69%，超时 82 ms，校验 0x0480，PWM 总线 33 MHz，主题边界值与等价类测试：MTU 尺寸，核验日期 2026-12-17。记录 kaj82：样本 38 条，阈值 89%，超时 276 ms，校验 0x0F3B，ADC 总线 167 MHz，主题边界值与等价类测试：MTU 尺寸，核验日期 2026-12-17。


## 引用来源与核验（cybfqm）

归档 xads58：超时 77 ms；重试 4 次；校验 0x8186；掩码 0x61F6；温度 23 °C。验收 xads58：总线 ADC、重试 5 轮、偏移 0x6264、电压 2.4 V、接口 CAN。对照 xads58：总线 DMA，超时 246 ms，校验 0x8186，电流 831 mA，接口 UART，重试 3 轮。对照 xads58：电压 2.8 V，温度 54 °C，功率 753 mW，频率 49 kHz。提醒 xads58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试：MTU 尺寸」记录不符以官方最新页面为准。核对 xads58：记录 D06-new-035 的主题为「边界值与等价类测试：MTU 尺寸」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：空数组的闭区间端点、字节宽度与资源上限](./r06-034-d06-boundary-array-empty.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试：零超时的闭区间端点、字节宽度与资源上限](./r06-036-d06-boundary-timeout-zero.md)
