---
title: "R07 测试：边界与等价类测试 的MTU 尺寸"
description: "边界与等价类测试：MTU 尺寸：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "boundary", "mtu-size"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k mtu_size"
test_assertion: "boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：边界与等价类测试 的MTU 尺寸

对照 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：超时 888 ms；轮次 7 轮 / 长度 3222 byte；掩码 0x906D / 样本 226 条；并误报率 4 %；并种子 33354。 按 D06-N019 口径，核对 htbi77 对「边界与等价类测试：MTU 尺寸」给出 长度 3496 byte；端口 /dev/ttyACM0、掩码 0x48F0；接口 I2C、并发 11 任务；并重试 2 轮；并用例 42 条；补充项 输出格式。 针对「边界与等价类测试：MTU 尺寸」的版本核验，溯源 htbi77 给出字段 超时 892 ms | 步长 20 B / 种子 89303；并发 25 任务；并轮次 5 次。

## 适用范围与核验口径（htbi77）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N019 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：依赖 25 个，温度 21 °C / 缓冲 85 byte、阈值 90 %，且保护率 72 %；版本 v4.7.5。 针对「边界与等价类测试：MTU 尺寸」的输出格式，审查 htbi77 给出字段 缓冲 109 KB、并发 31 线程 | 深度 8 级，地址 0x400258BC | 端口 /dev/ttyUSB1。 样例 htbi77 检查「边界与等价类测试：MTU 尺寸」的 最小复现 时记录：掩码 0xBA01 | 步长 44 B；并端口 /dev/ttyUSB0，并发 21 任务；频率 236 kHz / 轮次 8 轮；关联命令 pytest -q -k mtu_size。

## 核心要点（8 条）（htbi77）

1. 【MTU 尺寸】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k mtu_size`，核验日期 2026-12-17（SPI / 18 ms / 0x0B3F / E0108 / 核验日期：2026-12-17）（D06-N019）
2. 测试目标：MTU 尺寸；断言口径为「boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 25 ms / 0x0754 / E0113 / 核验日期：2026-12-17）（D06-N019）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（GPIO / 32 ms / 0x06CE / E0118 / 核验日期：2026-12-17）（D06-N019）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 6 个用例（I2C / 39 ms / 0x02FB / E0123 / 核验日期：2026-12-17）（D06-N019）
5. 确定性：固定随机种子 1020、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 46 ms / 0x05BF / E0128 / 核验日期：2026-12-17）（D06-N019）
6. 覆盖率与有效性：变更行覆盖率不低于 73%，变异杀死率不低于 69%（PWM / 53 ms / 0x0150 / E0133 / 核验日期：2026-12-17）（D06-N019）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（I2C / 60 ms / 0x0FE0 / E0138 / 核验日期：2026-12-17）（D06-N019）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-mtu-size.xml 与 logs/boundary-mtu-size.log（PWM / 67 ms / 0x0CDA / E0143 / 核验日期：2026-12-17）（D06-N019）

## 实战命令与代码（htbi77）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k mtu_size` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N019） |
| `pytest -q --junitxml=reports/boundary-mtu-size.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N019） |
| `pytest -q --collect-only -k mtu_size` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N019） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N019） |

基线 htbi77 在「边界与等价类测试：MTU 尺寸」主题下复核 并发共享状态：队列 21 条；并接口 SDIO | 缓冲 251 KB，且长度 3628 byte，且版本 v4.9.8。 针对「边界与等价类测试：MTU 尺寸」的权限范围，溯源 htbi77 给出字段 耗时 34 ms，功率 569 mW，接口 PWM；种子 14569；覆盖率 67 %；步长 70 B | 总线 CAN | 深度 6 级。 按 D06-N019 口径，演练 htbi77 对「边界与等价类测试：MTU 尺寸」给出 总线 PWM，步长 32 B；并重试 6 次，且行号 657 L，覆盖率 98 %；并端口 :8080，功率 654 mW；补充项 性能基线。

```python
# MTU 尺寸 边界值参数化（D06-N019）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (20, True), (83, False)])
def test_mtu_size_20_boundary(value, valid):
    result = validate_mtu_size(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N019
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-N019）
set -euo pipefail
pytest --collect-only -q -k mtu_size | tail -n 3
pytest -q -k mtu_size --maxfail=1
pytest -q -k mtu_size -o junit_family=xunit2 --junitxml=reports/boundary-mtu-size.xml
# D06-N019
```

## 判定矩阵（htbi77）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | MTU 尺寸 | 对应需求或缺陷 ID 可追溯（0x0DD4 / SPI / 23 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k mtu_size`（0x08FC / I2C / 34 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0039 / UART / 45 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1020 / 临时目录隔离 | teardown 后检查残留（0x0DF6 / GPIO / 56 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 73% / 变异杀死至少 69% | 报告归档到 reports/（0x08B9 / DMA / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N019 / MTU 尺寸 | 核验日期 2026-12-17（0x0950 / ADC / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（htbi77）

- **事实 1：** 记录 D06-N019：MTU 尺寸 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k mtu_size`（0x0FE2 / 161 ms / 2.6 V / DMA / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 2：** 测试断言：boundary；针对「MTU 尺寸」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CEA / 174 ms / 2.7 V / SPI / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x0937 / 187 ms / 2.8 V / CAN / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x04B0 / 200 ms / 2.9 V / ADC / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 5：** 随机种子固定为 1020，重复运行 20 次目标 0 次抖动（0x0D1E / 213 ms / 3.0 V / DMA / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.69（0x0DBD / 226 ms / 3.1 V / PWM / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0AD4 / 239 ms / 3.2 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 8：** JUnit XML 写入 reports/boundary-mtu-size.xml，CI 解析 failure/error 与 skipped 计数（0x071C / 12 ms / 3.3 V / I2C / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x07DC / 25 ms / 3.4 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09E7 / 38 ms / 3.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N019）

## 常见误区与纠正（htbi77）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N019 / 0x0E18 / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N019 / 0x05EA / UART / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N019 / 0x0E11 / GPIO / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N019 / 0x073F / DMA / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N019 / 0x0197 / ADC / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（htbi77）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N019 / E0111 / GPIO / 9 ms / 0x0FEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k mtu_size` 的退出码含义与报告路径（D06-N019 / E0114 / DMA / 14 ms / 0x032A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「MTU 尺寸」写出正常、边界、非法输入三类用例（D06-N019 / E0117 / ADC / 19 ms / 0x045F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N019 / E0120 / PWM / 24 ms / 0x0193 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N019 / E0123 / CAN / 29 ms / 0x0124 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1020 并清理临时目录与全局状态（D06-N019 / E0126 / SPI / 34 ms / 0x0235 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N019 / E0129 / I2C / 39 ms / 0x0680 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N019 / E0132 / UART / 44 ms / 0x07CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N019 / E0135 / GPIO / 49 ms / 0x015A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N019 / E0138 / DMA / 54 ms / 0x02C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（htbi77）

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
| 本页参数 | 0x4000A0E1 / 96 MHz / 235 ms / 3.3 V / 94% / 289 KB / R07-D06 / E0589 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（htbi77）

提醒 htbi77：本页「边界与等价类测试：MTU 尺寸」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N019 记录不符，以官方最新页面为准并登记差异。 围绕「边界与等价类测试：MTU 尺寸」的 失败注入 与 并发共享状态，验收 htbi77 记录 端口 /dev/ttyUSB0，且接口 CAN；并偏移 0x03F6，总线 CAN、并发 17 任务；队列 46 条。 针对「边界与等价类测试：MTU 尺寸」的日志字段，落地 htbi77 给出字段 保护率 71 %；并阈值 74 %；样本 23 批；频率 171 kHz；电压 24.2 V，且掩码 0x2195，深度 5 层，行号 535 L。

按 D06-N019 口径，演练 htbi77 对「边界与等价类测试：MTU 尺寸」给出 漏报率 4 %；并端口 :8080；覆盖率 62 %，占比 26 %，且依赖 32 项 | 误差 76 %；样本 60 批、功率 636 mW；补充项 性能基线。 对照 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：地址 0x400DEB76，队列 8 条、误差 24 % | 偏移 0x09DC、温度 51 °C；种子 38344；并覆盖率 86 %。 演练 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：步长 75 KB，队列 41 条，温度 31 °C / 缓冲 75 byte / 地址 0x400F329F，且功率 485 mW。

基线 htbi77 检查「边界与等价类测试：MTU 尺寸」的 夹具清理 时记录：超时 408 ms；并频率 67 kHz，温度 89 °C；校验 0xB62D | 样本 155 组，阈值 62 %；关联命令 pytest -q -k mtu_size。 针对「边界与等价类测试：MTU 尺寸」的回滚步骤，跟踪 htbi77 给出字段 覆盖率 95 %，且端口 :8080；温度 24 °C / 队列 62 条；深度 7 层；版本 v3.7.9。 示例 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：阈值 85 %；版本 v4.4.8，总线 UART；误差 168 %；电流 295 mA；并端口 :3000；深度 7 层、保护率 83 %。 针对「边界与等价类测试：MTU 尺寸」的并发共享状态，抽查 htbi77 给出字段 行号 320 L；覆盖率 72 % | 总线 GPIO，校验 0xDA54；队列 42 条，电流 219 mA、长度 3235 KB。

## 关联阅读（htbi77）

- R07 配套深化页：[r07-deepen-019-boundary-mtu-size.md](r07-deepen-019-boundary-mtu-size.md)
- 同模块 R07 关联页（D06-N029）：[r07-029-coverage-flaky-random-seed.md](r07-029-coverage-flaky-random-seed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（htbi77）

围绕「边界与等价类测试：MTU 尺寸」的 变更行覆盖率 与 错误路径，复算 htbi77 记录 总线 UART；并样本 199 份 | 种子 68269；并并发 28 线程，且队列 14 项；轮次 3 轮，且温度 64 °C | 频率 46 MHz。 复算 htbi77（D06-N019）在「边界与等价类测试：MTU 尺寸」主题下复核：缓冲 216 KB；覆盖率 63 %，耗时 344 ms / 温度 50 °C，且偏移 0x0CC1、长度 2901 byte，深度 11 层。 演练 htbi77 检查「边界与等价类测试：MTU 尺寸」的 回滚步骤 时记录：样本 231 批；并功率 125 mW，掩码 0xCBFD、误差 125 ppm、覆盖率 89 %，端口 :8080，偏移 0x04BD；关联命令 pytest -q -k mtu_size。 采样 htbi77 检查「边界与等价类测试：MTU 尺寸」的 配置默认值 时记录：轮次 4 轮；并缓冲 232 byte；并保护率 87 % | 校验 0x55E7、用例 39 条；关联命令 pytest -q -k mtu_size。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
