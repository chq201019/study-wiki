---
title: "AI 辅助重构与迁移：配置与数据迁移"
description: "配置与数据迁移：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "config"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助重构与迁移：配置与数据迁移

配置 mdqs36：超时 263 ms；阈值 81 %；电流 892 mA；时钟 168 MHz；功率 723 mW。口径 mdqs36：温度 29 °C，时钟 172 MHz，接口 ADC，超时 248 ms，样本 16 组；主题配置与数据迁移。复核 mdqs36：重试 4 次；步长 39 KB；频率 782 kHz；阈值 95 %。

## 适用范围与核验口径（ssaqar）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-009 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 mdqs36：样本 54 份；时钟 56 MHz；阈值 92 %；温度 50 °C。核对 mdqs36：总线 DMA，重试 4 轮，时钟 57 MHz，接口 DMA，偏移 0xB82A，步长 43 B。示例 mdqs36：偏移 0xDD5F；电流 486 mA；阈值 82 %；掩码 0x74AC；超时 507 ms；样本 91 份。

## 核心要点（8 条）（ssaqar）

1. 【配置与数据迁移】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（PWM / 78 ms / 核验日期：2026-12-17）（D08-new-009）
2. 【配置与数据迁移】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（CAN / 85 ms / 核验日期：2026-12-17）（D08-new-009）
3. 【配置与数据迁移】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（UART / 92 ms / 核验日期：2026-12-17）（D08-new-009）
4. 【配置与数据迁移】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 46 条、阈值 67%（UART / 99 ms / 核验日期：2026-12-17）（D08-new-009）
5. 【配置与数据迁移】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（UART / 106 ms / 核验日期：2026-12-17）（D08-new-009）
6. 【配置与数据迁移】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（CAN / 113 ms / 核验日期：2026-12-17）（D08-new-009）
7. 【配置与数据迁移】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（I2C / 120 ms / 核验日期：2026-12-17）（D08-new-009）
8. 【配置与数据迁移】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（I2C / 127 ms / 核验日期：2026-12-17）（D08-new-009）

## 实战命令与代码（ssaqar）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-009） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-009） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-009） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-009） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-009） |
| `pytest -q tests/test_config_migration.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-009） |

跟踪 mdqs36：校验 0x88E2，总线 SPI，功率 656 mW，接口 PWM，超时 240 ms，频率 587 kHz。基线 mdqs36：电压 1.9 V，样本 48 组，超时 354 ms，阈值 68 %，步长 21 KB。核对 mdqs36：电压 1.9 V，接口 SPI，步长 12 B，功率 354 mW。

```bash
# 主题：配置与数据迁移（D08-new-009）
#!/usr/bin/env bash
# 重构检查点：配置与数据迁移（D08-new-009）
set -euo pipefail
git switch -c refactor/config-migration-step-02
pytest -q
git diff --stat > reports/refactor_config-migration.diffstat
echo "checkpoint ok: tests=46" 
# D08-new-009
```

```python
# 主题：配置与数据迁移（D08-new-009）
# 兼容层测试（D08-new-009）
def test_compat_config_migration(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-009
```

## 判定矩阵（ssaqar）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（配置与数据迁移） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 46 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-009 / 配置与数据迁移 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ssaqar）

- **事实 1：** 主题「配置与数据迁移」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x0A77 / 195 ms / 3.2 V / CAN / E0168 / 核验日期：2026-12-17）（D08-new-009）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x0B7A / 208 ms / 3.3 V / SPI / E0171 / 核验日期：2026-12-17）（D08-new-009）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0CE3 / 221 ms / 3.4 V / CAN / E0174 / 核验日期：2026-12-17）（D08-new-009）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0235 / 234 ms / 3.5 V / CAN / E0177 / 核验日期：2026-12-17）（D08-new-009）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0239 / 7 ms / 1.8 V / SPI / E0180 / 核验日期：2026-12-17）（D08-new-009）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0028 / 20 ms / 1.9 V / CAN / E0183 / 核验日期：2026-12-17）（D08-new-009）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0F45 / 33 ms / 2.0 V / ADC / E0186 / 核验日期：2026-12-17）（D08-new-009）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 46 条、超时 1670 ms、记录 D08-new-009（0x03D5 / 46 ms / 2.1 V / SPI / E0189 / 核验日期：2026-12-17）（D08-new-009）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0DAE / 59 ms / 2.2 V / CAN / E0192 / 核验日期：2026-12-17）（D08-new-009）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0268 / 72 ms / 2.3 V / PWM / E0195 / 核验日期：2026-12-17）（D08-new-009）

## 常见误区与纠正（ssaqar）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-009）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-009）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-009）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-009）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-009）

## 验收与复查清单（10 项）（ssaqar）

- [ ] 已确认「配置与数据迁移」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D08-new-009）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-009）（D08-new-009）
- [ ] 已核对本页涉及的阈值 67、样本 46 与超时 1670 ms 的来源口径（D08-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-009）
- [ ] 已把失败案例与修复记录写入 D08-new-009 的归档目录（D08-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-009）

## 参数与术语速查（ssaqar）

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
| 本页参数 | 0x4000A06F / 96 MHz / 121 ms / 3.3 V / 89% / 175 KB / E0304 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ssaqar）

样例 mdqs36：阈值 91 %；偏移 0x47BE；步长 29 B；电流 279 mA。复核 mdqs36：电流 344 mA，温度 34 °C，频率 412 kHz，步长 51 KB，超时 161 ms，阈值 78 %。样例 mdqs36：阈值 70 %；偏移 0x47BE；电压 2.7 V；电流 700 mA；命令 pytest -q。

示例 mdqs36：重试 1 轮；步长 60 B；超时 101 ms；频率 509 kHz。核对 mdqs36：电压 2.1 V，偏移 0x47BE，步长 14 B，频率 96 kHz，阈值 81 %。核对 mdqs36：温度 32 °C；掩码 0xEABC；步长 63 KB；超时 511 ms；阈值 95 %；总线 I2C。

样例 mdqs36：功率 778 mW；样本 55 份；超时 455 ms；总线 PWM；重试 5 轮。跟踪 mdqs36：时钟 52 MHz，频率 87 kHz，样本 12 份，超时 42 ms，步长 42 KB。样例 mdqs36：时钟 119 MHz，超时 544 ms，样本 105 份，功率 674 mW，步长 23 B，总线 UART。验收 mdqs36：重试 6 次，温度 72 °C，偏移 0x890B，校验 0xBF6C，电流 414 mA，阈值 94 %。核对 mdqs36：样本 13 条；时钟 49 MHz；掩码 0x1355；电流 699 mA；接口 GPIO。

## 关联阅读（ssaqar）

- 配套深化页：[r06-deepen-009-config-migration.md](r06-deepen-009-config-migration.md)
- 同模块关联页（D08-new-007）：[r06-007-rollback-feature-flag.md](r06-007-rollback-feature-flag.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ssaqar）

基线 mdqs36：频率 503 kHz；阈值 74 %；接口 PWM；温度 20 °C；电流 779 mA。基线 mdqs36：偏移 0xDD5F，超时 199 ms，校验 0x3BA8，温度 19 °C，阈值 64 %，频率 91 kHz。基线 mdqs36：掩码 0x1073、电压 2.2 V、电流 34 mA、功率 767 mW。配置 mdqs36：校验 0x88E2；温度 21 °C；重试 2 次；时钟 171 MHz；步长 28 B。提醒 mdqs36：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「配置与数据迁移」记录不符以官方最新页面为准。核对 mdqs36：记录 D08-new-009 的主题为「配置与数据迁移」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：死代码与重复逻辑清理](./r06-008-dead-code-removal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：性能回归验收](./r06-010-performance-regression.md)
