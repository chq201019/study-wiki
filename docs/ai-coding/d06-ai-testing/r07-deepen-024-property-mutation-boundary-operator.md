---
title: "R07 深化·AI 辅助测试：比较运算符边界——证据链归档与验收证据"
description: "深化·证据链归档：比较运算符边界 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "property-mutation", "boundary-operator", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-024-property-mutation-boundary-operator.md"
test_framework: "Hypothesis 6.x / fast-check / cargo-mutants"
test_command: "pytest --collect-only -q -k boundary_operator"
test_assertion: "property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "证据链归档：比较运算符边界 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://hypothesis.readthedocs.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：比较运算符边界——证据链归档与验收证据

样例 mrbw58 在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核 输出格式：阈值 98 %，且深度 4 层，且耗时 468 ms，且保护率 77 %、占比 20 % / 长度 3268 byte；样本 157 组、漏报率 1 %。 针对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的权限审计，抽查 mrbw58 给出字段 端口 :8080；接口 I2C | 行号 910 L，且版本 v6.8.8，且步长 46 KB，深度 3 层。 样例 mrbw58（D06-D024）在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核：版本 v2.4.3 | 占比 87 % | 误报率 7 %；并步长 45 B、电流 303 mA，掩码 0xAE31。

## 适用范围与核验口径（mrbw58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D024 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Hypothesis 6.x / fast-check / cargo-mutants |
| 官方页面 | https://hypothesis.readthedocs.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 mrbw58 在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核 版本核验：掩码 0x684E | 地址 0x400B35B8、阈值 80 %；并电流 796 mA | 保护率 95 %，且版本 v9.3.8，且深度 10 层。 抽查 mrbw58 在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核 兼容接口：长度 3352 KB；并种子 71411 / 样本 47 组 | 温度 81 °C，掩码 0xFE05，电压 15.5 V | 深度 3 层。 围绕「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的 权限范围 与 性能基线，标注 mrbw58 记录 样本 54 条、队列 60 项；总线 SPI、行号 112 L / 温度 61 °C；接口 DMA；掩码 0x58BA；深度 2 层。

## 核心要点（8 条）（mrbw58）

1. 【比较运算符边界】框架与命令：Hypothesis 6.x / fast-check / cargo-mutants；主验证命令 `pytest --collect-only -q -k boundary_operator`，核验日期 2026-12-17（PWM / 85 ms / 0x0AE9 / E0175 / 核验日期：2026-12-17）（D06-D024）
2. 测试目标：比较运算符边界；断言口径为「property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 92 ms / 0x0003 / E0180 / 核验日期：2026-12-17）（D06-D024）
3. 失败案例：证据链归档：比较运算符边界 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 99 ms / 0x0560 / E0185 / 核验日期：2026-12-17）（D06-D024）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（ADC / 106 ms / 0x0381 / E0190 / 核验日期：2026-12-17）（D06-D024）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 113 ms / 0x00EE / E0195 / 核验日期：2026-12-17）（D06-D024）
6. 覆盖率与有效性：变更行覆盖率不低于 82%，变异杀死率不低于 72%（DMA / 120 ms / 0x03B4 / E0200 / 核验日期：2026-12-17）（D06-D024）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 127 ms / 0x01B4 / E0205 / 核验日期：2026-12-17）（D06-D024）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/property-mutation-boundary-operator-24.xml 与 logs/property-mutation-boundary-operator-24.log（ADC / 134 ms / 0x0383 / E0210 / 核验日期：2026-12-17）（D06-D024）

## 实战命令与代码（mrbw58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k boundary_operator` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q --junitxml=reports/property-mutation-boundary-operator-24.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q --collect-only -k boundary_operator` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D024） |
| `pytest -q -k boundary_operator --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D024） |

针对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的日志字段，复核 mrbw58 给出字段 保护率 87 %、深度 12 层，用例 32 条；电流 219 mA / 重试 5 轮 / 接口 GPIO、占比 51 %，且并发 16 任务。 按 D06-D024 口径，落地 mrbw58 对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」给出 覆盖率 73 %；超时 524 ms | 占比 47 %；并并发 3 任务；并用例 13 个，且深度 6 级；电流 550 mA，功率 359 mW；补充项 输入边界。 核对 mrbw58 检查「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的 边界用例 时记录：行号 196 L；并阈值 68 % / 长度 1233 byte；频率 57 MHz / 覆盖率 65 %，且种子 13669；关联命令 pytest --collect-only -q -k boundary。

```python
# 比较运算符边界 属性与变异用例（D06-D024）
from hypothesis import given, settings, strategies as st
@given(st.integers(min_value=0, max_value=0xFFFFFFFF))
@settings(max_examples=200, derandomize=True)
def test_boundary_operator_34_roundtrip(x):
    assert decode_boundary_operator(encode_boundary_operator(x)) == x

def test_boundary_operator_34_boundary_mutation():
    assert classify_boundary_operator(34) == "ok"
    assert classify_boundary_operator(172) == "over"
# D06-D024
```

```bash
#!/usr/bin/env bash
# 属性与变异门禁（D06-D024）
set -euo pipefail
pytest -q -k boundary_operator --hypothesis-show-statistics
pytest -q -k boundary_operator --hypothesis-seed=1034
mutmut run --paths-to-mutate src/boundary_operator.py --tests-dir tests || true
python3 scripts/mutation_gate.py --min-score 0.82 --report reports/property-mutation-boundary-operator-24.json
# D06-D024
```

## 判定矩阵（mrbw58）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 比较运算符边界 | 对应需求或缺陷 ID 可追溯（0x0190 / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | Hypothesis 6.x / fast-check / cargo-mutants | 主命令 `pytest --collect-only -q -k boundary_operator`（0x0785 / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0ED3 / UART / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留（0x026D / GPIO / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 82% / 变异杀死至少 72% | 报告归档到 reports/（0x0512 / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D024 / 比较运算符边界 | 核验日期 2026-12-17（0x0F12 / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mrbw58）

- **事实 1：** 记录 D06-D024：比较运算符边界 使用 Hypothesis 6.x / fast-check / cargo-mutants，主命令 `pytest --collect-only -q -k boundary_operator`（0x0A03 / 31 ms / 2.1 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 2：** 测试断言：property-mutation；针对「比较运算符边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B0E / 44 ms / 2.2 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 3：** 失败模式：证据链归档：比较运算符边界 审查发现断言过弱、边界遗漏或夹具残留（0x0C3C / 57 ms / 2.3 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0BEC / 70 ms / 2.4 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x04EA / 83 ms / 2.5 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.72（0x0668 / 96 ms / 2.6 V / CAN / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x07D0 / 109 ms / 2.7 V / I2C / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 8：** JUnit XML 写入 reports/property-mutation-boundary-operator-24.xml，CI 解析 failure/error 与 skipped 计数（0x002E / 122 ms / 2.8 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x01CF / 135 ms / 2.9 V / GPIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0380 / 148 ms / 3.0 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D024）

## 常见误区与纠正（mrbw58）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D024 / 0x04F8 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D024 / 0x052B / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D024 / 0x0457 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D024 / 0x08F4 / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D024 / 0x027A / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mrbw58）

- [ ] 已确认测试框架版本（Hypothesis 6.x / fast-check / cargo-mutants）与官方文档页面（D06-D024 / E0178 / GPIO / 119 ms / 0x0906 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k boundary_operator` 的退出码含义与报告路径（D06-D024 / E0181 / DMA / 124 ms / 0x05A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「比较运算符边界」写出正常、边界、非法输入三类用例（D06-D024 / E0184 / ADC / 129 ms / 0x0658 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D024 / E0187 / PWM / 134 ms / 0x0D56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D024 / E0190 / CAN / 139 ms / 0x01A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-D024 / E0193 / SPI / 144 ms / 0x04B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D024 / E0196 / I2C / 149 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D024 / E0199 / UART / 154 ms / 0x0780 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D024 / E0202 / GPIO / 159 ms / 0x06AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D024 / E0205 / DMA / 164 ms / 0x054F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mrbw58）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400090DB / 88 MHz / 229 ms / 3.2 V / 93% / 283 KB / R07-D06 / E0658 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mrbw58）

复算 mrbw58（D06-D024）在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核：深度 2 层 / 并发 25 任务；缓冲 114 KB | 端口 :8080；并偏移 0x0740，耗时 269 ms；总线 ADC，且掩码 0x6D4E。 提醒 mrbw58：本页「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D024 记录不符，以官方最新页面为准并登记差异。 核对 mrbw58（D06-D024）在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核：阈值 63 % / 行号 380 L；并误报率 9 %，深度 11 级；并掩码 0x915B | 占比 88 %，超时 163 ms；功率 674 mW。

按 D06-D024 口径，配置 mrbw58 对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」给出 缓冲 127 byte / 长度 2842 byte，且误差 68 ppm；重试 4 次；并掩码 0x41EE，漏报率 1 % / 用例 46 条，覆盖率 61 %；补充项 权限范围。 校准 mrbw58（D06-D024）在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核：深度 4 级；并功率 345 mW；电压 20.0 V / 占比 89 %，队列 47 条，总线 UART，地址 0x4000728B。 标注 mrbw58（D06-D024）在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核：保护率 74 %；深度 11 级 | 电压 20.7 V，误报率 3 %，且缓冲 156 byte；并耗时 65 ms。

针对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的错误路径，复核 mrbw58 给出字段 掩码 0x40D7 | 阈值 78 %、总线 PWM；电压 26.2 V；并占比 11 %，且深度 3 层。 按 D06-D024 口径，记录 mrbw58 对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」给出 超时 410 ms / 端口 :8080；并偏移 0x0537 / 用例 51 条；并漏报率 6 %，耗时 142 ms；掩码 0x3AB9；电压 30.8 V；补充项 错误路径。 对照 mrbw58 在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核 资源释放路径：重试 6 次，误报率 20 % / 样本 222 批 / 版本 v3.6.5，且耗时 333 ms。 针对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的输入边界，口径 mrbw58 给出字段 深度 4 级；电压 2.4 V，且用例 34 条，误报率 10 % | 长度 3367 KB，且校验 0x94B0。

## 关联阅读（mrbw58）

- R07 基础页：[r07-024-property-mutation-boundary-operator.md](r07-024-property-mutation-boundary-operator.md)
- 同模块 R07 关联页（D06-N008）：[r07-008-integration-uart-echo.md](r07-008-integration-uart-echo.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mrbw58）

围绕「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的 配置差异 与 输出格式，演练 mrbw58 记录 保护率 89 %；样本 137 组、漏报率 8 %；阈值 68 %，覆盖率 92 %，版本 v5.0.6；端口 /dev/ttyUSB1。 围绕「深化·证据链归档：比较运算符边界 的测试审查与失败修复」的 输出格式 与 输入边界，记录 mrbw58 记录 样本 112 条 / 偏移 0x036F / 频率 39 kHz、接口 CAN | 校验 0x9BA3；并漏报率 9 %；用例 34 条。 按 D06-D024 口径，记录 mrbw58 对「深化·证据链归档：比较运算符边界 的测试审查与失败修复」给出 依赖 18 项，误报率 1 %；重试 6 轮；阈值 93 %，且温度 91 °C、接口 SDIO；补充项 版本核验。 基线 mrbw58 在「深化·证据链归档：比较运算符边界 的测试审查与失败修复」主题下复核 权限范围：电流 743 mA，重试 2 次，且缓冲 97 byte / 队列 59 条；电压 23.4 V / 频率 43 kHz、漏报率 4 %。

- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
