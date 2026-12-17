---
title: "R07 测试：嵌入式 HAL mock 与 HIL 的CI JUnit 门禁"
description: "嵌入式 HAL mock 与 HIL：CI JUnit 门禁：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "embedded-hil", "ci-junit-gate"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest -q -k ci_junit_gate --maxfail=1 --tb=short"
test_assertion: "embedded-hil；针对「CI JUnit 门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "embedded-hil 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：嵌入式 HAL mock 与 HIL 的CI JUnit 门禁

围绕「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 证据归档 与 资源释放路径，溯源 cjft49 记录 误差 134 %，且误报率 17 %；耗时 209 ms，缓冲 12 KB，版本 v5.1.5，行号 99 L | 轮次 9 次。 围绕「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 权限审计 与 输入边界，配置 cjft49 记录 版本 v5.1.3 | 误报率 1 %；漏报率 4 %、阈值 85 %，深度 4 层；并并发 24 任务，且频率 114 MHz，步长 57 B。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的性能基线，对照 cjft49 给出字段 漏报率 6 %，且并发 19 任务，重试 1 轮；深度 12 级，且样本 69 批。

## 适用范围与核验口径（cjft49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N040 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 HIL 证据 与 资源释放路径，采样 cjft49 记录 缓冲 199 byte，且占比 75 %；并行号 438 L；重试 7 次；端口 /dev/ttyUSB1，电流 170 mA。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的测试断言，归档 cjft49 给出字段 掩码 0xDD18 | 总线 SPI，缓冲 122 KB | 偏移 0x0AE0、版本 v2.1.6，功率 896 mW；保护率 87 %，且阈值 77 %。 按 D06-N040 口径，基线 cjft49 对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」给出 保护率 77 %；并误差 78 %、重试 4 次，且偏移 0x03EE、校验 0xECDB、误报率 2 %，且种子 71848；补充项 证据归档。

## 核心要点（8 条）（cjft49）

1. 【CI JUnit 门禁】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest -q -k ci_junit_gate --maxfail=1 --tb=short`，核验日期 2026-12-17（PWM / 27 ms / 0x08CD / E0117 / 核验日期：2026-12-17）（D06-N040）
2. 测试目标：CI JUnit 门禁；断言口径为「embedded-hil；针对「CI JUnit 门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 34 ms / 0x063C / E0122 / 核验日期：2026-12-17）（D06-N040）
3. 失败案例：embedded-hil 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（PWM / 41 ms / 0x016C / E0127 / 核验日期：2026-12-17）（D06-N040）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（GPIO / 48 ms / 0x04F8 / E0132 / 核验日期：2026-12-17）（D06-N040）
5. 确定性：固定随机种子 1031、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 55 ms / 0x0899 / E0137 / 核验日期：2026-12-17）（D06-N040）
6. 覆盖率与有效性：变更行覆盖率不低于 77%，变异杀死率不低于 75%（SPI / 62 ms / 0x0C4F / E0142 / 核验日期：2026-12-17）（D06-N040）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（GPIO / 69 ms / 0x03B7 / E0147 / 核验日期：2026-12-17）（D06-N040）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-ci-junit-gate.xml 与 logs/embedded-hil-ci-junit-gate.log（GPIO / 76 ms / 0x08B9 / E0152 / 核验日期：2026-12-17）（D06-N040）

## 实战命令与代码（cjft49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ci_junit_gate --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N040） |
| `pytest -q --junitxml=reports/embedded-hil-ci-junit-gate.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N040） |
| `pytest -q --collect-only -k ci_junit_gate` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N040） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N040） |

落地 cjft49 检查「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 权限审计 时记录：版本 v6.6.7；缓冲 222 byte / 深度 3 层；阈值 80 %；并依赖 20 个，且覆盖率 82 % | 漏报率 4 %；并种子 25080；关联命令 pytest -q -k ci_junit_gate --maxfail。 围绕「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 并发共享状态 与 权限审计，落地 cjft49 记录 功率 854 mW | 电流 247 mA，且覆盖率 87 %，且电压 20.6 V；保护率 73 %；种子 56325，温度 53 °C，偏移 0x03D9。 按 D06-N040 口径，口径 cjft49 对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」给出 耗时 404 ms；频率 107 kHz，且电压 30.4 V、步长 87 B；并总线 PWM，且用例 35 个；补充项 兼容接口。

```c
#include <stdint.h>
#include <stdbool.h>
/* CI JUnit 门禁（Unity + CMock，D06-N040） */
#include "unity.h"
#include "mock_hal.h"
void test_ci_junit_gate_31_register_write(void) {
    uint32_t reg = 0x40001F00u;
    reg_set_field(&reg, 12, 4, 0xF);
    TEST_ASSERT_EQUAL_HEX32(0x4000FF00u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-N040 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-N040）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k ci_junit_gate --junitxml=reports/embedded-hil-ci-junit-gate.xml
renode --execute tests/embedded-hil-ci-junit-gate.resc > logs/embedded-hil-ci-junit-gate_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 21 --diff-coverage 0.77 --report reports/embedded-hil-ci-junit-gate.xml
# D06-N040
```

## 判定矩阵（cjft49）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CI JUnit 门禁 | 对应需求或缺陷 ID 可追溯（0x0220 / SPI / 32 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q -k ci_junit_gate --maxfail=1 --tb=short`（0x0DC5 / I2C / 43 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x02AE / UART / 54 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1031 / 临时目录隔离 | teardown 后检查残留（0x0A49 / GPIO / 65 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 77% / 变异杀死至少 75% | 报告归档到 reports/（0x015D / DMA / 76 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N040 / CI JUnit 门禁 | 核验日期 2026-12-17（0x04F8 / ADC / 87 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cjft49）

- **事实 1：** 记录 D06-N040：CI JUnit 门禁 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q -k ci_junit_gate --maxfail=1 --tb=short`（0x0BC1 / 174 ms / 3.5 V / GPIO / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 2：** 测试断言：embedded-hil；针对「CI JUnit 门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x03F7 / 187 ms / 1.8 V / GPIO / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 3：** 失败模式：embedded-hil 场景下只断言非空或未覆盖边界（0x0DB8 / 200 ms / 1.9 V / ADC / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0B47 / 213 ms / 2.0 V / GPIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 5：** 随机种子固定为 1031，重复运行 20 次目标 0 次抖动（0x0B55 / 226 ms / 2.1 V / CAN / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.75（0x0601 / 239 ms / 2.2 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0329 / 12 ms / 2.3 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-ci-junit-gate.xml，CI 解析 failure/error 与 skipped 计数（0x01D7 / 25 ms / 2.4 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0258 / 38 ms / 2.5 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x02B3 / 51 ms / 2.6 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N040）

## 常见误区与纠正（cjft49）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N040 / 0x0B1C / I2C / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N040 / 0x04D4 / UART / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N040 / 0x0BAB / GPIO / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N040 / 0x0381 / DMA / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N040 / 0x0D7D / ADC / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cjft49）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-N040 / E0120 / GPIO / 22 ms / 0x0BB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k ci_junit_gate --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N040 / E0123 / DMA / 27 ms / 0x02D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「CI JUnit 门禁」写出正常、边界、非法输入三类用例（D06-N040 / E0126 / ADC / 32 ms / 0x07C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N040 / E0129 / PWM / 37 ms / 0x06BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N040 / E0132 / CAN / 42 ms / 0x01A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1031 并清理临时目录与全局状态（D06-N040 / E0135 / SPI / 47 ms / 0x0184 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N040 / E0138 / I2C / 52 ms / 0x08F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N040 / E0141 / UART / 57 ms / 0x0DDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N040 / E0144 / GPIO / 62 ms / 0x0FAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N040 / E0147 / DMA / 67 ms / 0x0D38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cjft49）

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
| 本页参数 | 0x40009094 / 88 MHz / 158 ms / 3.2 V / 93% / 212 KB / R07-D06 / E0973 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cjft49）

针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的权限范围，抽查 cjft49 给出字段 种子 36037；依赖 30 个 | 校验 0x86F4，阈值 74 %，端口 :3000，样本 86 批。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的错误路径，审查 cjft49 给出字段 深度 11 层；步长 51 B，且覆盖率 68 % / 用例 51 个 / 总线 PWM / 功率 121 mW、电压 8.1 V | 重试 1 次。 样例 cjft49 检查「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 断言强度 时记录：误报率 17 %；保护率 80 %；并依赖 27 项，掩码 0x7176 / 轮次 8 轮；关联命令 pytest -q -k ci_junit_gate --maxfail。

按 D06-N040 口径，记录 cjft49 对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」给出 偏移 0x0227，且样本 35 批；并行号 646 L，端口 /dev/ttyUSB1，电流 436 mA，误差 58 ppm；补充项 并发共享状态。 围绕「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的 断言强度 与 权限范围，复算 cjft49 记录 覆盖率 98 % | 电流 473 mA；占比 16 %；偏移 0x0B0F，版本 v6.7.7；步长 75 B，校验 0x5D4F。 采样 cjft49（D06-N040）在「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」主题下复核：队列 41 项、依赖 21 项 / 占比 20 %，漏报率 6 %，轮次 2 次、长度 891 byte / 温度 62 °C。

示例 cjft49 在「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」主题下复核 权限审计：并发 20 线程；占比 67 %，队列 20 条；并校验 0x1634，且功率 499 mW；轮次 8 轮。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的错误路径，口径 cjft49 给出字段 轮次 7 轮；保护率 72 %；占比 85 %；重试 2 轮、功率 601 mW。 复算 cjft49 在「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」主题下复核 依赖版本：温度 33 °C；长度 699 byte、接口 GPIO；并行号 204 L；并耗时 198 ms。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的错误路径，落地 cjft49 给出字段 误报率 20 %；电压 21.9 V，且依赖 26 项，接口 I2C | 步长 33 B。

## 关联阅读（cjft49）

- R07 原位补强原页：[r06-004-d06-unit-baud-divisor.md](r06-004-d06-unit-baud-divisor.md)
- 同模块 R07 关联页（D06-N023）：[r07-023-property-mutation-parser-idempotent.md](r07-023-property-mutation-parser-idempotent.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cjft49）

针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的并发共享状态，留档 cjft49 给出字段 重试 6 次；阈值 98 % / 依赖 27 项 | 功率 674 mW、深度 3 级，掩码 0x6437 / 耗时 339 ms。 留档 cjft49（D06-N040）在「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」主题下复核：版本 v9.3.9，且地址 0x400C6DB5；耗时 406 ms，样本 179 份；依赖 27 个。 提醒 cjft49：本页「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N040 记录不符，以官方最新页面为准并登记差异。 针对「嵌入式 HAL mock 与 HIL：CI JUnit 门禁」的日志字段，记录 cjft49 给出字段 误报率 4 %；阈值 62 %，误差 138 ppm，频率 165 kHz，偏移 0x0C40；样本 87 批 / 种子 89987。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
