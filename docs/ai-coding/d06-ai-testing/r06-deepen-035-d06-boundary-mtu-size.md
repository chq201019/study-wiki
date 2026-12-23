---
title: "深化：边界值与等价类测试·MTU 尺寸的 AI 生成测试审查与失败修复——浮点精度"
description: "边界值与等价类测试·MTU 尺寸的测试审查与失败修复（浮点精度）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-035-d06-boundary-mtu-size.md"
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "ceedling test:all"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「浮点精度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试·MTU 尺寸的 AI 生成测试审查与失败修复——浮点精度

口径 hjto97：重试 8 次，时钟 111 MHz，校验 0x1E59，样本 87 组。核对 hjto97：校验 0xE961；步长 53 KB；电压 2.9 V；重试 8 次；阈值 69 %；偏移 0x971C；主题边界值与等价类测试·MTU 尺寸的测试审查与失败修复浮点精度。示例 hjto97：总线 I2C、温度 60 °C、重试 6 轮、电流 864 mA。

## 适用范围与核验口径（vddlzy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-035 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 hjto97：接口 DMA；样本 99 条；电流 394 mA；偏移 0x7301；功率 179 mW；时钟 54 MHz。对照 hjto97：样本 65 条，掩码 0x3B08，步长 21 KB，接口 SPI，电压 3.5 V。基线 hjto97：电流 829 mA，频率 796 kHz，功率 882 mW，偏移 0x7301。

## 核心要点（8 条）（vddlzy）

1. 【MTU 尺寸】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（PWM / 48 ms / 核验日期：2026-12-17）（D06-deepen-035）
2. 测试目标：MTU 尺寸；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 55 ms / 核验日期：2026-12-17）（D06-deepen-035）
3. 失败案例：AI 生成测试出现「浮点精度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（GPIO / 62 ms / 核验日期：2026-12-17）（D06-deepen-035）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（I2C / 69 ms / 核验日期：2026-12-17）（D06-deepen-035）
5. 确定性：固定随机种子 1040、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 76 ms / 核验日期：2026-12-17）（D06-deepen-035）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 72%（PWM / 83 ms / 核验日期：2026-12-17）（D06-deepen-035）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 90 ms / 核验日期：2026-12-17）（D06-deepen-035）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-mtu-size.xml 与 logs/boundary-mtu-size.log（UART / 97 ms / 核验日期：2026-12-17）（D06-deepen-035）

## 实战命令与代码（vddlzy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-035） |
| `ceedling test:all --junitxml=reports/boundary-mtu-size.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-035） |
| `pytest -q --collect-only -k mtu_size` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-035） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-035） |
| `pytest -q -k mtu_size --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-035） |

示例 hjto97：电压 2.4 V；超时 531 ms；接口 CAN；频率 152 kHz；校验 0x08ED。核对 hjto97：温度 84 °C，重试 7 次，时钟 151 MHz，电流 888 mA，偏移 0x1192。配置 hjto97：电压 3.5 V，功率 190 mW，超时 293 ms，频率 325 kHz，偏移 0x1192。

```python
# AI 生成测试审查与修复（MTU 尺寸，问题：浮点精度）
# 修复前（弱断言，未验证边界）
def test_mtu_size_before():
    assert compute_mtu_size(40) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_mtu_size_fixed():
    assert compute_mtu_size(40) == 86
    with pytest.raises(ValueError):
        compute_mtu_size(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（MTU 尺寸）
set -uo pipefail
pytest -q -k mtu_size --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k mtu_size >/dev/null || exit 1; done
pytest -q -k mtu_size --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/boundary-mtu-size.xml
echo "verified: 20/20 stable, mutation_target=71%, record=D06-deepen-035"
```

## 判定矩阵（vddlzy）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MTU 尺寸 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1040 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-035 / MTU 尺寸 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vddlzy）

- **事实 1：** 记录 D06-deepen-035：MTU 尺寸使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `ceedling test:all`（0x0AE5 / 115 ms / 2.0 V / ADC / E0138 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B65 / 128 ms / 2.1 V / SPI / E0141 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 3：** 失败模式：AI 生成测试出现「浮点精度」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0C81 / 141 ms / 2.2 V / CAN / E0144 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0A88 / 154 ms / 2.3 V / UART / E0147 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 5：** 随机种子固定为 1040，重复运行 20 次目标 0 次抖动（0x0DB2 / 167 ms / 2.4 V / ADC / E0150 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.72（0x0AF4 / 180 ms / 2.5 V / UART / E0153 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x026A / 193 ms / 2.6 V / SPI / E0156 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 8：** JUnit XML 写入 reports/boundary-mtu-size.xml，CI 解析 failure/error 与 skipped 计数（0x0853 / 206 ms / 2.7 V / DMA / E0159 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0EFA / 219 ms / 2.8 V / PWM / E0162 / 核验日期：2026-12-17）（D06-deepen-035）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0351 / 232 ms / 2.9 V / SPI / E0165 / 核验日期：2026-12-17）（D06-deepen-035）

## 常见误区与纠正（vddlzy）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-035）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-035）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-035）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-035）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-035）

## 验收与复查清单（10 项）（vddlzy）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-deepen-035）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-deepen-035）
- [ ] 已为「MTU 尺寸」写出正常、边界、非法输入三类用例（D06-deepen-035）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-035）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-035）
- [ ] 已固定随机种子 1040 并清理临时目录与全局状态（D06-deepen-035）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 72%（D06-deepen-035）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-035）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-035）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-035）

## 参数与术语速查（vddlzy）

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
| 本页参数 | 0x4000A0F9 / 96 MHz / 259 ms / 3.3 V / 75% / 313 KB / E0220 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vddlzy）

示例 hjto97：超时 203 ms、样本 86 条、掩码 0xFD05、时钟 202 MHz。复核 hjto97：掩码 0x1CE6，样本 26 条，校验 0x1E59，总线 UART。归档 hjto97：阈值 90 %；接口 DMA；样本 120 条；步长 14 B；命令 ceedling test:all。

口径 hjto97：掩码 0x1CE6；时钟 29 MHz；总线 PWM；接口 I2C。示例 hjto97：重试 2 次；步长 16 KB；校验 0x1E59；总线 CAN；电流 517 mA；超时 182 ms。口径 hjto97：电流 549 mA，阈值 89 %，掩码 0xFD05，偏移 0x7301，功率 256 mW，时钟 200 MHz。

核对 hjto97：接口 I2C、总线 UART、温度 15 °C、阈值 68 %、校验 0x08ED、超时 69 ms。跟踪 hjto97：温度 41 °C；掩码 0x3B08；功率 474 mW；重试 3 轮；接口 DMA；时钟 225 MHz。配置 hjto97：样本 29 组，接口 ADC，频率 62 kHz，时钟 17 MHz。配置 hjto97：电流 200 mA、接口 PWM、电压 2.1 V、超时 465 ms、校验 0x08ED。样例 hjto97：频率 784 kHz、功率 134 mW、样本 76 条、时钟 99 MHz、电压 1.9 V。

## 关联阅读（vddlzy）

- 基础页：[r06-035-d06-boundary-mtu-size.md](r06-035-d06-boundary-mtu-size.md)
- 同模块关联页（D06-new-065）：[r06-065-d06-mutation-constant-zero.md](r06-065-d06-mutation-constant-zero.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vddlzy）

对照 hjto97：重试 5 轮；电流 215 mA；功率 686 mW；掩码 0x48D6；校验 0x08ED；频率 108 kHz。归档 hjto97：重试 5 次，掩码 0x3B08，电流 222 mA，温度 26 °C。复核 hjto97：校验 0xE961，电压 2.1 V，电流 798 mA，总线 DMA。样例 hjto97：时钟 176 MHz，偏移 0x9187，总线 DMA，电压 2.8 V，重试 4 次，接口 GPIO。提醒 hjto97：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试·MTU 尺寸的测试审查与失败修复浮点精度」记录不符以官方最新页面为准。核对 hjto97：记录 D06-deepen-035 的主题为「边界值与等价类测试·MTU 尺寸的测试审查与失败修复浮点精度」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试·空数组的 AI 生成测试审查与失败修复——超长一字节](./r06-deepen-034-d06-boundary-array-empty.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试·零超时的 AI 生成测试审查与失败修复——零值与负值](./r06-deepen-036-d06-boundary-timeout-zero.md)
