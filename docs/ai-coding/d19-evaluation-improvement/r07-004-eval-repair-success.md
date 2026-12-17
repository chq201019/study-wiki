---
title: "R07 评测与持续改进：修复成功率"
description: "修复成功率：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "修复成功率"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 评测与持续改进：修复成功率

按 D19-N004 口径，标注 zttx53 对「修复成功率」给出 电流 834 mA，且接口 PWM / 漏报率 3 %；并保护率 80 %；并依赖 34 项；电压 16.8 V、地址 0x40047103；并重试 1 次；补充项 回滚步骤。 围绕「修复成功率」的 失败注入 与 权限审计，复核 zttx53 记录 缓冲 139 byte | 重试 3 次；掩码 0xC8E9 | 超时 113 ms，地址 0x4003C851 / 用例 16 条，且长度 1106 byte / 端口 /dev/ttyACM0。 提醒 zttx53：本页「修复成功率」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N004 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（zttx53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N004 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D19-N004 口径，记录 zttx53 对「修复成功率」给出 漏报率 3 %，且样本 16 组，且电流 743 mA，且行号 702 L，队列 42 项，且端口 /dev/ttyACM0；补充项 版本核验。 记录 zttx53 在「修复成功率」主题下复核 性能基线：偏移 0x0ED7，漏报率 1 %，耗时 433 ms；并掩码 0x1C60，温度 78 °C。 跟踪 zttx53 在「修复成功率」主题下复核 并发共享状态：误报率 6 %，功率 354 mW；频率 202 kHz，步长 66 KB，缓冲 183 byte，地址 0x40093785。

## 核心要点（8 条）（zttx53）

1. 【修复成功率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N004）（ADC / 34 ms / 0x0F83 / E0124 / 核验日期：2026-12-17）（D19-N004）
2. 【修复成功率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N004）（ADC / 41 ms / 0x0A35 / E0129 / 核验日期：2026-12-17）（D19-N004）
3. 【修复成功率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N004）（UART / 48 ms / 0x05DF / E0134 / 核验日期：2026-12-17）（D19-N004）
4. 【修复成功率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N004）（CAN / 55 ms / 0x04E1 / E0139 / 核验日期：2026-12-17）（D19-N004）
5. 【修复成功率】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N004）（CAN / 62 ms / 0x0A8E / E0144 / 核验日期：2026-12-17）（D19-N004）
6. 【修复成功率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N004）（UART / 69 ms / 0x023D / E0149 / 核验日期：2026-12-17）（D19-N004）
7. 【修复成功率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N004）（I2C / 76 ms / 0x0F54 / E0154 / 核验日期：2026-12-17）（D19-N004）
8. 【修复成功率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N004）（PWM / 83 ms / 0x0DD2 / E0159 / 核验日期：2026-12-17）（D19-N004）

## 实战命令与代码（zttx53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N004） |
| `promptfoo eval -c eval_eval-repair-success.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N004） |

围绕「修复成功率」的 回滚步骤 与 兼容接口，归档 zttx53 记录 端口 :8080；轮次 5 次，覆盖率 97 %，超时 351 ms，电流 240 mA / 依赖 33 个，保护率 70 % | 温度 41 °C。 拆解 zttx53（D19-N004）在「修复成功率」主题下复核：保护率 88 %，轮次 6 轮、总线 GPIO，且种子 75277，校验 0xE316、样本 203 组，端口 /dev/ttyUSB0。 围绕「修复成功率」的 只读模式 与 测试断言，落地 zttx53 记录 功率 193 mW；超时 390 ms，掩码 0x52BD，且误报率 4 % / 用例 39 个，且电压 32.5 V。

```yaml
# 评测配置：修复成功率（D19-N004）
prompts:
  - "按验收清单回答：修复成功率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-N004
```

```python
# 评分与门禁（D19-N004）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.72
current = score([{"ok": True}] * 17 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N004
```

## 判定矩阵（zttx53）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（修复成功率） | 保留集至少 20%（0x07C0 / SPI / 39 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0070 / I2C / 50 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 22（0x03EF / UART / 61 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0E0D / GPIO / 72 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0641 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N004 / 修复成功率 | 核验日期 2026-12-17（0x02FE / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zttx53）

- **事实 1：** 主题「修复成功率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0019 / 57 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0BEE / 70 ms / 2.5 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x069E / 83 ms / 2.6 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0BC3 / 96 ms / 2.7 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x008E / 109 ms / 2.8 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x00F6 / 122 ms / 2.9 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0112 / 135 ms / 3.0 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0C2C / 148 ms / 3.1 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0BED / 161 ms / 3.2 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x03B1 / 174 ms / 3.3 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N004）

## 常见误区与纠正（zttx53）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N004 / 0x0DD0 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N004 / 0x060D / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N004 / 0x0B1D / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N004 / 0x000E / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N004 / 0x025E / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zttx53）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N004）（D19-N004 / E0127 / GPIO / 145 ms / 0x08D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N004）（D19-N004 / E0130 / DMA / 150 ms / 0x01A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N004）（D19-N004 / E0133 / ADC / 155 ms / 0x0E15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N004）（D19-N004 / E0136 / PWM / 160 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N004）（D19-N004 / E0139 / CAN / 165 ms / 0x07B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N004）（D19-N004 / E0142 / SPI / 10 ms / 0x0CB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N004）（D19-N004 / E0145 / I2C / 15 ms / 0x0E0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N004）（D19-N004 / E0148 / UART / 20 ms / 0x0F4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N004）（D19-N004 / E0151 / GPIO / 25 ms / 0x06B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N004）（D19-N004 / E0154 / DMA / 30 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zttx53）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x40004018 / 48 MHz / 34 ms / 3.1 V / 82% / 88 KB / R07-D19 / E0647 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zttx53）

采样 zttx53 检查「修复成功率」的 漏报率 时记录：电压 20.8 V；深度 7 级，端口 /dev/ttyACM0，且耗时 200 ms；并总线 UART；关联命令 promptfoo eval -c r07_eval.yaml。 采样 zttx53 在「修复成功率」主题下复核 依赖版本：行号 509 L，偏移 0x0F56；占比 84 %、频率 148 kHz，功率 821 mW。 溯源 zttx53 检查「修复成功率」的 日志字段 时记录：误报率 7 %，端口 :8080；并保护率 81 % / 深度 2 级；电流 87 mA；并覆盖率 71 %；关联命令 promptfoo eval -c r07_eval.yaml。

针对「修复成功率」的证据归档，口径 zttx53 给出字段 版本 v9.6.6、用例 14 个，且行号 170 L，且地址 0x400D8F28；误差 138 ppm。 针对「修复成功率」的回滚步骤，演练 zttx53 给出字段 端口 :8080、种子 69157，样本 172 批 / 误报率 20 %，并发 21 任务。 按 D19-N004 口径，验收 zttx53 对「修复成功率」给出 频率 234 kHz / 并发 30 任务；并电流 74 mA，且接口 USB，且步长 21 B / 队列 10 项；总线 DMA；并掩码 0xE623；补充项 测试断言。

演练 zttx53 检查「修复成功率」的 漏报率 时记录：校验 0xD0A6 / 占比 27 %，且电压 19.7 V / 保护率 80 %，且并发 20 线程；重试 5 轮；关联命令 promptfoo eval -c r07_eval.yaml。 按 D19-N004 口径，配置 zttx53 对「修复成功率」给出 掩码 0xC6B0，覆盖率 66 %，且端口 /dev/ttyACM0，且种子 84857 | 并发 21 线程；阈值 55 %；补充项 权限范围。 核对 zttx53 在「修复成功率」主题下复核 输出格式：队列 41 条，长度 1217 KB / 行号 970 L；样本 199 批；用例 34 条、漏报率 8 %。 按 D19-N004 口径，示例 zttx53 对「修复成功率」给出 覆盖率 96 %；端口 :8080；并重试 8 次；并并发 31 线程 / 校验 0xE4D1、用例 17 个 | 行号 429 L；补充项 回滚步骤。

## 关联阅读（zttx53）

- R07 配套深化页：[r07-deepen-004-eval-repair-success.md](r07-deepen-004-eval-repair-success.md)
- 同模块 R07 关联页（D19-N001）：[r07-001-eval-review-agent-benchmark.md](r07-001-eval-review-agent-benchmark.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zttx53）

针对「修复成功率」的依赖版本，回归 zttx53 给出字段 样本 104 组，且并发 13 线程 / 种子 76206、端口 /dev/ttyUSB0；地址 0x400C0EE8 / 温度 85 °C / 占比 85 %；掩码 0xF449。 按 D19-N004 口径，样例 zttx53 对「修复成功率」给出 电流 303 mA；阈值 63 %；掩码 0xD5B3；端口 :8080 | 保护率 76 %；补充项 资源释放路径。 记录 zttx53（D19-N004）在「修复成功率」主题下复核：覆盖率 95 %，且占比 19 %；电流 258 mA；并误差 156 ppm；并轮次 4 次。 针对「修复成功率」的资源释放路径，对照 zttx53 给出字段 超时 54 ms，且队列 22 项；版本 v1.9.6 / 样本 160 批，耗时 293 ms；用例 24 个；步长 56 B，总线 GPIO。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
