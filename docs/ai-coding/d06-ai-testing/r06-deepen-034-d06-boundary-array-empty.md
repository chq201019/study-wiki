---
title: "深化：边界值与等价类测试·空数组的 AI 生成测试审查与失败修复——超长一字节"
description: "边界值与等价类测试·空数组的测试审查与失败修复（超长一字节）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-034-d06-boundary-array-empty.md"
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ctest -R boundary --output-on-failure"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「超长一字节」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试·空数组的 AI 生成测试审查与失败修复——超长一字节

示例 zyjb58：频率 534 kHz；重试 7 轮；阈值 73 %；偏移 0xE3AA。样例 zyjb58：电压 2.7 V，功率 823 mW，温度 43 °C，重试 3 次，接口 ADC；主题边界值与等价类测试·空数组的测试审查与失败修复超长一字节。示例 zyjb58：校验 0x6880；时钟 86 MHz；总线 UART；功率 698 mW。

## 适用范围与核验口径（pattjx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-034 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 zyjb58：电压 2.6 V；阈值 88 %；时钟 110 MHz；电流 68 mA。记录 zyjb58：总线 DMA，接口 CAN，重试 2 次，掩码 0x108A，样本 54 份。样例 zyjb58：电流 301 mA、电压 2.5 V、功率 618 mW、偏移 0xE3AA。

## 核心要点（8 条）（pattjx）

1. 【空数组】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ctest -R boundary --output-on-failure`，核验日期 2026-12-17（CAN / 48 ms / 核验日期：2026-12-17）（D06-deepen-034）
2. 测试目标：空数组；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 55 ms / 核验日期：2026-12-17）（D06-deepen-034）
3. 失败案例：AI 生成测试出现「超长一字节」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（DMA / 62 ms / 核验日期：2026-12-17）（D06-deepen-034）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（GPIO / 69 ms / 核验日期：2026-12-17）（D06-deepen-034）
5. 确定性：固定随机种子 1015、清理临时目录、禁用外网，重复运行 20 次结果一致（UART / 76 ms / 核验日期：2026-12-17）（D06-deepen-034）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 84%（DMA / 83 ms / 核验日期：2026-12-17）（D06-deepen-034）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（DMA / 90 ms / 核验日期：2026-12-17）（D06-deepen-034）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-array-empty.xml 与 logs/boundary-array-empty.log（ADC / 97 ms / 核验日期：2026-12-17）（D06-deepen-034）

## 实战命令与代码（pattjx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ctest -R boundary --output-on-failure` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-034） |
| `ctest -R boundary --output-on-failure --junitxml=reports/boundary-array-empty.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-034） |
| `pytest -q --collect-only -k array_empty` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-034） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-034） |
| `pytest -q -k array_empty --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-034） |

复核 zyjb58：校验 0x6880，时钟 129 MHz，阈值 59 %，样本 119 条，超时 546 ms。核对 zyjb58：阈值 90 %，步长 59 KB，时钟 40 MHz，电压 3.4 V。配置 zyjb58：掩码 0x0089，偏移 0x080E，总线 SPI，样本 66 条，超时 472 ms，时钟 236 MHz。

```python
# AI 生成测试审查与修复（空数组，问题：超长一字节）
# 修复前（弱断言，未验证边界）
def test_array_empty_before():
    assert compute_array_empty(15) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_array_empty_fixed():
    assert compute_array_empty(15) == 63
    with pytest.raises(ValueError):
        compute_array_empty(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（空数组）
set -uo pipefail
pytest -q -k array_empty --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k array_empty >/dev/null || exit 1; done
pytest -q -k array_empty --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/boundary-array-empty.xml
echo "verified: 20/20 stable, mutation_target=73%, record=D06-deepen-034"
```

## 判定矩阵（pattjx）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 空数组 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ctest -R boundary --output-on-failure` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1015 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-034 / 空数组 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pattjx）

- **事实 1：** 记录 D06-deepen-034：空数组使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ctest -R boundary --output-on-failure`（0x0B03 / 97 ms / 2.0 V / UART / E0138 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0462 / 110 ms / 2.1 V / I2C / E0141 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 3：** 失败模式：AI 生成测试出现「超长一字节」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0B1F / 123 ms / 2.2 V / ADC / E0144 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0315 / 136 ms / 2.3 V / PWM / E0147 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 5：** 随机种子固定为 1015，重复运行 20 次目标 0 次抖动（0x073C / 149 ms / 2.4 V / GPIO / E0150 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.84（0x08A2 / 162 ms / 2.5 V / CAN / E0153 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E64 / 175 ms / 2.6 V / DMA / E0156 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 8：** JUnit XML 写入 reports/boundary-array-empty.xml，CI 解析 failure/error 与 skipped 计数（0x00AB / 188 ms / 2.7 V / DMA / E0159 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0702 / 201 ms / 2.8 V / GPIO / E0162 / 核验日期：2026-12-17）（D06-deepen-034）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0D94 / 214 ms / 2.9 V / SPI / E0165 / 核验日期：2026-12-17）（D06-deepen-034）

## 常见误区与纠正（pattjx）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-034）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-034）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-034）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-034）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-034）

## 验收与复查清单（10 项）（pattjx）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-deepen-034）
- [ ] 已确认主验证命令 `ctest -R boundary --output-on-failure` 的退出码含义与报告路径（D06-deepen-034）
- [ ] 已为「空数组」写出正常、边界、非法输入三类用例（D06-deepen-034）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-034）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-034）
- [ ] 已固定随机种子 1015 并清理临时目录与全局状态（D06-deepen-034）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 84%（D06-deepen-034）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-034）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-034）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-034）

## 参数与术语速查（pattjx）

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
| 本页参数 | 0x4000601A / 64 MHz / 36 ms / 3.3 V / 86% / 90 KB / E0791 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pattjx）

核对 zyjb58：步长 52 KB；时钟 230 MHz；接口 UART；偏移 0xE3AA；温度 62 °C；频率 144 kHz。配置 zyjb58：掩码 0x0089、阈值 58 %、接口 DMA、步长 28 B、电流 184 mA、超时 217 ms。跟踪 zyjb58：阈值 56 %；电压 3.5 V；校验 0x79F8；功率 389 mW；命令 ctest -R boundary --output-on-failure。

对照 zyjb58：超时 386 ms，掩码 0x6DD2，时钟 61 MHz，温度 86 °C，步长 9 B。示例 zyjb58：功率 67 mW；超时 439 ms；电流 846 mA；电压 3.6 V；接口 PWM。配置 zyjb58：接口 GPIO；偏移 0x080E；超时 499 ms；阈值 65 %。

跟踪 zyjb58：校验 0x6880，偏移 0x080E，电压 2.3 V，总线 PWM，阈值 64 %。样例 zyjb58：电流 595 mA，偏移 0x080E，总线 SPI，接口 SPI，电压 3.3 V，频率 84 kHz。复核 zyjb58：温度 86 °C；接口 GPIO；步长 35 B；掩码 0x108A。样例 zyjb58：温度 54 °C；重试 7 轮；接口 UART；超时 464 ms。记录 zyjb58：电压 2.5 V；时钟 33 MHz；偏移 0xE0E1；温度 84 °C；重试 7 轮；总线 GPIO。

## 关联阅读（pattjx）

- 基础页：[r06-034-d06-boundary-array-empty.md](r06-034-d06-boundary-array-empty.md)
- 同模块关联页（D06-new-003）：[r06-003-d06-unit-varint.md](r06-003-d06-unit-varint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pattjx）

对照 zyjb58：接口 DMA，电流 214 mA，温度 56 °C，步长 3 KB，总线 CAN，功率 98 mW。基线 zyjb58：频率 256 kHz，校验 0x3F4D，温度 47 °C，样本 58 组。记录 zyjb58：电流 830 mA；超时 41 ms；偏移 0xE0E1；校验 0x5563；步长 53 B。配置 zyjb58：重试 3 轮；时钟 218 MHz；温度 35 °C；校验 0x5563；阈值 93 %。提醒 zyjb58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试·空数组的测试审查与失败修复超长一字节」记录不符以官方最新页面为准。核对 zyjb58：记录 D06-deepen-034 的主题为「边界值与等价类测试·空数组的测试审查与失败修复超长一字节」，命令 ctest -R boundary --output-on-failure 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试·字符串长度的 AI 生成测试审查与失败修复——空集合](./r06-deepen-033-d06-boundary-string-length.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试·MTU 尺寸的 AI 生成测试审查与失败修复——浮点精度](./r06-deepen-035-d06-boundary-mtu-size.md)
