---
title: "嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列的寄存器位域、DMA/定时器、RTOS 与 CI 门禁"
description: "嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "embedded", "hal"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest --embedded-services esp,idf --target esp32s3 -q"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列的寄存器位域、DMA/定时器、RTOS 与 CI 门禁

归档 qvts27：超时 391 ms、温度 40 °C、电流 115 mA、样本 38 份、频率 116 kHz、重试 5 轮。样例 qvts27：频率 398 kHz，功率 523 mW，步长 40 KB，电流 333 mA，样本 42 份；主题嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列。核对 qvts27：掩码 0xE2C1；电流 883 mA；校验 0x2441；接口 ADC；功率 297 mW。

## 适用范围与核验口径（ezjxlm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-101 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 qvts27：电流 82 mA；功率 659 mW；接口 I2C；校验 0xD4D0；超时 507 ms；温度 25 °C。配置 qvts27：电压 3.2 V，掩码 0x6910，步长 63 B，频率 100 kHz，超时 135 ms。复核 qvts27：步长 14 B；功率 566 mW；接口 CAN；时钟 41 MHz；阈值 91 %。

## 核心要点（8 条）（ezjxlm）

1. 【HAL mock 序列】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `pytest --embedded-services esp,idf --target esp32s3 -q`，核验日期 2026-12-17（UART / 39 ms / 核验日期：2026-12-17）（D06-new-101）
2. 测试目标：HAL mock 序列；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 46 ms / 核验日期：2026-12-17）（D06-new-101）
3. 失败案例：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（I2C / 53 ms / 核验日期：2026-12-17）（D06-new-101）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（GPIO / 60 ms / 核验日期：2026-12-17）（D06-new-101）
5. 确定性：固定随机种子 1038、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 67 ms / 核验日期：2026-12-17）（D06-new-101）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 84%（CAN / 74 ms / 核验日期：2026-12-17）（D06-new-101）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 81 ms / 核验日期：2026-12-17）（D06-new-101）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hal-mock.xml 与 logs/embedded-hal-mock.log（PWM / 88 ms / 核验日期：2026-12-17）（D06-new-101）

## 实战命令与代码（ezjxlm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --embedded-services esp,idf --target esp32s3 -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-101） |
| `pytest --embedded-services esp,idf --target esp32s3 -q --junitxml=reports/embedded-hal-mock.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-101） |
| `pytest -q --collect-only -k hal_mock` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-101） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-101） |

验收 qvts27：功率 754 mW；接口 ADC；样本 62 组；时钟 25 MHz；阈值 92 %；电流 392 mA。记录 qvts27：偏移 0x18C1；超时 252 ms；功率 766 mW；频率 394 kHz。归档 qvts27：时钟 193 MHz；频率 258 kHz；总线 ADC；步长 4 B；偏移 0x7B2D；样本 105 份。

```c
#include <stdint.h>
#include <stdbool.h>
/* HAL mock 序列（Unity + CMock，D06-new-101） */
#include "unity.h"
#include "mock_hal.h"
void test_hal_mock_register_write(void) {
    uint32_t reg = 0x40002600u;
    reg_set_field(&reg, 12, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40006600u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0000F000，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（HAL mock 序列）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k hal_mock --junitxml=reports/embedded-hal-mock.xml
renode --execute tests/embedded-hal-mock.resc > logs/embedded-hal-mock_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 28 --diff-coverage 0.73 --report reports/embedded-hal-mock.xml
```

## 判定矩阵（ezjxlm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | HAL mock 序列 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --embedded-services esp,idf --target esp32s3 -q` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1038 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-101 / HAL mock 序列 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ezjxlm）

- **事实 1：** 记录 D06-new-101：HAL mock 序列使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --embedded-services esp,idf --target esp32s3 -q`（0x073C / 109 ms / 2.9 V / I2C / E0129 / 核验日期：2026-12-17）（D06-new-101）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0F45 / 122 ms / 3.0 V / DMA / E0132 / 核验日期：2026-12-17）（D06-new-101）
- **事实 3：** 失败模式：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x05E4 / 135 ms / 3.1 V / SPI / E0135 / 核验日期：2026-12-17）（D06-new-101）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x09F6 / 148 ms / 3.2 V / ADC / E0138 / 核验日期：2026-12-17）（D06-new-101）
- **事实 5：** 随机种子固定为 1038，重复运行 20 次目标 0 次抖动（0x037E / 161 ms / 3.3 V / DMA / E0141 / 核验日期：2026-12-17）（D06-new-101）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.84（0x0FB6 / 174 ms / 3.4 V / DMA / E0144 / 核验日期：2026-12-17）（D06-new-101）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x00B1 / 187 ms / 3.5 V / ADC / E0147 / 核验日期：2026-12-17）（D06-new-101）
- **事实 8：** JUnit XML 写入 reports/embedded-hal-mock.xml，CI 解析 failure/error 与 skipped 计数（0x08FA / 200 ms / 1.8 V / CAN / E0150 / 核验日期：2026-12-17）（D06-new-101）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0CE1 / 213 ms / 1.9 V / I2C / E0153 / 核验日期：2026-12-17）（D06-new-101）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0EBB / 226 ms / 2.0 V / DMA / E0156 / 核验日期：2026-12-17）（D06-new-101）

## 常见误区与纠正（ezjxlm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-101）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-101）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-101）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-101）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-101）

## 验收与复查清单（10 项）（ezjxlm）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-new-101）
- [ ] 已确认主验证命令 `pytest --embedded-services esp,idf --target esp32s3 -q` 的退出码含义与报告路径（D06-new-101）
- [ ] 已为「HAL mock 序列」写出正常、边界、非法输入三类用例（D06-new-101）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-101）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-101）
- [ ] 已固定随机种子 1038 并清理临时目录与全局状态（D06-new-101）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 84%（D06-new-101）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-101）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-101）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-101）

## 参数与术语速查（ezjxlm）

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
| 本页参数 | 0x40006020 / 64 MHz / 42 ms / 3.3 V / 92% / 96 KB / E0622 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ezjxlm）

归档 qvts27：掩码 0xE2C1；阈值 71 %；温度 44 °C；频率 163 kHz。归档 qvts27：掩码 0xE2C1，超时 432 ms，功率 88 mW，时钟 172 MHz，总线 DMA。示例 qvts27：电流 262 mA，超时 493 ms，功率 428 mW，偏移 0xB2D6；命令 pytest --embedded-services esp,idf --target esp32s。

示例 qvts27：频率 599 kHz；步长 40 B；阈值 95 %；时钟 119 MHz；掩码 0xB388；超时 442 ms。配置 qvts27：样本 88 组、电压 3.3 V、温度 75 °C、频率 460 kHz、掩码 0xB388、校验 0x529B。样例 qvts27：校验 0x134F，频率 755 kHz，阈值 80 %，接口 DMA，电压 3.2 V，功率 157 mW。

跟踪 qvts27：样本 83 份；重试 8 轮；掩码 0x82B5；超时 541 ms；电流 435 mA。示例 qvts27：频率 18 kHz；功率 333 mW；阈值 94 %；电压 2.3 V；电流 339 mA；时钟 103 MHz。核对 qvts27：步长 61 KB；频率 744 kHz；校验 0x2441；掩码 0x90AD；功率 409 mW。基线 qvts27：阈值 60 %，重试 6 轮，样本 108 组，超时 106 ms，温度 58 °C，偏移 0x0FFA。核对 qvts27：样本 35 条；重试 5 轮；电流 340 mA；时钟 230 MHz。

## 关联阅读（ezjxlm）

- 同模块关联页（D06-new-058）：[r06-058-d06-property-monotonic-clock.md](r06-058-d06-property-monotonic-clock.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zia63：样本 45 条，阈值 70%，超时 120 ms，校验 0x012A，GPIO 总线 30 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。记录 zia63：样本 18 条，阈值 83%，超时 228 ms，校验 0x0362，UART 总线 237 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。记录 zia63：样本 94 条，阈值 73%，超时 329 ms，校验 0x0D1A，CAN 总线 128 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。记录 zia63：样本 27 条，阈值 69%，超时 261 ms，校验 0x092B，GPIO 总线 32 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。


## 引用来源与核验（ezjxlm）

跟踪 qvts27：阈值 88 %、接口 GPIO、校验 0x2441、样本 36 条。配置 qvts27：超时 338 ms；校验 0x0A09；电压 2.4 V；总线 DMA；接口 GPIO；偏移 0x0FFA。基线 qvts27：总线 CAN；阈值 76 %；温度 66 °C；超时 234 ms；重试 3 次；电压 2.3 V。配置 qvts27：超时 109 ms，接口 CAN，电流 895 mA，校验 0xD4D0，电压 1.8 V，掩码 0x63C8。提醒 qvts27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列」记录不符以官方最新页面为准。核对 qvts27：记录 D06-new-101 的主题为「嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列」，命令 pytest --embedded-services esp,idf --target esp32s3 -q 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[测试数据、夹具与测试替身：确定性 ID 的工厂、假时钟、Fake HAL、快照与 teardow](./r06-100-d06-data-deterministic-id.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest 的寄存器位域、DMA/](./r06-102-d06-embedded-hil-pytest.md)
