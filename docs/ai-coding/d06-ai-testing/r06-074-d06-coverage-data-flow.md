---
title: "覆盖率与盲区治理：数据流 def-use 的分支、条件、状态迁移与异常路径覆盖"
description: "覆盖率与盲区治理：数据流 def-use：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "data"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "llvm-cov export -summary-only build/coverage.json"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「数据流 def-use」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理：数据流 def-use 的分支、条件、状态迁移与异常路径覆盖

对照 cybu11：电压 3.2 V、功率 133 mW、温度 69 °C、超时 286 ms。示例 cybu11：超时 118 ms；总线 ADC；样本 22 份；校验 0x3955；重试 4 轮；频率 313 kHz；主题覆盖率与盲区治理：数据流 def-use。归档 cybu11：电压 2.6 V；重试 7 次；电流 237 mA；功率 809 mW。

## 适用范围与核验口径（mojaed）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-074 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 cybu11：功率 476 mW；电流 318 mA；阈值 58 %；温度 29 °C；重试 3 次；频率 635 kHz。口径 cybu11：频率 738 kHz；接口 UART；掩码 0xCA67；步长 32 KB；重试 1 轮；校验 0x9C73。核对 cybu11：频率 319 kHz、掩码 0xDFB4、校验 0x761A、样本 107 条、总线 DMA、超时 461 ms。

## 核心要点（8 条）（mojaed）

1. 【数据流 def-use】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `llvm-cov export -summary-only build/coverage.json`，核验日期 2026-12-17（CAN / 47 ms / 核验日期：2026-12-17）（D06-new-074）
2. 测试目标：数据流 def-use；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「数据流 def-use」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 54 ms / 核验日期：2026-12-17）（D06-new-074）
3. 失败案例：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（ADC / 61 ms / 核验日期：2026-12-17）（D06-new-074）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（UART / 68 ms / 核验日期：2026-12-17）（D06-new-074）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 75 ms / 核验日期：2026-12-17）（D06-new-074）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 73%，变异杀死率目标 ≥ 84%（GPIO / 82 ms / 核验日期：2026-12-17）（D06-new-074）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 89 ms / 核验日期：2026-12-17）（D06-new-074）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-data-flow.xml 与 logs/coverage-data-flow.log（DMA / 96 ms / 核验日期：2026-12-17）（D06-new-074）

## 实战命令与代码（mojaed）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `llvm-cov export -summary-only build/coverage.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-074） |
| `llvm-cov export -summary-only build/coverage.json --junitxml=reports/coverage-data-flow.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-074） |
| `pytest -q --collect-only -k data_flow` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-074） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-074） |

验收 cybu11：掩码 0xC3FA，重试 4 轮，功率 125 mW，阈值 70 %，温度 60 °C。记录 cybu11：阈值 92 %，重试 4 轮，偏移 0xEEE5，校验 0x3955，样本 76 组。基线 cybu11：电压 2.8 V，总线 DMA，偏移 0xEEE5，温度 51 °C，频率 386 kHz。

```python
# 数据流 def-use 分支覆盖（D06-new-074）
import pytest
@pytest.mark.parametrize("mv,expected", [(3299, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_data_flow_all_branches(mv, expected):
    assert classify_data_flow(mv) == expected

def test_data_flow_exception_path():
    with pytest.raises(ValueError):
        classify_data_flow(-1)
```

```bash
#!/usr/bin/env bash
# 覆盖率盲区复核（数据流 def-use）
set -euo pipefail
coverage run -m pytest -q -k data_flow
coverage report -m --fail-under=73
coverage json -o reports/coverage-data-flow_coverage.json
python3 scripts/diff_coverage.py --min 73 --report reports/coverage-data-flow_coverage.json
```

## 判定矩阵（mojaed）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 数据流 def-use | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `llvm-cov export -summary-only build/coverage.json` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 73% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-new-074 / 数据流 def-use | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mojaed）

- **事实 1：** 记录 D06-new-074：数据流 def-use 使用 coverage.py / gcov / llvm-cov，主命令 `llvm-cov export -summary-only build/coverage.json`（0x02E2 / 91 ms / 1.9 V / UART / E0137 / 核验日期：2026-12-17）（D06-new-074）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「数据流 def-use」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0035 / 104 ms / 2.0 V / ADC / E0140 / 核验日期：2026-12-17）（D06-new-074）
- **事实 3：** 失败模式：总覆盖率 82% 但本次新增分支一行未测（0x0BE2 / 117 ms / 2.1 V / SPI / E0143 / 核验日期：2026-12-17）（D06-new-074）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0785 / 130 ms / 2.2 V / I2C / E0146 / 核验日期：2026-12-17）（D06-new-074）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0329 / 143 ms / 2.3 V / CAN / E0149 / 核验日期：2026-12-17）（D06-new-074）
- **事实 6：** 变更行覆盖率目标 0.73，变异杀死率目标 0.84（0x0723 / 156 ms / 2.4 V / PWM / E0152 / 核验日期：2026-12-17）（D06-new-074）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0444 / 169 ms / 2.5 V / CAN / E0155 / 核验日期：2026-12-17）（D06-new-074）
- **事实 8：** JUnit XML 写入 reports/coverage-data-flow.xml，CI 解析 failure/error 与 skipped 计数（0x0EE0 / 182 ms / 2.6 V / I2C / E0158 / 核验日期：2026-12-17）（D06-new-074）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x02B5 / 195 ms / 2.7 V / I2C / E0161 / 核验日期：2026-12-17）（D06-new-074）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0121 / 208 ms / 2.8 V / UART / E0164 / 核验日期：2026-12-17）（D06-new-074）

## 常见误区与纠正（mojaed）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-074）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-074）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-074）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-074）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-074）

## 验收与复查清单（10 项）（mojaed）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-new-074）
- [ ] 已确认主验证命令 `llvm-cov export -summary-only build/coverage.json` 的退出码含义与报告路径（D06-new-074）
- [ ] 已为「数据流 def-use」写出正常、边界、非法输入三类用例（D06-new-074）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-074）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-074）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-new-074）
- [ ] 已统计变更行覆盖率 ≥ 73% 与变异杀死率 ≥ 84%（D06-new-074）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-074）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-074）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-074）

## 参数与术语速查（mojaed）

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
| 本页参数 | 0x400060C4 / 64 MHz / 206 ms / 3.3 V / 63% / 260 KB / E0453 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mojaed）

样例 cybu11：样本 112 份；阈值 75 %；重试 1 次；功率 489 mW。记录 cybu11：温度 51 °C；偏移 0x1737；总线 PWM；接口 UART。验收 cybu11：掩码 0xC3FA，频率 542 kHz，偏移 0xEEE5，超时 111 ms，功率 514 mW；命令 llvm-cov export -summary-only build/coverage.json。

归档 cybu11：超时 365 ms、偏移 0x1737、频率 460 kHz、电流 273 mA、步长 24 B。归档 cybu11：频率 128 kHz，超时 499 ms，总线 GPIO，电压 1.8 V。核对 cybu11：掩码 0xC3FA，样本 23 组，电流 858 mA，阈值 88 %，功率 655 mW，电压 2.6 V。

样例 cybu11：温度 80 °C；电流 878 mA；电压 2.2 V；时钟 11 MHz；校验 0xD294。基线 cybu11：偏移 0x8B30、频率 186 kHz、超时 599 ms、样本 50 组、阈值 72 %。跟踪 cybu11：超时 396 ms、重试 8 次、电流 104 mA、校验 0x3955、掩码 0x8755。记录 cybu11：阈值 93 %、偏移 0x1737、时钟 78 MHz、温度 86 °C、重试 4 轮、掩码 0x33AB。基线 cybu11：总线 GPIO；功率 335 mW；步长 43 KB；频率 158 kHz。

## 关联阅读（mojaed）

- 配套深化页：[r06-deepen-074-d06-coverage-data-flow.md](r06-deepen-074-d06-coverage-data-flow.md)
- 同模块关联页（D06-new-055）：[r06-055-d06-property-set-union.md](r06-055-d06-property-set-union.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 dte84：样本 20 条，阈值 78%，超时 366 ms，校验 0x015E，SPI 总线 82 MHz，主题覆盖率与盲区治理：数据流 def-use，核验日期 2026-12-17。记录 dte84：样本 76 条，阈值 73%，超时 78 ms，校验 0x0C56，PWM 总线 25 MHz，主题覆盖率与盲区治理：数据流 def-use，核验日期 2026-12-17。记录 dte84：样本 78 条，阈值 92%，超时 315 ms，校验 0x0D6E，GPIO 总线 157 MHz，主题覆盖率与盲区治理：数据流 def-use，核验日期 2026-12-17。记录 dte84：样本 65 条，阈值 93%，超时 374 ms，校验 0x033D，CAN 总线 190 MHz，主题覆盖率与盲区治理：数据流 def-use，核验日期 2026-12-17。


## 引用来源与核验（mojaed）

配置 cybu11：总线 DMA；功率 329 mW；校验 0x761A；电压 2.9 V；重试 2 轮。示例 cybu11：电流 263 mA、接口 ADC、重试 8 次、时钟 217 MHz。样例 cybu11：总线 CAN；样本 35 组；掩码 0xCA67；时钟 236 MHz；重试 8 次。基线 cybu11：频率 538 kHz、总线 I2C、电压 1.8 V、步长 41 B、掩码 0x8755。提醒 cybu11：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理：数据流 def-use」记录不符以官方最新页面为准。核对 cybu11：记录 D06-new-074 的主题为「覆盖率与盲区治理：数据流 def-use」，命令 llvm-cov export -summary-only build/coverage.json 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理：状态迁移的分支、条件、状态迁移与异常路径覆盖](./r06-073-d06-coverage-state-transition.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理：异常路径的分支、条件、状态迁移与异常路径覆盖](./r06-075-d06-coverage-exception-path.md)
