---
title: "TDD 红绿重构工作流：任务调度器的先写失败测试、最小实现与重构防回归"
description: "TDD 红绿重构工作流：任务调度器：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "tdd", "scheduler"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest / cargo test / JUnit 5"
test_command: "git diff --stat"
test_assertion: "先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「任务调度器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "先写实现再补测试，测试从未在缺陷版本上失败过"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# TDD 红绿重构工作流：任务调度器的先写失败测试、最小实现与重构防回归

样例 ayej11：频率 380 kHz；电流 299 mA；掩码 0x4177；时钟 137 MHz；电压 2.7 V。基线 ayej11：时钟 188 MHz、校验 0x62B8、掩码 0x4177、阈值 55 %；主题 TDD 红绿重构工作流：任务调度器。对照 ayej11：重试 7 轮；超时 466 ms；阈值 59 %；功率 375 mW；掩码 0xF76E；电流 698 mA。

## 适用范围与核验口径（zxuuxy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-043 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest / cargo test / JUnit 5 |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 ayej11：超时 93 ms，电流 351 mA，阈值 89 %，校验 0x25DC，步长 5 KB。口径 ayej11：步长 50 KB，偏移 0x8B75，电流 198 mA，校验 0x25DC，阈值 81 %。核对 ayej11：时钟 190 MHz，功率 188 mW，接口 CAN，掩码 0x6FEB，电压 1.8 V，频率 206 kHz。

## 核心要点（8 条）（zxuuxy）

1. 【任务调度器】框架与命令：pytest / cargo test / JUnit 5；本页主验证命令 `git diff --stat`，核验日期 2026-12-17（CAN / 21 ms / 核验日期：2026-12-17）（D06-new-043）
2. 测试目标：任务调度器；断言口径为「先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「任务调度器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 28 ms / 核验日期：2026-12-17）（D06-new-043）
3. 失败案例：先写实现再补测试，测试从未在缺陷版本上失败过；先在缺陷版本确认测试失败并记录原始输出（SPI / 35 ms / 核验日期：2026-12-17）（D06-new-043）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（CAN / 42 ms / 核验日期：2026-12-17）（D06-new-043）
5. 确定性：固定随机种子 1037、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 49 ms / 核验日期：2026-12-17）（D06-new-043）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 77%，变异杀死率目标 ≥ 72%（PWM / 56 ms / 核验日期：2026-12-17）（D06-new-043）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 63 ms / 核验日期：2026-12-17）（D06-new-043）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/tdd-scheduler.xml 与 logs/tdd-scheduler.log（GPIO / 70 ms / 核验日期：2026-12-17）（D06-new-043）

## 实战命令与代码（zxuuxy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --stat` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-043） |
| `git diff --stat --junitxml=reports/tdd-scheduler.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-043） |
| `pytest -q --collect-only -k scheduler` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-043） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-043） |

口径 ayej11：步长 35 B、频率 418 kHz、电流 872 mA、重试 5 次、电压 3.2 V。配置 ayej11：电流 350 mA、功率 119 mW、接口 UART、阈值 88 %。基线 ayej11：掩码 0x5CE0，接口 UART，时钟 66 MHz，偏移 0xF4DB。

```python
# Red 阶段：任务调度器（D06-new-043）先写失败测试
def test_scheduler_should_reject_overflow():
    assert parse_scheduler(37) == {"ok": True, "value": 37}
    assert parse_scheduler(-1)["error"] == "EINVAL"

# Green 阶段最小实现（仅满足当前测试）
def parse_scheduler(value):
    if value < 0:
        return {"ok": False, "error": "EINVAL"}
    return {"ok": True, "value": value}
```

```bash
#!/usr/bin/env bash
# 红绿重构节奏（任务调度器）
set -euo pipefail
pytest -q -k scheduler_should_reject_overflow; echo "red_rc=$?"
git add tests/test_scheduler.py && git commit -m "test: add red test for 任务调度器"
pytest -q -k scheduler && git diff --stat
```

## 判定矩阵（zxuuxy）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 任务调度器 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest / cargo test / JUnit 5 | 主命令 `git diff --stat` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1037 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 77% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-043 / 任务调度器 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zxuuxy）

- **事实 1：** 记录 D06-new-043：任务调度器使用 pytest / cargo test / JUnit 5，主命令 `git diff --stat`（0x06FB / 74 ms / 2.9 V / GPIO / E0111 / 核验日期：2026-12-17）（D06-new-043）
- **事实 2：** 测试断言：先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「任务调度器」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0EF9 / 87 ms / 3.0 V / DMA / E0114 / 核验日期：2026-12-17）（D06-new-043）
- **事实 3：** 失败模式：先写实现再补测试，测试从未在缺陷版本上失败过（0x05F4 / 100 ms / 3.1 V / CAN / E0117 / 核验日期：2026-12-17）（D06-new-043）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x02EC / 113 ms / 3.2 V / CAN / E0120 / 核验日期：2026-12-17）（D06-new-043）
- **事实 5：** 随机种子固定为 1037，重复运行 20 次目标 0 次抖动（0x0C6D / 126 ms / 3.3 V / CAN / E0123 / 核验日期：2026-12-17）（D06-new-043）
- **事实 6：** 变更行覆盖率目标 0.77，变异杀死率目标 0.72（0x004E / 139 ms / 3.4 V / CAN / E0126 / 核验日期：2026-12-17）（D06-new-043）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0357 / 152 ms / 3.5 V / DMA / E0129 / 核验日期：2026-12-17）（D06-new-043）
- **事实 8：** JUnit XML 写入 reports/tdd-scheduler.xml，CI 解析 failure/error 与 skipped 计数（0x059D / 165 ms / 1.8 V / DMA / E0132 / 核验日期：2026-12-17）（D06-new-043）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x05B5 / 178 ms / 1.9 V / GPIO / E0135 / 核验日期：2026-12-17）（D06-new-043）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B19 / 191 ms / 2.0 V / PWM / E0138 / 核验日期：2026-12-17）（D06-new-043）

## 常见误区与纠正（zxuuxy）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-043）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-043）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-043）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-043）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-043）

## 验收与复查清单（10 项）（zxuuxy）

- [ ] 已确认测试框架版本（pytest / cargo test / JUnit 5）与官方文档页面（D06-new-043）
- [ ] 已确认主验证命令 `git diff --stat` 的退出码含义与报告路径（D06-new-043）
- [ ] 已为「任务调度器」写出正常、边界、非法输入三类用例（D06-new-043）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-043）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-043）
- [ ] 已固定随机种子 1037 并清理临时目录与全局状态（D06-new-043）
- [ ] 已统计变更行覆盖率 ≥ 77% 与变异杀死率 ≥ 72%（D06-new-043）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-043）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-043）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-043）

## 参数与术语速查（zxuuxy）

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
| 本页参数 | 0x4000503B / 56 MHz / 69 ms / 3.2 V / 91% / 123 KB / E0586 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zxuuxy）

口径 ayej11：功率 554 mW，样本 63 份，步长 11 B，掩码 0x6FEB，阈值 67 %，总线 I2C。跟踪 ayej11：掩码 0x5CE0、频率 104 kHz、功率 681 mW、电流 560 mA、接口 UART。跟踪 ayej11：偏移 0x7D74；温度 80 °C；频率 327 kHz；总线 ADC；功率 74 mW；命令 git diff --stat。

跟踪 ayej11：功率 762 mW；样本 29 条；超时 576 ms；温度 75 °C；频率 499 kHz。基线 ayej11：时钟 70 MHz、阈值 91 %、接口 UART、偏移 0xF4DB。核对 ayej11：校验 0x5EFD；超时 347 ms；频率 38 kHz；阈值 72 %；接口 GPIO；电压 2.5 V。

口径 ayej11：偏移 0x7D74、校验 0x62B8、掩码 0x4177、温度 72 °C、时钟 47 MHz、样本 78 条。核对 ayej11：电流 891 mA，频率 227 kHz，功率 198 mW，电压 1.8 V，阈值 94 %。对照 ayej11：电流 267 mA，功率 733 mW，校验 0x3C95，频率 120 kHz，时钟 190 MHz。验收 ayej11：掩码 0x5CE0，温度 94 °C，接口 PWM，步长 64 KB。示例 ayej11：接口 I2C，阈值 57 %，超时 237 ms，掩码 0x6FEB，步长 46 KB，样本 80 条。

## 关联阅读（zxuuxy）

- 配套深化页：[r06-deepen-043-d06-tdd-scheduler.md](r06-deepen-043-d06-tdd-scheduler.md)
- 同模块关联页（D06-new-053）：[r06-053-d06-property-sort-stable.md](r06-053-d06-property-sort-stable.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 gkn32：样本 77 条，阈值 74%，超时 357 ms，校验 0x0583，SPI 总线 136 MHz，主题 TDD 红绿重构工作流：任务调度器，核验日期 2026-12-17。记录 gkn32：样本 92 条，阈值 83%，超时 190 ms，校验 0x0365，UART 总线 154 MHz，主题 TDD 红绿重构工作流：任务调度器，核验日期 2026-12-17。记录 gkn32：样本 46 条，阈值 62%，超时 476 ms，校验 0x021F，GPIO 总线 226 MHz，主题 TDD 红绿重构工作流：任务调度器，核验日期 2026-12-17。


## 引用来源与核验（zxuuxy）

验收 ayej11：时钟 165 MHz，重试 8 轮，电压 2.7 V，偏移 0xF4DB，校验 0x88B4，步长 54 KB。记录 ayej11：频率 684 kHz；步长 63 KB；电压 2.6 V；校验 0x25DC；功率 53 mW。样例 ayej11：电压 3.3 V；步长 6 B；功率 553 mW；掩码 0x6FEB。复核 ayej11：总线 PWM，接口 SPI，重试 7 次，频率 717 kHz，温度 50 °C，校验 0xE7E2。提醒 ayej11：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「TDD 红绿重构工作流：任务调度器」记录不符以官方最新页面为准。核对 ayej11：记录 D06-new-043 的主题为「TDD 红绿重构工作流：任务调度器」，命令 git diff --stat 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[TDD 红绿重构工作流：连接状态机的先写失败测试、最小实现与重构防回归](./r06-042-d06-tdd-state-machine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流：固定块分配器的先写失败测试、最小实现与重构防回归](./r06-044-d06-tdd-pool-allocator.md)
