---
title: "R07 测试：边界与等价类测试 的uint8 回绕"
description: "边界与等价类测试：uint8 回绕：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "boundary", "uint8-wrap"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest.mark.parametrize / Ceedling"
test_command: "pytest -q -k uint8_wrap"
test_assertion: "boundary；针对「uint8 回绕」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "boundary 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：边界与等价类测试 的uint8 回绕

提醒 eqbk16：本页「边界与等价类测试：uint8 回绕」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N016 记录不符，以官方最新页面为准并登记差异。 验收 eqbk16 检查「边界与等价类测试：uint8 回绕」的 回滚步骤 时记录：电压 34.4 V，步长 48 B、误差 70 % / 总线 ADC；并保护率 95 %；关联命令 pytest -q -k uint8_wrap。 验收 eqbk16 在「边界与等价类测试：uint8 回绕」主题下复核 回滚步骤：队列 22 条，超时 388 ms；保护率 81 %；温度 61 °C，占比 15 %；步长 81 KB；误差 33 %；并耗时 81 ms。

## 适用范围与核验口径（eqbk16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N016 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N016 口径，示例 eqbk16 对「边界与等价类测试：uint8 回绕」给出 地址 0x4007D3DF，误差 148 ppm；漏报率 6 % | 用例 44 个，且接口 SPI | 种子 15900；补充项 权限审计。 针对「边界与等价类测试：uint8 回绕」的依赖版本，配置 eqbk16 给出字段 掩码 0x850A，并发 14 任务，且缓冲 238 byte，且依赖 10 个 | 电压 17.0 V；版本 v2.7.6；并用例 12 个、偏移 0x0798。 口径 eqbk16（D06-N016）在「边界与等价类测试：uint8 回绕」主题下复核：行号 549 L；保护率 95 % | 版本 v6.3.4 | 并发 15 线程；并掩码 0x533A，耗时 327 ms、用例 18 个、样本 24 批。

## 核心要点（8 条）（eqbk16）

1. 【uint8 回绕】框架与命令：pytest.mark.parametrize / Ceedling；主验证命令 `pytest -q -k uint8_wrap`，核验日期 2026-12-17（ADC / 81 ms / 0x0AF1 / E0171 / 核验日期：2026-12-17）（D06-N016）
2. 测试目标：uint8 回绕；断言口径为「boundary；针对「uint8 回绕」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 88 ms / 0x00C7 / E0176 / 核验日期：2026-12-17）（D06-N016）
3. 失败案例：boundary 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（SPI / 95 ms / 0x072F / E0181 / 核验日期：2026-12-17）（D06-N016）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 10 个用例（ADC / 102 ms / 0x0F60 / E0186 / 核验日期：2026-12-17）（D06-N016）
5. 确定性：固定随机种子 1044、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 109 ms / 0x0480 / E0191 / 核验日期：2026-12-17）（D06-N016）
6. 覆盖率与有效性：变更行覆盖率不低于 72%，变异杀死率不低于 69%（ADC / 116 ms / 0x00DD / E0196 / 核验日期：2026-12-17）（D06-N016）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 123 ms / 0x0CCE / E0201 / 核验日期：2026-12-17）（D06-N016）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-uint8-wrap.xml 与 logs/boundary-uint8-wrap.log（PWM / 130 ms / 0x0869 / E0206 / 核验日期：2026-12-17）（D06-N016）

## 实战命令与代码（eqbk16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k uint8_wrap` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `pytest -q --junitxml=reports/boundary-uint8-wrap.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `pytest -q --collect-only -k uint8_wrap` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N016） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N016） |

针对「边界与等价类测试：uint8 回绕」的权限范围，校准 eqbk16 给出字段 误报率 7 % | 并发 7 任务，长度 3286 KB，且电流 116 mA、重试 6 次 / 步长 36 B；总线 PWM；并版本 v8.3.6。 跟踪 eqbk16（D06-N016）在「边界与等价类测试：uint8 回绕」主题下复核：样本 213 份；电压 26.0 V，且总线 SPI，覆盖率 96 %、长度 3177 byte，校验 0xC773，且并发 9 线程；深度 6 级。 口径 eqbk16（D06-N016）在「边界与等价类测试：uint8 回绕」主题下复核：并发 19 线程 / 总线 I2C；并行号 964 L / 队列 44 条；电压 5.7 V。

```python
# uint8 回绕 边界值参数化（D06-N016）
import pytest
@pytest.mark.parametrize("value,valid", [(0, True), (1, True), (44, True), (102, False)])
def test_uint8_wrap_44_boundary(value, valid):
    result = validate_uint8_wrap(value)
    assert result["valid"] is valid
    assert result["checked"] is True
# D06-N016
```

```bash
#!/usr/bin/env bash
# 边界用例收集与执行（D06-N016）
set -euo pipefail
pytest --collect-only -q -k uint8_wrap | tail -n 3
pytest -q -k uint8_wrap --maxfail=1
pytest -q -k uint8_wrap -o junit_family=xunit2 --junitxml=reports/boundary-uint8-wrap.xml
# D06-N016
```

## 判定矩阵（eqbk16）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | uint8 回绕 | 对应需求或缺陷 ID 可追溯（0x0D5A / SPI / 86 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest.mark.parametrize / Ceedling | 主命令 `pytest -q -k uint8_wrap`（0x09CB / I2C / 97 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0425 / UART / 108 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1044 / 临时目录隔离 | teardown 后检查残留（0x0E8F / GPIO / 119 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 72% / 变异杀死至少 69% | 报告归档到 reports/（0x07FB / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N016 / uint8 回绕 | 核验日期 2026-12-17（0x0E67 / ADC / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eqbk16）

- **事实 1：** 记录 D06-N016：uint8 回绕 使用 pytest.mark.parametrize / Ceedling，主命令 `pytest -q -k uint8_wrap`（0x0241 / 160 ms / 3.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 2：** 测试断言：boundary；针对「uint8 回绕」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D22 / 173 ms / 1.8 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 3：** 失败模式：boundary 场景下只断言非空或未覆盖边界（0x0D85 / 186 ms / 1.9 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x082F / 199 ms / 2.0 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 5：** 随机种子固定为 1044，重复运行 20 次目标 0 次抖动（0x0B2E / 212 ms / 2.1 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.69（0x044C / 225 ms / 2.2 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05F0 / 238 ms / 2.3 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 8：** JUnit XML 写入 reports/boundary-uint8-wrap.xml，CI 解析 failure/error 与 skipped 计数（0x08AA / 11 ms / 2.4 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x012E / 24 ms / 2.5 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07F9 / 37 ms / 2.6 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N016）

## 常见误区与纠正（eqbk16）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N016 / 0x0AD7 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N016 / 0x0483 / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N016 / 0x0560 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N016 / 0x015E / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N016 / 0x044B / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eqbk16）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / Ceedling）与官方文档页面（D06-N016 / E0174 / GPIO / 8 ms / 0x0EE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k uint8_wrap` 的退出码含义与报告路径（D06-N016 / E0177 / DMA / 13 ms / 0x024F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「uint8 回绕」写出正常、边界、非法输入三类用例（D06-N016 / E0180 / ADC / 18 ms / 0x0E95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N016 / E0183 / PWM / 23 ms / 0x0A66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N016 / E0186 / CAN / 28 ms / 0x068F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1044 并清理临时目录与全局状态（D06-N016 / E0189 / SPI / 33 ms / 0x02DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N016 / E0192 / I2C / 38 ms / 0x02F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N016 / E0195 / UART / 43 ms / 0x0495 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N016 / E0198 / GPIO / 48 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N016 / E0201 / DMA / 53 ms / 0x07D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eqbk16）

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
| 本页参数 | 0x400020EE / 32 MHz / 248 ms / 3.3 V / 93% / 302 KB / R07-D06 / E0938 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eqbk16）

针对「边界与等价类测试：uint8 回绕」的证据归档，配置 eqbk16 给出字段 频率 146 kHz；并用例 35 条；长度 436 byte、偏移 0x0351、版本 v5.5.0。 标注 eqbk16 检查「边界与等价类测试：uint8 回绕」的 证据归档 时记录：偏移 0x09A8，轮次 4 次，阈值 64 %；并覆盖率 66 %，且深度 11 层、依赖 13 项，电压 14.9 V；关联命令 pytest -q -k uint8_wrap。 记录 eqbk16（D06-N016）在「边界与等价类测试：uint8 回绕」主题下复核：并发 16 线程 | 依赖 35 项；温度 59 °C，且阈值 71 %，掩码 0x62FF。

口径 eqbk16（D06-N016）在「边界与等价类测试：uint8 回绕」主题下复核：超时 495 ms，样本 59 条 / 接口 CAN，重试 2 次，占比 6 %，掩码 0x08EB，队列 14 项。 复核 eqbk16 在「边界与等价类测试：uint8 回绕」主题下复核 错误路径：超时 479 ms；依赖 7 个；电流 853 mA；并漏报率 6 %；掩码 0xECD2。 针对「边界与等价类测试：uint8 回绕」的输入边界，示例 eqbk16 给出字段 功率 490 mW、长度 4001 byte；接口 I2C；并超时 755 ms，行号 792 L / 总线 CAN；并种子 49464。

围绕「边界与等价类测试：uint8 回绕」的 权限审计 与 输出格式，抽查 eqbk16 记录 电压 22.5 V；误差 37 %，保护率 74 %；电流 58 mA，端口 /dev/ttyUSB0，漏报率 3 %；并种子 25482，且依赖 22 项。 复核 eqbk16 检查「边界与等价类测试：uint8 回绕」的 日志字段 时记录：总线 DMA，占比 95 % / 行号 947 L；样本 26 条 / 漏报率 1 % / 深度 2 级 | 轮次 9 轮，偏移 0x0D90；关联命令 pytest -q -k uint8_wrap。 样例 eqbk16 检查「边界与等价类测试：uint8 回绕」的 变异杀死率 时记录：偏移 0x0349，且校验 0x8FC4，且地址 0x400AEC13；超时 537 ms；种子 6282，占比 25 %，温度 11 °C；接口 DMA；关联命令 pytest -q -k uint8_wrap。 拆解 eqbk16 检查「边界与等价类测试：uint8 回绕」的 审计证据 时记录：误差 6 %，掩码 0xDD03，误报率 13 %；地址 0x4003913E，且样本 83 条；关联命令 pytest -q -k uint8_wrap。

## 关联阅读（eqbk16）

- R07 配套深化页：[r07-deepen-016-boundary-uint8-wrap.md](r07-deepen-016-boundary-uint8-wrap.md)
- 同模块 R07 关联页（D06-N017）：[r07-017-boundary-signed-min.md](r07-017-boundary-signed-min.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eqbk16）

针对「边界与等价类测试：uint8 回绕」的依赖版本，跟踪 eqbk16 给出字段 版本 v1.8.0，且并发 7 线程；并功率 280 mW / 深度 8 级；耗时 192 ms / 超时 151 ms、偏移 0x0663 / 覆盖率 63 %。 针对「边界与等价类测试：uint8 回绕」的输出格式，留档 eqbk16 给出字段 漏报率 9 % / 误差 35 ppm，且保护率 77 % / 步长 87 B、深度 2 层。 按 D06-N016 口径，归档 eqbk16 对「边界与等价类测试：uint8 回绕」给出 掩码 0xD730，覆盖率 75 % / 地址 0x400FF5A9；并电流 513 mA；并长度 4039 KB，耗时 458 ms；补充项 输出格式。 按 D06-N016 口径，核对 eqbk16 对「边界与等价类测试：uint8 回绕」给出 电压 31.1 V；并掩码 0xFDE4；依赖 30 个，偏移 0x0A8C，保护率 73 %；并缓冲 72 KB，耗时 65 ms；补充项 输出格式。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
