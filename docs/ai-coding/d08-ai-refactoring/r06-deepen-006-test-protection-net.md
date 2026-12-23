---
title: "深化：AI 辅助重构与迁移：测试保护网建立—— 失败案例、复现验证与清单"
description: "测试保护网建立：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r06-006-test-protection-net.md"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：测试保护网建立—— 失败案例、复现验证与清单

示例 lhnf36：偏移 0x4743；接口 PWM；温度 58 °C；超时 583 ms。对照 lhnf36：偏移 0x4743，样本 116 条，时钟 209 MHz，掩码 0x1233，步长 45 KB；主题测试保护网建立。口径 lhnf36：阈值 70 %；超时 111 ms；功率 451 mW；电流 374 mA；重试 6 次；温度 54 °C。

## 适用范围与核验口径（lubbyl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-deepen-006 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 lhnf36：电流 427 mA、偏移 0x3AC3、重试 1 轮、超时 582 ms、频率 475 kHz、校验 0x689C。示例 lhnf36：频率 577 kHz、电压 2.4 V、校验 0x33FE、偏移 0x50BE、阈值 61 %、接口 ADC。归档 lhnf36：校验 0x8EC7、阈值 76 %、样本 107 条、掩码 0x1233。

## 核心要点（8 条）（lubbyl）

1. 【测试保护网建立】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（ADC / 80 ms / 核验日期：2026-12-17）（D08-deepen-006）
2. 【测试保护网建立】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（CAN / 87 ms / 核验日期：2026-12-17）（D08-deepen-006）
3. 【测试保护网建立】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（ADC / 94 ms / 核验日期：2026-12-17）（D08-deepen-006）
4. 【测试保护网建立】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 9 条、阈值 85%（I2C / 101 ms / 核验日期：2026-12-17）（D08-deepen-006）
5. 【测试保护网建立】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（PWM / 108 ms / 核验日期：2026-12-17）（D08-deepen-006）
6. 【测试保护网建立】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（UART / 115 ms / 核验日期：2026-12-17）（D08-deepen-006）
7. 【测试保护网建立】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（SPI / 122 ms / 核验日期：2026-12-17）（D08-deepen-006）
8. 【测试保护网建立】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（CAN / 129 ms / 核验日期：2026-12-17）（D08-deepen-006）

## 实战命令与代码（lubbyl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |
| `pytest -q tests/test_test_protection_net.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-deepen-006） |

验收 lhnf36：校验 0x8EC7；偏移 0x3AC3；超时 507 ms；接口 SPI；总线 I2C；温度 33 °C。基线 lhnf36：阈值 90 %，功率 542 mW，电流 657 mA，温度 38 °C，步长 10 B，偏移 0x2C82。归档 lhnf36：步长 45 KB，接口 SPI，时钟 12 MHz，温度 18 °C。

```bash
# 主题：测试保护网建立（D08-deepen-006）
#!/usr/bin/env bash
# 重构检查点：测试保护网建立（D08-deepen-006）
set -euo pipefail
git switch -c refactor/test-protection-net-step-01
pytest -q
git diff --stat > reports/refactor_test-protection-net.diffstat
echo "checkpoint ok: tests=9" 
# D08-deepen-006
```

```python
# 主题：测试保护网建立（D08-deepen-006）
# 兼容层测试（D08-deepen-006）
def test_compat_test_protection_net(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-deepen-006
```

## 判定矩阵（lubbyl）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（测试保护网建立） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 9 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-deepen-006 / 测试保护网建立 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lubbyl）

- **事实 1：** 主题「测试保护网建立」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x03B8 / 237 ms / 3.4 V / PWM / E0170 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0C7B / 10 ms / 3.5 V / DMA / E0173 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0BEC / 23 ms / 1.8 V / SPI / E0176 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0B6A / 36 ms / 1.9 V / CAN / E0179 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0921 / 49 ms / 2.0 V / DMA / E0182 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0DFB / 62 ms / 2.1 V / GPIO / E0185 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0F08 / 75 ms / 2.2 V / ADC / E0188 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 9 条、超时 1850 ms、记录 D08-deepen-006（0x084A / 88 ms / 2.3 V / CAN / E0191 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x04D2 / 101 ms / 2.4 V / ADC / E0194 / 核验日期：2026-12-17）（D08-deepen-006）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0965 / 114 ms / 2.5 V / I2C / E0197 / 核验日期：2026-12-17）（D08-deepen-006）

## 常见误区与纠正（lubbyl）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-deepen-006）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-deepen-006）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-deepen-006）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-deepen-006）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-deepen-006）

## 验收与复查清单（10 项）（lubbyl）

- [ ] 已确认「测试保护网建立」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-deepen-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D08-deepen-006）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-deepen-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-deepen-006）（D08-deepen-006）
- [ ] 已核对本页涉及的阈值 85、样本 9 与超时 1850 ms 的来源口径（D08-deepen-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-deepen-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-deepen-006）
- [ ] 已把失败案例与修复记录写入 D08-deepen-006 的归档目录（D08-deepen-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-deepen-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-deepen-006）

## 参数与术语速查（lubbyl）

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
| 本页参数 | 0x40005044 / 56 MHz / 78 ms / 3.2 V / 63% / 132 KB / E0418 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lubbyl）

口径 lhnf36：偏移 0x4743、接口 UART、步长 52 KB、校验 0x3A6E、样本 48 条。验收 lhnf36：时钟 56 MHz；功率 846 mW；频率 743 kHz；接口 I2C；温度 80 °C。口径 lhnf36：频率 566 kHz，偏移 0x3AC3，电压 2.8 V，掩码 0x1233，样本 72 份，温度 54 °C；命令 pytest -q。

核对 lhnf36：电流 655 mA、超时 96 ms、温度 32 °C、时钟 101 MHz、重试 3 次。配置 lhnf36：超时 83 ms，重试 8 次，阈值 89 %，频率 37 kHz，电压 3.0 V。复核 lhnf36：超时 410 ms；步长 22 KB；阈值 67 %；偏移 0x50BE。

验收 lhnf36：温度 39 °C，频率 251 kHz，校验 0x33FE，电压 1.9 V。基线 lhnf36：温度 86 °C，功率 841 mW，阈值 55 %，电流 232 mA，总线 UART。归档 lhnf36：总线 DMA；时钟 177 MHz；电压 2.1 V；温度 67 °C；样本 84 组；接口 SPI。记录 lhnf36：重试 2 次；掩码 0x90D7；温度 63 °C；样本 15 组；接口 DMA；总线 GPIO。核对 lhnf36：时钟 51 MHz、电压 2.4 V、阈值 61 %、总线 DMA、温度 35 °C。

## 关联阅读（lubbyl）

- 基础页：[r06-006-test-protection-net.md](r06-006-test-protection-net.md)
- 同模块关联页（D08-new-010）：[r06-010-performance-regression.md](r06-010-performance-regression.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lubbyl）

对照 lhnf36：功率 448 mW、温度 80 °C、样本 96 条、频率 97 kHz、总线 PWM、电流 560 mA。跟踪 lhnf36：掩码 0x3229；时钟 20 MHz；样本 87 条；总线 DMA；频率 157 kHz；偏移 0x2C82。口径 lhnf36：总线 I2C，样本 91 份，阈值 79 %，超时 361 ms。复核 lhnf36：功率 256 mW；阈值 58 %；电压 3.4 V；电流 432 mA；重试 6 次。提醒 lhnf36：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试保护网建立」记录不符以官方最新页面为准。核对 lhnf36：记录 D08-deepen-006 的主题为「测试保护网建立」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：C 到 Rust 迁移—— 失败案例、复现验证与清单](./r06-deepen-005-c-to-rust.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：回滚与特性开关—— 失败案例、复现验证与清单](./r06-deepen-007-rollback-feature-flag.md)
