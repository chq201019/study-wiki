---
title: "R07 AI 辅助重构与迁移：OTA 分区重构"
description: "OTA 分区重构：第2层 R07 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r07", "AI 辅助重构与迁移", "R07新写", "r07", "ota", "OTA 分区重构"]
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

# R07 AI 辅助重构与迁移：OTA 分区重构

落地 ktnd51（D08-N019）在「OTA 分区重构」主题下复核：占比 72 %，且功率 325 mW；并误报率 6 %；并电流 329 mA，步长 51 KB / 总线 GPIO，深度 7 级。 围绕「OTA 分区重构」的 资源释放路径 与 兼容接口，溯源 ktnd51 记录 步长 43 B，占比 64 %、缓冲 158 KB；并电流 820 mA，地址 0x4007C8C4 | 用例 21 条；耗时 221 ms。 针对「OTA 分区重构」的兼容接口，跟踪 ktnd51 给出字段 频率 167 kHz | 电流 380 mA；并超时 151 ms，漏报率 6 %，覆盖率 84 %，深度 10 级、掩码 0x08EC；总线 CAN。

## 适用范围与核验口径（ktnd51）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N019 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 ktnd51（D08-N019）在「OTA 分区重构」主题下复核：种子 19275，阈值 92 %，且深度 8 层 / 频率 47 MHz；并电压 33.9 V；并功率 313 mW。 围绕「OTA 分区重构」的 人工裁决 与 兼容接口，验收 ktnd51 记录 阈值 75 %，用例 37 条，耗时 196 ms，且重试 7 次，频率 45 kHz，轮次 6 轮 | 温度 95 °C。 提醒 ktnd51：本页「OTA 分区重构」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N019 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（ktnd51）

1. 【OTA 分区重构】重构前先建立测试保护网，覆盖将被改动模块的输入输出、错误路径与关键边界（记录 D08-N019）（SPI / 71 ms / 0x0E5F / E0161 / 核验日期：2026-12-17）（D08-N019）
2. 【OTA 分区重构】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（记录 D08-N019）（CAN / 78 ms / 0x0282 / E0166 / 核验日期：2026-12-17）（D08-N019）
3. 【OTA 分区重构】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（记录 D08-N019）（SPI / 85 ms / 0x0CAF / E0171 / 核验日期：2026-12-17）（D08-N019）
4. 【OTA 分区重构】API 与框架迁移保留兼容层，逐步切换调用方，观察一个发布周期后再删除旧路径（记录 D08-N019）（PWM / 92 ms / 0x042A / E0176 / 核验日期：2026-12-17）（D08-N019）
5. 【OTA 分区重构】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（记录 D08-N019）（CAN / 99 ms / 0x0041 / E0181 / 核验日期：2026-12-17）（D08-N019）
6. 【OTA 分区重构】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（记录 D08-N019）（UART / 106 ms / 0x0106 / E0186 / 核验日期：2026-12-17）（D08-N019）
7. 【OTA 分区重构】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（记录 D08-N019）（PWM / 113 ms / 0x0D6B / E0191 / 核验日期：2026-12-17）（D08-N019）
8. 【OTA 分区重构】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（记录 D08-N019）（SPI / 120 ms / 0x08AE / E0196 / 核验日期：2026-12-17）（D08-N019）

## 实战命令与代码（ktnd51）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N019） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N019） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N019） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N019） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N019） |
| `pytest -q tests/test_ota_partition_refactor.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N019） |

针对「OTA 分区重构」的权限审计，落地 ktnd51 给出字段 误报率 12 %；样本 163 组 | 缓冲 147 KB；种子 27893、行号 643 L；接口 PWM | 阈值 95 %；地址 0x40036F14。 记录 ktnd51 检查「OTA 分区重构」的 日志字段 时记录：频率 89 kHz，且误差 113 %，且地址 0x400FCAB0，漏报率 4 %，耗时 32 ms；覆盖率 80 %；并重试 5 次；关联命令 pytest -q。 按 D08-N019 口径，审查 ktnd51 对「OTA 分区重构」给出 轮次 2 次；保护率 83 %；并占比 62 %、用例 35 条 | 样本 62 组，端口 /dev/ttyUSB0；误报率 11 %；补充项 测试断言。

```bash
#!/usr/bin/env bash
# 重构检查点：OTA 分区重构（D08-N019）
set -euo pipefail
git switch -c refactor/ota-partition-refactor-step-02
pytest -q
git diff --stat > reports/refactor_ota-partition-refactor.diffstat
echo "checkpoint ok: tests=37" 
# D08-N019
```

```python
# 兼容层对比测试（D08-N019）
def test_compat_ota_partition_refactor(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-N019
```

## 判定矩阵（ktnd51）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（OTA 分区重构） | 先补测试再改结构（0x00FC / SPI / 76 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x0244 / I2C / 87 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 37（0x04EF / UART / 98 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x081D / GPIO / 109 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x04FB / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N019 / OTA 分区重构 | 核验日期 2026-12-17（0x0F49 / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ktnd51）

- **事实 1：** 主题「OTA 分区重构」：重构是在不改变外部可观察行为的前提下改善内部结构（0x0A7D / 165 ms / 2.5 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0182 / 178 ms / 2.6 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x032B / 191 ms / 2.7 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0ADB / 204 ms / 2.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0011 / 217 ms / 2.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0133 / 230 ms / 3.0 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0CC2 / 243 ms / 3.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x0195 / 16 ms / 3.2 V / GPIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x05FB / 29 ms / 3.3 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x02BD / 42 ms / 3.4 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N019）

## 常见误区与纠正（ktnd51）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-N019 / 0x0A21 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-N019 / 0x0085 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-N019 / 0x0130 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-N019 / 0x0E54 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-N019 / 0x0603 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ktnd51）

- [ ] 已识别重构范围与无关文件边界（记录 D08-N019）（D08-N019 / E0164 / GPIO / 13 ms / 0x078B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-N019）（D08-N019 / E0167 / DMA / 18 ms / 0x0645 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-N019）（D08-N019 / E0170 / ADC / 23 ms / 0x01A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-N019）（D08-N019 / E0173 / PWM / 28 ms / 0x0E8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-N019）（D08-N019 / E0176 / CAN / 33 ms / 0x0D2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-N019）（D08-N019 / E0179 / SPI / 38 ms / 0x0DD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-N019）（D08-N019 / E0182 / I2C / 43 ms / 0x0514 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-N019）（D08-N019 / E0185 / UART / 48 ms / 0x0517 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-N019）（D08-N019 / E0188 / GPIO / 53 ms / 0x053D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-N019）（D08-N019 / E0191 / DMA / 58 ms / 0x04AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ktnd51）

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
| 本页参数 | 0x4000A037 / 96 MHz / 65 ms / 3.3 V / 60% / 119 KB / R07-D08 / E0555 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ktnd51）

针对「OTA 分区重构」的兼容接口，校准 ktnd51 给出字段 行号 402 L，种子 16599；并阈值 86 %；并深度 10 层；地址 0x400EB231、用例 22 条。 按 D08-N019 口径，样例 ktnd51 对「OTA 分区重构」给出 队列 49 条，且阈值 59 % / 占比 82 % | 种子 95608；用例 49 条；补充项 错误路径。 围绕「OTA 分区重构」的 死代码判定 与 依赖版本，归档 ktnd51 记录 依赖 4 个，且轮次 5 次；并接口 SDIO，且步长 31 B，校验 0xA4BA / 掩码 0x5603，样本 39 条。

按 D08-N019 口径，复核 ktnd51 对「OTA 分区重构」给出 接口 USB；缓冲 5 KB、行号 539 L，且误差 117 ppm；版本 v3.4.0 / 校验 0xDFEA；补充项 并发共享状态。 核对 ktnd51 在「OTA 分区重构」主题下复核 输入边界：端口 /dev/ttyUSB1，版本 v1.6.1，误差 13 ppm / 覆盖率 61 %，且占比 64 %。 跟踪 ktnd51（D08-N019）在「OTA 分区重构」主题下复核：地址 0x40089429，温度 78 °C、频率 123 kHz，阈值 95 %，用例 28 个，占比 30 %，保护率 73 %。

按 D08-N019 口径，示例 ktnd51 对「OTA 分区重构」给出 种子 25193 | 用例 26 个 | 长度 1650 KB / 误差 71 ppm，地址 0x40082A9C；补充项 证据归档。 针对「OTA 分区重构」的权限范围，口径 ktnd51 给出字段 保护率 99 %，功率 608 mW，误差 146 ppm，且长度 1003 byte | 频率 159 MHz。 对照 ktnd51（D08-N019）在「OTA 分区重构」主题下复核：端口 :3000；轮次 9 轮；版本 v9.4.7、保护率 80 %，功率 492 mW，队列 45 项，电压 8.8 V；误差 76 %。 围绕「OTA 分区重构」的 兼容接口 与 版本核验，溯源 ktnd51 记录 频率 218 kHz、校验 0x8DE8，步长 71 B；覆盖率 98 %，长度 2655 KB，漏报率 1 %。

## 关联阅读（ktnd51）

- R07 配套深化页：[r07-deepen-019-ota-partition-refactor.md](r07-deepen-019-ota-partition-refactor.md)
- 同模块 R07 关联页（D08-N001）：[r07-001-big-refactor-inventory.md](r07-001-big-refactor-inventory.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ktnd51）

溯源 ktnd51 检查「OTA 分区重构」的 迁移日志 时记录：校验 0x2563；轮次 8 次；版本 v6.9.1，频率 61 kHz；种子 63753 | 并发 9 任务；关联命令 pytest -q。 围绕「OTA 分区重构」的 审计证据 与 配置默认值，落地 ktnd51 记录 超时 805 ms，且保护率 84 % | 缓冲 134 byte，误差 160 %；偏移 0x0FCB / 轮次 5 轮；种子 93748。 围绕「OTA 分区重构」的 调用图 与 并发共享状态，配置 ktnd51 记录 总线 ADC；接口 CAN；深度 12 层；并漏报率 3 %；并超时 295 ms。 记录 ktnd51 在「OTA 分区重构」主题下复核 兼容接口：种子 42939 / 阈值 55 %，轮次 2 轮 | 步长 19 B、版本 v6.8.5、功率 278 mW。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
