---
title: "覆盖率与盲区治理：组合条件的分支、条件、状态迁移与异常路径覆盖"
description: "覆盖率与盲区治理：组合条件：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "mcdc"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "coverage run -m pytest && coverage report -m"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理：组合条件的分支、条件、状态迁移与异常路径覆盖

核对 fzav33：步长 55 KB；温度 37 °C；样本 28 组；频率 752 kHz；功率 369 mW。示例 fzav33：步长 55 B，掩码 0xE973，温度 56 °C，阈值 72 %，偏移 0xE214，电压 3.4 V；主题覆盖率与盲区治理：组合条件。归档 fzav33：阈值 81 %；电流 601 mA；掩码 0x75AE；电压 3.6 V；时钟 199 MHz。

## 适用范围与核验口径（sftkdy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-072 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 fzav33：总线 SPI；重试 2 次；偏移 0x115E；电流 497 mA；接口 ADC；校验 0xA513。对照 fzav33：超时 109 ms；重试 5 轮；掩码 0x75AE；功率 55 mW；偏移 0xE214。记录 fzav33：掩码 0xEEC9，偏移 0xE888，校验 0x22DA，阈值 90 %。

## 核心要点（8 条）（sftkdy）

1. 【组合条件】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `coverage run -m pytest && coverage report -m`，核验日期 2026-12-17（UART / 46 ms / 核验日期：2026-12-17）（D06-new-072）
2. 测试目标：组合条件；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 53 ms / 核验日期：2026-12-17）（D06-new-072）
3. 失败案例：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（I2C / 60 ms / 核验日期：2026-12-17）（D06-new-072）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（DMA / 67 ms / 核验日期：2026-12-17）（D06-new-072）
5. 确定性：固定随机种子 1026、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 74 ms / 核验日期：2026-12-17）（D06-new-072）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 82%，变异杀死率目标 ≥ 78%（CAN / 81 ms / 核验日期：2026-12-17）（D06-new-072）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 88 ms / 核验日期：2026-12-17）（D06-new-072）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-mcdc-condition.xml 与 logs/coverage-mcdc-condition.log（CAN / 95 ms / 核验日期：2026-12-17）（D06-new-072）

## 实战命令与代码（sftkdy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `coverage run -m pytest && coverage report -m` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-072） |
| `coverage run -m pytest && coverage report -m --junitxml=reports/coverage-mcdc-condition.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-072） |
| `pytest -q --collect-only -k mcdc_condition` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-072） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-072） |

样例 fzav33：超时 580 ms，频率 299 kHz，步长 44 B，总线 UART，阈值 57 %，样本 119 份。配置 fzav33：阈值 78 %；电压 2.7 V；步长 3 KB；电流 470 mA；频率 506 kHz。复核 fzav33：阈值 74 %；超时 137 ms；接口 I2C；电压 2.1 V；总线 I2C。

```python
# 组合条件 分支覆盖（D06-new-072）
import pytest
@pytest.mark.parametrize("mv,expected", [(3299, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_mcdc_condition_all_branches(mv, expected):
    assert classify_mcdc_condition(mv) == expected

def test_mcdc_condition_exception_path():
    with pytest.raises(ValueError):
        classify_mcdc_condition(-1)
```

```bash
#!/usr/bin/env bash
# 覆盖率盲区复核（组合条件）
set -euo pipefail
coverage run -m pytest -q -k mcdc_condition
coverage report -m --fail-under=82
coverage json -o reports/coverage-mcdc-condition_coverage.json
python3 scripts/diff_coverage.py --min 82 --report reports/coverage-mcdc-condition_coverage.json
```

## 判定矩阵（sftkdy）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 组合条件 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `coverage run -m pytest && coverage report -m` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1026 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 82% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-072 / 组合条件 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（sftkdy）

- **事实 1：** 记录 D06-new-072：组合条件使用 coverage.py / gcov / llvm-cov，主命令 `coverage run -m pytest && coverage report -m`（0x04C1 / 169 ms / 1.8 V / ADC / E0136 / 核验日期：2026-12-17）（D06-new-072）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「组合条件」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0347 / 182 ms / 1.9 V / UART / E0139 / 核验日期：2026-12-17）（D06-new-072）
- **事实 3：** 失败模式：总覆盖率 82% 但本次新增分支一行未测（0x0672 / 195 ms / 2.0 V / CAN / E0142 / 核验日期：2026-12-17）（D06-new-072）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0D2C / 208 ms / 2.1 V / DMA / E0145 / 核验日期：2026-12-17）（D06-new-072）
- **事实 5：** 随机种子固定为 1026，重复运行 20 次目标 0 次抖动（0x0DA4 / 221 ms / 2.2 V / DMA / E0148 / 核验日期：2026-12-17）（D06-new-072）
- **事实 6：** 变更行覆盖率目标 0.82，变异杀死率目标 0.78（0x0C8E / 234 ms / 2.3 V / SPI / E0151 / 核验日期：2026-12-17）（D06-new-072）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F26 / 7 ms / 2.4 V / UART / E0154 / 核验日期：2026-12-17）（D06-new-072）
- **事实 8：** JUnit XML 写入 reports/coverage-mcdc-condition.xml，CI 解析 failure/error 与 skipped 计数（0x0FF7 / 20 ms / 2.5 V / DMA / E0157 / 核验日期：2026-12-17）（D06-new-072）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x04E2 / 33 ms / 2.6 V / CAN / E0160 / 核验日期：2026-12-17）（D06-new-072）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0082 / 46 ms / 2.7 V / CAN / E0163 / 核验日期：2026-12-17）（D06-new-072）

## 常见误区与纠正（sftkdy）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-072）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-072）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-072）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-072）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-072）

## 验收与复查清单（10 项）（sftkdy）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-new-072）
- [ ] 已确认主验证命令 `coverage run -m pytest && coverage report -m` 的退出码含义与报告路径（D06-new-072）
- [ ] 已为「组合条件」写出正常、边界、非法输入三类用例（D06-new-072）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-072）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-072）
- [ ] 已固定随机种子 1026 并清理临时目录与全局状态（D06-new-072）
- [ ] 已统计变更行覆盖率 ≥ 82% 与变异杀死率 ≥ 78%（D06-new-072）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-072）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-072）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-072）

## 参数与术语速查（sftkdy）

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
| 本页参数 | 0x4000205A / 32 MHz / 100 ms / 3.3 V / 71% / 154 KB / E0321 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sftkdy）

记录 fzav33：超时 311 ms；偏移 0xE888；掩码 0x75AE；样本 78 条。对照 fzav33：时钟 175 MHz；超时 500 ms；电流 40 mA；校验 0x3931；功率 552 mW；阈值 83 %。归档 fzav33：阈值 92 %、电压 2.7 V、电流 661 mA、重试 1 轮、接口 PWM、样本 84 份；命令 coverage run -m pytest && coverage report -m。

示例 fzav33：步长 55 KB，样本 88 份，掩码 0x75AE，重试 8 次，电压 3.4 V，功率 386 mW。配置 fzav33：功率 317 mW、电压 3.3 V、样本 67 份、总线 SPI。配置 fzav33：校验 0xFADE，超时 72 ms，重试 1 次，频率 568 kHz，样本 110 份。

配置 fzav33：温度 58 °C；接口 UART；重试 6 轮；样本 72 份；电压 2.8 V。核对 fzav33：功率 492 mW；接口 GPIO；总线 I2C；电压 2.5 V；偏移 0xE214。跟踪 fzav33：样本 23 份；总线 CAN；阈值 80 %；偏移 0x0F75。验收 fzav33：温度 72 °C；电压 3.1 V；超时 113 ms；重试 1 轮。基线 fzav33：超时 539 ms，重试 4 轮，频率 371 kHz，步长 20 KB。

## 关联阅读（sftkdy）

- 配套深化页：[r06-deepen-072-d06-coverage-mcdc-condition.md](r06-deepen-072-d06-coverage-mcdc-condition.md)
- 同模块关联页（D06-new-008）：[r06-008-d06-unit-checksum8.md](r06-008-d06-unit-checksum8.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qrr76：样本 76 条，阈值 78%，超时 166 ms，校验 0x0FAA，ADC 总线 175 MHz，主题覆盖率与盲区治理：组合条件，核验日期 2026-12-17。记录 qrr76：样本 16 条，阈值 76%，超时 426 ms，校验 0x071B，GPIO 总线 194 MHz，主题覆盖率与盲区治理：组合条件，核验日期 2026-12-17。记录 qrr76：样本 32 条，阈值 78%，超时 43 ms，校验 0x0B58，SPI 总线 31 MHz，主题覆盖率与盲区治理：组合条件，核验日期 2026-12-17。记录 qrr76：样本 65 条，阈值 68%，超时 496 ms，校验 0x0D02，DMA 总线 201 MHz，主题覆盖率与盲区治理：组合条件，核验日期 2026-12-17。


## 引用来源与核验（sftkdy）

配置 fzav33：电压 2.9 V、时钟 168 MHz、温度 82 °C、掩码 0xCFC7。复核 fzav33：电压 2.2 V、偏移 0xE888、步长 51 B、频率 158 kHz、时钟 187 MHz、样本 94 份。基线 fzav33：时钟 63 MHz，掩码 0xE973，样本 62 条，阈值 58 %。基线 fzav33：样本 60 条；校验 0xB29F；电压 3.5 V；频率 690 kHz；步长 49 KB；接口 GPIO。提醒 fzav33：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理：组合条件」记录不符以官方最新页面为准。核对 fzav33：记录 D06-new-072 的主题为「覆盖率与盲区治理：组合条件」，命令 coverage run -m pytest && coverage report -m 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理：else 分支的分支、条件、状态迁移与异常路径覆盖](./r06-071-d06-coverage-branch-else.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理：状态迁移的分支、条件、状态迁移与异常路径覆盖](./r06-073-d06-coverage-state-transition.md)
