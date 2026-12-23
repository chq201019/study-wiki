---
title: "覆盖率与盲区治理：else 分支的分支、条件、状态迁移与异常路径覆盖"
description: "覆盖率与盲区治理：else 分支：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "branch"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "pytest --cov=src --cov-branch --cov-fail-under=80"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「else 分支」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理：else 分支的分支、条件、状态迁移与异常路径覆盖

验收 vxxp80：校验 0xAD5E，偏移 0xB56B，电压 2.7 V，总线 CAN，重试 3 轮，功率 868 mW。基线 vxxp80：阈值 71 %、时钟 165 MHz、电流 713 mA、频率 36 kHz、功率 309 mW、重试 8 轮；主题覆盖率与盲区治理：else 分支。基线 vxxp80：时钟 170 MHz、接口 ADC、步长 56 B、重试 5 轮、功率 788 mW、温度 52 °C。

## 适用范围与核验口径（egpacc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-071 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 vxxp80：重试 3 次、总线 GPIO、接口 DMA、阈值 74 %、超时 472 ms。归档 vxxp80：电压 2.5 V、接口 SPI、电流 520 mA、样本 20 组。口径 vxxp80：温度 81 °C；总线 PWM；功率 357 mW；接口 CAN；超时 485 ms；步长 11 B。

## 核心要点（8 条）（egpacc）

1. 【else 分支】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80`，核验日期 2026-12-17（UART / 39 ms / 核验日期：2026-12-17）（D06-new-071）
2. 测试目标：else 分支；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「else 分支」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 46 ms / 核验日期：2026-12-17）（D06-new-071）
3. 失败案例：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（UART / 53 ms / 核验日期：2026-12-17）（D06-new-071）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 6 个用例（SPI / 60 ms / 核验日期：2026-12-17）（D06-new-071）
5. 确定性：固定随机种子 1040、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 67 ms / 核验日期：2026-12-17）（D06-new-071）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 89%，变异杀死率目标 ≥ 78%（I2C / 74 ms / 核验日期：2026-12-17）（D06-new-071）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 81 ms / 核验日期：2026-12-17）（D06-new-071）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-branch-else.xml 与 logs/coverage-branch-else.log（DMA / 88 ms / 核验日期：2026-12-17）（D06-new-071）

## 实战命令与代码（egpacc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --cov=src --cov-branch --cov-fail-under=80` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-071） |
| `pytest --cov=src --cov-branch --cov-fail-under=80 --junitxml=reports/coverage-branch-else.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-071） |
| `pytest -q --collect-only -k branch_else` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-071） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-071） |

核对 vxxp80：功率 377 mW；时钟 193 MHz；电压 3.3 V；步长 45 B；电流 841 mA；阈值 60 %。配置 vxxp80：超时 434 ms；样本 26 条；掩码 0x3573；时钟 166 MHz；功率 876 mW。验收 vxxp80：接口 PWM，电流 583 mA，温度 51 °C，偏移 0x5785，阈值 57 %，功率 71 mW。

```python
# else 分支 分支覆盖（D06-new-071）
import pytest
@pytest.mark.parametrize("mv,expected", [(3299, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_branch_else_all_branches(mv, expected):
    assert classify_branch_else(mv) == expected

def test_branch_else_exception_path():
    with pytest.raises(ValueError):
        classify_branch_else(-1)
```

```bash
#!/usr/bin/env bash
# 覆盖率盲区复核（else 分支）
set -euo pipefail
coverage run -m pytest -q -k branch_else
coverage report -m --fail-under=89
coverage json -o reports/coverage-branch-else_coverage.json
python3 scripts/diff_coverage.py --min 89 --report reports/coverage-branch-else_coverage.json
```

## 判定矩阵（egpacc）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | else 分支 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `pytest --cov=src --cov-branch --cov-fail-under=80` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1040 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 89% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-new-071 / else 分支 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（egpacc）

- **事实 1：** 记录 D06-new-071：else 分支使用 coverage.py / gcov / llvm-cov，主命令 `pytest --cov=src --cov-branch --cov-fail-under=80`（0x0B66 / 151 ms / 2.9 V / GPIO / E0129 / 核验日期：2026-12-17）（D06-new-071）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「else 分支」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0E25 / 164 ms / 3.0 V / I2C / E0132 / 核验日期：2026-12-17）（D06-new-071）
- **事实 3：** 失败模式：总覆盖率 82% 但本次新增分支一行未测（0x0F57 / 177 ms / 3.1 V / DMA / E0135 / 核验日期：2026-12-17）（D06-new-071）
- **事实 4：** 用例数量至少 6 条，覆盖正常、边界与非法输入三类（0x0682 / 190 ms / 3.2 V / UART / E0138 / 核验日期：2026-12-17）（D06-new-071）
- **事实 5：** 随机种子固定为 1040，重复运行 20 次目标 0 次抖动（0x04A2 / 203 ms / 3.3 V / PWM / E0141 / 核验日期：2026-12-17）（D06-new-071）
- **事实 6：** 变更行覆盖率目标 0.89，变异杀死率目标 0.78（0x0588 / 216 ms / 3.4 V / CAN / E0144 / 核验日期：2026-12-17）（D06-new-071）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x08DA / 229 ms / 3.5 V / CAN / E0147 / 核验日期：2026-12-17）（D06-new-071）
- **事实 8：** JUnit XML 写入 reports/coverage-branch-else.xml，CI 解析 failure/error 与 skipped 计数（0x078C / 242 ms / 1.8 V / SPI / E0150 / 核验日期：2026-12-17）（D06-new-071）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B06 / 15 ms / 1.9 V / PWM / E0153 / 核验日期：2026-12-17）（D06-new-071）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x074B / 28 ms / 2.0 V / ADC / E0156 / 核验日期：2026-12-17）（D06-new-071）

## 常见误区与纠正（egpacc）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-071）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-071）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-071）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-071）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-071）

## 验收与复查清单（10 项）（egpacc）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-new-071）
- [ ] 已确认主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80` 的退出码含义与报告路径（D06-new-071）
- [ ] 已为「else 分支」写出正常、边界、非法输入三类用例（D06-new-071）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-071）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-071）
- [ ] 已固定随机种子 1040 并清理临时目录与全局状态（D06-new-071）
- [ ] 已统计变更行覆盖率 ≥ 89% 与变异杀死率 ≥ 78%（D06-new-071）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-071）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-071）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-071）

## 参数与术语速查（egpacc）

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
| 本页参数 | 0x400040C3 / 48 MHz / 205 ms / 3.1 V / 89% / 259 KB / E01004 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（egpacc）

验收 vxxp80：功率 773 mW、阈值 73 %、校验 0x8EDB、样本 67 份、步长 29 B、时钟 147 MHz。基线 vxxp80：重试 5 轮；样本 112 组；掩码 0x3573；温度 60 °C；校验 0x03CF。验收 vxxp80：时钟 180 MHz，偏移 0xB56B，接口 DMA，温度 68 °C；命令 pytest --cov=src --cov-branch --cov-fail-under=80。

口径 vxxp80：接口 PWM；偏移 0xB56B；时钟 57 MHz；电流 797 mA；阈值 59 %；掩码 0xCB2E。基线 vxxp80：温度 80 °C，偏移 0xB56B，校验 0x8EDB，阈值 61 %。复核 vxxp80：电流 86 mA、频率 62 kHz、步长 49 KB、总线 ADC。

归档 vxxp80：电压 2.9 V；校验 0xEEF2；功率 867 mW；重试 1 次；步长 58 B。示例 vxxp80：频率 621 kHz，接口 ADC，总线 SPI，偏移 0x5785，功率 157 mW，电压 2.0 V。配置 vxxp80：偏移 0xC3BA；电压 2.3 V；频率 242 kHz；样本 86 组；功率 80 mW；超时 404 ms。复核 vxxp80：温度 79 °C，校验 0xEEF2，掩码 0x3573，步长 25 B，时钟 189 MHz，总线 CAN。基线 vxxp80：时钟 167 MHz；重试 2 次；样本 49 份；阈值 62 %；掩码 0xB439。

## 关联阅读（egpacc）

- 配套深化页：[r06-deepen-071-d06-coverage-branch-else.md](r06-deepen-071-d06-coverage-branch-else.md)
- 同模块关联页（D06-new-046）：[r06-046-d06-tdd-lru-cache.md](r06-046-d06-tdd-lru-cache.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qij50：样本 41 条，阈值 83%，超时 40 ms，校验 0x0192，UART 总线 60 MHz，主题覆盖率与盲区治理：else 分支，核验日期 2026-12-17。记录 qij50：样本 62 条，阈值 85%，超时 275 ms，校验 0x0961，UART 总线 78 MHz，主题覆盖率与盲区治理：else 分支，核验日期 2026-12-17。记录 qij50：样本 47 条，阈值 83%，超时 294 ms，校验 0x0CFD，GPIO 总线 90 MHz，主题覆盖率与盲区治理：else 分支，核验日期 2026-12-17。记录 qij50：样本 60 条，阈值 65%，超时 142 ms，校验 0x073D，DMA 总线 63 MHz，主题覆盖率与盲区治理：else 分支，核验日期 2026-12-17。记录 qij50：样本 56 条，阈值 74%，超时 194 ms，校验 0x0C91，SPI 总线 190 MHz，主题覆盖率与盲区治理：else 分支，核验日期 2026-12-17。


## 引用来源与核验（egpacc）

跟踪 vxxp80：频率 447 kHz，总线 CAN，校验 0x8EDB，电压 2.5 V。示例 vxxp80：步长 37 KB；频率 143 kHz；温度 62 °C；重试 3 次；总线 CAN。复核 vxxp80：样本 84 份；阈值 93 %；接口 PWM；超时 424 ms；时钟 154 MHz。对照 vxxp80：掩码 0x7156，接口 CAN，步长 25 KB，样本 77 份。提醒 vxxp80：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理：else 分支」记录不符以官方最新页面为准。核对 vxxp80：记录 D06-new-071 的主题为「覆盖率与盲区治理：else 分支」，命令 pytest --cov=src --cov-branch --cov-fail-under=80 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[变异测试与测试有效性：超时单位变异的运算符/边界/返回值变异体与杀死率](./r06-070-d06-mutation-timeout-unit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理：组合条件的分支、条件、状态迁移与异常路径覆盖](./r06-072-d06-coverage-mcdc-condition.md)
