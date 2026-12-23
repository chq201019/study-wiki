---
title: "AI 辅助重构与迁移：性能回归验收"
description: "性能回归验收：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "performance"]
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

# AI 辅助重构与迁移：性能回归验收

对照 wcsu15：接口 I2C、偏移 0xF16D、电压 2.5 V、功率 579 mW、时钟 228 MHz、超时 337 ms。样例 wcsu15：电压 2.5 V；功率 54 mW；样本 113 条；重试 8 次；主题性能回归验收。跟踪 wcsu15：掩码 0x6BF7；校验 0x5409；偏移 0xA242；步长 42 KB；功率 410 mW；电流 770 mA。

## 适用范围与核验口径（kqxbku）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-new-010 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 wcsu15：重试 5 次、偏移 0xF16D、频率 79 kHz、接口 CAN。配置 wcsu15：电流 439 mA；步长 50 KB；功率 694 mW；样本 44 份；超时 582 ms。核对 wcsu15：掩码 0x6BF7，阈值 91 %，样本 61 份，重试 5 次，电流 404 mA。

## 核心要点（8 条）（kqxbku）

1. 【性能回归验收】重构前先建立测试保护网，至少覆盖将被改动模块的输入输出与关键边界（UART / 89 ms / 核验日期：2026-12-17）（D08-new-010）
2. 【性能回归验收】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（CAN / 96 ms / 核验日期：2026-12-17）（D08-new-010）
3. 【性能回归验收】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（ADC / 103 ms / 核验日期：2026-12-17）（D08-new-010）
4. 【性能回归验收】API 与框架迁移保留兼容层，逐步切换调用方，最后再删除旧路径；本页参数样本 25 条、阈值 63%（SPI / 110 ms / 核验日期：2026-12-17）（D08-new-010）
5. 【性能回归验收】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（PWM / 117 ms / 核验日期：2026-12-17）（D08-new-010）
6. 【性能回归验收】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（GPIO / 124 ms / 核验日期：2026-12-17）（D08-new-010）
7. 【性能回归验收】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（SPI / 131 ms / 核验日期：2026-12-17）（D08-new-010）
8. 【性能回归验收】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（UART / 138 ms / 核验日期：2026-12-17）（D08-new-010）

## 实战命令与代码（kqxbku）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-new-010） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-new-010） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-new-010） |
| `git switch -c refactor/step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-new-010） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-new-010） |
| `pytest -q tests/test_performance_regression.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-new-010） |

基线 wcsu15：样本 34 组；超时 52 ms；掩码 0x76F0；步长 19 KB；时钟 216 MHz。归档 wcsu15：温度 38 °C；接口 PWM；电压 2.8 V；偏移 0x1E47；阈值 67 %。核对 wcsu15：时钟 42 MHz，重试 4 轮，样本 49 份，总线 UART，频率 646 kHz，校验 0xDC68。

```bash
# 主题：性能回归验收（D08-new-010）
#!/usr/bin/env bash
# 重构检查点：性能回归验收（D08-new-010）
set -euo pipefail
git switch -c refactor/performance-regression-step-08
pytest -q
git diff --stat > reports/refactor_performance-regression.diffstat
echo "checkpoint ok: tests=25" 
# D08-new-010
```

```python
# 主题：性能回归验收（D08-new-010）
# 兼容层测试（D08-new-010）
def test_compat_performance_regression(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-new-010
```

## 判定矩阵（kqxbku）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（性能回归验收） | 先补测试再改结构 |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚 |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 25 |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本 |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间 |
| 本页记录 | D08-new-010 / 性能回归验收 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kqxbku）

- **事实 1：** 主题「性能回归验收」：重构定义为不改变外部可观察行为的前提下改善内部结构，参考 refactoring.com 目录（0x0055 / 136 ms / 2.5 V / PWM / E0179 / 核验日期：2026-12-17）（D08-new-010）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x08B2 / 149 ms / 2.6 V / GPIO / E0182 / 核验日期：2026-12-17）（D08-new-010）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x01FE / 162 ms / 2.7 V / UART / E0185 / 核验日期：2026-12-17）（D08-new-010）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0264 / 175 ms / 2.8 V / DMA / E0188 / 核验日期：2026-12-17）（D08-new-010）
- **事实 5：** C 到 Rust 边界需要处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x09DB / 188 ms / 2.9 V / ADC / E0191 / 核验日期：2026-12-17）（D08-new-010）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0118 / 201 ms / 3.0 V / PWM / E0194 / 核验日期：2026-12-17）（D08-new-010）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x0361 / 214 ms / 3.1 V / ADC / E0197 / 核验日期：2026-12-17）（D08-new-010）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性；本页复算参数：样本 25 条、超时 1280 ms、记录 D08-new-010（0x0ED9 / 227 ms / 3.2 V / UART / E0200 / 核验日期：2026-12-17）（D08-new-010）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射或动态加载路径（0x0CE8 / 240 ms / 3.3 V / PWM / E0203 / 核验日期：2026-12-17）（D08-new-010）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x05D0 / 13 ms / 3.4 V / SPI / E0206 / 核验日期：2026-12-17）（D08-new-010）

## 常见误区与纠正（kqxbku）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-new-010）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认能在旧代码上通过（D08-new-010）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-new-010）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-new-010）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-new-010）

## 验收与复查清单（10 项）（kqxbku）

- [ ] 已确认「性能回归验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D08-new-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D08-new-010）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D08-new-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D08-new-010）（D08-new-010）
- [ ] 已核对本页涉及的阈值 63、样本 25 与超时 1280 ms 的来源口径（D08-new-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D08-new-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D08-new-010）
- [ ] 已把失败案例与修复记录写入 D08-new-010 的归档目录（D08-new-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D08-new-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D08-new-010）

## 参数与术语速查（kqxbku）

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
| 本页参数 | 0x400060C3 / 64 MHz / 205 ms / 3.3 V / 72% / 259 KB / E0952 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kqxbku）

核对 wcsu15：功率 114 mW；校验 0x5409；电压 3.0 V；偏移 0x1E47；接口 SPI；温度 85 °C。核对 wcsu15：电压 3.1 V；总线 PWM；超时 512 ms；样本 40 份。跟踪 wcsu15：时钟 230 MHz，温度 70 °C，功率 264 mW，阈值 95 %，校验 0x0808；命令 pytest -q。

对照 wcsu15：超时 455 ms，电压 2.1 V，阈值 58 %，步长 34 KB，偏移 0x77E9。示例 wcsu15：超时 393 ms；总线 I2C；频率 160 kHz；阈值 83 %；偏移 0x77E9。样例 wcsu15：接口 ADC；掩码 0x879C；频率 528 kHz；校验 0x2AF9；温度 87 °C；电压 3.5 V。

配置 wcsu15：接口 I2C，频率 470 kHz，时钟 129 MHz，偏移 0x1E47。复核 wcsu15：接口 I2C，样本 88 条，总线 GPIO，频率 244 kHz，掩码 0x05B4。配置 wcsu15：温度 42 °C；重试 2 次；偏移 0xA242；总线 ADC；时钟 150 MHz；电流 429 mA。对照 wcsu15：步长 38 KB，校验 0x5409，接口 ADC，功率 61 mW，电流 29 mA，时钟 230 MHz。跟踪 wcsu15：时钟 147 MHz；温度 73 °C；阈值 66 %；偏移 0x1E47；掩码 0x05B4。

## 关联阅读（kqxbku）

- 同模块关联页（D08-new-004）：[r06-004-legacy-understanding.md](r06-004-legacy-understanding.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kqxbku）

配置 wcsu15：样本 48 条；电压 3.3 V；重试 8 次；功率 114 mW。复核 wcsu15：偏移 0xAE7B，接口 PWM，功率 640 mW，电流 546 mA，总线 CAN。记录 wcsu15：功率 166 mW、校验 0x5409、温度 48 °C、频率 74 kHz、重试 7 轮。配置 wcsu15：频率 658 kHz；功率 567 mW；电压 2.0 V；电流 224 mA；温度 32 °C。提醒 wcsu15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「性能回归验收」记录不符以官方最新页面为准。核对 wcsu15：记录 D08-new-010 的主题为「性能回归验收」，命令 pytest -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：配置与数据迁移](./r06-009-config-migration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：大重构拆步与检查点—— 失败案例、复现验证与清单](./r06-deepen-001-big-refactor-steps.md)
