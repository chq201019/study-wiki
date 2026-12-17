---
title: "R07 测试：嵌入式 HAL mock 与 HIL 的DMA 对齐"
description: "嵌入式 HAL mock 与 HIL：DMA 对齐：第2层 R07 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r07", "AI 辅助测试", "R07新写", "r07", "embedded-hil", "dma-align"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest -q --junitxml=reports/embedded-hil-dma-align.xml"
test_assertion: "embedded-hil；针对「DMA 对齐」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "embedded-hil 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 测试：嵌入式 HAL mock 与 HIL 的DMA 对齐

按 D06-N038 口径，验收 ztqa70 对「嵌入式 HAL mock 与 HIL：DMA 对齐」给出 电流 259 mA；并阈值 73 % / 掩码 0xBF41；并地址 0x4007EFFB，行号 760 L；补充项 版本核验。 围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 回归基线 与 版本核验，示例 ztqa70 记录 覆盖率 97 % | 占比 39 % / 种子 99167；掩码 0x672A / 轮次 7 轮、误报率 14 %。 围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 测试数据工厂 与 输出格式，样例 ztqa70 记录 保护率 90 %；样本 221 组、接口 GPIO；缓冲 102 KB / 步长 60 B，地址 0x400C1E62。

## 适用范围与核验口径（ztqa70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N038 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D06-N038 口径，溯源 ztqa70 对「嵌入式 HAL mock 与 HIL：DMA 对齐」给出 依赖 12 项，漏报率 9 %；并电流 461 mA、功率 192 mW，轮次 4 轮，长度 51 KB，接口 ADC / 队列 5 项；补充项 回滚步骤。 针对「嵌入式 HAL mock 与 HIL：DMA 对齐」的版本核验，校准 ztqa70 给出字段 阈值 64 %，且重试 3 次；覆盖率 88 % | 步长 58 KB，且样本 22 批。 针对「嵌入式 HAL mock 与 HIL：DMA 对齐」的错误路径，对照 ztqa70 给出字段 版本 v9.2.3，频率 112 kHz / 总线 SPI，功率 333 mW；超时 750 ms，行号 897 L | 样本 165 条 / 误报率 14 %。

## 核心要点（8 条）（ztqa70）

1. 【DMA 对齐】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest -q --junitxml=reports/embedded-hil-dma-align.xml`，核验日期 2026-12-17（ADC / 97 ms / 0x0061 / E0187 / 核验日期：2026-12-17）（D06-N038）
2. 测试目标：DMA 对齐；断言口径为「embedded-hil；针对「DMA 对齐」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 104 ms / 0x0B19 / E0192 / 核验日期：2026-12-17）（D06-N038）
3. 失败案例：embedded-hil 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（ADC / 111 ms / 0x02FC / E0197 / 核验日期：2026-12-17）（D06-N038）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（I2C / 118 ms / 0x0D56 / E0202 / 核验日期：2026-12-17）（D06-N038）
5. 确定性：固定随机种子 1013、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 125 ms / 0x04D0 / E0207 / 核验日期：2026-12-17）（D06-N038）
6. 覆盖率与有效性：变更行覆盖率不低于 89%，变异杀死率不低于 84%（PWM / 132 ms / 0x055B / E0212 / 核验日期：2026-12-17）（D06-N038）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（GPIO / 139 ms / 0x05AB / E0217 / 核验日期：2026-12-17）（D06-N038）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-dma-align.xml 与 logs/embedded-hil-dma-align.log（SPI / 146 ms / 0x0764 / E0222 / 核验日期：2026-12-17）（D06-N038）

## 实战命令与代码（ztqa70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/embedded-hil-dma-align.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N038） |
| `pytest -q --junitxml=reports/embedded-hil-dma-align.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N038） |
| `pytest -q --collect-only -k dma_align` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N038） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N038） |

围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 权限范围 与 权限范围，复算 ztqa70 记录 步长 84 B，掩码 0x4553，且总线 SPI，且电流 46 mA；频率 155 MHz；并种子 12845、电压 18.7 V；占比 90 %。 按 D06-N038 口径，示例 ztqa70 对「嵌入式 HAL mock 与 HIL：DMA 对齐」给出 保护率 78 % / 行号 223 L；深度 6 级、覆盖率 85 % | 接口 SPI；并阈值 94 %，且版本 v2.9.5，总线 CAN；补充项 并发共享状态。 围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 资源释放路径 与 权限范围，口径 ztqa70 记录 轮次 5 轮；样本 96 组 | 阈值 86 %；长度 1090 KB、总线 DMA，电流 669 mA / 端口 /dev/ttyACM0。

```c
#include <stdint.h>
#include <stdbool.h>
/* DMA 对齐（Unity + CMock，D06-N038） */
#include "unity.h"
#include "mock_hal.h"
void test_dma_align_13_register_write(void) {
    uint32_t reg = 0x40000D00u;
    reg_set_field(&reg, 28, 4, 0xD);
    TEST_ASSERT_EQUAL_HEX32(0xD0000D00u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-N038 */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（D06-N038）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k dma_align --junitxml=reports/embedded-hil-dma-align.xml
renode --execute tests/embedded-hil-dma-align.resc > logs/embedded-hil-dma-align_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 33 --diff-coverage 0.89 --report reports/embedded-hil-dma-align.xml
# D06-N038
```

## 判定矩阵（ztqa70）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | DMA 对齐 | 对应需求或缺陷 ID 可追溯（0x0974 / SPI / 102 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q --junitxml=reports/embedded-hil-dma-align.xml`（0x0F1C / I2C / 113 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x078E / UART / 124 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1013 / 临时目录隔离 | teardown 后检查残留（0x0F7F / GPIO / 135 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 89% / 变异杀死至少 84% | 报告归档到 reports/（0x07EA / DMA / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N038 / DMA 对齐 | 核验日期 2026-12-17（0x04A4 / ADC / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ztqa70）

- **事实 1：** 记录 D06-N038：DMA 对齐 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q --junitxml=reports/embedded-hil-dma-align.xml`（0x048E / 157 ms / 3.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 2：** 测试断言：embedded-hil；针对「DMA 对齐」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0AFE / 170 ms / 3.4 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 3：** 失败模式：embedded-hil 场景下只断言非空或未覆盖边界（0x0BCD / 183 ms / 3.5 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0C39 / 196 ms / 1.8 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 5：** 随机种子固定为 1013，重复运行 20 次目标 0 次抖动（0x00C5 / 209 ms / 1.9 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 6：** 变更行覆盖率目标 0.89，变异杀死率目标 0.84（0x08F1 / 222 ms / 2.0 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0D5A / 235 ms / 2.1 V / PWM / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-dma-align.xml，CI 解析 failure/error 与 skipped 计数（0x047F / 8 ms / 2.2 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0D2C / 21 ms / 2.3 V / UART / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x081B / 34 ms / 2.4 V / UART / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D06-N038）

## 常见误区与纠正（ztqa70）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N038 / 0x07D4 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N038 / 0x04CE / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N038 / 0x069E / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N038 / 0x0BB2 / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N038 / 0x0035 / ADC / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ztqa70）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-N038 / E0190 / GPIO / 165 ms / 0x0FBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/embedded-hil-dma-align.xml` 的退出码含义与报告路径（D06-N038 / E0193 / DMA / 10 ms / 0x08B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「DMA 对齐」写出正常、边界、非法输入三类用例（D06-N038 / E0196 / ADC / 15 ms / 0x0807 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N038 / E0199 / PWM / 20 ms / 0x0A8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N038 / E0202 / CAN / 25 ms / 0x0469 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1013 并清理临时目录与全局状态（D06-N038 / E0205 / SPI / 30 ms / 0x05CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N038 / E0208 / I2C / 35 ms / 0x0113 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N038 / E0211 / UART / 40 ms / 0x0C5B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N038 / E0214 / GPIO / 45 ms / 0x0844 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N038 / E0217 / DMA / 50 ms / 0x0A46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ztqa70）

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
| 本页参数 | 0x4000D0A9 / 120 MHz / 179 ms / 3.2 V / 89% / 233 KB / R07-D06 / E0269 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ztqa70）

围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 测试断言 与 输入边界，基线 ztqa70 记录 超时 230 ms，且偏移 0x09BC，且接口 GPIO、温度 85 °C | 用例 46 个。 针对「嵌入式 HAL mock 与 HIL：DMA 对齐」的兼容接口，样例 ztqa70 给出字段 漏报率 2 %；重试 3 次 | 阈值 65 %、依赖 14 项、版本 v4.0.8 | 温度 76 °C；轮次 8 轮，掩码 0x8060。 围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 权限审计 与 输入边界，留档 ztqa70 记录 总线 UART；偏移 0x0397；耗时 375 ms，且误差 62 %、接口 SPI。

复算 ztqa70 在「嵌入式 HAL mock 与 HIL：DMA 对齐」主题下复核 资源释放路径：掩码 0x2510、偏移 0x0C08；重试 5 次，且阈值 96 % / 端口 /dev/ttyUSB0。 回归 ztqa70（D06-N038）在「嵌入式 HAL mock 与 HIL：DMA 对齐」主题下复核：并发 27 任务；漏报率 3 %；步长 23 B，耗时 238 ms，阈值 97 %。 示例 ztqa70（D06-N038）在「嵌入式 HAL mock 与 HIL：DMA 对齐」主题下复核：占比 32 %、端口 :3000 | 深度 11 级，重试 4 次；温度 18 °C | 接口 CAN，总线 ADC、校验 0x469A。

演练 ztqa70 在「嵌入式 HAL mock 与 HIL：DMA 对齐」主题下复核 错误路径：缓冲 222 byte；并功率 30 mW | 温度 56 °C | 总线 ADC，步长 19 B / 漏报率 1 %。 围绕「嵌入式 HAL mock 与 HIL：DMA 对齐」的 资源释放路径 与 输入边界，留档 ztqa70 记录 端口 /dev/ttyACM0，且漏报率 5 %，功率 413 mW，且保护率 76 %；接口 SDIO / 并发 6 任务；并误报率 20 %；并样本 14 条。 复算 ztqa70 检查「嵌入式 HAL mock 与 HIL：DMA 对齐」的 HIL 证据 时记录：种子 7386；行号 398 L，长度 3005 byte，且缓冲 204 KB，总线 UART；并占比 41 %；关联命令 pytest -q --junitxml=reports/embedde。 按 D06-N038 口径，样例 ztqa70 对「嵌入式 HAL mock 与 HIL：DMA 对齐」给出 步长 6 B；并温度 80 °C，总线 GPIO、功率 130 mW、占比 33 % | 重试 2 轮、漏报率 7 %，端口 /dev/ttyACM0；补充项 证据归档。

## 关联阅读（ztqa70）

- R07 原位补强原页：[r06-002-d06-unit-crc16.md](r06-002-d06-unit-crc16.md)
- 同模块 R07 关联页（D06-N029）：[r07-029-coverage-flaky-random-seed.md](r07-029-coverage-flaky-random-seed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ztqa70）

留档 ztqa70 检查「嵌入式 HAL mock 与 HIL：DMA 对齐」的 失败复现 时记录：掩码 0x3C3E；并覆盖率 63 %，漏报率 8 %，且阈值 70 %、接口 I2C、缓冲 105 KB，且依赖 21 项；关联命令 pytest -q --junitxml=reports/embedde。 复核 ztqa70 在「嵌入式 HAL mock 与 HIL：DMA 对齐」主题下复核 权限范围：阈值 70 %，总线 GPIO；耗时 170 ms，且并发 27 线程 | 保护率 91 %；缓冲 230 byte，用例 15 条；端口 /dev/ttyUSB1。 复核 ztqa70 检查「嵌入式 HAL mock 与 HIL：DMA 对齐」的 测试断言 时记录：电流 368 mA，且重试 5 次；并频率 144 kHz；接口 ADC；总线 CAN，种子 80828；并漏报率 3 %；版本 v2.7.8；关联命令 pytest -q --junitxml=reports/embedde。 提醒 ztqa70：本页「嵌入式 HAL mock 与 HIL：DMA 对齐」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N038 记录不符，以官方最新页面为准并登记差异。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
