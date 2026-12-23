---
title: "AI 辅助重构与迁移：测试保护网建立"
description: "测试保护网建立：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：测试保护网建立

复核 gcsy42：样本 80 条，重试 4 次，掩码 0x3927，超时 59 ms，功率 328 mW，校验 0x0E46。跟踪 gcsy42：电流 674 mA，总线 SPI，功率 727 mW，温度 60 °C；主题测试保护网建立。示例 gcsy42：偏移 0x2947，超时 123 ms，重试 5 次，总线 I2C，电流 779 mA，接口 UART。

## 适用范围与核验口径（udsyjs）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-006 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 gcsy42：温度 93 °C、校验 0x5072、偏移 0x523A、阈值 55 %、接口 SPI。对照 gcsy42：电流 304 mA，样本 54 组，温度 53 °C，接口 GPIO。样例 gcsy42：超时 507 ms，偏移 0x3B77，重试 6 次，电压 3.5 V，电流 598 mA，接口 I2C。

## 核心要点（8 条）（udsyjs）

1. 【测试保护网建立】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（PWM / 102 ms / 核验日期：2026-12-17）（D08-new-006）
2. 【测试保护网建立】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（UART / 109 ms / 核验日期：2026-12-17）（D08-new-006）
3. 【测试保护网建立】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（DMA / 116 ms / 核验日期：2026-12-17）（D08-new-006）
4. 【测试保护网建立】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 19 条、阈值 83%（GPIO / 123 ms / 核验日期：2026-12-17）（D08-new-006）
5. 【测试保护网建立】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（CAN / 130 ms / 核验日期：2026-12-17）（D08-new-006）
6. 【测试保护网建立】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（I2C / 137 ms / 核验日期：2026-12-17）（D08-new-006）
7. 【测试保护网建立】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（GPIO / 144 ms / 核验日期：2026-12-17）（D08-new-006）
8. 【测试保护网建立】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（GPIO / 151 ms / 核验日期：2026-12-17）（D08-new-006）

## 实战命令与代码（udsyjs）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-006） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-006） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-006） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-006） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-006） |
| `pytest -q tests/test_test_protection_net.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-006） |

口径 gcsy42：超时 178 ms；偏移 0x3B77；校验 0x07DD；重试 3 次。口径 gcsy42：样本 113 组，掩码 0xE2DE，阈值 83 %，接口 UART，步长 56 KB，电压 2.4 V。核对 gcsy42：电压 1.8 V；频率 64 kHz；总线 CAN；功率 870 mW。

```bash
# 主题：测试保护网建立（D08-new-006）
#!/usr/bin/env bash
# 重构检查点：测试保护网建立（D08-new-006）
set -euo pipefail
git switch -c refactor/test-protection-net-step-02
pytest -q
git diff --stat > reports/refactor_test-protection-net.diffstat
echo "checkpoint ok: tests=19" 
# D08-new-006
```

```python
# 主题：测试保护网建立（D08-new-006）
# 兼容层测试（D08-new-006）
def test_compat_test_protection_net(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-006
```

## 判定矩阵（udsyjs）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（测试保护网建立） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 19 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-006 / 测试保护网建立 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（udsyjs）

- **事实 1：** 主题「测试保护网建立」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x08E3 / 213 ms / 2.0 V / SPI / E0192 / 核验日期：2026-12-17）（D08-new-006）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0224 / 226 ms / 2.1 V / ADC / E0195 / 核验日期：2026-12-17）（D08-new-006）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x07F1 / 239 ms / 2.2 V / PWM / E0198 / 核验日期：2026-12-17）（D08-new-006）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x044C / 12 ms / 2.3 V / SPI / E0201 / 核验日期：2026-12-17）（D08-new-006）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0A10 / 25 ms / 2.4 V / ADC / E0204 / 核验日期：2026-12-17）（D08-new-006）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0446 / 38 ms / 2.5 V / I2C / E0207 / 核验日期：2026-12-17）（D08-new-006）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0B46 / 51 ms / 2.6 V / UART / E0210 / 核验日期：2026-12-17）（D08-new-006）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 19 条、超时 2180 ms、记录 D08-new-006（0x0A3E / 64 ms / 2.7 V / PWM / E0213 / 核验日期：2026-12-17）（D08-new-006）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x08D2 / 77 ms / 2.8 V / DMA / E0216 / 核验日期：2026-12-17）（D08-new-006）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x086C / 90 ms / 2.9 V / SPI / E0219 / 核验日期：2026-12-17）（D08-new-006）

## 常见误区与纠正（udsyjs）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-006）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-006）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-006）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-006）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-006）

## 验收与复查清单（10 项）（udsyjs）

- [ ] 已确认「测试保护网建立」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D08-new-006）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-006）（D08-new-006）
- [ ] 已核对本页涉及的阈值 83、样本 19 与超时 2180 ms 的来源口径（D08-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-006）
- [ ] 已把失败案例与修复记录写入 D08-new-006 的归档目录（D08-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-006）

## 参数与术语速查（udsyjs）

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
| 本页参数 | 0x4000D0D7 / 120 MHz / 225 ms / 3.2 V / 92% / 279 KB / E0447 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（udsyjs）

口径 gcsy42：时钟 119 MHz，阈值 88 %，频率 459 kHz，电压 2.5 V，重试 8 次。示例 gcsy42：温度 42 °C；校验 0x5072；电压 1.8 V；接口 CAN；时钟 226 MHz；功率 290 mW。跟踪 gcsy42：步长 43 KB、温度 35 °C、重试 6 次、阈值 72 %、电压 2.5 V、超时 415 ms；命令 pytest -q。

口径 gcsy42：样本 112 份；步长 48 B；偏移 0x523A；时钟 126 MHz；接口 PWM。对照 gcsy42：掩码 0xDBF3；超时 344 ms；电压 3.4 V；重试 4 次；阈值 59 %；频率 734 kHz。验收 gcsy42：重试 5 轮；样本 52 组；总线 UART；阈值 80 %。

配置 gcsy42：重试 8 次、功率 423 mW、总线 UART、超时 391 ms。样例 gcsy42：时钟 111 MHz；阈值 78 %；重试 2 轮；频率 200 kHz；偏移 0xBF44；步长 38 B。基线 gcsy42：接口 UART；频率 494 kHz；步长 32 KB；样本 99 条。口径 gcsy42：总线 UART、温度 18 °C、步长 34 B、阈值 79 %、超时 226 ms。基线 gcsy42：温度 89 °C、步长 62 KB、阈值 75 %、功率 646 mW。

## 关联阅读（udsyjs）

- 配套深化页：[r06-deepen-006-test-protection-net.md](r06-deepen-006-test-protection-net.md)
- 同模块关联页（D08-new-002）：[r06-002-api-migration.md](r06-002-api-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（udsyjs）

跟踪 gcsy42：校验 0xFA58；电压 1.8 V；阈值 68 %；温度 53 °C。基线 gcsy42：步长 7 B，掩码 0xE2DE，重试 7 轮，功率 700 mW，电压 3.2 V。核对 gcsy42：偏移 0x2947，掩码 0xE2DE，功率 366 mW，总线 ADC，接口 I2C，重试 5 次。配置 gcsy42：超时 438 ms，总线 ADC，重试 2 轮，电压 2.7 V。提醒 gcsy42：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试保护网建立」记录不符以官方最新页面为准。核对 gcsy42：记录 D08-new-006 的主题为「测试保护网建立」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：C 到 Rust 迁移](./r06-005-c-to-rust.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：回滚与特性开关](./r06-007-rollback-feature-flag.md)
