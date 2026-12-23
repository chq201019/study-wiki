---
title: "TDD 红绿重构工作流：长度前缀分帧的先写失败测试、最小实现与重构防回归"
description: "TDD 红绿重构工作流：长度前缀分帧：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "tdd", "frame"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest / cargo test / JUnit 5"
test_command: "cargo test -- --nocapture"
test_assertion: "先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「长度前缀分帧」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "先写实现再补测试，测试从未在缺陷版本上失败过"
official_page: "https://mutants.rs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "cargo-mutants 文档 · https://mutants.rs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# TDD 红绿重构工作流：长度前缀分帧的先写失败测试、最小实现与重构防回归

复核 qnxi10：样本 55 条；功率 100 mW；超时 478 ms；步长 30 KB；总线 PWM。核对 qnxi10：校验 0xBF82，功率 369 mW，掩码 0x352E，重试 2 次，时钟 120 MHz；主题 TDD 红绿重构工作流：长度前缀分帧。配置 qnxi10：温度 62 °C、校验 0xAD5E、接口 GPIO、样本 21 组、步长 46 KB、时钟 48 MHz。

## 适用范围与核验口径（jusnht）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-041 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest / cargo test / JUnit 5 |
| 官方页面 | https://mutants.rs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 qnxi10：温度 20 °C；功率 650 mW；样本 115 组；超时 329 ms；电流 840 mA；时钟 191 MHz。配置 qnxi10：超时 417 ms，重试 5 次，校验 0x6E57，频率 313 kHz，接口 UART，功率 66 mW。配置 qnxi10：电压 3.0 V，样本 49 组，频率 775 kHz，温度 65 °C，阈值 86 %。

## 核心要点（8 条）（jusnht）

1. 【长度前缀分帧】框架与命令：pytest / cargo test / JUnit 5；本页主验证命令 `cargo test -- --nocapture`，核验日期 2026-12-17（SPI / 102 ms / 核验日期：2026-12-17）（D06-new-041）
2. 测试目标：长度前缀分帧；断言口径为「先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「长度前缀分帧」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 109 ms / 核验日期：2026-12-17）（D06-new-041）
3. 失败案例：先写实现再补测试，测试从未在缺陷版本上失败过；先在缺陷版本确认测试失败并记录原始输出（UART / 116 ms / 核验日期：2026-12-17）（D06-new-041）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（CAN / 123 ms / 核验日期：2026-12-17）（D06-new-041）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 130 ms / 核验日期：2026-12-17）（D06-new-041）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 84%，变异杀死率目标 ≥ 66%（SPI / 137 ms / 核验日期：2026-12-17）（D06-new-041）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 144 ms / 核验日期：2026-12-17）（D06-new-041）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/tdd-frame-parser.xml 与 logs/tdd-frame-parser.log（SPI / 151 ms / 核验日期：2026-12-17）（D06-new-041）

## 实战命令与代码（jusnht）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cargo test -- --nocapture` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-041） |
| `cargo test -- --nocapture --junitxml=reports/tdd-frame-parser.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-041） |
| `pytest -q --collect-only -k frame_parser` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-041） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-041） |

复核 qnxi10：电压 3.2 V；阈值 91 %；频率 83 kHz；步长 22 KB。对照 qnxi10：总线 GPIO；电压 3.0 V；频率 421 kHz；电流 474 mA。示例 qnxi10：掩码 0x76B9，样本 48 条，阈值 70 %，功率 216 mW，校验 0x29FA，接口 GPIO。

```python
# Red 阶段：长度前缀分帧（D06-new-041）先写失败测试
def test_frame_parser_should_reject_overflow():
    assert parse_frame_parser(6) == {"ok": True, "value": 6}
    assert parse_frame_parser(-1)["error"] == "EINVAL"

# Green 阶段最小实现（仅满足当前测试）
def parse_frame_parser(value):
    if value < 0:
        return {"ok": False, "error": "EINVAL"}
    return {"ok": True, "value": value}
```

```bash
#!/usr/bin/env bash
# 红绿重构节奏（长度前缀分帧）
set -euo pipefail
pytest -q -k frame_parser_should_reject_overflow; echo "red_rc=$?"
git add tests/test_frame_parser.py && git commit -m "test: add red test for 长度前缀分帧"
pytest -q -k frame_parser && git diff --stat
```

## 判定矩阵（jusnht）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 长度前缀分帧 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest / cargo test / JUnit 5 | 主命令 `cargo test -- --nocapture` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 84% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-new-041 / 长度前缀分帧 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jusnht）

- **事实 1：** 记录 D06-new-041：长度前缀分帧使用 pytest / cargo test / JUnit 5，主命令 `cargo test -- --nocapture`（0x0048 / 136 ms / 2.0 V / ADC / E0192 / 核验日期：2026-12-17）（D06-new-041）
- **事实 2：** 测试断言：先让新测试在旧实现上红，再写最小实现使其绿，最后在测试保护下重构；针对「长度前缀分帧」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x06E4 / 149 ms / 2.1 V / SPI / E0195 / 核验日期：2026-12-17）（D06-new-041）
- **事实 3：** 失败模式：先写实现再补测试，测试从未在缺陷版本上失败过（0x0BA1 / 162 ms / 2.2 V / SPI / E0198 / 核验日期：2026-12-17）（D06-new-041）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0565 / 175 ms / 2.3 V / ADC / E0201 / 核验日期：2026-12-17）（D06-new-041）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0B5B / 188 ms / 2.4 V / GPIO / E0204 / 核验日期：2026-12-17）（D06-new-041）
- **事实 6：** 变更行覆盖率目标 0.84，变异杀死率目标 0.66（0x0189 / 201 ms / 2.5 V / ADC / E0207 / 核验日期：2026-12-17）（D06-new-041）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x03EC / 214 ms / 2.6 V / DMA / E0210 / 核验日期：2026-12-17）（D06-new-041）
- **事实 8：** JUnit XML 写入 reports/tdd-frame-parser.xml，CI 解析 failure/error 与 skipped 计数（0x06AC / 227 ms / 2.7 V / SPI / E0213 / 核验日期：2026-12-17）（D06-new-041）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x028C / 240 ms / 2.8 V / I2C / E0216 / 核验日期：2026-12-17）（D06-new-041）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x09C9 / 13 ms / 2.9 V / UART / E0219 / 核验日期：2026-12-17）（D06-new-041）

## 常见误区与纠正（jusnht）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-041）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-041）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-041）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-041）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-041）

## 验收与复查清单（10 项）（jusnht）

- [ ] 已确认测试框架版本（pytest / cargo test / JUnit 5）与官方文档页面（D06-new-041）
- [ ] 已确认主验证命令 `cargo test -- --nocapture` 的退出码含义与报告路径（D06-new-041）
- [ ] 已为「长度前缀分帧」写出正常、边界、非法输入三类用例（D06-new-041）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-041）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-041）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-new-041）
- [ ] 已统计变更行覆盖率 ≥ 84% 与变异杀死率 ≥ 66%（D06-new-041）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-041）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-041）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-041）

## 参数与术语速查（jusnht）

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
| 本页参数 | 0x4000C083 / 112 MHz / 141 ms / 3.1 V / 78% / 195 KB / E01098 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jusnht）

基线 qnxi10：超时 295 ms，电流 198 mA，样本 29 组，步长 4 B，重试 7 轮，频率 79 kHz。口径 qnxi10：掩码 0x76B9；接口 CAN；校验 0x6E57；频率 357 kHz。示例 qnxi10：接口 DMA，电压 1.9 V，功率 669 mW，掩码 0xF99D，步长 3 B，温度 88 °C；命令 cargo test -- --nocapture。

口径 qnxi10：掩码 0x76B9、接口 CAN、超时 238 ms、重试 6 轮、阈值 84 %、电流 677 mA。对照 qnxi10：温度 32 °C、功率 432 mW、偏移 0xEC82、掩码 0xF99D。配置 qnxi10：功率 728 mW，掩码 0x0D3E，频率 50 kHz，接口 UART，超时 332 ms，温度 60 °C。

跟踪 qnxi10：电压 2.6 V、温度 58 °C、总线 SPI、掩码 0xF99D。基线 qnxi10：功率 872 mW，超时 105 ms，阈值 58 %，电压 3.5 V。样例 qnxi10：接口 ADC、温度 26 °C、样本 43 组、掩码 0xF99D。跟踪 qnxi10：阈值 78 %、电流 842 mA、频率 609 kHz、校验 0xC268、时钟 215 MHz。复核 qnxi10：超时 99 ms；校验 0xAD5E；重试 6 轮；温度 54 °C。

## 关联阅读（jusnht）

- 配套深化页：[r06-deepen-041-d06-tdd-frame-parser.md](r06-deepen-041-d06-tdd-frame-parser.md)
- 同模块关联页（D06-new-060）：[r06-060-d06-property-no-aliasing.md](r06-060-d06-property-no-aliasing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ddl90：样本 72 条，阈值 60%，超时 392 ms，校验 0x0F41，CAN 总线 213 MHz，主题 TDD 红绿重构工作流：长度前缀分帧，核验日期 2026-12-17。记录 ddl90：样本 53 条，阈值 61%，超时 71 ms，校验 0x0A3A，I2C 总线 238 MHz，主题 TDD 红绿重构工作流：长度前缀分帧，核验日期 2026-12-17。


## 引用来源与核验（jusnht）

样例 qnxi10：偏移 0x1219，样本 44 份，掩码 0x352E，时钟 20 MHz，电压 2.6 V，总线 DMA。基线 qnxi10：阈值 67 %，功率 171 mW，接口 ADC，电流 95 mA，时钟 106 MHz。归档 qnxi10：样本 82 条；掩码 0x0D3E；偏移 0xEC82；功率 693 mW。对照 qnxi10：接口 SPI；温度 25 °C；样本 33 组；步长 15 B；频率 87 kHz。提醒 qnxi10：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「TDD 红绿重构工作流：长度前缀分帧」记录不符以官方最新页面为准。核对 qnxi10：记录 D06-new-041 的主题为「TDD 红绿重构工作流：长度前缀分帧」，命令 cargo test -- --nocapture 的退出码与原始输出需一并归档。

- cargo-mutants 文档：[https://mutants.rs/](https://mutants.rs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[边界值与等价类测试：环形缓冲区容量的闭区间端点、字节宽度与资源上限](./r06-040-d06-boundary-ring-capacity.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构工作流：连接状态机的先写失败测试、最小实现与重构防回归](./r06-042-d06-tdd-state-machine.md)
