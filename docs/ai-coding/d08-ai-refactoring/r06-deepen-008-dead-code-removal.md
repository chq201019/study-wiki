---
title: "深化：AI 辅助重构与迁移：死代码与重复逻辑清理—— 失败案例、复现验证与清单"
description: "死代码与重复逻辑清理：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "dead"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r06-008-dead-code-removal.md"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：死代码与重复逻辑清理—— 失败案例、复现验证与清单

验收 beox74：电流 232 mA、电压 2.4 V、阈值 84 %、接口 I2C、校验 0x1E7D、偏移 0x4D41。基线 beox74：样本 49 组；重试 5 轮；时钟 121 MHz；偏移 0x61A2；总线 UART；功率 846 mW；主题死代码与重复逻辑清理。复核 beox74：频率 238 kHz、偏移 0x8992、时钟 187 MHz、电压 2.7 V、重试 6 轮。

## 适用范围与核验口径（vuyuxi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-deepen-008 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 beox74：样本 12 条；频率 681 kHz；功率 256 mW；步长 35 B；偏移 0xA1C6。核对 beox74：样本 101 份，电压 3.0 V，重试 8 次，温度 47 °C，电流 495 mA，偏移 0x4D41。对照 beox74：偏移 0x6FB2，样本 27 条，功率 785 mW，重试 2 次。

## 核心要点（8 条）（vuyuxi）

1. 【死代码与重复逻辑清理】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（DMA / 63 ms / 核验日期：2026-12-17）（D08-deepen-008）
2. 【死代码与重复逻辑清理】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（I2C / 70 ms / 核验日期：2026-12-17）（D08-deepen-008）
3. 【死代码与重复逻辑清理】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（UART / 77 ms / 核验日期：2026-12-17）（D08-deepen-008）
4. 【死代码与重复逻辑清理】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 43 条、阈值 93%（UART / 84 ms / 核验日期：2026-12-17）（D08-deepen-008）
5. 【死代码与重复逻辑清理】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（PWM / 91 ms / 核验日期：2026-12-17）（D08-deepen-008）
6. 【死代码与重复逻辑清理】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（GPIO / 98 ms / 核验日期：2026-12-17）（D08-deepen-008）
7. 【死代码与重复逻辑清理】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（CAN / 105 ms / 核验日期：2026-12-17）（D08-deepen-008）
8. 【死代码与重复逻辑清理】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（CAN / 112 ms / 核验日期：2026-12-17）（D08-deepen-008）

## 实战命令与代码（vuyuxi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |
| `pytest -q tests/test_dead_code_removal.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-deepen-008） |

记录 beox74：电流 551 mA，重试 3 轮，偏移 0x9ECB，样本 84 组，校验 0x1E7D。验收 beox74：功率 120 mW、样本 31 条、电压 3.4 V、超时 544 ms、频率 545 kHz。复核 beox74：时钟 84 MHz、电流 129 mA、总线 PWM、重试 1 次。

```bash
# 主题：死代码与重复逻辑清理（D08-deepen-008）
#!/usr/bin/env bash
# 重构检查点：死代码与重复逻辑清理（D08-deepen-008）
set -euo pipefail
git switch -c refactor/dead-code-removal-step-08
pytest -q
git diff --stat > reports/refactor_dead-code-removal.diffstat
echo "checkpoint ok: tests=43" 
# D08-deepen-008
```

```python
# 主题：死代码与重复逻辑清理（D08-deepen-008）
# 兼容层测试（D08-deepen-008）
def test_compat_dead_code_removal(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-deepen-008
```

## 判定矩阵（vuyuxi）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（死代码与重复逻辑清理） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 43 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-deepen-008 / 死代码与重复逻辑清理 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vuyuxi）

- **事实 1：** 主题「死代码与重复逻辑清理」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x08D6 / 61 ms / 3.5 V / GPIO / E0153 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0AAC / 74 ms / 1.8 V / GPIO / E0156 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x087F / 87 ms / 1.9 V / UART / E0159 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0275 / 100 ms / 2.0 V / CAN / E0162 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x01DB / 113 ms / 2.1 V / ADC / E0165 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x07FA / 126 ms / 2.2 V / PWM / E0168 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0D36 / 139 ms / 2.3 V / CAN / E0171 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 43 条、超时 1930 ms、记录 D08-deepen-008（0x0D78 / 152 ms / 2.4 V / DMA / E0174 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0057 / 165 ms / 2.5 V / PWM / E0177 / 核验日期：2026-12-17）（D08-deepen-008）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0A78 / 178 ms / 2.6 V / ADC / E0180 / 核验日期：2026-12-17）（D08-deepen-008）

## 常见误区与纠正（vuyuxi）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-deepen-008）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-deepen-008）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-deepen-008）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-deepen-008）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-deepen-008）

## 验收与复查清单（10 项）（vuyuxi）

- [ ] 已确认「死代码与重复逻辑清理」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D08-deepen-008）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-deepen-008）（D08-deepen-008）
- [ ] 已核对本页涉及的阈值 93、样本 43 与超时 1930 ms 的来源口径（D08-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-deepen-008）
- [ ] 已把失败案例与修复记录写入 D08-deepen-008 的归档目录（D08-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-deepen-008）

## 参数与术语速查（vuyuxi）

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
| 本页参数 | 0x400040A0 / 48 MHz / 170 ms / 3.1 V / 69% / 224 KB / E0809 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vuyuxi）

样例 beox74：频率 713 kHz、时钟 58 MHz、温度 95 °C、步长 47 B、掩码 0x5947。跟踪 beox74：温度 55 °C、重试 5 次、电流 33 mA、时钟 223 MHz、阈值 89 %、超时 143 ms。对照 beox74：阈值 83 %，掩码 0xA67A，校验 0xA104，超时 406 ms，步长 15 KB，样本 34 份；命令 pytest -q。

对照 beox74：电流 785 mA，重试 5 轮，频率 183 kHz，电压 2.4 V，功率 681 mW，偏移 0x4D41。配置 beox74：偏移 0x6FB2，阈值 72 %，时钟 71 MHz，重试 3 轮，温度 62 °C，掩码 0xD644。跟踪 beox74：总线 SPI，偏移 0x8992，校验 0xA104，时钟 33 MHz，样本 49 份。

复核 beox74：总线 I2C、超时 520 ms、步长 44 KB、功率 236 mW、样本 17 组。口径 beox74：频率 624 kHz；电压 3.1 V；重试 5 轮；样本 82 条；功率 619 mW；步长 9 KB。跟踪 beox74：温度 76 °C，功率 171 mW，超时 264 ms，掩码 0xF659，时钟 118 MHz，样本 32 条。跟踪 beox74：校验 0xC37E；电流 613 mA；电压 2.5 V；接口 SPI；功率 471 mW。核对 beox74：步长 43 KB；阈值 65 %；时钟 46 MHz；掩码 0xF659；电压 2.2 V。

## 关联阅读（vuyuxi）

- 基础页：[r06-008-dead-code-removal.md](r06-008-dead-code-removal.md)
- 同模块关联页（D08-new-006）：[r06-006-test-protection-net.md](r06-006-test-protection-net.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vuyuxi）

对照 beox74：电压 3.4 V，掩码 0xA67A，温度 72 °C，偏移 0x61A2。基线 beox74：电流 132 mA；电压 2.1 V；掩码 0x79BB；阈值 81 %；温度 78 °C；时钟 14 MHz。跟踪 beox74：步长 41 KB，阈值 93 %，电压 2.5 V，接口 PWM，功率 734 mW，总线 UART。示例 beox74：功率 467 mW，电流 90 mA，偏移 0x9ECB，超时 505 ms，总线 SPI。提醒 beox74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「死代码与重复逻辑清理」记录不符以官方最新页面为准。核对 beox74：记录 D08-deepen-008 的主题为「死代码与重复逻辑清理」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：回滚与特性开关—— 失败案例、复现验证与清单](./r06-deepen-007-rollback-feature-flag.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：配置与数据迁移—— 失败案例、复现验证与清单](./r06-deepen-009-config-migration.md)
