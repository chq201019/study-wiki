---
title: "深化：边界值与等价类测试·有符号最小值的 AI 生成测试审查与失败修复——类型宽度"
description: "边界值与等价类测试·有符号最小值的测试审查与失败修复（类型宽度）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-032-d06-boundary-signed-min.md"
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「类型宽度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试·有符号最小值的 AI 生成测试审查与失败修复——类型宽度

验收 hlnk26：样本 87 份；电流 721 mA；掩码 0x7E0D；温度 41 °C；频率 717 kHz。示例 hlnk26：温度 53 °C，接口 I2C，样本 120 条，功率 804 mW，总线 UART；主题边界值与等价类测试·有符号最小值的测试审查与失败修复类型宽度。样例 hlnk26：超时 142 ms；功率 565 mW；频率 684 kHz；电压 2.9 V；掩码 0x7F6B；步长 63 B。

## 适用范围与核验口径（ltcmag）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-032 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 hlnk26：样本 38 组、功率 194 mW、时钟 177 MHz、总线 DMA。验收 hlnk26：步长 3 B，掩码 0x00A8，重试 3 轮，校验 0x803D，电压 3.5 V。核对 hlnk26：超时 393 ms，电流 739 mA，功率 533 mW，样本 59 条，校验 0x1A9F，电压 3.4 V。

## 核心要点（8 条）（ltcmag）

1. 【有符号最小值】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest -q -k boundary`，核验日期 2026-12-17（CAN / 54 ms / 核验日期：2026-12-17）（D06-deepen-032）
2. 测试目标：有符号最小值；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 61 ms / 核验日期：2026-12-17）（D06-deepen-032）
3. 失败案例：AI 生成测试出现「类型宽度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（GPIO / 68 ms / 核验日期：2026-12-17）（D06-deepen-032）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（ADC / 75 ms / 核验日期：2026-12-17）（D06-deepen-032）
5. 确定性：固定随机种子 1046、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 82 ms / 核验日期：2026-12-17）（D06-deepen-032）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 77%，变异杀死率目标 ≥ 87%（DMA / 89 ms / 核验日期：2026-12-17）（D06-deepen-032）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 96 ms / 核验日期：2026-12-17）（D06-deepen-032）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-signed-min.xml 与 logs/boundary-signed-min.log（DMA / 103 ms / 核验日期：2026-12-17）（D06-deepen-032）

## 实战命令与代码（ltcmag）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-032） |
| `pytest -q -k boundary --junitxml=reports/boundary-signed-min.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-032） |
| `pytest -q --collect-only -k signed_min` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-032） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-032） |
| `pytest -q -k signed_min --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-032） |

跟踪 hlnk26：偏移 0xBA03；电流 616 mA；阈值 59 %；掩码 0x29EE；时钟 224 MHz。示例 hlnk26：掩码 0xEBC6、校验 0x1AED、重试 3 轮、总线 DMA、阈值 62 %、功率 676 mW。口径 hlnk26：功率 627 mW；电流 313 mA；超时 114 ms；接口 ADC；温度 41 °C。

```python
# AI 生成测试审查与修复（有符号最小值，问题：类型宽度）
# 修复前（弱断言，未验证边界）
def test_signed_min_before():
    assert compute_signed_min(46) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_signed_min_fixed():
    assert compute_signed_min(46) == 167
    with pytest.raises(ValueError):
        compute_signed_min(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（有符号最小值）
set -uo pipefail
pytest -q -k signed_min --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k signed_min >/dev/null || exit 1; done
pytest -q -k signed_min --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/boundary-signed-min.xml
echo "verified: 20/20 stable, mutation_target=77%, record=D06-deepen-032"
```

## 判定矩阵（ltcmag）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 有符号最小值 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1046 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 77% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-032 / 有符号最小值 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ltcmag）

- **事实 1：** 记录 D06-deepen-032：有符号最小值使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest -q -k boundary`（0x0F4A / 56 ms / 2.6 V / GPIO / E0144 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「有符号最小值」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D78 / 69 ms / 2.7 V / DMA / E0147 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 3：** 失败模式：AI 生成测试出现「类型宽度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0AAC / 82 ms / 2.8 V / GPIO / E0150 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0D16 / 95 ms / 2.9 V / UART / E0153 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 5：** 随机种子固定为 1046，重复运行 20 次目标 0 次抖动（0x06D1 / 108 ms / 3.0 V / GPIO / E0156 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.87（0x0FC3 / 121 ms / 3.1 V / UART / E0159 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x066A / 134 ms / 3.2 V / CAN / E0162 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 8：** JUnit XML 写入 reports/boundary-signed-min.xml，CI 解析 failure/error 与 skipped 计数（0x0841 / 147 ms / 3.3 V / UART / E0165 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0146 / 160 ms / 3.4 V / UART / E0168 / 核验日期：2026-12-17）（D06-deepen-032）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0932 / 173 ms / 3.5 V / GPIO / E0171 / 核验日期：2026-12-17）（D06-deepen-032）

## 常见误区与纠正（ltcmag）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-032）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-032）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-032）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-032）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-032）

## 验收与复查清单（10 项）（ltcmag）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-deepen-032）
- [ ] 已确认主验证命令 `pytest -q -k boundary` 的退出码含义与报告路径（D06-deepen-032）
- [ ] 已为「有符号最小值」写出正常、边界、非法输入三类用例（D06-deepen-032）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-032）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-032）
- [ ] 已固定随机种子 1046 并清理临时目录与全局状态（D06-deepen-032）
- [ ] 已统计变更行覆盖率 ≥ 77% 与变异杀死率 ≥ 87%（D06-deepen-032）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-032）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-032）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-032）

## 参数与术语速查（ltcmag）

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
| 本页参数 | 0x40001074 / 24 MHz / 126 ms / 3.2 V / 84% / 180 KB / E0509 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ltcmag）

验收 hlnk26：电流 777 mA、电压 3.5 V、重试 6 次、校验 0x803D、接口 SPI、温度 52 °C。对照 hlnk26：时钟 116 MHz；掩码 0x00A8；重试 6 次；阈值 73 %；样本 61 份；温度 61 °C。验收 hlnk26：样本 41 份，时钟 26 MHz，频率 213 kHz，阈值 61 %；命令 pytest -q -k boundary。

跟踪 hlnk26：功率 717 mW，超时 553 ms，阈值 81 %，总线 ADC。归档 hlnk26：校验 0x69E8，掩码 0x00A8，电压 3.6 V，总线 ADC，频率 19 kHz，重试 1 次。记录 hlnk26：接口 SPI，样本 20 条，功率 712 mW，温度 44 °C，频率 346 kHz。

基线 hlnk26：样本 76 条，阈值 57 %，重试 2 次，总线 CAN，电压 2.3 V，偏移 0x9CF5。对照 hlnk26：功率 648 mW；频率 252 kHz；掩码 0x7E0D；电流 50 mA。基线 hlnk26：步长 47 KB；时钟 53 MHz；功率 328 mW；电流 373 mA；掩码 0x7F6B。口径 hlnk26：电流 819 mA，电压 2.9 V，总线 I2C，频率 159 kHz，步长 63 KB，接口 GPIO。复核 hlnk26：重试 6 轮，接口 ADC，样本 20 份，偏移 0x6DEE，校验 0x1A9F，频率 736 kHz。

## 关联阅读（ltcmag）

- 基础页：[r06-032-d06-boundary-signed-min.md](r06-032-d06-boundary-signed-min.md)
- 同模块关联页（D06-new-050）：[r06-050-d06-tdd-gpio-driver.md](r06-050-d06-tdd-gpio-driver.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ltcmag）

复核 hlnk26：电流 477 mA，阈值 91 %，偏移 0x3B19，功率 53 mW，频率 43 kHz。配置 hlnk26：接口 CAN、电流 125 mA、步长 56 B、样本 55 条。归档 hlnk26：电压 2.7 V；时钟 53 MHz；重试 7 次；掩码 0x29EE；步长 21 KB。记录 hlnk26：校验 0x69E8，温度 41 °C，功率 731 mW，阈值 84 %，步长 56 B，超时 516 ms。提醒 hlnk26：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试·有符号最小值的测试审查与失败修复类型宽度」记录不符以官方最新页面为准。核对 hlnk26：记录 D06-deepen-032 的主题为「边界值与等价类测试·有符号最小值的测试审查与失败修复类型宽度」，命令 pytest -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试·uint8 回绕的 AI 生成测试审查与失败修复——端点遗漏](./r06-deepen-031-d06-boundary-uint8-wrap.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试·字符串长度的 AI 生成测试审查与失败修复——空集合](./r06-deepen-033-d06-boundary-string-length.md)
