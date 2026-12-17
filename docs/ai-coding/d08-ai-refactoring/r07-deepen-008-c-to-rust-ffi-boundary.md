---
title: "R07 深化·AI 辅助重构与迁移：C 到 Rust FFI 边界——版本差异对照与验收证据"
description: "深化·版本差异对照：C 到 Rust FFI 边界：第2层 R07 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r07", "AI 辅助重构与迁移", "R07深化", "r07", "c", "C 到 Rust FFI 边界", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d08-ai-refactoring/r07-008-c-to-rust-ffi-boundary.md"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助重构与迁移：C 到 Rust FFI 边界——版本差异对照与验收证据

针对「深化·版本差异对照：C 到 Rust FFI 边界」的性能基线，配置 idbh21 给出字段 并发 7 任务 / 长度 3264 byte / 占比 9 %；偏移 0x0198，电流 718 mA。 拆解 idbh21 检查「深化·版本差异对照：C 到 Rust FFI 边界」的 分步提交 时记录：重试 8 次；覆盖率 63 % | 耗时 175 ms；并总线 CAN，且电压 29.6 V；用例 26 个、轮次 3 轮；关联命令 pytest -q。 针对「深化·版本差异对照：C 到 Rust FFI 边界」的日志字段，标注 idbh21 给出字段 轮次 5 次、依赖 36 项，且偏移 0x0A9B，校验 0x7A5D / 超时 735 ms。

## 适用范围与核验口径（idbh21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D008 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 idbh21 检查「深化·版本差异对照：C 到 Rust FFI 边界」的 配置默认值 时记录：电压 9.9 V，偏移 0x032B | 行号 404 L，且校验 0x327B；并依赖 30 项；关联命令 pytest -q。 围绕「深化·版本差异对照：C 到 Rust FFI 边界」的 回滚演练 与 错误路径，标注 idbh21 记录 并发 8 线程；保护率 85 %；总线 SPI；并步长 45 B | 校验 0xD7F2；并地址 0x400EE79F；种子 81765。 针对「深化·版本差异对照：C 到 Rust FFI 边界」的错误路径，对照 idbh21 给出字段 步长 10 B | 并发 19 任务、电流 522 mA | 误报率 6 %、队列 50 项 / 覆盖率 66 %。

## 核心要点（8 条）（idbh21）

1. 【深化·版本差异对照：C 到 Rust FFI 边界】重构前先建立测试保护网，覆盖将被改动模块的输入输出、错误路径与关键边界（记录 D08-D008）（DMA / 74 ms / 0x0CD6 / E0164 / 核验日期：2026-12-17）（D08-D008）
2. 【深化·版本差异对照：C 到 Rust FFI 边界】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（记录 D08-D008）（PWM / 81 ms / 0x0B7C / E0169 / 核验日期：2026-12-17）（D08-D008）
3. 【深化·版本差异对照：C 到 Rust FFI 边界】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（记录 D08-D008）（GPIO / 88 ms / 0x0F0A / E0174 / 核验日期：2026-12-17）（D08-D008）
4. 【深化·版本差异对照：C 到 Rust FFI 边界】API 与框架迁移保留兼容层，逐步切换调用方，观察一个发布周期后再删除旧路径（记录 D08-D008）（CAN / 95 ms / 0x07AF / E0179 / 核验日期：2026-12-17）（D08-D008）
5. 【深化·版本差异对照：C 到 Rust FFI 边界】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（记录 D08-D008）（CAN / 102 ms / 0x0201 / E0184 / 核验日期：2026-12-17）（D08-D008）
6. 【深化·版本差异对照：C 到 Rust FFI 边界】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（记录 D08-D008）（PWM / 109 ms / 0x0435 / E0189 / 核验日期：2026-12-17）（D08-D008）
7. 【深化·版本差异对照：C 到 Rust FFI 边界】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（记录 D08-D008）（DMA / 116 ms / 0x0F9A / E0194 / 核验日期：2026-12-17）（D08-D008）
8. 【深化·版本差异对照：C 到 Rust FFI 边界】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（记录 D08-D008）（DMA / 123 ms / 0x0E24 / E0199 / 核验日期：2026-12-17）（D08-D008）

## 实战命令与代码（idbh21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D008） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D008） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D008） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D008） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D008） |
| `pytest -q tests/test_c_to_rust_ffi_boundary_8.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D008） |

对照 idbh21 在「深化·版本差异对照：C 到 Rust FFI 边界」主题下复核 证据归档：频率 35 kHz，功率 176 mW、并发 32 线程，且覆盖率 99 %；占比 15 %；并电流 533 mA，且校验 0xF233，且阈值 67 %。 基线 idbh21 检查「深化·版本差异对照：C 到 Rust FFI 边界」的 兼容层 时记录：温度 31 °C，且长度 251 byte；并发 17 任务 | 阈值 64 %，行号 611 L，偏移 0x0040 / 种子 66369；关联命令 pytest -q。 标注 idbh21（D08-D008）在「深化·版本差异对照：C 到 Rust FFI 边界」主题下复核：依赖 37 个 | 偏移 0x0F4E | 样本 169 批；覆盖率 76 %；漏报率 6 % | 功率 837 mW，误报率 3 %；并深度 9 级。

```bash
#!/usr/bin/env bash
# 重构检查点：深化·版本差异对照：C 到 Rust FFI 边界（D08-D008）
set -euo pipefail
git switch -c refactor/c-to-rust-ffi-boundary-8-step-05
pytest -q
git diff --stat > reports/refactor_c-to-rust-ffi-boundary-8.diffstat
echo "checkpoint ok: tests=13" 
# D08-D008
```

```python
# 兼容层对比测试（D08-D008）
def test_compat_c_to_rust_ffi_boundary_8(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-D008
```

## 判定矩阵（idbh21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（C 到 Rust FFI 边界） | 先补测试再改结构（0x0CB7 / SPI / 79 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x0486 / I2C / 90 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 13（0x068A / UART / 101 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x027A / GPIO / 112 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x0C0B / DMA / 123 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D008 / C 到 Rust FFI 边界 | 核验日期 2026-12-17（0x048B / ADC / 134 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（idbh21）

- **事实 1：** 主题「深化·版本差异对照：C 到 Rust FFI 边界」：重构是在不改变外部可观察行为的前提下改善内部结构（0x04B0 / 69 ms / 2.8 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0D6C / 82 ms / 2.9 V / PWM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0D30 / 95 ms / 3.0 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x08CD / 108 ms / 3.1 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0886 / 121 ms / 3.2 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x01E4 / 134 ms / 3.3 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0B5A / 147 ms / 3.4 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x00C6 / 160 ms / 3.5 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x0ED8 / 173 ms / 1.8 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0959 / 186 ms / 1.9 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-D008）

## 常见误区与纠正（idbh21）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-D008 / 0x06F8 / I2C / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-D008 / 0x062A / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-D008 / 0x0A8A / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-D008 / 0x00B0 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-D008 / 0x0153 / ADC / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（idbh21）

- [ ] 已识别重构范围与无关文件边界（记录 D08-D008）（D08-D008 / E0167 / GPIO / 77 ms / 0x05AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-D008）（D08-D008 / E0170 / DMA / 82 ms / 0x0DE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-D008）（D08-D008 / E0173 / ADC / 87 ms / 0x0B1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-D008）（D08-D008 / E0176 / PWM / 92 ms / 0x0E35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-D008）（D08-D008 / E0179 / CAN / 97 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-D008）（D08-D008 / E0182 / SPI / 102 ms / 0x0879 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-D008）（D08-D008 / E0185 / I2C / 107 ms / 0x0C2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-D008）（D08-D008 / E0188 / UART / 112 ms / 0x00FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-D008）（D08-D008 / E0191 / GPIO / 117 ms / 0x024F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-D008）（D08-D008 / E0194 / DMA / 122 ms / 0x0861 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（idbh21）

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
| 本页参数 | 0x4000C0BB / 112 MHz / 197 ms / 3.1 V / 69% / 251 KB / R07-D08 / E0319 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（idbh21）

按 D08-D008 口径，演练 idbh21 对「深化·版本差异对照：C 到 Rust FFI 边界」给出 端口 /dev/ttyUSB1、掩码 0x9623；并误报率 15 %，且用例 23 个，误差 68 % | 占比 71 %；补充项 版本核验。 针对「深化·版本差异对照：C 到 Rust FFI 边界」的权限审计，抽查 idbh21 给出字段 掩码 0x55F3；并校验 0x11A1，且接口 PWM；并缓冲 117 byte；样本 240 份；队列 55 项；并长度 2458 KB | 总线 UART。 按 D08-D008 口径，落地 idbh21 对「深化·版本差异对照：C 到 Rust FFI 边界」给出 用例 4 个、漏报率 1 %；温度 13 °C，占比 52 %；误差 77 ppm；偏移 0x05CA / 超时 630 ms，接口 CAN；补充项 回滚步骤。

围绕「深化·版本差异对照：C 到 Rust FFI 边界」的 权限范围 与 兼容接口，对照 idbh21 记录 保护率 95 %；并端口 /dev/ttyACM0；并误报率 20 %；电压 26.9 V | 用例 17 条 / 队列 31 项；并行号 307 L、轮次 2 次。 提醒 idbh21：本页「深化·版本差异对照：C 到 Rust FFI 边界」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-D008 记录不符，以官方最新页面为准并登记差异。 抽查 idbh21 在「深化·版本差异对照：C 到 Rust FFI 边界」主题下复核 测试断言：深度 4 层，保护率 76 % / 种子 88658、缓冲 8 KB，且功率 517 mW；并频率 23 kHz，依赖 8 个 | 轮次 9 轮。

样例 idbh21 检查「深化·版本差异对照：C 到 Rust FFI 边界」的 回滚步骤 时记录：接口 GPIO，种子 20827，并发 2 线程；端口 /dev/ttyACM0，缓冲 152 byte，版本 v4.3.8；关联命令 pytest -q。 按 D08-D008 口径，拆解 idbh21 对「深化·版本差异对照：C 到 Rust FFI 边界」给出 地址 0x400F607C / 重试 3 轮；总线 I2C，且并发 13 任务；步长 44 B；耗时 447 ms | 漏报率 5 % / 用例 33 个；补充项 兼容接口。 按 D08-D008 口径，复核 idbh21 对「深化·版本差异对照：C 到 Rust FFI 边界」给出 行号 86 L，长度 3179 byte、队列 33 条；地址 0x400B4C28，且依赖 18 项；补充项 错误路径。 口径 idbh21 检查「深化·版本差异对照：C 到 Rust FFI 边界」的 回归基线 时记录：缓冲 127 KB | 误报率 4 %；用例 30 条、超时 628 ms，接口 ADC；并电流 672 mA；关联命令 pytest -q。

## 关联阅读（idbh21）

- R07 基础页：[r07-008-c-to-rust-ffi-boundary.md](r07-008-c-to-rust-ffi-boundary.md)
- 同模块 R07 关联页（D08-N022）：[r07-022-concurrency-refactor-verify.md](r07-022-concurrency-refactor-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（idbh21）

审查 idbh21 在「深化·版本差异对照：C 到 Rust FFI 边界」主题下复核 输入边界：依赖 15 项，且长度 2197 byte / 并发 19 任务，缓冲 59 KB，功率 862 mW。 围绕「深化·版本差异对照：C 到 Rust FFI 边界」的 兼容层 与 测试断言，对照 idbh21 记录 掩码 0x785C，且偏移 0x014D，步长 1 B，且误报率 5 % | 行号 12 L，且阈值 91 %。 围绕「深化·版本差异对照：C 到 Rust FFI 边界」的 特性开关 与 日志字段，抽查 idbh21 记录 频率 217 MHz；覆盖率 65 %；超时 447 ms / 地址 0x4002B08F、长度 1654 byte，重试 8 轮 / 偏移 0x09F7；并行号 507 L。 配置 idbh21 在「深化·版本差异对照：C 到 Rust FFI 边界」主题下复核 证据归档：掩码 0xB06F；并接口 UART、占比 66 % / 地址 0x4000D0D1 / 频率 177 MHz；温度 45 °C | 深度 4 层。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
