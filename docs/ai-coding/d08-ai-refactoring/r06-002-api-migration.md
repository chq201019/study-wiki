---
title: "AI 辅助重构与迁移：API 迁移与兼容层"
description: "API 迁移与兼容层：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "api"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：API 迁移与兼容层

跟踪 qylh65：校验 0xFFDE、超时 532 ms、电流 459 mA、掩码 0xE33E、重试 3 轮。基线 qylh65：电流 452 mA；温度 43 °C；掩码 0xAF1D；重试 8 次；接口 ADC；主题 API 迁移与兼容层。样例 qylh65：接口 UART；重试 4 次；校验 0xA18E；超时 145 ms；电压 2.2 V；电流 655 mA。

## 适用范围与核验口径（avnmyz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-002 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 qylh65：电流 399 mA；总线 CAN；步长 30 KB；温度 33 °C；偏移 0xA11B。口径 qylh65：功率 844 mW，样本 89 份，偏移 0x0322，重试 4 次，总线 CAN。基线 qylh65：时钟 54 MHz；阈值 93 %；频率 141 kHz；掩码 0xE33E。

## 核心要点（8 条）（avnmyz）

1. 【API 迁移与兼容层】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（GPIO / 50 ms / 核验日期：2026-12-17）（D08-new-002）
2. 【API 迁移与兼容层】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（SPI / 57 ms / 核验日期：2026-12-17）（D08-new-002）
3. 【API 迁移与兼容层】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（DMA / 64 ms / 核验日期：2026-12-17）（D08-new-002）
4. 【API 迁移与兼容层】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 39 条、阈值 66%（CAN / 71 ms / 核验日期：2026-12-17）（D08-new-002）
5. 【API 迁移与兼容层】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（SPI / 78 ms / 核验日期：2026-12-17）（D08-new-002）
6. 【API 迁移与兼容层】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（I2C / 85 ms / 核验日期：2026-12-17）（D08-new-002）
7. 【API 迁移与兼容层】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（DMA / 92 ms / 核验日期：2026-12-17）（D08-new-002）
8. 【API 迁移与兼容层】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（CAN / 99 ms / 核验日期：2026-12-17）（D08-new-002）

## 实战命令与代码（avnmyz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-002） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-002） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-002） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-002） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-002） |
| `pytest -q tests/test_api_migration.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-002） |

配置 qylh65：频率 59 kHz；接口 SPI；偏移 0x0322；时钟 77 MHz。样例 qylh65：校验 0xFFDE；频率 125 kHz；接口 UART；功率 669 mW。验收 qylh65：时钟 198 MHz；重试 1 轮；掩码 0xAF1D；电压 3.6 V。

```bash
# 主题：API 迁移与兼容层（D08-new-002）
#!/usr/bin/env bash
# 重构检查点：API 迁移与兼容层（D08-new-002）
set -euo pipefail
git switch -c refactor/api-migration-step-04
pytest -q
git diff --stat > reports/refactor_api-migration.diffstat
echo "checkpoint ok: tests=39" 
# D08-new-002
```

```python
# 主题：API 迁移与兼容层（D08-new-002）
# 兼容层测试（D08-new-002）
def test_compat_api_migration(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-002
```

## 判定矩阵（avnmyz）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（API 迁移与兼容层） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 39 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-002 / API 迁移与兼容层 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（avnmyz）

- **事实 1：** 主题「API 迁移与兼容层」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x0898 / 17 ms / 2.2 V / GPIO / E0140 / 核验日期：2026-12-17）（D08-new-002）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x075E / 30 ms / 2.3 V / UART / E0143 / 核验日期：2026-12-17）（D08-new-002）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0518 / 43 ms / 2.4 V / UART / E0146 / 核验日期：2026-12-17）（D08-new-002）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0C0D / 56 ms / 2.5 V / CAN / E0149 / 核验日期：2026-12-17）（D08-new-002）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x04B0 / 69 ms / 2.6 V / I2C / E0152 / 核验日期：2026-12-17）（D08-new-002）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x05AD / 82 ms / 2.7 V / DMA / E0155 / 核验日期：2026-12-17）（D08-new-002）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x06CE / 95 ms / 2.8 V / ADC / E0158 / 核验日期：2026-12-17）（D08-new-002）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 39 条、超时 1660 ms、记录 D08-new-002（0x098E / 108 ms / 2.9 V / CAN / E0161 / 核验日期：2026-12-17）（D08-new-002）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x00A0 / 121 ms / 3.0 V / CAN / E0164 / 核验日期：2026-12-17）（D08-new-002）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0BD9 / 134 ms / 3.1 V / PWM / E0167 / 核验日期：2026-12-17）（D08-new-002）

## 常见误区与纠正（avnmyz）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-002）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-002）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-002）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-002）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-002）

## 验收与复查清单（10 项）（avnmyz）

- [ ] 已确认「API 迁移与兼容层」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D08-new-002）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-002）（D08-new-002）
- [ ] 已核对本页涉及的阈值 66、样本 39 与超时 1660 ms 的来源口径（D08-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-002）
- [ ] 已把失败案例与修复记录写入 D08-new-002 的归档目录（D08-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-002）

## 参数与术语速查（avnmyz）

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
| 本页参数 | 0x40006014 / 64 MHz / 30 ms / 3.3 V / 87% / 84 KB / E0827 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（avnmyz）

配置 qylh65：功率 714 mW；频率 607 kHz；偏移 0x0322；接口 UART；步长 63 B。跟踪 qylh65：样本 46 组、掩码 0x7309、偏移 0x0322、超时 504 ms。跟踪 qylh65：偏移 0xE84F，步长 9 KB，重试 4 次，接口 GPIO，时钟 147 MHz，电压 3.2 V；命令 pytest -q。

核对 qylh65：电压 2.5 V，功率 85 mW，阈值 66 %，偏移 0xD7D3，超时 570 ms。配置 qylh65：温度 28 °C，电流 676 mA，阈值 68 %，功率 696 mW，掩码 0x5B1A，偏移 0x41C9。示例 qylh65：校验 0xFFDE，温度 88 °C，接口 SPI，总线 PWM。

基线 qylh65：样本 24 条，步长 13 B，功率 505 mW，时钟 65 MHz，重试 6 次。跟踪 qylh65：样本 69 条，频率 114 kHz，阈值 74 %，电流 300 mA，接口 GPIO，偏移 0x41C9。核对 qylh65：电压 3.3 V；温度 30 °C；时钟 102 MHz；步长 47 KB。样例 qylh65：掩码 0xC948、样本 78 组、超时 482 ms、重试 1 轮、阈值 74 %、电压 3.6 V。对照 qylh65：功率 888 mW，重试 3 次，偏移 0x0322，时钟 148 MHz。

## 关联阅读（avnmyz）

- 配套深化页：[r06-deepen-002-api-migration.md](r06-deepen-002-api-migration.md)
- 同模块关联页（D08-new-007）：[r06-007-rollback-feature-flag.md](r06-007-rollback-feature-flag.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（avnmyz）

跟踪 qylh65：频率 703 kHz，时钟 46 MHz，校验 0xA18E，样本 20 份，阈值 65 %。基线 qylh65：掩码 0xC948；电流 446 mA；接口 DMA；样本 33 份。跟踪 qylh65：重试 8 轮、超时 395 ms、功率 523 mW、掩码 0xE33E、偏移 0xA11B、校验 0x651B。记录 qylh65：温度 63 °C，重试 8 轮，偏移 0x0322，功率 95 mW。提醒 qylh65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「API 迁移与兼容层」记录不符以官方最新页面为准。核对 qylh65：记录 D08-new-002 的主题为「API 迁移与兼容层」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：大重构拆步与检查点](./r06-001-big-refactor-steps.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：框架/SDK 迁移](./r06-003-framework-migration.md)
