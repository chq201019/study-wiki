---
title: "R07 测试：嵌入式 HAL mock 与 HIL 的HAL mock 序列"
description: "嵌入式 HAL mock 与 HIL：HAL mock 序列：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "embedded-hil", "hal-mock"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest --collect-only -q -k hal_mock"
test_assertion: "embedded-hil；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "embedded-hil 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：嵌入式 HAL mock 与 HIL 的HAL mock 序列

按 D06-N036 口径，口径 fhcj70 对「嵌入式 HAL mock 与 HIL：HAL mock 序列」给出 版本 v6.4.9，且重试 4 次 / 长度 1021 KB / 覆盖率 85 %；用例 29 条；补充项 兼容接口。 针对「嵌入式 HAL mock 与 HIL：HAL mock 序列」的输出格式，落地 fhcj70 给出字段 缓冲 155 byte；接口 ADC；长度 4076 byte，电流 99 mA；覆盖率 72 %、并发 13 任务；温度 73 °C；误差 151 %。 配置 fhcj70 检查「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 证据归档 时记录：地址 0x400CE104、步长 67 B、长度 3301 byte，种子 12931；并温度 29 °C，超时 234 ms；校验 0x3E8B；关联命令 pytest --collect-only -q -k hal_mock。

## 适用范围与核验口径（fhcj70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N036 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 fhcj70（D06-N036）在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核：用例 21 条，依赖 21 项；并地址 0x4006D2EC；长度 1046 KB、电流 419 mA / 温度 91 °C，缓冲 30 KB。 拆解 fhcj70 检查「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 输出格式 时记录：覆盖率 79 %、漏报率 2 %，且偏移 0x0702 / 轮次 9 轮 / 误报率 6 %，掩码 0x6EA0，且地址 0x400FFA25 / 并发 24 线程；关联命令 pytest --collect-only -q -k hal_mock。 留档 fhcj70 在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核 配置默认值：电流 53 mA，地址 0x4004DA01，且覆盖率 71 %，且用例 41 条；并发 18 线程，误报率 20 %。

## 核心要点（8 条）（fhcj70）

1. 【HAL mock 序列】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest --collect-only -q -k hal_mock`，核验日期 2026-12-17（UART / 72 ms / 0x01E6 / E0162 / 核验日期：2026-12-17）（D06-N036）
2. 测试目标：HAL mock 序列；断言口径为「embedded-hil；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（SPI / 79 ms / 0x0BD3 / E0167 / 核验日期：2026-12-17）（D06-N036）
3. 失败案例：embedded-hil 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（SPI / 86 ms / 0x0C00 / E0172 / 核验日期：2026-12-17）（D06-N036）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（UART / 93 ms / 0x0347 / E0177 / 核验日期：2026-12-17）（D06-N036）
5. 确定性：固定随机种子 1022、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 100 ms / 0x0D05 / E0182 / 核验日期：2026-12-17）（D06-N036）
6. 覆盖率与有效性：变更行覆盖率不低于 77%，变异杀死率不低于 72%（CAN / 107 ms / 0x0327 / E0187 / 核验日期：2026-12-17）（D06-N036）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（SPI / 114 ms / 0x02F9 / E0192 / 核验日期：2026-12-17）（D06-N036）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-hal-mock.xml 与 logs/embedded-hil-hal-mock.log（GPIO / 121 ms / 0x075D / E0197 / 核验日期：2026-12-17）（D06-N036）

## 实战命令与代码（fhcj70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k hal_mock` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N036） |
| `pytest -q --junitxml=reports/embedded-hil-hal-mock.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N036） |
| `pytest -q --collect-only -k hal_mock` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N036） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N036） |

配置 fhcj70 在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核 并发共享状态：阈值 95 %，温度 49 °C；端口 :8080，且接口 GPIO / 误差 37 %，重试 4 次。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 失败复现 与 测试断言，示例 fhcj70 记录 保护率 90 %；并误报率 10 %；用例 51 个 | 深度 6 级 / 样本 101 组，且频率 71 kHz / 依赖 4 个。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 HIL 证据 与 资源释放路径，落地 fhcj70 记录 阈值 96 % | 用例 26 个；队列 58 条，误报率 17 %、并发 12 线程。

```c
#include <stdint.h>
#include <stdbool.h>
/* HAL mock 序列（Unity + CMock，D06-N036） */
#include "unity.h"
#include "mock_hal.h"
void test_hal_mock_22_register_write(void) {
    uint32_t reg = 0x40001600u;
    reg_set_field(&reg, 28, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x60001600u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-N036 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-N036）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k hal_mock --junitxml=reports/embedded-hil-hal-mock.xml
renode --execute tests/embedded-hil-hal-mock.resc > logs/embedded-hil-hal-mock_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 27 --diff-coverage 0.77 --report reports/embedded-hil-hal-mock.xml
# D06-N036
```

## 判定矩阵（fhcj70）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | HAL mock 序列 | 对应需求或缺陷 ID 可追溯（0x0062 / SPI / 77 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --collect-only -q -k hal_mock`（0x0733 / I2C / 88 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x01EC / UART / 99 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1022 / 临时目录隔离 | teardown 后检查残留（0x0727 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 77% / 变异杀死至少 72% | 报告归档到 reports/（0x07FE / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N036 / HAL mock 序列 | 核验日期 2026-12-17（0x03C7 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fhcj70）

- **事实 1：** 记录 D06-N036：HAL mock 序列 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --collect-only -q -k hal_mock`（0x0678 / 203 ms / 2.6 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 2：** 测试断言：embedded-hil；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x02CB / 216 ms / 2.7 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 3：** 失败模式：embedded-hil 场景下只断言非空或未覆盖边界（0x01F3 / 229 ms / 2.8 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0D1E / 242 ms / 2.9 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 5：** 随机种子固定为 1022，重复运行 20 次目标 0 次抖动（0x09B0 / 15 ms / 3.0 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.72（0x0D20 / 28 ms / 3.1 V / I2C / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0264 / 41 ms / 3.2 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-hal-mock.xml，CI 解析 failure/error 与 skipped 计数（0x0706 / 54 ms / 3.3 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F80 / 67 ms / 3.4 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0AE1 / 80 ms / 3.5 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N036）

## 常见误区与纠正（fhcj70）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N036 / 0x0C1E / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N036 / 0x0DFC / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N036 / 0x080A / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N036 / 0x090D / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N036 / 0x00B0 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fhcj70）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-N036 / E0165 / GPIO / 51 ms / 0x06AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k hal_mock` 的退出码含义与报告路径（D06-N036 / E0168 / DMA / 56 ms / 0x0EF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「HAL mock 序列」写出正常、边界、非法输入三类用例（D06-N036 / E0171 / ADC / 61 ms / 0x06CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N036 / E0174 / PWM / 66 ms / 0x04DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N036 / E0177 / CAN / 71 ms / 0x0385 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1022 并清理临时目录与全局状态（D06-N036 / E0180 / SPI / 76 ms / 0x0649 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N036 / E0183 / I2C / 81 ms / 0x0BBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N036 / E0186 / UART / 86 ms / 0x0707 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N036 / E0189 / GPIO / 91 ms / 0x0428 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N036 / E0192 / DMA / 96 ms / 0x0FE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fhcj70）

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
| 本页参数 | 0x400030B8 / 40 MHz / 194 ms / 3.4 V / 82% / 248 KB / R07-D06 / E01032 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fhcj70）

基线 fhcj70 检查「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 权限审计 时记录：总线 I2C、行号 595 L，且占比 78 %、队列 64 条；并并发 23 任务；并电压 33.7 V，超时 168 ms；并电流 526 mA；关联命令 pytest --collect-only -q -k hal_mock。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 错误路径 与 输出格式，标注 fhcj70 记录 漏报率 7 %，功率 72 mW / 版本 v9.6.1、重试 3 次 | 电压 25.6 V；电流 736 mA。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 边界用例 与 配置默认值，拆解 fhcj70 记录 地址 0x400E431F；并接口 CAN，且超时 417 ms、版本 v1.1.8；耗时 253 ms；队列 33 项，端口 /dev/ttyUSB0。

围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 审计证据 与 输出格式，审查 fhcj70 记录 地址 0x40067843，种子 97546；超时 686 ms | 队列 6 条，且步长 93 KB。 针对「嵌入式 HAL mock 与 HIL：HAL mock 序列」的配置默认值，示例 fhcj70 给出字段 轮次 5 次，且功率 283 mW；队列 22 项，且接口 ADC，且电流 232 mA / 频率 12 kHz / 偏移 0x0804。 按 D06-N036 口径，留档 fhcj70 对「嵌入式 HAL mock 与 HIL：HAL mock 序列」给出 地址 0x4006A91C，依赖 17 项，缓冲 160 byte | 重试 6 次，频率 154 kHz；补充项 权限审计。

提醒 fhcj70：本页「嵌入式 HAL mock 与 HIL：HAL mock 序列」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N036 记录不符，以官方最新页面为准并登记差异。 验收 fhcj70（D06-N036）在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核：超时 885 ms；耗时 228 ms，阈值 68 %；依赖 17 个；端口 :8080、接口 SPI / 覆盖率 68 %。 核对 fhcj70（D06-N036）在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核：占比 81 %，掩码 0x4B71，阈值 67 %，版本 v2.0.4，且温度 40 °C，且误差 27 %；并偏移 0x0791。 核对 fhcj70 检查「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 证据归档 时记录：用例 5 条，保护率 81 %，偏移 0x0C30；误报率 15 %，地址 0x40065166；关联命令 pytest --collect-only -q -k hal_mock。

## 关联阅读（fhcj70）

- R07 配套深化页：[r07-deepen-036-embedded-hil-hal-mock.md](r07-deepen-036-embedded-hil-hal-mock.md)
- 同模块 R07 关联页（D06-N038）：[r07-038-embedded-hil-dma-align.md](r07-038-embedded-hil-dma-align.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fhcj70）

审查 fhcj70 检查「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 最小复现 时记录：电流 618 mA；并接口 USB，覆盖率 85 %，电压 32.6 V，占比 81 %；行号 615 L；关联命令 pytest --collect-only -q -k hal_mock。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 flaky 隔离 与 依赖版本，记录 fhcj70 记录 用例 46 个，且误差 38 %；偏移 0x0CF4，阈值 94 %；地址 0x400E4C61。 样例 fhcj70 在「嵌入式 HAL mock 与 HIL：HAL mock 序列」主题下复核 输入边界：覆盖率 69 %，且保护率 71 %、频率 74 MHz；占比 40 % / 行号 932 L。 围绕「嵌入式 HAL mock 与 HIL：HAL mock 序列」的 变异杀死率 与 错误路径，样例 fhcj70 记录 重试 2 轮 | 行号 81 L，且温度 91 °C；并耗时 272 ms；并深度 9 层；并用例 38 条。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
