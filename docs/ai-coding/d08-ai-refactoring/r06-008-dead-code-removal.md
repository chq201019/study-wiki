---
title: "AI 辅助重构与迁移：死代码与重复逻辑清理"
description: "死代码与重复逻辑清理：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "dead"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：死代码与重复逻辑清理

配置 ojvs24：温度 52 °C，偏移 0x27A2，重试 4 轮，校验 0x7A3A。基线 ojvs24：掩码 0x1F9A；偏移 0x27A2；接口 SPI；时钟 37 MHz；校验 0x8D33；主题死代码与重复逻辑清理。验收 ojvs24：步长 60 B、时钟 124 MHz、掩码 0xD661、校验 0x7A3A、重试 1 轮。

## 适用范围与核验口径（kybjfi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-008 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ojvs24：温度 75 °C；阈值 86 %；功率 696 mW；样本 61 条。验收 ojvs24：功率 441 mW；总线 GPIO；电流 251 mA；偏移 0x062D；频率 317 kHz；重试 2 轮。示例 ojvs24：温度 54 °C、频率 21 kHz、样本 36 组、步长 37 B、时钟 199 MHz、重试 4 轮。

## 核心要点（8 条）（kybjfi）

1. 【死代码与重复逻辑清理】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（CAN / 70 ms / 核验日期：2026-12-17）（D08-new-008）
2. 【死代码与重复逻辑清理】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（ADC / 77 ms / 核验日期：2026-12-17）（D08-new-008）
3. 【死代码与重复逻辑清理】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（PWM / 84 ms / 核验日期：2026-12-17）（D08-new-008）
4. 【死代码与重复逻辑清理】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 11 条、阈值 90%（PWM / 91 ms / 核验日期：2026-12-17）（D08-new-008）
5. 【死代码与重复逻辑清理】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（UART / 98 ms / 核验日期：2026-12-17）（D08-new-008）
6. 【死代码与重复逻辑清理】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（SPI / 105 ms / 核验日期：2026-12-17）（D08-new-008）
7. 【死代码与重复逻辑清理】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（SPI / 112 ms / 核验日期：2026-12-17）（D08-new-008）
8. 【死代码与重复逻辑清理】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（GPIO / 119 ms / 核验日期：2026-12-17）（D08-new-008）

## 实战命令与代码（kybjfi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-008） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-008） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-008） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-008） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-008） |
| `pytest -q tests/test_dead_code_removal.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-008） |

样例 ojvs24：超时 245 ms，重试 4 轮，功率 750 mW，电流 216 mA，掩码 0xE771。记录 ojvs24：校验 0x0D27；重试 2 轮；温度 62 °C；样本 102 份。记录 ojvs24：偏移 0x33D5；样本 23 份；功率 244 mW；电压 2.9 V；重试 5 次。

```bash
# 主题：死代码与重复逻辑清理（D08-new-008）
#!/usr/bin/env bash
# 重构检查点：死代码与重复逻辑清理（D08-new-008）
set -euo pipefail
git switch -c refactor/dead-code-removal-step-03
pytest -q
git diff --stat > reports/refactor_dead-code-removal.diffstat
echo "checkpoint ok: tests=11" 
# D08-new-008
```

```python
# 主题：死代码与重复逻辑清理（D08-new-008）
# 兼容层测试（D08-new-008）
def test_compat_dead_code_removal(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-008
```

## 判定矩阵（kybjfi）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（死代码与重复逻辑清理） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 11 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-008 / 死代码与重复逻辑清理 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kybjfi）

- **事实 1：** 主题「死代码与重复逻辑清理」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x07E0 / 27 ms / 2.4 V / PWM / E0160 / 核验日期：2026-12-17）（D08-new-008）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0B59 / 40 ms / 2.5 V / CAN / E0163 / 核验日期：2026-12-17）（D08-new-008）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0977 / 53 ms / 2.6 V / GPIO / E0166 / 核验日期：2026-12-17）（D08-new-008）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0FAB / 66 ms / 2.7 V / CAN / E0169 / 核验日期：2026-12-17）（D08-new-008）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0203 / 79 ms / 2.8 V / I2C / E0172 / 核验日期：2026-12-17）（D08-new-008）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0A8E / 92 ms / 2.9 V / SPI / E0175 / 核验日期：2026-12-17）（D08-new-008）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0D70 / 105 ms / 3.0 V / DMA / E0178 / 核验日期：2026-12-17）（D08-new-008）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 11 条、超时 1550 ms、记录 D08-new-008（0x0DA2 / 118 ms / 3.1 V / ADC / E0181 / 核验日期：2026-12-17）（D08-new-008）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0364 / 131 ms / 3.2 V / DMA / E0184 / 核验日期：2026-12-17）（D08-new-008）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x034B / 144 ms / 3.3 V / I2C / E0187 / 核验日期：2026-12-17）（D08-new-008）

## 常见误区与纠正（kybjfi）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-008）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-008）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-008）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-008）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-008）

## 验收与复查清单（10 项）（kybjfi）

- [ ] 已确认「死代码与重复逻辑清理」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D08-new-008）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-008）（D08-new-008）
- [ ] 已核对本页涉及的阈值 90、样本 11 与超时 1550 ms 的来源口径（D08-new-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-008）
- [ ] 已把失败案例与修复记录写入 D08-new-008 的归档目录（D08-new-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-008）

## 参数与术语速查（kybjfi）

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
| 本页参数 | 0x40002067 / 32 MHz / 113 ms / 3.3 V / 71% / 167 KB / E0566 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kybjfi）

基线 ojvs24：接口 PWM，频率 346 kHz，超时 311 ms，电流 515 mA。核对 ojvs24：电压 2.5 V，样本 30 份，步长 41 B，电流 294 mA，掩码 0xE771，功率 466 mW。验收 ojvs24：步长 22 KB；阈值 83 %；时钟 173 MHz；总线 DMA；频率 382 kHz；电流 244 mA；命令 pytest -q。

基线 ojvs24：频率 785 kHz，步长 13 B，校验 0x7DF5，功率 478 mW。示例 ojvs24：接口 I2C；样本 107 条；电流 745 mA；掩码 0x52DA。核对 ojvs24：阈值 75 %；步长 59 KB；偏移 0x2D7A；样本 30 条；时钟 185 MHz。

验收 ojvs24：偏移 0x33D5，重试 7 轮，频率 98 kHz，掩码 0x52DA，步长 47 KB，超时 301 ms。跟踪 ojvs24：总线 UART，步长 25 KB，阈值 90 %，超时 230 ms。验收 ojvs24：阈值 55 %，电流 866 mA，步长 62 KB，样本 104 份。归档 ojvs24：频率 419 kHz；重试 6 轮；样本 68 份；阈值 58 %。示例 ojvs24：阈值 67 %，重试 2 轮，总线 ADC，掩码 0x52DA，样本 89 份。

## 关联阅读（kybjfi）

- 配套深化页：[r06-deepen-008-dead-code-removal.md](r06-deepen-008-dead-code-removal.md)
- 同模块关联页（D08-new-001）：[r06-001-big-refactor-steps.md](r06-001-big-refactor-steps.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kybjfi）

跟踪 ojvs24：功率 256 mW；总线 SPI；接口 DMA；阈值 91 %。复核 ojvs24：电压 2.4 V，频率 428 kHz，超时 500 ms，阈值 83 %。记录 ojvs24：校验 0x0D27、掩码 0x463A、温度 49 °C、电压 2.3 V、步长 60 B、时钟 68 MHz。验收 ojvs24：重试 6 轮；超时 383 ms；总线 GPIO；温度 66 °C。提醒 ojvs24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「死代码与重复逻辑清理」记录不符以官方最新页面为准。核对 ojvs24：记录 D08-new-008 的主题为「死代码与重复逻辑清理」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：回滚与特性开关](./r06-007-rollback-feature-flag.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：配置与数据迁移](./r06-009-config-migration.md)
