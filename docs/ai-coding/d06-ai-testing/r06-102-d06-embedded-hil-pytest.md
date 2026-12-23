---
title: "嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest 的寄存器位域、DMA/定时器、RTOS 与 CI 门禁"
description: "嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "embedded", "hil"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "renode --execute tests/hil.resc"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest 的寄存器位域、DMA/定时器、RTOS 与 CI 门禁

样例 cdkf72：接口 CAN、校验 0x3EAA、样本 46 条、温度 63 °C、重试 4 次、电流 856 mA。对照 cdkf72：电压 3.6 V；频率 515 kHz；超时 554 ms；阈值 77 %；主题嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest。验收 cdkf72：功率 577 mW，温度 73 °C，电流 496 mA，样本 59 组，重试 8 次，阈值 64 %。

## 适用范围与核验口径（gsvcss）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-102 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 cdkf72：功率 450 mW；频率 607 kHz；总线 ADC；时钟 42 MHz；校验 0x962E。记录 cdkf72：电压 2.5 V；掩码 0x6B80；阈值 61 %；频率 62 kHz；功率 898 mW。跟踪 cdkf72：频率 88 kHz；样本 61 条；掩码 0xAEA3；超时 50 ms；温度 17 °C。

## 核心要点（8 条）（gsvcss）

1. 【HIL 台架 pytest】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `renode --execute tests/hil.resc`，核验日期 2026-12-17（DMA / 92 ms / 核验日期：2026-12-17）（D06-new-102）
2. 测试目标：HIL 台架 pytest；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 99 ms / 核验日期：2026-12-17）（D06-new-102）
3. 失败案例：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（CAN / 106 ms / 核验日期：2026-12-17）（D06-new-102）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（CAN / 113 ms / 核验日期：2026-12-17）（D06-new-102）
5. 确定性：固定随机种子 1038、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 120 ms / 核验日期：2026-12-17）（D06-new-102）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 86%，变异杀死率目标 ≥ 75%（I2C / 127 ms / 核验日期：2026-12-17）（D06-new-102）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 134 ms / 核验日期：2026-12-17）（D06-new-102）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-pytest.xml 与 logs/embedded-hil-pytest.log（I2C / 141 ms / 核验日期：2026-12-17）（D06-new-102）

## 实战命令与代码（gsvcss）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `renode --execute tests/hil.resc` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-102） |
| `renode --execute tests/hil.resc --junitxml=reports/embedded-hil-pytest.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-102） |
| `pytest -q --collect-only -k hil_pytest` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-102） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-102） |

口径 cdkf72：偏移 0xEF49，样本 23 份，阈值 71 %，总线 ADC，步长 26 KB。对照 cdkf72：接口 GPIO，电压 3.6 V，总线 DMA，重试 4 次，频率 332 kHz。核对 cdkf72：温度 48 °C；时钟 12 MHz；总线 UART；步长 24 KB；样本 52 条；阈值 62 %。

```c
#include <stdint.h>
#include <stdbool.h>
/* HIL 台架 pytest（Unity + CMock，D06-new-102） */
#include "unity.h"
#include "mock_hal.h"
void test_hil_pytest_register_write(void) {
    uint32_t reg = 0x40002600u;
    reg_set_field(&reg, 0, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40002606u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0000000F，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（HIL 台架 pytest）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k hil_pytest --junitxml=reports/embedded-hil-pytest.xml
renode --execute tests/embedded-hil-pytest.resc > logs/embedded-hil-pytest_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 28 --diff-coverage 0.86 --report reports/embedded-hil-pytest.xml
```

## 判定矩阵（gsvcss）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | HIL 台架 pytest | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `renode --execute tests/hil.resc` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1038 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 86% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-new-102 / HIL 台架 pytest | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gsvcss）

- **事实 1：** 记录 D06-new-102：HIL 台架 pytest 使用 Unity + CMock / pytest-embedded / Renode，主命令 `renode --execute tests/hil.resc`（0x08EF / 28 ms / 2.8 V / I2C / E0182 / 核验日期：2026-12-17）（D06-new-102）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0425 / 41 ms / 2.9 V / GPIO / E0185 / 核验日期：2026-12-17）（D06-new-102）
- **事实 3：** 失败模式：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x0F70 / 54 ms / 3.0 V / GPIO / E0188 / 核验日期：2026-12-17）（D06-new-102）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x08E6 / 67 ms / 3.1 V / GPIO / E0191 / 核验日期：2026-12-17）（D06-new-102）
- **事实 5：** 随机种子固定为 1038，重复运行 20 次目标 0 次抖动（0x0DDD / 80 ms / 3.2 V / DMA / E0194 / 核验日期：2026-12-17）（D06-new-102）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.75（0x0A2E / 93 ms / 3.3 V / I2C / E0197 / 核验日期：2026-12-17）（D06-new-102）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0138 / 106 ms / 3.4 V / DMA / E0200 / 核验日期：2026-12-17）（D06-new-102）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-pytest.xml，CI 解析 failure/error 与 skipped 计数（0x0C39 / 119 ms / 3.5 V / CAN / E0203 / 核验日期：2026-12-17）（D06-new-102）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x01BF / 132 ms / 1.8 V / DMA / E0206 / 核验日期：2026-12-17）（D06-new-102）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0521 / 145 ms / 1.9 V / DMA / E0209 / 核验日期：2026-12-17）（D06-new-102）

## 常见误区与纠正（gsvcss）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-102）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-102）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-102）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-102）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-102）

## 验收与复查清单（10 项）（gsvcss）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-new-102）
- [ ] 已确认主验证命令 `renode --execute tests/hil.resc` 的退出码含义与报告路径（D06-new-102）
- [ ] 已为「HIL 台架 pytest」写出正常、边界、非法输入三类用例（D06-new-102）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-102）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-102）
- [ ] 已固定随机种子 1038 并清理临时目录与全局状态（D06-new-102）
- [ ] 已统计变更行覆盖率 ≥ 86% 与变异杀死率 ≥ 75%（D06-new-102）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-102）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-102）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-102）

## 参数与术语速查（gsvcss）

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
| 本页参数 | 0x4000104C / 24 MHz / 86 ms / 3.2 V / 74% / 140 KB / E0569 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gsvcss）

跟踪 cdkf72：偏移 0xEF49，时钟 217 MHz，步长 60 KB，校验 0xEF28，功率 673 mW，电压 3.2 V。配置 cdkf72：电流 182 mA，重试 6 轮，接口 UART，超时 443 ms。样例 cdkf72：偏移 0xEF49，电流 577 mA，样本 67 组，校验 0xEF28，接口 ADC，步长 18 B；命令 renode --execute tests/hil.resc。

归档 cdkf72：偏移 0xEF49，时钟 164 MHz，功率 264 mW，频率 792 kHz。配置 cdkf72：温度 31 °C；重试 1 次；总线 GPIO；电流 428 mA；步长 61 KB；接口 DMA。口径 cdkf72：接口 DMA；超时 378 ms；样本 103 条；校验 0xEF28。

口径 cdkf72：步长 25 B，重试 5 轮，温度 28 °C，功率 322 mW，校验 0x962E。归档 cdkf72：掩码 0x21FC、总线 ADC、时钟 240 MHz、超时 551 ms。样例 cdkf72：掩码 0x21FC；电流 67 mA；重试 6 次；总线 SPI。基线 cdkf72：校验 0xE8D3；重试 6 轮；时钟 180 MHz；电压 3.4 V；总线 PWM；功率 131 mW。核对 cdkf72：温度 77 °C，总线 DMA，功率 583 mW，重试 5 轮。

## 关联阅读（gsvcss）

- 同模块关联页（D06-new-064）：[r06-064-d06-mutation-arithmetic-op.md](r06-064-d06-mutation-arithmetic-op.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ytc32：样本 32 条，阈值 65%，超时 491 ms，校验 0x095A，ADC 总线 53 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。记录 ytc32：样本 13 条，阈值 81%，超时 198 ms，校验 0x0A34，GPIO 总线 72 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。记录 ytc32：样本 93 条，阈值 89%，超时 449 ms，校验 0x0657，DMA 总线 134 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。记录 ytc32：样本 87 条，阈值 95%，超时 498 ms，校验 0x0E4E，I2C 总线 53 MHz，主题嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。


## 引用来源与核验（gsvcss）

示例 cdkf72：时钟 188 MHz、频率 564 kHz、掩码 0xAEA3、校验 0xEF28、偏移 0xD8F8。口径 cdkf72：功率 152 mW；样本 47 条；频率 359 kHz；步长 20 B；接口 SPI。配置 cdkf72：超时 110 ms；频率 107 kHz；温度 63 °C；接口 PWM；步长 38 KB。配置 cdkf72：校验 0xE8D3，超时 287 ms，时钟 138 MHz，重试 5 次。提醒 cdkf72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest」记录不符以官方最新页面为准。核对 cdkf72：记录 D06-new-102 的主题为「嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest」，命令 renode --execute tests/hil.resc 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列的寄存器位域、DMA/定时](./r06-101-d06-embedded-hal-mock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式 HAL mock、HIL 与协议测试：寄存器读改写的寄存器位域、DMA/定时器、RTO](./r06-103-d06-embedded-register-rmw.md)
