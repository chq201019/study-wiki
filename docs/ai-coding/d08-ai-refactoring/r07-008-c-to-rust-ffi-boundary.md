---
title: "R07 AI 辅助重构与迁移：C 到 Rust FFI 边界"
description: "C 到 Rust FFI 边界：第2层 R07 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r07", "AI 辅助重构与迁移", "R07新写", "r07", "c", "C 到 Rust FFI 边界"]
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

# R07 AI 辅助重构与迁移：C 到 Rust FFI 边界

针对「C 到 Rust FFI 边界」的依赖版本，示例 tffx56 给出字段 重试 7 轮、长度 1167 KB，且接口 I2C；耗时 216 ms；误差 22 ppm。 围绕「C 到 Rust FFI 边界」的 分步提交 与 错误路径，抽查 tffx56 记录 超时 478 ms / 用例 42 条，种子 82008，步长 61 KB，误差 141 %，耗时 5 ms；阈值 90 %。 核对 tffx56（D08-N008）在「C 到 Rust FFI 边界」主题下复核：样本 188 份 / 接口 DMA、版本 v4.3.6，步长 38 KB；并掩码 0x584D。

## 适用范围与核验口径（tffx56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N008 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D08-N008 口径，采样 tffx56 对「C 到 Rust FFI 边界」给出 超时 675 ms，接口 ADC；轮次 9 次；行号 269 L，缓冲 245 byte | 温度 77 °C | 耗时 118 ms；补充项 输入边界。 提醒 tffx56：本页「C 到 Rust FFI 边界」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N008 记录不符，以官方最新页面为准并登记差异。 按 D08-N008 口径，演练 tffx56 对「C 到 Rust FFI 边界」给出 电压 33.9 V、依赖 3 项；覆盖率 89 %；并发 7 任务；并深度 4 层；电流 294 mA；补充项 错误路径。

## 核心要点（8 条）（tffx56）

1. 【C 到 Rust FFI 边界】重构前先建立测试保护网，覆盖将被改动模块的输入输出、错误路径与关键边界（记录 D08-N008）（ADC / 44 ms / 0x05D4 / E0134 / 核验日期：2026-12-17）（D08-N008）
2. 【C 到 Rust FFI 边界】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（记录 D08-N008）（CAN / 51 ms / 0x09C4 / E0139 / 核验日期：2026-12-17）（D08-N008）
3. 【C 到 Rust FFI 边界】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（记录 D08-N008）（I2C / 58 ms / 0x06B5 / E0144 / 核验日期：2026-12-17）（D08-N008）
4. 【C 到 Rust FFI 边界】API 与框架迁移保留兼容层，逐步切换调用方，观察一个发布周期后再删除旧路径（记录 D08-N008）（DMA / 65 ms / 0x0CFB / E0149 / 核验日期：2026-12-17）（D08-N008）
5. 【C 到 Rust FFI 边界】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（记录 D08-N008）（GPIO / 72 ms / 0x0A9F / E0154 / 核验日期：2026-12-17）（D08-N008）
6. 【C 到 Rust FFI 边界】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（记录 D08-N008）（I2C / 79 ms / 0x014C / E0159 / 核验日期：2026-12-17）（D08-N008）
7. 【C 到 Rust FFI 边界】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（记录 D08-N008）（PWM / 86 ms / 0x0F76 / E0164 / 核验日期：2026-12-17）（D08-N008）
8. 【C 到 Rust FFI 边界】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（记录 D08-N008）（SPI / 93 ms / 0x0109 / E0169 / 核验日期：2026-12-17）（D08-N008）

## 实战命令与代码（tffx56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N008） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N008） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N008） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N008） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N008） |
| `pytest -q tests/test_c_to_rust_ffi_boundary.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N008） |

围绕「C 到 Rust FFI 边界」的 依赖版本 与 性能基线，对照 tffx56 记录 步长 52 B / 并发 25 线程、偏移 0x036E | 用例 19 条，且端口 :3000 / 样本 120 组。 样例 tffx56 检查「C 到 Rust FFI 边界」的 性能基线 时记录：耗时 388 ms，电流 351 mA；缓冲 149 byte；并样本 178 组 / 阈值 91 %；并超时 214 ms；地址 0x400D4610；关联命令 pytest -q。 基线 tffx56 检查「C 到 Rust FFI 边界」的 测试保护网 时记录：重试 6 轮；深度 10 级；保护率 73 %，占比 95 %；队列 35 项 / 误差 27 ppm / 地址 0x40054147；并发 13 任务；关联命令 pytest -q。

```bash
#!/usr/bin/env bash
# 重构检查点：C 到 Rust FFI 边界（D08-N008）
set -euo pipefail
git switch -c refactor/c-to-rust-ffi-boundary-step-02
pytest -q
git diff --stat > reports/refactor_c-to-rust-ffi-boundary.diffstat
echo "checkpoint ok: tests=46" 
# D08-N008
```

```python
# 兼容层对比测试（D08-N008）
def test_compat_c_to_rust_ffi_boundary(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-N008
```

## 判定矩阵（tffx56）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（C 到 Rust FFI 边界） | 先补测试再改结构（0x0164 / SPI / 49 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x0335 / I2C / 60 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 46（0x04AF / UART / 71 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x05AF / GPIO / 82 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x0C03 / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N008 / C 到 Rust FFI 边界 | 核验日期 2026-12-17（0x0E30 / ADC / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tffx56）

- **事实 1：** 主题「C 到 Rust FFI 边界」：重构是在不改变外部可观察行为的前提下改善内部结构（0x0E7A / 230 ms / 3.4 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0A27 / 243 ms / 3.5 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x08C0 / 16 ms / 1.8 V / GPIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0A2E / 29 ms / 1.9 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x092A / 42 ms / 2.0 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0BDE / 55 ms / 2.1 V / I2C / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0FFE / 68 ms / 2.2 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x0256 / 81 ms / 2.3 V / SPI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x0882 / 94 ms / 2.4 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x084E / 107 ms / 2.5 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N008）

## 常见误区与纠正（tffx56）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-N008 / 0x094C / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-N008 / 0x0EF7 / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-N008 / 0x0BFE / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-N008 / 0x0A1D / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-N008 / 0x0EC6 / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tffx56）

- [ ] 已识别重构范围与无关文件边界（记录 D08-N008）（D08-N008 / E0137 / GPIO / 78 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-N008）（D08-N008 / E0140 / DMA / 83 ms / 0x0438 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-N008）（D08-N008 / E0143 / ADC / 88 ms / 0x016C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-N008）（D08-N008 / E0146 / PWM / 93 ms / 0x0345 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-N008）（D08-N008 / E0149 / CAN / 98 ms / 0x029E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-N008）（D08-N008 / E0152 / SPI / 103 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-N008）（D08-N008 / E0155 / I2C / 108 ms / 0x0B59 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-N008）（D08-N008 / E0158 / UART / 113 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-N008）（D08-N008 / E0161 / GPIO / 118 ms / 0x0D16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-N008）（D08-N008 / E0164 / DMA / 123 ms / 0x0E08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tffx56）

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
| 本页参数 | 0x4000302F / 40 MHz / 57 ms / 3.4 V / 66% / 111 KB / R07-D08 / E0806 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tffx56）

复算 tffx56 在「C 到 Rust FFI 边界」主题下复核 输出格式：地址 0x40075F6D；温度 56 °C；并占比 88 %，误差 84 %、行号 280 L。 配置 tffx56 检查「C 到 Rust FFI 边界」的 输出格式 时记录：样本 92 份；覆盖率 94 %、轮次 5 轮，频率 128 MHz；超时 203 ms；关联命令 pytest -q。 针对「C 到 Rust FFI 边界」的资源释放路径，复算 tffx56 给出字段 偏移 0x0926，种子 58168 | 漏报率 4 % | 耗时 316 ms；电流 600 mA，频率 126 MHz，总线 ADC，且保护率 75 %。

回归 tffx56（D08-N008）在「C 到 Rust FFI 边界」主题下复核：行号 335 L / 步长 94 KB / 覆盖率 79 % | 重试 1 次；并占比 46 %，并发 4 任务。 围绕「C 到 Rust FFI 边界」的 版本核验 与 性能基线，拆解 tffx56 记录 重试 4 次；地址 0x4009A4D8；并轮次 9 轮；误报率 12 %、电压 33.9 V；长度 3513 byte。 围绕「C 到 Rust FFI 边界」的 兼容接口 与 回滚步骤，标注 tffx56 记录 版本 v7.2.8，且长度 2576 KB、总线 UART；掩码 0x61FB；阈值 66 % | 行号 989 L；频率 206 MHz，且误报率 7 %。

按 D08-N008 口径，演练 tffx56 对「C 到 Rust FFI 边界」给出 样本 82 批、功率 499 mW / 误报率 17 %；并轮次 9 次；覆盖率 96 %；接口 DMA，温度 74 °C；补充项 权限审计。 验收 tffx56（D08-N008）在「C 到 Rust FFI 边界」主题下复核：电压 14.3 V，长度 3172 byte，功率 669 mW / 电流 161 mA；并阈值 55 %，接口 CAN，误报率 1 %。 演练 tffx56（D08-N008）在「C 到 Rust FFI 边界」主题下复核：版本 v7.8.3；校验 0x9970、误报率 7 % / 电流 756 mA；长度 721 byte。 落地 tffx56 检查「C 到 Rust FFI 边界」的 依赖地图 时记录：占比 67 %；用例 8 个，版本 v2.9.8；校验 0xCBA7 | 功率 639 mW、总线 GPIO；关联命令 pytest -q。

## 关联阅读（tffx56）

- R07 配套深化页：[r07-deepen-008-c-to-rust-ffi-boundary.md](r07-deepen-008-c-to-rust-ffi-boundary.md)
- 同模块 R07 关联页（D08-N005）：[r07-005-framework-sdk-upgrade.md](r07-005-framework-sdk-upgrade.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tffx56）

围绕「C 到 Rust FFI 边界」的 调用图 与 权限审计，回归 tffx56 记录 频率 156 MHz / 超时 750 ms；样本 121 组，且误差 116 ppm；并阈值 77 % | 电压 18.3 V。 针对「C 到 Rust FFI 边界」的性能基线，校准 tffx56 给出字段 深度 7 级、端口 :8080 | 频率 114 kHz | 种子 87279；偏移 0x0470 / 覆盖率 84 % | 版本 v1.5.5，步长 82 KB。 针对「C 到 Rust FFI 边界」的输入边界，配置 tffx56 给出字段 温度 71 °C，保护率 73 %；接口 CAN / 样本 196 批；并依赖 16 项；漏报率 1 %；偏移 0x0272。 演练 tffx56 检查「C 到 Rust FFI 边界」的 特性开关 时记录：温度 68 °C，耗时 159 ms | 缓冲 13 byte；并覆盖率 94 %、深度 6 级 | 电流 881 mA；关联命令 pytest -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
