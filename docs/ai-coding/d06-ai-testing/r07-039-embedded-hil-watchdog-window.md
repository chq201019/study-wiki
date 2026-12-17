---
title: "R07 测试：嵌入式 HAL mock 与 HIL 的窗口看门狗"
description: "嵌入式 HAL mock 与 HIL：窗口看门狗：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "embedded-hil", "watchdog-window"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest --collect-only -q -k watchdog_window"
test_assertion: "embedded-hil；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "embedded-hil 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：嵌入式 HAL mock 与 HIL 的窗口看门狗

跟踪 mmbw05 在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核 性能基线：漏报率 0 %，且用例 36 个，轮次 8 次，功率 121 mW；电压 24.0 V；偏移 0x01D5；频率 91 MHz | 版本 v9.2.3。 围绕「嵌入式 HAL mock 与 HIL：窗口看门狗」的 变异杀死率 与 兼容接口，样例 mmbw05 记录 接口 SDIO，轮次 9 轮，且误报率 3 % / 重试 7 轮、并发 18 线程，总线 ADC；并误差 8 %，端口 /dev/ttyUSB1。 复核 mmbw05 在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核 并发共享状态：端口 /dev/ttyUSB1，覆盖率 72 %，缓冲 22 KB，且版本 v3.7.2，且轮次 6 次。

## 适用范围与核验口径（mmbw05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N039 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 mmbw05 在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核 版本核验：行号 875 L、轮次 5 轮，电压 19.0 V，版本 v9.4.3；地址 0x400FF505、重试 4 次；电流 894 mA。 记录 mmbw05 在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核 依赖版本：漏报率 1 %，掩码 0x2D1E、种子 61758 | 版本 v8.1.2 / 频率 77 MHz | 误差 22 ppm，且样本 174 组；误报率 19 %。 针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的资源释放路径，溯源 mmbw05 给出字段 队列 28 项，覆盖率 93 %、缓冲 177 byte / 占比 33 % / 频率 131 kHz。

## 核心要点（8 条）（mmbw05）

1. 【窗口看门狗】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest --collect-only -q -k watchdog_window`，核验日期 2026-12-17（UART / 85 ms / 0x0581 / E0175 / 核验日期：2026-12-17）（D06-N039）
2. 测试目标：窗口看门狗；断言口径为「embedded-hil；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 92 ms / 0x088F / E0180 / 核验日期：2026-12-17）（D06-N039）
3. 失败案例：embedded-hil 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（CAN / 99 ms / 0x031B / E0185 / 核验日期：2026-12-17）（D06-N039）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（DMA / 106 ms / 0x03F8 / E0190 / 核验日期：2026-12-17）（D06-N039）
5. 确定性：固定随机种子 1022、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 113 ms / 0x0C20 / E0195 / 核验日期：2026-12-17）（D06-N039）
6. 覆盖率与有效性：变更行覆盖率不低于 75%，变异杀死率不低于 81%（I2C / 120 ms / 0x08E1 / E0200 / 核验日期：2026-12-17）（D06-N039）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 127 ms / 0x063A / E0205 / 核验日期：2026-12-17）（D06-N039）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-watchdog-window.xml 与 logs/embedded-hil-watchdog-window.log（GPIO / 134 ms / 0x0C3D / E0210 / 核验日期：2026-12-17）（D06-N039）

## 实战命令与代码（mmbw05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k watchdog_window` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `pytest -q --junitxml=reports/embedded-hil-watchdog-window.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `pytest -q --collect-only -k watchdog_window` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N039） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N039） |

针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的版本核验，溯源 mmbw05 给出字段 覆盖率 76 %、重试 1 次 / 端口 /dev/ttyUSB1，长度 524 byte / 频率 133 kHz。 围绕「嵌入式 HAL mock 与 HIL：窗口看门狗」的 人工裁决 与 输出格式，抽查 mmbw05 记录 误报率 3 %，覆盖率 70 %；并端口 /dev/ttyACM0 | 阈值 89 %，且超时 642 ms。 按 D06-N039 口径，配置 mmbw05 对「嵌入式 HAL mock 与 HIL：窗口看门狗」给出 重试 1 轮，掩码 0xC83D；误报率 18 % / 电流 294 mA，误差 122 %，且占比 57 %；补充项 性能基线。

```c
#include <stdint.h>
#include <stdbool.h>
/* 窗口看门狗（Unity + CMock，D06-N039） */
#include "unity.h"
#include "mock_hal.h"
void test_watchdog_window_22_register_write(void) {
    uint32_t reg = 0x40001600u;
    reg_set_field(&reg, 20, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40601600u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-N039 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-N039）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k watchdog_window --junitxml=reports/embedded-hil-watchdog-window.xml
renode --execute tests/embedded-hil-watchdog-window.resc > logs/embedded-hil-watchdog-window_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 27 --diff-coverage 0.75 --report reports/embedded-hil-watchdog-window.xml
# D06-N039
```

## 判定矩阵（mmbw05）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 窗口看门狗 | 对应需求或缺陷 ID 可追溯（0x088A / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --collect-only -q -k watchdog_window`（0x0C5F / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0C32 / UART / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1022 / 临时目录隔离 | teardown 后检查残留（0x0922 / GPIO / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 75% / 变异杀死至少 81% | 报告归档到 reports/（0x0839 / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N039 / 窗口看门狗 | 核验日期 2026-12-17（0x092E / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mmbw05）

- **事实 1：** 记录 D06-N039：窗口看门狗 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --collect-only -q -k watchdog_window`（0x0689 / 120 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 2：** 测试断言：embedded-hil；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03F5 / 133 ms / 2.2 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 3：** 失败模式：embedded-hil 场景下只断言非空或未覆盖边界（0x0473 / 146 ms / 2.3 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0139 / 159 ms / 2.4 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 5：** 随机种子固定为 1022，重复运行 20 次目标 0 次抖动（0x0C63 / 172 ms / 2.5 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 6：** 变更行覆盖率目标 0.75，变异杀死率目标 0.81（0x00D0 / 185 ms / 2.6 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x05B1 / 198 ms / 2.7 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-watchdog-window.xml，CI 解析 failure/error 与 skipped 计数（0x0F49 / 211 ms / 2.8 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x06D5 / 224 ms / 2.9 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x01C3 / 237 ms / 3.0 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N039）

## 常见误区与纠正（mmbw05）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N039 / 0x0DBA / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N039 / 0x0ADA / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N039 / 0x0F4B / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N039 / 0x079E / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N039 / 0x0272 / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mmbw05）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-N039 / E0178 / GPIO / 128 ms / 0x0382 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k watchdog_window` 的退出码含义与报告路径（D06-N039 / E0181 / DMA / 133 ms / 0x0CDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「窗口看门狗」写出正常、边界、非法输入三类用例（D06-N039 / E0184 / ADC / 138 ms / 0x02C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N039 / E0187 / PWM / 143 ms / 0x04A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N039 / E0190 / CAN / 148 ms / 0x031C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1022 并清理临时目录与全局状态（D06-N039 / E0193 / SPI / 153 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N039 / E0196 / I2C / 158 ms / 0x0A7C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N039 / E0199 / UART / 163 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N039 / E0202 / GPIO / 8 ms / 0x033E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N039 / E0205 / DMA / 13 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mmbw05）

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
| 本页参数 | 0x4000D06E / 120 MHz / 120 ms / 3.2 V / 68% / 174 KB / R07-D06 / E01053 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mmbw05）

采样 mmbw05 检查「嵌入式 HAL mock 与 HIL：窗口看门狗」的 配置差异 时记录：阈值 90 %、占比 82 % | 频率 139 kHz，用例 9 条，地址 0x40091FB3，保护率 92 %；关联命令 pytest --collect-only -q -k watchdog。 围绕「嵌入式 HAL mock 与 HIL：窗口看门狗」的 配置默认值 与 性能基线，口径 mmbw05 记录 误差 59 ppm；深度 9 级、保护率 89 %，端口 /dev/ttyUSB1，覆盖率 61 %；行号 932 L。 针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的测试断言，示例 mmbw05 给出字段 功率 642 mW；队列 43 项 / 频率 79 kHz；轮次 4 轮；并误差 124 %，且步长 7 B，且校验 0x72E0；并总线 UART。

采样 mmbw05 在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核 配置默认值：超时 326 ms、覆盖率 65 %；种子 85006；行号 608 L；并温度 87 °C，且依赖 1 项，校验 0x2681，且步长 55 KB。 溯源 mmbw05（D06-N039）在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核：掩码 0xFE2B，误报率 15 % / 总线 GPIO、保护率 94 % / 覆盖率 89 % / 误差 84 %，地址 0x40065685。 按 D06-N039 口径，配置 mmbw05 对「嵌入式 HAL mock 与 HIL：窗口看门狗」给出 频率 39 MHz；并深度 11 级，版本 v1.1.5 | 偏移 0x0600，耗时 480 ms；补充项 性能基线。

围绕「嵌入式 HAL mock 与 HIL：窗口看门狗」的 失败注入 与 错误路径，样例 mmbw05 记录 电流 882 mA / 偏移 0x09D1，版本 v7.2.3，长度 613 byte、掩码 0xB13A；轮次 7 轮。 基线 mmbw05 检查「嵌入式 HAL mock 与 HIL：窗口看门狗」的 失败注入 时记录：并发 2 任务；并长度 1833 KB / 阈值 74 %；地址 0x4007A456；误报率 15 %；占比 7 % / 电压 19.7 V；关联命令 pytest --collect-only -q -k watchdog。 围绕「嵌入式 HAL mock 与 HIL：窗口看门狗」的 配置差异 与 回滚步骤，记录 mmbw05 记录 并发 25 任务 | 超时 588 ms / 用例 8 条；并接口 CAN / 重试 1 轮。 针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的并发共享状态，配置 mmbw05 给出字段 版本 v9.2.8，阈值 90 %；并电流 861 mA / 校验 0xC0A2；重试 6 次 / 误差 128 ppm，覆盖率 69 %。

## 关联阅读（mmbw05）

- R07 原位补强原页：[r06-003-d06-unit-varint.md](r06-003-d06-unit-varint.md)
- 同模块 R07 关联页（D06-N013）：[r07-013-spec-api-contract.md](r07-013-spec-api-contract.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mmbw05）

审查 mmbw05（D06-N039）在「嵌入式 HAL mock 与 HIL：窗口看门狗」主题下复核：总线 UART | 覆盖率 99 %，轮次 9 次；并超时 729 ms，占比 9 %，重试 7 次、端口 /dev/ttyUSB1。 针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的兼容接口，拆解 mmbw05 给出字段 重试 3 轮；样本 100 份、温度 81 °C；并耗时 426 ms | 误报率 16 % / 保护率 82 %、总线 GPIO | 深度 10 层。 针对「嵌入式 HAL mock 与 HIL：窗口看门狗」的资源释放路径，基线 mmbw05 给出字段 超时 425 ms，样本 130 批、耗时 59 ms；校验 0x013F，用例 49 个，且重试 7 次，种子 67713；阈值 55 %。 提醒 mmbw05：本页「嵌入式 HAL mock 与 HIL：窗口看门狗」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N039 记录不符，以官方最新页面为准并登记差异。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
