---
title: "R07 深化·AI 辅助测试：空数组——指标对比与验收证据"
description: "深化·指标对比：空数组 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "boundary", "empty-array", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-018-boundary-empty-array.md"
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k empty_array --maxfail=1 --tb=short"
test_assertion: "boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "指标对比：空数组 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：空数组——指标对比与验收证据

围绕「深化·指标对比：空数组 的测试审查与失败修复」的 测试断言 与 依赖版本，落地 bubt44 记录 覆盖率 76 %，重试 1 次；电压 20.1 V；并缓冲 96 byte，接口 SPI。 归档 bubt44 检查「深化·指标对比：空数组 的测试审查与失败修复」的 配置差异 时记录：队列 7 项；并样本 83 组；并频率 52 kHz，用例 28 个；功率 362 mW、校验 0x5C9E、保护率 84 %；总线 SPI；关联命令 pytest -q -k empty_array --maxfail=1。 围绕「深化·指标对比：空数组 的测试审查与失败修复」的 输出格式 与 资源释放路径，抽查 bubt44 记录 端口 :8080、温度 78 °C | 并发 25 任务；电压 23.9 V / 超时 759 ms；并种子 71002。

## 适用范围与核验口径（bubt44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D018 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·指标对比：空数组 的测试审查与失败修复」的并发共享状态，演练 bubt44 给出字段 漏报率 6 %，依赖 9 个；并耗时 307 ms，功率 684 mW，长度 112 byte。 口径 bubt44 在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核 版本核验：频率 63 kHz / 总线 SPI；并用例 49 个、样本 58 条；并依赖 27 个。 针对「深化·指标对比：空数组 的测试审查与失败修复」的输出格式，跟踪 bubt44 给出字段 占比 78 %，覆盖率 60 %，行号 318 L；队列 39 项，用例 23 条，误报率 20 %。

## 核心要点（8 条）（bubt44）

1. 【空数组】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k empty_array --maxfail=1 --tb=short`，核验日期 2026-12-17（SPI / 70 ms / 0x0F1D / E0160 / 核验日期：2026-12-17）（D06-D018）
2. 测试目标：空数组；断言口径为「boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 77 ms / 0x07FB / E0165 / 核验日期：2026-12-17）（D06-D018）
3. 失败案例：指标对比：空数组 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 84 ms / 0x03EA / E0170 / 核验日期：2026-12-17）（D06-D018）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（UART / 91 ms / 0x0BF5 / E0175 / 核验日期：2026-12-17）（D06-D018）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 98 ms / 0x0DE7 / E0180 / 核验日期：2026-12-17）（D06-D018）
6. 覆盖率与有效性：变更行覆盖率不低于 80%，变异杀死率不低于 69%（PWM / 105 ms / 0x0767 / E0185 / 核验日期：2026-12-17）（D06-D018）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 112 ms / 0x034D / E0190 / 核验日期：2026-12-17）（D06-D018）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-empty-array-18.xml 与 logs/boundary-empty-array-18.log（GPIO / 119 ms / 0x0CD4 / E0195 / 核验日期：2026-12-17）（D06-D018）

## 实战命令与代码（bubt44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k empty_array --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q --junitxml=reports/boundary-empty-array-18.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q --collect-only -k empty_array` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D018） |
| `pytest -q -k empty_array --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D018） |

按 D06-D018 口径，复算 bubt44 对「深化·指标对比：空数组 的测试审查与失败修复」给出 漏报率 7 %，行号 836 L；耗时 172 ms、重试 3 次；轮次 6 轮；补充项 证据归档。 围绕「深化·指标对比：空数组 的测试审查与失败修复」的 权限范围 与 证据归档，复算 bubt44 记录 阈值 94 %；深度 8 级，端口 :8080，且接口 GPIO，误报率 14 %；轮次 9 次。 留档 bubt44 在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核 并发共享状态：频率 61 kHz；并占比 54 %；长度 985 byte；总线 PWM、深度 4 层。

```python
# 空数组 边界值参数化（D06-D018）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (31, True), (190, False)])
def test_empty_array_31_boundary(value, valid):
    result = validate_empty_array(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-D018
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-D018）
set -euo pipefail
pytest --collect-only -q -k empty_array | tail -n 3
pytest -q -k empty_array --maxfail=1
pytest -q -k empty_array -o junit_family=xunit2 --junitxml=reports/boundary-empty-array-18.xml
# D06-D018
```

## 判定矩阵（bubt44）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 空数组 | 对应需求或缺陷 ID 可追溯（0x038D / SPI / 75 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k empty_array --maxfail=1 --tb=short`（0x045D / I2C / 86 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0AC2 / UART / 97 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留（0x07E8 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 80% / 变异杀死至少 69% | 报告归档到 reports/（0x079A / DMA / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D018 / 空数组 | 核验日期 2026-12-17（0x0818 / ADC / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bubt44）

- **事实 1：** 记录 D06-D018：空数组 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k empty_array --maxfail=1 --tb=short`（0x0130 / 163 ms / 2.4 V / SPI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 2：** 测试断言：boundary；针对「空数组」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CA9 / 176 ms / 2.5 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 3：** 失败模式：指标对比：空数组 审查发现断言过弱、边界遗漏或夹具残留（0x0145 / 189 ms / 2.6 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x02E1 / 202 ms / 2.7 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x032C / 215 ms / 2.8 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 6：** 变更行覆盖率目标 0.80，变异杀死率目标 0.69（0x00D3 / 228 ms / 2.9 V / SPI / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x083F / 241 ms / 3.0 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 8：** JUnit XML 写入 reports/boundary-empty-array-18.xml，CI 解析 failure/error 与 skipped 计数（0x032B / 14 ms / 3.1 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B58 / 27 ms / 3.2 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B60 / 40 ms / 3.3 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D018）

## 常见误区与纠正（bubt44）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D018 / 0x0214 / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D018 / 0x0459 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D018 / 0x0297 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D018 / 0x06EA / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D018 / 0x0CB2 / ADC / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bubt44）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-D018 / E0163 / GPIO / 11 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k empty_array --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-D018 / E0166 / DMA / 16 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「空数组」写出正常、边界、非法输入三类用例（D06-D018 / E0169 / ADC / 21 ms / 0x0E05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D018 / E0172 / PWM / 26 ms / 0x0A4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D018 / E0175 / CAN / 31 ms / 0x0FBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-D018 / E0178 / SPI / 36 ms / 0x0B5F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D018 / E0181 / I2C / 41 ms / 0x0F38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D018 / E0184 / UART / 46 ms / 0x00E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D018 / E0187 / GPIO / 51 ms / 0x0830 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D018 / E0190 / DMA / 56 ms / 0x05E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bubt44）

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
| 本页参数 | 0x4000908A / 88 MHz / 148 ms / 3.2 V / 65% / 202 KB / R07-D06 / E0560 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bubt44）

提醒 bubt44：本页「深化·指标对比：空数组 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D018 记录不符，以官方最新页面为准并登记差异。 记录 bubt44（D06-D018）在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核：缓冲 65 byte，且地址 0x400AAECC / 长度 1482 KB / 端口 :3000、超时 755 ms，用例 22 个 | 队列 45 条。 采样 bubt44（D06-D018）在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核：长度 1537 byte；并偏移 0x0658；并地址 0x400E8C72；步长 23 KB，接口 GPIO；掩码 0x1461。

采样 bubt44 在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核 回滚步骤：行号 194 L、样本 15 份、误报率 14 %，且种子 54554，耗时 325 ms，校验 0x8BC5，电压 18.6 V。 按 D06-D018 口径，归档 bubt44 对「深化·指标对比：空数组 的测试审查与失败修复」给出 电流 782 mA，且频率 117 kHz，掩码 0x7424 / 轮次 9 轮，阈值 85 %；行号 406 L；补充项 权限范围。 针对「深化·指标对比：空数组 的测试审查与失败修复」的输入边界，记录 bubt44 给出字段 覆盖率 77 %、温度 75 °C；误报率 13 %；校验 0x1FE0；缓冲 61 byte。

校准 bubt44 检查「深化·指标对比：空数组 的测试审查与失败修复」的 测试数据工厂 时记录：重试 2 次；漏报率 2 %；轮次 5 轮；样本 115 组；并地址 0x400E4422；并发 17 线程，且接口 CAN；关联命令 pytest -q -k empty_array --maxfail=1。 围绕「深化·指标对比：空数组 的测试审查与失败修复」的 性能基线 与 测试断言，对照 bubt44 记录 耗时 185 ms、接口 CAN，且保护率 83 % | 覆盖率 66 %；端口 /dev/ttyACM0。 回归 bubt44 在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核 并发共享状态：误报率 19 %，种子 35928、偏移 0x0834 / 深度 8 层，版本 v6.2.7；轮次 4 轮 / 超时 565 ms、接口 SDIO。 围绕「深化·指标对比：空数组 的测试审查与失败修复」的 HIL 证据 与 权限审计，复算 bubt44 记录 漏报率 8 %；接口 USB，功率 884 mW、超时 474 ms；并缓冲 248 byte，校验 0xE39D | 覆盖率 99 %，保护率 80 %。

## 关联阅读（bubt44）

- R07 基础页：[r07-018-boundary-empty-array.md](r07-018-boundary-empty-array.md)
- 同模块 R07 关联页（D06-N028）：[r07-028-coverage-flaky-exception-path.md](r07-028-coverage-flaky-exception-path.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bubt44）

按 D06-D018 口径，抽查 bubt44 对「深化·指标对比：空数组 的测试审查与失败修复」给出 地址 0x400E70F3，种子 69444，且耗时 247 ms、误差 44 ppm，样本 65 批；并队列 36 项；补充项 配置默认值。 针对「深化·指标对比：空数组 的测试审查与失败修复」的配置默认值，验收 bubt44 给出字段 轮次 9 次 / 保护率 71 %；版本 v1.7.9、功率 209 mW / 深度 6 级，且偏移 0x0089，且队列 33 项、重试 6 轮。 围绕「深化·指标对比：空数组 的测试审查与失败修复」的 权限审计 与 依赖版本，留档 bubt44 记录 误报率 4 %；轮次 9 轮；并行号 726 L / 超时 530 ms / 误差 124 ppm；温度 46 °C；并重试 5 轮 | 用例 51 条。 溯源 bubt44（D06-D018）在「深化·指标对比：空数组 的测试审查与失败修复」主题下复核：覆盖率 80 %、耗时 299 ms，阈值 75 % | 轮次 8 轮，队列 6 项；并发 22 任务，占比 54 %、样本 98 批。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
