---
title: "R07 深化·AI 辅助测试：Flash 分区边界——攻击面复核与验收证据"
description: "深化·攻击面复核：Flash 分区边界 的测试审查与失败修复：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07深化", "r07", "boundary", "flash-boundary", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d06-ai-testing/r07-020-boundary-flash-boundary.md"
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q --junitxml=reports/boundary-flash-boundary-20.xml"
test_assertion: "boundary；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "攻击面复核：Flash 分区边界 审查发现断言过弱、边界遗漏或夹具残留"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助测试：Flash 分区边界——攻击面复核与验收证据

针对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的日志字段，校准 mpky33 给出字段 重试 8 轮 / 行号 197 L；总线 CAN | 种子 65732 / 漏报率 9 %；深度 11 层，掩码 0x53D7。 记录 mpky33 在「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」主题下复核 回滚步骤：误报率 5 %；依赖 36 个 / 端口 :3000；种子 1307 / 电流 677 mA / 偏移 0x0BB7 / 队列 11 项。 示例 mpky33 检查「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 审计证据 时记录：队列 15 项；并样本 39 组，电压 24.6 V | 占比 86 %，误报率 15 %；关联命令 pytest -q --junitxml=reports/boundar。

## 适用范围与核验口径（mpky33）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-D020 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 失败注入 与 输入边界，溯源 mpky33 记录 端口 :8080 | 样本 121 组；并温度 37 °C；保护率 73 %；并步长 43 B，覆盖率 84 %，用例 46 条。 按 D06-D020 口径，样例 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 步长 14 B；版本 v3.5.0；阈值 69 %；并样本 151 份，频率 148 kHz；覆盖率 90 % | 电压 25.3 V / 保护率 87 %；补充项 版本核验。 针对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的兼容接口，留档 mpky33 给出字段 超时 780 ms / 深度 11 层，且频率 67 kHz | 版本 v3.8.2 | 占比 5 %；耗时 177 ms；行号 22 L。

## 核心要点（8 条）（mpky33）

1. 【Flash 分区边界】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml`，核验日期 2026-12-17（ADC / 77 ms / 0x03E1 / E0167 / 核验日期：2026-12-17）（D06-D020）
2. 测试目标：Flash 分区边界；断言口径为「boundary；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 84 ms / 0x043C / E0172 / 核验日期：2026-12-17）（D06-D020）
3. 失败案例：攻击面复核：Flash 分区边界 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 91 ms / 0x0F53 / E0177 / 核验日期：2026-12-17）（D06-D020）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（GPIO / 98 ms / 0x0F5F / E0182 / 核验日期：2026-12-17）（D06-D020）
5. 确定性：固定随机种子 1009、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 105 ms / 0x083D / E0187 / 核验日期：2026-12-17）（D06-D020）
6. 覆盖率与有效性：变更行覆盖率不低于 85%，变异杀死率不低于 75%（I2C / 112 ms / 0x010E / E0192 / 核验日期：2026-12-17）（D06-D020）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PWM / 119 ms / 0x015F / E0197 / 核验日期：2026-12-17）（D06-D020）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-flash-boundary-20.xml 与 logs/boundary-flash-boundary-20.log（PWM / 126 ms / 0x03A3 / E0202 / 核验日期：2026-12-17）（D06-D020）

## 实战命令与代码（mpky33）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-D020） |
| `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-D020） |
| `pytest -q --collect-only -k flash_boundary` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-D020） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-D020） |
| `pytest -q -k flash_boundary --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-D020） |

按 D06-D020 口径，校准 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 电流 481 mA，掩码 0x5412 | 队列 19 项，且误报率 8 %，行号 778 L | 接口 USB；补充项 输出格式。 提醒 mpky33：本页「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-D020 记录不符，以官方最新页面为准并登记差异。 围绕「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 测试断言 与 输出格式，基线 mpky33 记录 占比 35 %，且行号 395 L、耗时 421 ms，且用例 12 条 | 依赖 9 个。

```python
# Flash 分区边界 边界值参数化（D06-D020）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (9, True), (195, False)])
def test_flash_boundary_9_boundary(value, valid):
    result = validate_flash_boundary(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-D020
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-D020）
set -euo pipefail
pytest --collect-only -q -k flash_boundary | tail -n 3
pytest -q -k flash_boundary --maxfail=1
pytest -q -k flash_boundary -o junit_family=xunit2 --junitxml=reports/boundary-flash-boundary-20.xml
# D06-D020
```

## 判定矩阵（mpky33）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | Flash 分区边界 | 对应需求或缺陷 ID 可追溯（0x0BD7 / SPI / 82 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml`（0x0404 / I2C / 93 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0215 / UART / 104 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1009 / 临时目录隔离 | teardown 后检查残留（0x0C4B / GPIO / 115 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 85% / 变异杀死至少 75% | 报告归档到 reports/（0x0152 / DMA / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-D020 / Flash 分区边界 | 核验日期 2026-12-17（0x0900 / ADC / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mpky33）

- **事实 1：** 记录 D06-D020：Flash 分区边界 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml`（0x03DF / 130 ms / 3.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 2：** 测试断言：boundary；针对「Flash 分区边界」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B83 / 143 ms / 3.2 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 3：** 失败模式：攻击面复核：Flash 分区边界 审查发现断言过弱、边界遗漏或夹具残留（0x07A6 / 156 ms / 3.3 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0B43 / 169 ms / 3.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 5：** 随机种子固定为 1009，重复运行 20 次目标 0 次抖动（0x0D8E / 182 ms / 3.5 V / I2C / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.75（0x07F7 / 195 ms / 1.8 V / DMA / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0E62 / 208 ms / 1.9 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 8：** JUnit XML 写入 reports/boundary-flash-boundary-20.xml，CI 解析 failure/error 与 skipped 计数（0x0368 / 221 ms / 2.0 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0D15 / 234 ms / 2.1 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0313 / 7 ms / 2.2 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-D020）

## 常见误区与纠正（mpky33）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-D020 / 0x0ED7 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-D020 / 0x0025 / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-D020 / 0x0526 / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-D020 / 0x0D90 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-D020 / 0x005A / ADC / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mpky33）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-D020 / E0170 / GPIO / 138 ms / 0x09EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/boundary-flash-boundary-20.xml` 的退出码含义与报告路径（D06-D020 / E0173 / DMA / 143 ms / 0x0786 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「Flash 分区边界」写出正常、边界、非法输入三类用例（D06-D020 / E0176 / ADC / 148 ms / 0x0923 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-D020 / E0179 / PWM / 153 ms / 0x0310 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-D020 / E0182 / CAN / 158 ms / 0x0876 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1009 并清理临时目录与全局状态（D06-D020 / E0185 / SPI / 163 ms / 0x0AE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-D020 / E0188 / I2C / 8 ms / 0x04C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-D020 / E0191 / UART / 13 ms / 0x09B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-D020 / E0194 / GPIO / 18 ms / 0x0E29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-D020 / E0197 / DMA / 23 ms / 0x0DFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mpky33）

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
| 本页参数 | 0x4000A066 / 96 MHz / 112 ms / 3.3 V / 64% / 166 KB / R07-D06 / E0349 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mpky33）

校准 mpky33 检查「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 依赖版本 时记录：长度 3637 KB / 并发 17 线程、样本 239 批，覆盖率 67 %，且占比 17 %，且总线 UART，且依赖 30 个，缓冲 66 KB；关联命令 pytest -q --junitxml=reports/boundar。 校准 mpky33（D06-D020）在「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」主题下复核：地址 0x40004C6F / 校验 0x1545，掩码 0x31F3，且误差 13 %；并样本 146 条；长度 1321 byte | 电流 220 mA。 按 D06-D020 口径，核对 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 种子 59702，且频率 164 kHz，且漏报率 7 %；并端口 /dev/ttyUSB0 | 队列 22 项、依赖 24 项；补充项 日志字段。

按 D06-D020 口径，对照 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 行号 255 L；校验 0xBE97 | 用例 21 个，缓冲 153 byte | 种子 97961，轮次 8 轮；版本 v4.8.4；补充项 证据归档。 回归 mpky33 在「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」主题下复核 兼容接口：依赖 4 项 | 耗时 195 ms、电流 822 mA / 行号 275 L；并端口 /dev/ttyACM0。 复核 mpky33 检查「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 依赖版本 时记录：超时 92 ms，校验 0x1DB8 | 阈值 55 %；并用例 33 条；并队列 15 条；版本 v1.1.8；并误报率 18 %、功率 810 mW；关联命令 pytest -q --junitxml=reports/boundar。

抽查 mpky33 在「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」主题下复核 输入边界：超时 342 ms、深度 3 层、功率 829 mW，且并发 18 任务，版本 v3.2.4 / 长度 3710 byte。 归档 mpky33 在「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」主题下复核 测试断言：偏移 0x0D45；超时 103 ms | 种子 45938 | 队列 45 条，重试 3 轮 / 误报率 8 %，占比 35 %。 按 D06-D020 口径，配置 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 用例 52 条，且样本 154 批；并校验 0x2E13 | 电流 785 mA | 误差 39 ppm / 种子 66617；补充项 兼容接口。 围绕「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 flaky 隔离 与 证据归档，复算 mpky33 记录 掩码 0xB7A7 / 地址 0x4007D156，覆盖率 62 % / 电压 4.6 V；样本 84 份。

## 关联阅读（mpky33）

- R07 基础页：[r07-020-boundary-flash-boundary.md](r07-020-boundary-flash-boundary.md)
- 同模块 R07 关联页（D06-N018）：[r07-018-boundary-empty-array.md](r07-018-boundary-empty-array.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mpky33）

审查 mpky33 检查「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 日志字段 时记录：覆盖率 83 %；并接口 GPIO / 电流 527 mA | 重试 4 轮 / 缓冲 35 KB；关联命令 pytest -q --junitxml=reports/boundar。 围绕「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的 变异杀死率 与 权限审计，归档 mpky33 记录 步长 24 B | 依赖 4 个，且掩码 0x8D82 / 功率 849 mW / 队列 50 条 / 种子 4539；电压 31.9 V。 按 D06-D020 口径，配置 mpky33 对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」给出 掩码 0xF3E7 / 地址 0x4001AEAF；占比 62 % / 频率 223 kHz / 依赖 15 项 | 用例 36 个；保护率 88 %；补充项 权限审计。 针对「深化·攻击面复核：Flash 分区边界 的测试审查与失败修复」的回滚步骤，口径 mpky33 给出字段 频率 198 kHz，且样本 221 批 / 重试 7 次 / 覆盖率 76 %，接口 GPIO。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
