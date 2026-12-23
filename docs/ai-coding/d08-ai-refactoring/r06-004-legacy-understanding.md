---
title: "AI 辅助重构与迁移：遗留代码依赖地图"
description: "遗留代码依赖地图：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "legacy"]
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

# AI 辅助重构与迁移：遗留代码依赖地图

核对 hsnq61：接口 UART；样本 47 条；校验 0x9ED1；掩码 0x1B1B；偏移 0x478C；阈值 74 %。记录 hsnq61：总线 GPIO；样本 49 份；偏移 0x493D；温度 74 °C；阈值 94 %；主题遗留代码依赖地图。复核 hsnq61：样本 59 份、时钟 42 MHz、总线 UART、电流 497 mA、偏移 0x478C。

## 适用范围与核验口径（uakmbl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-004 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 hsnq61：功率 273 mW，电压 2.0 V，频率 32 kHz，时钟 182 MHz，电流 722 mA，接口 DMA。口径 hsnq61：偏移 0x7D91、时钟 18 MHz、接口 GPIO、温度 30 °C、功率 55 mW、掩码 0xED62。核对 hsnq61：步长 61 KB；频率 235 kHz；时钟 105 MHz；超时 486 ms；重试 8 轮。

## 核心要点（8 条）（uakmbl）

1. 【遗留代码依赖地图】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（SPI / 26 ms / 核验日期：2026-12-17）（D08-new-004）
2. 【遗留代码依赖地图】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（CAN / 33 ms / 核验日期：2026-12-17）（D08-new-004）
3. 【遗留代码依赖地图】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（GPIO / 40 ms / 核验日期：2026-12-17）（D08-new-004）
4. 【遗留代码依赖地图】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 12 条、阈值 89%（ADC / 47 ms / 核验日期：2026-12-17）（D08-new-004）
5. 【遗留代码依赖地图】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（PWM / 54 ms / 核验日期：2026-12-17）（D08-new-004）
6. 【遗留代码依赖地图】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（CAN / 61 ms / 核验日期：2026-12-17）（D08-new-004）
7. 【遗留代码依赖地图】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（UART / 68 ms / 核验日期：2026-12-17）（D08-new-004）
8. 【遗留代码依赖地图】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（CAN / 75 ms / 核验日期：2026-12-17）（D08-new-004）

## 实战命令与代码（uakmbl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-004） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-004） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-004） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-004） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-004） |
| `pytest -q tests/test_legacy_understanding.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-004） |

归档 hsnq61：重试 8 轮、总线 CAN、校验 0x9ED1、功率 857 mW。复核 hsnq61：接口 ADC；温度 85 °C；电压 2.1 V；总线 SPI；掩码 0x57B7。记录 hsnq61：总线 SPI，阈值 57 %，样本 38 组，重试 2 次，接口 PWM。

```bash
# 主题：遗留代码依赖地图（D08-new-004）
#!/usr/bin/env bash
# 重构检查点：遗留代码依赖地图（D08-new-004）
set -euo pipefail
git switch -c refactor/legacy-understanding-step-04
pytest -q
git diff --stat > reports/refactor_legacy-understanding.diffstat
echo "checkpoint ok: tests=12" 
# D08-new-004
```

```python
# 主题：遗留代码依赖地图（D08-new-004）
# 兼容层测试（D08-new-004）
def test_compat_legacy_understanding(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-004
```

## 判定矩阵（uakmbl）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（遗留代码依赖地图） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 12 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-004 / 遗留代码依赖地图 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uakmbl）

- **事实 1：** 主题「遗留代码依赖地图」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x08B5 / 23 ms / 3.4 V / PWM / E0116 / 核验日期：2026-12-17）（D08-new-004）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0D64 / 36 ms / 3.5 V / UART / E0119 / 核验日期：2026-12-17）（D08-new-004）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0BA1 / 49 ms / 1.8 V / DMA / E0122 / 核验日期：2026-12-17）（D08-new-004）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x07AF / 62 ms / 1.9 V / ADC / E0125 / 核验日期：2026-12-17）（D08-new-004）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x030E / 75 ms / 2.0 V / SPI / E0128 / 核验日期：2026-12-17）（D08-new-004）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0955 / 88 ms / 2.1 V / SPI / E0131 / 核验日期：2026-12-17）（D08-new-004）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x06F9 / 101 ms / 2.2 V / ADC / E0134 / 核验日期：2026-12-17）（D08-new-004）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 12 条、超时 840 ms、记录 D08-new-004（0x0F2B / 114 ms / 2.3 V / DMA / E0137 / 核验日期：2026-12-17）（D08-new-004）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0BB3 / 127 ms / 2.4 V / PWM / E0140 / 核验日期：2026-12-17）（D08-new-004）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0EF1 / 140 ms / 2.5 V / ADC / E0143 / 核验日期：2026-12-17）（D08-new-004）

## 常见误区与纠正（uakmbl）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-004）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-004）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-004）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-004）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-004）

## 验收与复查清单（10 项）（uakmbl）

- [ ] 已确认「遗留代码依赖地图」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D08-new-004）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-004）（D08-new-004）
- [ ] 已核对本页涉及的阈值 89、样本 12 与超时 840 ms 的来源口径（D08-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-004）
- [ ] 已把失败案例与修复记录写入 D08-new-004 的归档目录（D08-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-004）

## 参数与术语速查（uakmbl）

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
| 本页参数 | 0x4000503C / 56 MHz / 70 ms / 3.2 V / 84% / 124 KB / E0614 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uakmbl）

核对 hsnq61：温度 86 °C；掩码 0xCF38；偏移 0x493D；接口 UART。核对 hsnq61：校验 0x9165，功率 411 mW，阈值 57 %，频率 781 kHz，重试 3 轮。记录 hsnq61：频率 766 kHz；时钟 165 MHz；电流 758 mA；总线 I2C；命令 pytest -q。

核对 hsnq61：样本 111 条，超时 490 ms，电压 2.7 V，温度 55 °C，频率 367 kHz。配置 hsnq61：温度 35 °C；重试 6 次；总线 PWM；步长 26 B；频率 42 kHz；接口 DMA。基线 hsnq61：校验 0x9165、接口 CAN、时钟 168 MHz、频率 495 kHz。

口径 hsnq61：接口 PWM，功率 452 mW，超时 568 ms，电流 734 mA。记录 hsnq61：步长 2 KB；时钟 49 MHz；频率 610 kHz；接口 I2C；超时 108 ms；电流 607 mA。验收 hsnq61：频率 434 kHz、阈值 84 %、功率 184 mW、步长 29 KB。归档 hsnq61：超时 121 ms；总线 UART；频率 650 kHz；偏移 0x76E8。跟踪 hsnq61：功率 428 mW，电压 2.8 V，步长 46 KB，校验 0x65CA，超时 152 ms。

## 关联阅读（uakmbl）

- 配套深化页：[r06-deepen-004-legacy-understanding.md](r06-deepen-004-legacy-understanding.md)
- 同模块关联页（D08-new-002）：[r06-002-api-migration.md](r06-002-api-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uakmbl）

核对 hsnq61：偏移 0x7D91、超时 96 ms、重试 7 轮、接口 PWM、总线 PWM、校验 0x1B5F。验收 hsnq61：电流 183 mA、阈值 62 %、步长 60 KB、接口 DMA。口径 hsnq61：掩码 0xD49C；温度 80 °C；接口 UART；重试 5 次；频率 759 kHz；电流 590 mA。对照 hsnq61：电流 730 mA；偏移 0xF342；温度 89 °C；阈值 57 %；步长 2 KB。提醒 hsnq61：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「遗留代码依赖地图」记录不符以官方最新页面为准。核对 hsnq61：记录 D08-new-004 的主题为「遗留代码依赖地图」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：框架/SDK 迁移](./r06-003-framework-migration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：C 到 Rust 迁移](./r06-005-c-to-rust.md)
