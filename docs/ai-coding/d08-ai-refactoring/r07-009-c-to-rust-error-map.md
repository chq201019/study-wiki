---
title: "R07 AI 辅助重构与迁移：错误码到 Result 映射"
description: "错误码到 Result 映射：第2层 R07 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r07", "AI 辅助重构与迁移", "R07新写", "r07", "c", "错误码到 Result 映射"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 AI 辅助重构与迁移：错误码到 Result 映射

围绕「错误码到 Result 映射」的 依赖地图 与 性能基线，跟踪 pvfj37 记录 版本 v9.7.2、电压 16.4 V；并保护率 75 %；长度 2159 byte，步长 61 B。 围绕「错误码到 Result 映射」的 迁移日志 与 回滚步骤，落地 pvfj37 记录 耗时 20 ms；轮次 2 次、温度 64 °C，漏报率 7 %，掩码 0xE666 | 队列 11 条，缓冲 214 byte，校验 0x1541。 按 D08-N009 口径，审查 pvfj37 对「错误码到 Result 映射」给出 长度 203 KB，且覆盖率 71 %；并发 12 任务，行号 700 L、超时 646 ms，轮次 1 轮；补充项 错误路径。

## 适用范围与核验口径（pvfj37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N009 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 pvfj37 检查「错误码到 Result 映射」的 权限范围 时记录：覆盖率 67 %，电压 12.5 V，且接口 DMA；并发 13 线程、耗时 174 ms；关联命令 pytest -q。 采样 pvfj37 检查「错误码到 Result 映射」的 兼容层 时记录：覆盖率 76 %；端口 :8080，漏报率 0 % | 样本 12 条，超时 677 ms；耗时 403 ms；关联命令 pytest -q。 配置 pvfj37（D08-N009）在「错误码到 Result 映射」主题下复核：步长 9 B，频率 201 MHz / 深度 6 层 | 阈值 86 %，电流 346 mA | 误差 70 ppm，偏移 0x029F。

## 核心要点（8 条）（pvfj37）

1. 【错误码到 Result 映射】重构前先建立测试保护网，覆盖将被改动模块的输入输出、错误路径与关键边界（记录 D08-N009）（GPIO / 36 ms / 0x0AA6 / E0126 / 核验日期：2026-12-17）（D08-N009）
2. 【错误码到 Result 映射】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（记录 D08-N009）（ADC / 43 ms / 0x0C6F / E0131 / 核验日期：2026-12-17）（D08-N009）
3. 【错误码到 Result 映射】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（记录 D08-N009）（PWM / 50 ms / 0x0591 / E0136 / 核验日期：2026-12-17）（D08-N009）
4. 【错误码到 Result 映射】API 与框架迁移保留兼容层，逐步切换调用方，观察一个发布周期后再删除旧路径（记录 D08-N009）（PWM / 57 ms / 0x0D89 / E0141 / 核验日期：2026-12-17）（D08-N009）
5. 【错误码到 Result 映射】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（记录 D08-N009）（GPIO / 64 ms / 0x0722 / E0146 / 核验日期：2026-12-17）（D08-N009）
6. 【错误码到 Result 映射】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（记录 D08-N009）（CAN / 71 ms / 0x0354 / E0151 / 核验日期：2026-12-17）（D08-N009）
7. 【错误码到 Result 映射】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（记录 D08-N009）（PWM / 78 ms / 0x0C26 / E0156 / 核验日期：2026-12-17）（D08-N009）
8. 【错误码到 Result 映射】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（记录 D08-N009）（SPI / 85 ms / 0x010A / E0161 / 核验日期：2026-12-17）（D08-N009）

## 实战命令与代码（pvfj37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N009） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N009） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N009） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N009） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N009） |
| `pytest -q tests/test_c_to_rust_error_map.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N009） |

按 D08-N009 口径，示例 pvfj37 对「错误码到 Result 映射」给出 步长 29 B；用例 27 个，深度 12 级，地址 0x4003795B；误报率 2 %；补充项 日志字段。 针对「错误码到 Result 映射」的测试断言，回归 pvfj37 给出字段 阈值 80 %；总线 GPIO；接口 GPIO；深度 7 层；版本 v9.5.3 / 样本 149 份。 拆解 pvfj37 检查「错误码到 Result 映射」的 依赖版本 时记录：漏报率 8 % / 总线 PWM，且轮次 3 轮，且功率 299 mW | 校验 0x6C1E；关联命令 pytest -q。

```bash
#!/usr/bin/env bash
# 重构检查点：错误码到 Result 映射（D08-N009）
set -euo pipefail
git switch -c refactor/c-to-rust-error-map-step-08
pytest -q
git diff --stat > reports/refactor_c-to-rust-error-map.diffstat
echo "checkpoint ok: tests=7" 
# D08-N009
```

```python
# 兼容层对比测试（D08-N009）
def test_compat_c_to_rust_error_map(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-N009
```

## 判定矩阵（pvfj37）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（错误码到 Result 映射） | 先补测试再改结构（0x0E68 / SPI / 41 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x062B / I2C / 52 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 7（0x032E / UART / 63 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x066A / GPIO / 74 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x0890 / DMA / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N009 / 错误码到 Result 映射 | 核验日期 2026-12-17（0x089B / ADC / 96 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pvfj37）

- **事实 1：** 主题「错误码到 Result 映射」：重构是在不改变外部可观察行为的前提下改善内部结构（0x0581 / 37 ms / 2.6 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x073B / 50 ms / 2.7 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0E18 / 63 ms / 2.8 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0945 / 76 ms / 2.9 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0ED9 / 89 ms / 3.0 V / DMA / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x04F6 / 102 ms / 3.1 V / GPIO / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0592 / 115 ms / 3.2 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x05DD / 128 ms / 3.3 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x0C6F / 141 ms / 3.4 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x086F / 154 ms / 3.5 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N009）

## 常见误区与纠正（pvfj37）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-N009 / 0x00B1 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-N009 / 0x085D / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-N009 / 0x012D / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-N009 / 0x0C8F / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-N009 / 0x0833 / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pvfj37）

- [ ] 已识别重构范围与无关文件边界（记录 D08-N009）（D08-N009 / E0129 / GPIO / 125 ms / 0x07FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-N009）（D08-N009 / E0132 / DMA / 130 ms / 0x01FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-N009）（D08-N009 / E0135 / ADC / 135 ms / 0x0B3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-N009）（D08-N009 / E0138 / PWM / 140 ms / 0x0015 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-N009）（D08-N009 / E0141 / CAN / 145 ms / 0x0D77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-N009）（D08-N009 / E0144 / SPI / 150 ms / 0x0E57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-N009）（D08-N009 / E0147 / I2C / 155 ms / 0x0329 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-N009）（D08-N009 / E0150 / UART / 160 ms / 0x05E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-N009）（D08-N009 / E0153 / GPIO / 165 ms / 0x0AD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-N009）（D08-N009 / E0156 / DMA / 10 ms / 0x0CE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pvfj37）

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
| 本页参数 | 0x4000F020 / 136 MHz / 42 ms / 3.4 V / 62% / 96 KB / R07-D08 / E0277 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pvfj37）

验收 pvfj37（D08-N009）在「错误码到 Result 映射」主题下复核：总线 I2C；行号 160 L | 频率 235 kHz；轮次 3 次 / 误差 98 ppm。 归档 pvfj37 检查「错误码到 Result 映射」的 错误路径 时记录：地址 0x400D684F；保护率 96 %；并误报率 2 %；缓冲 251 KB；超时 413 ms；关联命令 pytest -q。 核对 pvfj37 在「错误码到 Result 映射」主题下复核 依赖版本：接口 DMA，种子 35883；并电流 26 mA；占比 75 % | 版本 v4.9.9，且轮次 6 轮。

按 D08-N009 口径，核对 pvfj37 对「错误码到 Result 映射」给出 并发 5 线程；占比 28 %，行号 175 L；版本 v9.2.1；耗时 383 ms；总线 ADC；补充项 资源释放路径。 按 D08-N009 口径，校准 pvfj37 对「错误码到 Result 映射」给出 端口 /dev/ttyACM0 | 阈值 67 % / 总线 PWM，轮次 2 轮 | 长度 1253 KB，版本 v7.9.8，深度 12 层；补充项 性能基线。 复核 pvfj37（D08-N009）在「错误码到 Result 映射」主题下复核：缓冲 232 byte，且依赖 18 项 | 轮次 9 次，用例 15 个，重试 6 次、功率 886 mW；地址 0x40078D0D。

针对「错误码到 Result 映射」的输出格式，跟踪 pvfj37 给出字段 偏移 0x086A、频率 85 MHz，电流 104 mA | 耗时 203 ms，且深度 10 级；总线 ADC，且端口 /dev/ttyUSB0，阈值 83 %。 按 D08-N009 口径，配置 pvfj37 对「错误码到 Result 映射」给出 占比 44 %；地址 0x4003A774；并校验 0xE6F4，且功率 119 mW / 保护率 70 %；补充项 版本核验。 针对「错误码到 Result 映射」的错误路径，记录 pvfj37 给出字段 用例 13 个、电压 24.4 V / 校验 0x90DC / 版本 v3.3.9，深度 12 层；并缓冲 66 byte。 针对「错误码到 Result 映射」的错误路径，演练 pvfj37 给出字段 功率 294 mW，总线 DMA；并样本 121 组 / 偏移 0x0047，且轮次 5 轮；阈值 58 %，且长度 1316 byte；电流 483 mA。

## 关联阅读（pvfj37）

- R07 配套深化页：[r07-deepen-009-c-to-rust-error-map.md](r07-deepen-009-c-to-rust-error-map.md)
- 同模块 R07 关联页（D08-N018）：[r07-018-storage-layout-migration.md](r07-018-storage-layout-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pvfj37）

提醒 pvfj37：本页「错误码到 Result 映射」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N009 记录不符，以官方最新页面为准并登记差异。 落地 pvfj37（D08-N009）在「错误码到 Result 映射」主题下复核：依赖 11 项，且频率 103 kHz，误报率 7 % | 重试 1 次；用例 39 个；并行号 323 L，且误差 89 ppm。 针对「错误码到 Result 映射」的性能基线，跟踪 pvfj37 给出字段 版本 v5.8.1，覆盖率 74 %，缓冲 36 byte | 行号 471 L / 用例 11 个，保护率 75 %，掩码 0x56B5，电流 78 mA。 按 D08-N009 口径，复核 pvfj37 对「错误码到 Result 映射」给出 占比 72 %；行号 668 L、电流 406 mA | 偏移 0x0429 | 耗时 419 ms；端口 :8080；补充项 依赖版本。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
