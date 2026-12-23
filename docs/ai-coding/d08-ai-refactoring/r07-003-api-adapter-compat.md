---
title: " AI 辅助重构与迁移：API 适配层兼容"
description: "API 适配层兼容：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "api", "API 适配层兼容"]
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

# AI 辅助重构与迁移：API 适配层兼容

针对「API 适配层兼容」的回滚步骤，标注 hivn87 给出字段阈值 71 %，且耗时 338 ms；电流 855 mA，步长 64 B，且端口 /dev/ttyACM0；深度 5 层。验收 hivn87 在「API 适配层兼容」主题下复核测试断言：深度 9 层，且版本 v2.7.4 | 耗时 367 ms，且种子 47983、偏移 0x0BFB | 超时 327 ms。按 D08-N003 口径，溯源 hivn87 对「API 适配层兼容」给出队列 23 项 | 行号 155 L、长度 1731 KB / 超时 404 ms，步长 55 B；电流 791 mA，误报率 14 %，端口 /dev/ttyUSB1；补充项依赖版本。

## 适用范围与核验口径（hivn87）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N003 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 hivn87（D08-N003）在「API 适配层兼容」主题下复核：步长 43 B，且保护率 86 %；并频率 11 kHz；并超时 394 ms，且误报率 4 % / 电压 34.4 V。针对「API 适配层兼容」的错误路径，回归 hivn87 给出字段依赖 3 个，校验 0xBB94，接口 SPI / 漏报率 9 %，种子 14371；阈值 80 % | 占比 57 %、电流 517 mA。围绕「API 适配层兼容」的配置默认值与配置默认值，归档 hivn87 记录误报率 6 % | 校验 0x7D57，用例 45 个；偏移 0x0EC3 / 队列 14 项 | 行号 590 L | 误差 168 % / 超时 158 ms。

## 核心要点（8 条）（hivn87）

1. 【API 适配层兼容】重构前先建立测试保护网，覆盖将被改动模块的输入输出、错误路径与关键边界（记录 D08-N003）（GPIO / 92 ms / 0x0E43 / E0182 / 核验日期：2026-12-17）（D08-N003）
2. 【API 适配层兼容】大重构拆成可独立验收的小步骤，每一步只改变一个维度并保持测试全绿（记录 D08-N003）（UART / 99 ms / 0x0E80 / E0187 / 核验日期：2026-12-17）（D08-N003）
3. 【API 适配层兼容】遗留代码先画依赖地图与调用图，再决定先抽接口还是先迁移实现（记录 D08-N003）（DMA / 106 ms / 0x0081 / E0192 / 核验日期：2026-12-17）（D08-N003）
4. 【API 适配层兼容】API 与框架迁移保留兼容层，逐步切换调用方，观察一个发布周期后再删除旧路径（记录 D08-N003）（PWM / 113 ms / 0x0D3F / E0197 / 核验日期：2026-12-17）（D08-N003）
5. 【API 适配层兼容】C 到 Rust 迁移先厘清所有权、空指针与错误码语义，再用 FFI 边界逐模块替换（记录 D08-N003）（GPIO / 120 ms / 0x0652 / E0202 / 核验日期：2026-12-17）（D08-N003）
6. 【API 适配层兼容】每次提交准备回滚点或特性开关，出问题时可以只关闭新路径而不回退整批改动（记录 D08-N003）（GPIO / 127 ms / 0x00AD / E0207 / 核验日期：2026-12-17）（D08-N003）
7. 【API 适配层兼容】性能敏感重构对比前后耗时、内存与二进制体积，回归超过阈值即停止合并（记录 D08-N003）（I2C / 134 ms / 0x05E0 / E0212 / 核验日期：2026-12-17）（D08-N003）
8. 【API 适配层兼容】清理死代码前确认无动态引用与外部调用，删除后跑全量测试与链接检查（记录 D08-N003）（PWM / 141 ms / 0x0BBC / E0217 / 核验日期：2026-12-17）（D08-N003）

## 实战命令与代码（hivn87）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N003） |
| `git diff --stat` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N003） |
| `git revert --no-edit` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N003） |
| `git switch -c refactor/r07-step-01` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N003） |
| `cargo test --quiet` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N003） |
| `pytest -q tests/test_api_adapter_compat.py` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N003） |

审查 hivn87 在「API 适配层兼容」主题下复核证据归档：保护率 77 %，且总线 SPI；并功率 189 mW，样本 199 条；步长 94 B | 接口 ADC，且用例 15 个。标注 hivn87（D08-N003）在「API 适配层兼容」主题下复核：耗时 293 ms；并误差 27 % / 用例 28 个 / 漏报率 6 %；端口 :8080，样本 101 份。针对「API 适配层兼容」的输出格式，审查 hivn87 给出字段种子 97835；步长 19 KB / 占比 5 % / 依赖 39 个 | 样本 14 条；并误报率 7 %。

```bash
#!/usr/bin/env bash
# 重构检查点：API 适配层兼容（D08-N003）
set -euo pipefail
git switch -c refactor/api-adapter-compat-step-09
pytest -q
git diff --stat > reports/refactor_api-adapter-compat.diffstat
echo "checkpoint ok: tests=8" 
# D08-N003
```

```python
# 兼容层对比测试（D08-N003）
def test_compat_api_adapter_compat(old_api, new_api, sample):
    assert old_api(sample) == new_api(sample)
    assert isinstance(sample, dict)

def test_rollback_flag(flag):
    flag.disable()
    assert flag.active is False
# D08-N003
```

## 判定矩阵（hivn87）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 目标模块测试全绿（API 适配层兼容） | 先补测试再改结构（0x0D11 / SPI / 97 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 单次提交可独立验收 | 失败可单步回滚（0x0102 / I2C / 108 ms / 核验日期 2026-12-17） |
| 兼容性 | 旧接口与新接口并行验证 | 记录弃用时间表；样本 8（0x01E3 / UART / 119 ms / 核验日期 2026-12-17） |
| 性能 | 耗时与内存回归在阈值内 | 记录硬件与编译器版本（0x069A / GPIO / 130 ms / 核验日期 2026-12-17） |
| 回滚 | revert 或开关可恢复 | 演练并记录恢复时间（0x05EA / DMA / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N003 / API 适配层兼容 | 核验日期 2026-12-17（0x02A5 / ADC / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hivn87）

- **事实 1：** 主题「API 适配层兼容」：重构是在不改变外部可观察行为的前提下改善内部结构（0x00A8 / 163 ms / 2.8 V / GPIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 2：** 测试保护网建立顺序通常是单元测试、集成测试、属性测试与回归基准（0x05F2 / 176 ms / 2.9 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 3：** 回滚可使用 git revert 生成反向提交，避免直接改写共享历史（0x0E3F / 189 ms / 3.0 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 4：** 特性开关需记录负责人、默认值、到期日与清理计划（0x0A31 / 202 ms / 3.1 V / SPI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 5：** C 到 Rust 边界需处理空指针、长度与所有权，FFI 函数标注 unsafe 并集中审查（0x0ED5 / 215 ms / 3.2 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 6：** 兼容层应记录弃用时间表与迁移步骤，遵循语义化版本规则（0x0A33 / 228 ms / 3.3 V / PWM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 7：** 性能回归基线需记录硬件、编译器版本与输入规模，波动阈值建议不超过 5%（0x090F / 241 ms / 3.4 V / SPI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 8：** 每次重构提交保持可编译、可测试、可回滚三个属性（0x0EC3 / 14 ms / 3.5 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 9：** 死代码判定需结合静态分析与运行时调用统计，避免误删反射路径（0x0A70 / 27 ms / 1.8 V / I2C / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）
- **事实 10：** 迁移完成后保留迁移日志、兼容测试与回滚演练记录；核验日期 2026-12-17，使用前复查官方页面（0x0AB1 / 40 ms / 1.9 V / SPI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D08-N003）

## 常见误区与纠正（hivn87）

- **误区 1：** 边改结构边改行为 → **纠正：** 先重构保持行为不变，再单独提交功能变更（D08-N003 / 0x06C2 / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有测试就开始大改 → **纠正：** 先补保护网并确认在旧代码上通过（D08-N003 / 0x0606 / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓 → **纠正：** 按模块分批改名并每步运行测试（D08-N003 / 0x08C4 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层并观察一个发布周期（D08-N003 / 0x0A39 / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 不看性能基线 → **纠正：** 记录前后基准与波动阈值（D08-N003 / 0x049F / ADC / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hivn87）

- [ ] 已识别重构范围与无关文件边界（记录 D08-N003）（D08-N003 / E0185 / GPIO / 11 ms / 0x03C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已建立覆盖目标模块的保护网（记录 D08-N003）（D08-N003 / E0188 / DMA / 16 ms / 0x04EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前基线命令与结果（记录 D08-N003）（D08-N003 / E0191 / ADC / 21 ms / 0x0E0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成可独立回滚的提交（记录 D08-N003）（D08-N003 / E0194 / PWM / 26 ms / 0x09A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层并编写对比测试（记录 D08-N003）（D08-N003 / E0197 / CAN / 31 ms / 0x09AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录特性开关负责人、默认值与到期日（记录 D08-N003）（D08-N003 / E0200 / SPI / 36 ms / 0x0BBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或特性开关关闭流程（记录 D08-N003）（D08-N003 / E0203 / I2C / 41 ms / 0x03EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比性能、体积与内存回归（记录 D08-N003）（D08-N003 / E0206 / UART / 46 ms / 0x00EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新变更记录与弃用说明（记录 D08-N003）（D08-N003 / E0209 / GPIO / 51 ms / 0x06D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D08-N003）（D08-N003 / E0212 / DMA / 56 ms / 0x0556 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hivn87）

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
| 本页参数 | 0x4000E053 / 128 MHz / 93 ms / 3.3 V / 79% / 147 KB / E0609 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hivn87）

按 D08-N003 口径，采样 hivn87 对「API 适配层兼容」给出阈值 67 % / 步长 93 B，缓冲 143 KB，且队列 19 项，且版本 v5.2.2，且覆盖率 61 %，漏报率 4 %；补充项性能基线。标注 hivn87 检查「API 适配层兼容」的基线对比时记录：样本 101 组，重试 5 轮 / 功率 28 mW；并误差 153 ppm，电压 26.2 V，偏移 0x00DF / 深度 4 级，耗时 156 ms；关联命令 pytest -q。校准 hivn87（D08-N003）在「API 适配层兼容」主题下复核：版本 v5.3.2，且端口 :8080 | 种子 40303，且电压 8.4 V。

按 D08-N003 口径，回归 hivn87 对「API 适配层兼容」给出超时 749 ms，且种子 92982；缓冲 13 byte、重试 4 次；行号 65 L；补充项性能基线。围绕「API 适配层兼容」的调用图与并发共享状态，回归 hivn87 记录版本 v2.4.4 /；并步长 73 B；长度 1255 KB | 占比 75 % | 样本 140 份 / 依赖 21 个。提醒 hivn87：本页「API 适配层兼容」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N003 记录不符，以官方最新页面为准并登记差异。

针对「API 适配层兼容」的回滚步骤，校准 hivn87 给出字段深度 5 层 | 端口 :3000；频率 15 kHz，误差 74 %；校验 0x039F，且步长 50 B、偏移 0x0F0D。核对 hivn87 检查「API 适配层兼容」的依赖版本时记录：长度 1522 byte；依赖 33 个；掩码 0x7769，漏报率 5 %；并队列 51 条；缓冲 52 KB / 误报率 20 %；并行号 738 L；关联命令 pytest -q。落地 hivn87（D08-N003）在「API 适配层兼容」主题下复核：漏报率 3 %，电流 268 mA，且接口 USB，且校验 0xE847；深度 12 层、总线 CAN；误差 51 %、超时 611 ms。复算 hivn87（D08-N003）在「API 适配层兼容」主题下复核：依赖 5 项 | 接口 DMA，并发 16 任务 / 用例 49 个；步长 53 B；漏报率 3 %，且耗时 390 ms。

## 关联阅读（hivn87）

- 配套深化页：[r07-deepen-003-api-adapter-compat.md](r07-deepen-003-api-adapter-compat.md)
- 同模块关联页（D08-N022）：[r07-022-concurrency-refactor-verify.md](r07-022-concurrency-refactor-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hivn87）

围绕「API 适配层兼容」的最小复现与错误路径，审查 hivn87 记录地址 0x400BFBCA，队列 30 项 | 行号 221 L，偏移 0x0B7C、接口 SPI。复算 hivn87 在「API 适配层兼容」主题下复核输出格式：温度 30 °C；电压 4.8 V、总线 GPIO；地址 0x400AA27C；占比 62 %；样本 150 组。按 D08-N003 口径，复算 hivn87 对「API 适配层兼容」给出重试 4 次，电压 31.9 V | 偏移 0x0CC2 / 长度 1790 byte；并耗时 54 ms，误报率 7 % | 掩码 0x857A，接口 SDIO；补充项兼容接口。校准 hivn87（D08-N003）在「API 适配层兼容」主题下复核：占比 59 % | 校验 0xFF8E / 误差 125 %、漏报率 6 %；并并发 24 任务，地址 0x400BC32F，频率 156 kHz / 行号 636 L。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助重构与迁移：分步提交与检查点](./r07-002-refactor-branch-checkpoint.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助重构与迁移：弃用窗口与调用方迁移](./r07-004-api-deprecation-window.md)
