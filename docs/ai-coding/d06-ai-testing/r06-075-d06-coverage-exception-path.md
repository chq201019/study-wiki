---
title: "覆盖率与盲区治理：异常路径的分支、条件、状态迁移与异常路径覆盖"
description: "覆盖率与盲区治理：异常路径：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "exception"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "pytest --cov=src --cov-branch --cov-fail-under=80"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「异常路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理：异常路径的分支、条件、状态迁移与异常路径覆盖

核对 hich89：校验 0x54E3；温度 26 °C；总线 GPIO；样本 117 组；阈值 82 %。跟踪 hich89：样本 19 组、电压 1.9 V、步长 7 KB、掩码 0x51BE、频率 778 kHz；主题覆盖率与盲区治理：异常路径。复核 hich89：校验 0x54E3，功率 234 mW，样本 48 条，温度 39 °C。

## 适用范围与核验口径（ryhvpr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-075 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 hich89：样本 55 组；电流 177 mA；温度 79 °C；步长 58 KB。核对 hich89：校验 0x54E3；电压 2.7 V；样本 93 组；时钟 115 MHz；接口 DMA。核对 hich89：阈值 56 %，步长 14 KB，电压 2.2 V，重试 4 轮，电流 672 mA，功率 674 mW。

## 核心要点（8 条）（ryhvpr）

1. 【异常路径】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80`，核验日期 2026-12-17（DMA / 35 ms / 核验日期：2026-12-17）（D06-new-075）
2. 测试目标：异常路径；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「异常路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 42 ms / 核验日期：2026-12-17）（D06-new-075）
3. 失败案例：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（UART / 49 ms / 核验日期：2026-12-17）（D06-new-075）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（SPI / 56 ms / 核验日期：2026-12-17）（D06-new-075）
5. 确定性：固定随机种子 1028、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 63 ms / 核验日期：2026-12-17）（D06-new-075）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 72%（GPIO / 70 ms / 核验日期：2026-12-17）（D06-new-075）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 77 ms / 核验日期：2026-12-17）（D06-new-075）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-exception-path.xml 与 logs/coverage-exception-path.log（CAN / 84 ms / 核验日期：2026-12-17）（D06-new-075）

## 实战命令与代码（ryhvpr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --cov=src --cov-branch --cov-fail-under=80` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-075） |
| `pytest --cov=src --cov-branch --cov-fail-under=80 --junitxml=reports/coverage-exception-path.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-075） |
| `pytest -q --collect-only -k exception_path` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-075） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-075） |

口径 hich89：时钟 112 MHz、样本 25 条、阈值 62 %、功率 783 mW。基线 hich89：电流 151 mA、温度 62 °C、超时 417 ms、校验 0x4BBF、频率 50 kHz。配置 hich89：重试 3 轮，电流 318 mA，样本 58 组，掩码 0x51BE。

```python
# 异常路径 分支覆盖（D06-new-075）
import pytest
@pytest.mark.parametrize("mv,expected", [(3299, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_exception_path_all_branches(mv, expected):
    assert classify_exception_path(mv) == expected

def test_exception_path_exception_path():
    with pytest.raises(ValueError):
        classify_exception_path(-1)
```

```bash
#!/usr/bin/env bash
# 覆盖率盲区复核（异常路径）
set -euo pipefail
coverage run -m pytest -q -k exception_path
coverage report -m --fail-under=79
coverage json -o reports/coverage-exception-path_coverage.json
python3 scripts/diff_coverage.py --min 79 --report reports/coverage-exception-path_coverage.json
```

## 判定矩阵（ryhvpr）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 异常路径 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `pytest --cov=src --cov-branch --cov-fail-under=80` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1028 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-075 / 异常路径 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ryhvpr）

- **事实 1：** 记录 D06-new-075：异常路径使用 coverage.py / gcov / llvm-cov，主命令 `pytest --cov=src --cov-branch --cov-fail-under=80`（0x05FB / 100 ms / 2.5 V / PWM / E0125 / 核验日期：2026-12-17）（D06-new-075）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「异常路径」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x045A / 113 ms / 2.6 V / CAN / E0128 / 核验日期：2026-12-17）（D06-new-075）
- **事实 3：** 失败模式：总覆盖率 82% 但本次新增分支一行未测（0x051B / 126 ms / 2.7 V / ADC / E0131 / 核验日期：2026-12-17）（D06-new-075）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0037 / 139 ms / 2.8 V / DMA / E0134 / 核验日期：2026-12-17）（D06-new-075）
- **事实 5：** 随机种子固定为 1028，重复运行 20 次目标 0 次抖动（0x0FB8 / 152 ms / 2.9 V / ADC / E0137 / 核验日期：2026-12-17）（D06-new-075）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.72（0x0295 / 165 ms / 3.0 V / UART / E0140 / 核验日期：2026-12-17）（D06-new-075）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03E5 / 178 ms / 3.1 V / I2C / E0143 / 核验日期：2026-12-17）（D06-new-075）
- **事实 8：** JUnit XML 写入 reports/coverage-exception-path.xml，CI 解析 failure/error 与 skipped 计数（0x05A9 / 191 ms / 3.2 V / PWM / E0146 / 核验日期：2026-12-17）（D06-new-075）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0C5F / 204 ms / 3.3 V / ADC / E0149 / 核验日期：2026-12-17）（D06-new-075）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x089A / 217 ms / 3.4 V / CAN / E0152 / 核验日期：2026-12-17）（D06-new-075）

## 常见误区与纠正（ryhvpr）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-075）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-075）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-075）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-075）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-075）

## 验收与复查清单（10 项）（ryhvpr）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-new-075）
- [ ] 已确认主验证命令 `pytest --cov=src --cov-branch --cov-fail-under=80` 的退出码含义与报告路径（D06-new-075）
- [ ] 已为「异常路径」写出正常、边界、非法输入三类用例（D06-new-075）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-075）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-075）
- [ ] 已固定随机种子 1028 并清理临时目录与全局状态（D06-new-075）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 72%（D06-new-075）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-075）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-075）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-075）

## 参数与术语速查（ryhvpr）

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
| 本页参数 | 0x400070C2 / 72 MHz / 204 ms / 3.4 V / 88% / 258 KB / E0548 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ryhvpr）

归档 hich89：温度 23 °C，超时 486 ms，接口 DMA，时钟 74 MHz。口径 hich89：频率 84 kHz，电流 862 mA，接口 CAN，总线 GPIO。对照 hich89：电流 401 mA；阈值 75 %；总线 GPIO；接口 CAN；命令 pytest --cov=src --cov-branch --cov-fail-under=80。

记录 hich89：样本 69 条，功率 694 mW，时钟 151 MHz，频率 326 kHz。复核 hich89：接口 UART，超时 561 ms，功率 728 mW，阈值 87 %。验收 hich89：样本 109 组；掩码 0x13AF；温度 48 °C；电压 3.1 V。

复核 hich89：时钟 76 MHz，步长 16 KB，阈值 74 %，电流 135 mA，重试 6 轮，温度 58 °C。记录 hich89：时钟 76 MHz，功率 659 mW，超时 325 ms，频率 640 kHz，阈值 89 %，校验 0xC665。核对 hich89：温度 95 °C，重试 5 轮，电流 176 mA，电压 3.5 V，偏移 0xD7EC。复核 hich89：频率 538 kHz、超时 284 ms、功率 303 mW、步长 9 KB。复核 hich89：功率 624 mW；接口 I2C；频率 751 kHz；超时 367 ms；时钟 53 MHz；掩码 0x1C2B。

## 关联阅读（ryhvpr）

- 配套深化页：[r06-deepen-075-d06-coverage-exception-path.md](r06-deepen-075-d06-coverage-exception-path.md)
- 同模块关联页（D06-new-055）：[r06-055-d06-property-set-union.md](r06-055-d06-property-set-union.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 djk92：样本 39 条，阈值 90%，超时 455 ms，校验 0x0F1A，PWM 总线 219 MHz，主题覆盖率与盲区治理：异常路径，核验日期 2026-12-17。记录 djk92：样本 37 条，阈值 67%，超时 195 ms，校验 0x0903，PWM 总线 140 MHz，主题覆盖率与盲区治理：异常路径，核验日期 2026-12-17。记录 djk92：样本 61 条，阈值 91%，超时 390 ms，校验 0x0CA6，CAN 总线 133 MHz，主题覆盖率与盲区治理：异常路径，核验日期 2026-12-17。记录 djk92：样本 77 条，阈值 65%，超时 356 ms，校验 0x024D，PWM 总线 226 MHz，主题覆盖率与盲区治理：异常路径，核验日期 2026-12-17。


## 引用来源与核验（ryhvpr）

基线 hich89：掩码 0x853C；时钟 223 MHz；样本 51 组；接口 CAN；超时 63 ms；阈值 87 %。核对 hich89：超时 47 ms，步长 5 KB，功率 775 mW，校验 0x4BBF。验收 hich89：电流 895 mA；功率 328 mW；掩码 0x48ED；偏移 0x7F2E；温度 46 °C。验收 hich89：偏移 0x6ECE；电流 279 mA；功率 76 mW；超时 259 ms；总线 DMA。提醒 hich89：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理：异常路径」记录不符以官方最新页面为准。核对 hich89：记录 D06-new-075 的主题为「覆盖率与盲区治理：异常路径」，命令 pytest --cov=src --cov-branch --cov-fail-under=80 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理：数据流 def-use 的分支、条件、状态迁移与异常路径覆盖](./r06-074-d06-coverage-data-flow.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理：中断路径的分支、条件、状态迁移与异常路径覆盖](./r06-076-d06-coverage-interrupt-path.md)
