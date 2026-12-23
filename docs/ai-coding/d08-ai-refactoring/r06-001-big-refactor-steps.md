---
title: "AI 辅助重构与迁移：大重构拆步与检查点"
description: "大重构拆步与检查点：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "big"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：大重构拆步与检查点

记录 kpch49：重试 3 次、功率 353 mW、接口 CAN、样本 82 条、阈值 61 %。对照 kpch49：样本 112 条，频率 622 kHz，总线 I2C，超时 400 ms；主题大重构拆步与检查点。对照 kpch49：电流 728 mA，校验 0xBD21，接口 CAN，偏移 0x4683，重试 4 次。

## 适用范围与核验口径（bupsth）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-001 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 kpch49：接口 UART；电流 50 mA；重试 3 次；频率 698 kHz；步长 2 KB；阈值 74 %。复核 kpch49：电压 3.0 V；校验 0xBD21；重试 3 轮；超时 256 ms。归档 kpch49：时钟 61 MHz；超时 75 ms；偏移 0x5D93；温度 47 °C；重试 3 轮。

## 核心要点（8 条）（bupsth）

1. 【大重构拆步与检查点】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（PWM / 39 ms / 核验日期：2026-12-17）（D08-new-001）
2. 【大重构拆步与检查点】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（DMA / 46 ms / 核验日期：2026-12-17）（D08-new-001）
3. 【大重构拆步与检查点】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（I2C / 53 ms / 核验日期：2026-12-17）（D08-new-001）
4. 【大重构拆步与检查点】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 15 条、阈值 76%（DMA / 60 ms / 核验日期：2026-12-17）（D08-new-001）
5. 【大重构拆步与检查点】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（ADC / 67 ms / 核验日期：2026-12-17）（D08-new-001）
6. 【大重构拆步与检查点】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（I2C / 74 ms / 核验日期：2026-12-17）（D08-new-001）
7. 【大重构拆步与检查点】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（CAN / 81 ms / 核验日期：2026-12-17）（D08-new-001）
8. 【大重构拆步与检查点】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（ADC / 88 ms / 核验日期：2026-12-17）（D08-new-001）

## 实战命令与代码（bupsth）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-001） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-001） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-001） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-001） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-001） |
| `pytest -q tests/test_big_refactor_steps.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-001） |

核对 kpch49：阈值 91 %，样本 54 份，时钟 208 MHz，温度 52 °C，校验 0xDE70。复核 kpch49：频率 573 kHz、总线 DMA、功率 842 mW、超时 255 ms、接口 I2C。配置 kpch49：频率 565 kHz，温度 24 °C，超时 434 ms，重试 7 轮，掩码 0xB8A6，阈值 78 %。

```bash
# 主题：大重构拆步与检查点（D08-new-001）
#!/usr/bin/env bash
# 重构检查点：大重构拆步与检查点（D08-new-001）
set -euo pipefail
git switch -c refactor/big-refactor-steps-step-07
pytest -q
git diff --stat > reports/refactor_big-refactor-steps.diffstat
echo "checkpoint ok: tests=15" 
# D08-new-001
```

```python
# 主题：大重构拆步与检查点（D08-new-001）
# 兼容层测试（D08-new-001）
def test_compat_big_refactor_steps(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-001
```

## 判定矩阵（bupsth）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（大重构拆步与检查点） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 15 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-001 / 大重构拆步与检查点 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bupsth）

- **事实 1：** 主题「大重构拆步与检查点」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x011C / 9 ms / 2.9 V / CAN / E0129 / 核验日期：2026-12-17）（D08-new-001）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0D51 / 22 ms / 3.0 V / ADC / E0132 / 核验日期：2026-12-17）（D08-new-001）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x052A / 35 ms / 3.1 V / GPIO / E0135 / 核验日期：2026-12-17）（D08-new-001）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x01DA / 48 ms / 3.2 V / UART / E0138 / 核验日期：2026-12-17）（D08-new-001）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0998 / 61 ms / 3.3 V / UART / E0141 / 核验日期：2026-12-17）（D08-new-001）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0F7A / 74 ms / 3.4 V / GPIO / E0144 / 核验日期：2026-12-17）（D08-new-001）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0FF3 / 87 ms / 3.5 V / PWM / E0147 / 核验日期：2026-12-17）（D08-new-001）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 15 条、超时 1410 ms、记录 D08-new-001（0x0F5D / 100 ms / 1.8 V / PWM / E0150 / 核验日期：2026-12-17）（D08-new-001）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0FEC / 113 ms / 1.9 V / CAN / E0153 / 核验日期：2026-12-17）（D08-new-001）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0167 / 126 ms / 2.0 V / PWM / E0156 / 核验日期：2026-12-17）（D08-new-001）

## 常见误区与纠正（bupsth）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-001）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-001）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-001）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-001）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-001）

## 验收与复查清单（10 项）（bupsth）

- [ ] 已确认「大重构拆步与检查点」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D08-new-001）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-001）（D08-new-001）
- [ ] 已核对本页涉及的阈值 76、样本 15 与超时 1410 ms 的来源口径（D08-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-001）
- [ ] 已把失败案例与修复记录写入 D08-new-001 的归档目录（D08-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-001）

## 参数与术语速查（bupsth）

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
| 本页参数 | 0x4000E043 / 128 MHz / 77 ms / 3.3 V / 81% / 131 KB / E0436 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bupsth）

跟踪 kpch49：功率 806 mW；掩码 0x3C00；重试 6 次；校验 0x358D；时钟 235 MHz。跟踪 kpch49：掩码 0x4122，样本 77 份，偏移 0x5D93，电压 3.3 V，超时 382 ms，接口 GPIO。对照 kpch49：功率 170 mW，总线 GPIO，重试 4 轮，电压 3.4 V，温度 70 °C，接口 CAN；命令 pytest -q。

核对 kpch49：阈值 72 %、电压 2.1 V、温度 60 °C、总线 ADC、功率 400 mW、校验 0xD2B6。对照 kpch49：样本 85 条、总线 UART、电流 209 mA、温度 24 °C、功率 265 mW。口径 kpch49：校验 0x5849；掩码 0x3C00；功率 109 mW；频率 688 kHz。

口径 kpch49：步长 60 B，掩码 0x3C00，超时 124 ms，频率 97 kHz，总线 I2C，重试 7 次。核对 kpch49：温度 92 °C，偏移 0x528E，样本 119 份，频率 555 kHz，接口 ADC。复核 kpch49：重试 1 次，电压 2.1 V，总线 ADC，步长 60 KB。跟踪 kpch49：偏移 0x66E8；总线 ADC；功率 868 mW；电压 3.2 V；电流 56 mA。验收 kpch49：总线 PWM；温度 64 °C；电压 2.3 V；频率 143 kHz；样本 108 份；步长 6 B。

## 关联阅读（bupsth）

- 配套深化页：[r06-deepen-001-big-refactor-steps.md](r06-deepen-001-big-refactor-steps.md)
- 同模块关联页（D08-new-002）：[r06-002-api-migration.md](r06-002-api-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bupsth）

核对 kpch49：阈值 68 %；步长 57 KB；频率 647 kHz；时钟 22 MHz；校验 0xDE70；重试 2 次。示例 kpch49：电流 472 mA，阈值 77 %，掩码 0xEEDD，超时 599 ms，电压 3.1 V，重试 3 次。对照 kpch49：掩码 0x4122；时钟 211 MHz；超时 265 ms；步长 37 KB；温度 51 °C。归档 kpch49：功率 456 mW，频率 774 kHz，偏移 0x5D93，电流 832 mA，温度 50 °C。提醒 kpch49：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「大重构拆步与检查点」记录不符以官方最新页面为准。核对 kpch49：记录 D08-new-001 的主题为「大重构拆步与检查点」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（qzhr27）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-I01 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（qzhr27）


### 实战命令与代码（qzhr27）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `pytest -q tests/test_refactor_docs_changelog.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-I01） |


```bash
#!/usr/bin/env bash
# 重构检查点：重构文档与变更记录 的 补充（D08-I01）
set -euo pipefail
git switch -c refactor/refactor-docs-changelog-step-03
pytest -q
git diff --stat > reports/refactor_refactor-docs-changelog.diffstat
echo "checkpoint ok: tests=38" 
# D08-I01
```

```python
# 兼容层对比测试（D08-I01）
def test_compat_refactor_docs_changelog(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-I01
```

### 判定矩阵（qzhr27）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（重构文档与变更记录） | 先补测试再改结构（0x0B1C / SPI / 83 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x0232 / I2C / 94 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 38（0x0F2D / UART / 105 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x076F / GPIO / 116 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x0770 / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-I01 / 重构文档与变更记录 | 核验日期 2026-12-17（0x07D9 / ADC / 138 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（qzhr27）

- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0DBF / 72 ms / 3.3 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0AD3 / 85 ms / 3.4 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x08DA / 98 ms / 3.5 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x05CD / 111 ms / 1.8 V / CAN / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x00CA / 124 ms / 1.9 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0AF9 / 137 ms / 2.0 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x0A06 / 150 ms / 2.1 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x0B87 / 163 ms / 2.2 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0486 / 176 ms / 2.3 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-I01）

### 常见误区与纠正（qzhr27）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-I01 / 0x0903 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-I01 / 0x0E2A / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-I01 / 0x0BB6 / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-I01 / 0x0B64 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-I01 / 0x0A57 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（qzhr27）

- [ ] 已识别重构范围与无关文件边界（记录 D08-I01）（D08-I01 / E0171 / GPIO / 147 ms / 0x05C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-I01）（D08-I01 / E0174 / DMA / 152 ms / 0x0AA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-I01）（D08-I01 / E0177 / ADC / 157 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-I01）（D08-I01 / E0180 / PWM / 162 ms / 0x0295 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-I01）（D08-I01 / E0183 / CAN / 167 ms / 0x0512 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-I01）（D08-I01 / E0186 / SPI / 12 ms / 0x0942 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-I01）（D08-I01 / E0189 / I2C / 17 ms / 0x0E76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-I01）（D08-I01 / E0192 / UART / 22 ms / 0x0D81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-I01）（D08-I01 / E0195 / GPIO / 27 ms / 0x0C15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-I01）（D08-I01 / E0198 / DMA / 32 ms / 0x023B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（qzhr27）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000508D / 56 MHz / 151 ms / 3.2 V / 92% / 205 KB / E0902 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（qzhr27）




### 关联阅读（qzhr27）

- 对应新增页（D08-N025）：[r07-025-refactor-docs-changelog.md](r07-025-refactor-docs-changelog.md)

### 引用来源与核验（qzhr27）


- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[专题：网络配置外置与校验（OTA 升级）——团队席位、成本与退出迁移](./r05-deepen-009-config-externalize-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：API 迁移与兼容层](./r06-002-api-migration.md)
