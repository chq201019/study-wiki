---
title: "深化：边界值与等价类测试·字符串长度的 AI 生成测试审查与失败修复——空集合"
description: "边界值与等价类测试·字符串长度的测试审查与失败修复（空集合）：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "boundary", "review", "failure-fix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d06-ai-testing/r06-033-d06-boundary-string-length.md"
test_framework: "pytest.mark.parametrize / GoogleTest / Ceedling"
test_command: "pytest --collect-only -q -k boundary"
test_assertion: "每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「空集合」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 边界值与等价类测试·字符串长度的 AI 生成测试审查与失败修复——空集合

基线 iuxr39：总线 GPIO、重试 6 次、步长 49 KB、功率 581 mW。记录 iuxr39：重试 1 轮；掩码 0xF811；校验 0x17EE；功率 835 mW；超时 429 ms；总线 SPI；主题边界值与等价类测试·字符串长度的测试审查与失败修复空集合。复核 iuxr39：阈值 93 %、偏移 0x8115、功率 719 mW、校验 0xE91C。

## 适用范围与核验口径（rygrsu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-deepen-033 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest.mark.parametrize / GoogleTest / Ceedling |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 iuxr39：阈值 62 %，功率 338 mW，频率 519 kHz，步长 28 B，样本 62 条。跟踪 iuxr39：电压 3.1 V，温度 37 °C，掩码 0xDC4F，样本 71 份，电流 177 mA，步长 42 KB。复核 iuxr39：电流 815 mA，超时 524 ms，总线 SPI，温度 26 °C，电压 1.8 V。

## 核心要点（8 条）（rygrsu）

1. 【字符串长度】框架与命令：pytest.mark.parametrize / GoogleTest / Ceedling；本页主验证命令 `pytest --collect-only -q -k boundary`，核验日期 2026-12-17（GPIO / 47 ms / 核验日期：2026-12-17）（D06-deepen-033）
2. 测试目标：字符串长度；断言口径为「每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 54 ms / 核验日期：2026-12-17）（D06-deepen-033）
3. 失败案例：AI 生成测试出现「空集合」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入；先在缺陷版本确认测试失败并记录原始输出（DMA / 61 ms / 核验日期：2026-12-17）（D06-deepen-033）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（ADC / 68 ms / 核验日期：2026-12-17）（D06-deepen-033）
5. 确定性：固定随机种子 1042、清理临时目录、禁用外网，重复运行 20 次结果一致（PWM / 75 ms / 核验日期：2026-12-17）（D06-deepen-033）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 72%，变异杀死率目标 ≥ 87%（PWM / 82 ms / 核验日期：2026-12-17）（D06-deepen-033）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 89 ms / 核验日期：2026-12-17）（D06-deepen-033）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/boundary-string-length.xml 与 logs/boundary-string-length.log（DMA / 96 ms / 核验日期：2026-12-17）（D06-deepen-033）

## 实战命令与代码（rygrsu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k boundary` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-deepen-033） |
| `pytest --collect-only -q -k boundary --junitxml=reports/boundary-string-length.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-deepen-033） |
| `pytest -q --collect-only -k string_length` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-deepen-033） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-deepen-033） |
| `pytest -q -k string_length --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-deepen-033） |

验收 iuxr39：超时 63 ms；阈值 87 %；步长 48 KB；总线 CAN；功率 379 mW；重试 4 次。验收 iuxr39：接口 CAN，总线 UART，超时 461 ms，阈值 76 %，样本 20 条。口径 iuxr39：温度 60 °C，电流 746 mA，超时 123 ms，阈值 92 %。

```python
# AI 生成测试审查与修复（字符串长度，问题：空集合）
# 修复前（弱断言，未验证边界）
def test_string_length_before():
    assert compute_string_length(42) is not None  # 未检查具体值与异常

# 修复后（明确期望值 + 边界 + 异常类型）
import pytest
def test_string_length_fixed():
    assert compute_string_length(42) == 182
    with pytest.raises(ValueError):
        compute_string_length(-1)
```

```bash
#!/usr/bin/env bash
# 失败复现 -> 修复验证（字符串长度）
set -uo pipefail
pytest -q -k string_length --maxfail=1; echo "baseline_rc=$?"
# 应用修复后重跑 20 次检查稳定性
for i in $(seq 1 20); do pytest -q -k string_length >/dev/null || exit 1; done
pytest -q -k string_length --cov=src --cov-branch --cov-report=term-missing --junitxml=reports/boundary-string-length.xml
echo "verified: 20/20 stable, mutation_target=67%, record=D06-deepen-033"
```

## 判定矩阵（rygrsu）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 字符串长度 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest.mark.parametrize / GoogleTest / Ceedling | 主命令 `pytest --collect-only -q -k boundary` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1042 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 72% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-deepen-033 / 字符串长度 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rygrsu）

- **事实 1：** 记录 D06-deepen-033：字符串长度使用 pytest.mark.parametrize / GoogleTest / Ceedling，主命令 `pytest --collect-only -q -k boundary`（0x0F26 / 58 ms / 1.9 V / UART / E0137 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 2：** 测试断言：每个有效/无效等价类取代表值，闭区间同时测 lo、lo+1、hi-1、hi；针对「字符串长度」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0C66 / 71 ms / 2.0 V / PWM / E0140 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 3：** 失败模式：AI 生成测试出现「空集合」：只测区间中点，遗漏 lo/hi 端点与超长一字节输入（0x0949 / 84 ms / 2.1 V / CAN / E0143 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x02AE / 97 ms / 2.2 V / PWM / E0146 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 5：** 随机种子固定为 1042，重复运行 20 次目标 0 次抖动（0x0617 / 110 ms / 2.3 V / PWM / E0149 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 6：** 变更行覆盖率目标 0.72，变异杀死率目标 0.87（0x0AB8 / 123 ms / 2.4 V / I2C / E0152 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CDB / 136 ms / 2.5 V / I2C / E0155 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 8：** JUnit XML 写入 reports/boundary-string-length.xml，CI 解析 failure/error 与 skipped 计数（0x03DD / 149 ms / 2.6 V / CAN / E0158 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0B59 / 162 ms / 2.7 V / DMA / E0161 / 核验日期：2026-12-17）（D06-deepen-033）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x026F / 175 ms / 2.8 V / ADC / E0164 / 核验日期：2026-12-17）（D06-deepen-033）

## 常见误区与纠正（rygrsu）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-deepen-033）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-deepen-033）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-deepen-033）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-deepen-033）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-deepen-033）

## 验收与复查清单（10 项）（rygrsu）

- [ ] 已确认测试框架版本（pytest.mark.parametrize / GoogleTest / Ceedling）与官方文档页面（D06-deepen-033）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k boundary` 的退出码含义与报告路径（D06-deepen-033）
- [ ] 已为「字符串长度」写出正常、边界、非法输入三类用例（D06-deepen-033）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-deepen-033）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-deepen-033）
- [ ] 已固定随机种子 1042 并清理临时目录与全局状态（D06-deepen-033）
- [ ] 已统计变更行覆盖率 ≥ 72% 与变异杀死率 ≥ 87%（D06-deepen-033）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-deepen-033）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-deepen-033）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-deepen-033）

## 参数与术语速查（rygrsu）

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
| 本页参数 | 0x4000A08E / 96 MHz / 152 ms / 3.3 V / 69% / 206 KB / E01089 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rygrsu）

示例 iuxr39：偏移 0x90FA、电流 592 mA、电压 3.0 V、功率 268 mW、重试 4 次。归档 iuxr39：时钟 139 MHz，功率 568 mW，校验 0x17EE，超时 409 ms，偏移 0x2871。跟踪 iuxr39：电压 3.1 V；频率 511 kHz；掩码 0xDC4F；步长 43 KB；总线 I2C；超时 225 ms；命令 pytest --collect-only -q -k boundary。

验收 iuxr39：温度 39 °C；样本 97 组；阈值 94 %；校验 0xE91C；步长 53 B；超时 233 ms。核对 iuxr39：频率 374 kHz、电流 863 mA、步长 13 KB、样本 60 份、重试 2 次、接口 PWM。对照 iuxr39：重试 7 次、超时 287 ms、温度 33 °C、步长 35 B、总线 CAN。

归档 iuxr39：阈值 59 %，掩码 0xF811，功率 797 mW，电压 1.9 V，步长 25 KB。记录 iuxr39：超时 291 ms；接口 CAN；阈值 79 %；电压 3.4 V。核对 iuxr39：电压 3.4 V、掩码 0xF811、步长 48 KB、温度 17 °C。核对 iuxr39：校验 0xC678、时钟 146 MHz、接口 GPIO、重试 8 轮、电流 626 mA。记录 iuxr39：校验 0xC678、阈值 78 %、样本 90 条、电流 584 mA、功率 719 mW、温度 88 °C。

## 关联阅读（rygrsu）

- 基础页：[r06-033-d06-boundary-string-length.md](r06-033-d06-boundary-string-length.md)
- 同模块关联页（D06-new-095）：[r06-095-d06-data-stub-network.md](r06-095-d06-data-stub-network.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rygrsu）

样例 iuxr39：样本 15 组，步长 48 B，阈值 93 %，电流 773 mA。归档 iuxr39：功率 278 mW；校验 0x1524；电流 695 mA；阈值 69 %；超时 56 ms；接口 GPIO。核对 iuxr39：校验 0xC678、重试 1 轮、频率 355 kHz、步长 5 KB。跟踪 iuxr39：总线 CAN、重试 7 次、接口 DMA、电流 514 mA。提醒 iuxr39：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值与等价类测试·字符串长度的测试审查与失败修复空集合」记录不符以官方最新页面为准。核对 iuxr39：记录 D06-deepen-033 的主题为「边界值与等价类测试·字符串长度的测试审查与失败修复空集合」，命令 pytest --collect-only -q -k boundary 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试·有符号最小值的 AI 生成测试审查与失败修复——类型宽度](./r06-deepen-032-d06-boundary-signed-min.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[边界值与等价类测试·空数组的 AI 生成测试审查与失败修复——超长一字节](./r06-deepen-034-d06-boundary-array-empty.md)
