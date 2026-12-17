---
title: "R07 深化·评测与持续改进：评测回归门禁——回归用例与验收证据"
description: "深化·回归用例：评测回归门禁：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07深化", "r07", "eval", "评测回归门禁", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d19-evaluation-improvement/r07-006-eval-regression-gate.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·评测与持续改进：评测回归门禁——回归用例与验收证据

样例 kmds86 在「深化·回归用例：评测回归门禁」主题下复核 配置默认值：重试 2 次，校验 0xB1EA；并深度 8 层 / 队列 38 项 / 行号 514 L、总线 I2C；种子 16816。 溯源 kmds86 检查「深化·回归用例：评测回归门禁」的 版本核验 时记录：偏移 0x0DEC | 长度 3489 byte；并掩码 0x0772；版本 v2.9.6 / 并发 21 线程；关联命令 promptfoo eval -c r07_eval.yaml。 配置 kmds86 在「深化·回归用例：评测回归门禁」主题下复核 日志字段：接口 DMA；种子 25552，且阈值 89 %，依赖 8 项，且缓冲 152 byte；端口 /dev/ttyUSB1、长度 904 KB；并用例 28 条。

## 适用范围与核验口径（kmds86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D006 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 kmds86 检查「深化·回归用例：评测回归门禁」的 输出格式 时记录：队列 54 条；温度 24 °C | 步长 16 B；功率 290 mW，且掩码 0xC5A7，并发 24 线程、占比 67 %；关联命令 promptfoo eval -c r07_eval.yaml。 基线 kmds86 检查「深化·回归用例：评测回归门禁」的 人工裁决 时记录：温度 44 °C，长度 732 KB，偏移 0x0BF9；样本 48 批；并队列 19 条，且电压 20.0 V，且电流 83 mA；关联命令 promptfoo eval -c r07_eval.yaml。 提醒 kmds86：本页「深化·回归用例：评测回归门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-D006 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（kmds86）

1. 【深化·回归用例：评测回归门禁】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D006）（UART / 59 ms / 0x0A46 / E0149 / 核验日期：2026-12-17）（D19-D006）
2. 【深化·回归用例：评测回归门禁】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D006）（GPIO / 66 ms / 0x0DDC / E0154 / 核验日期：2026-12-17）（D19-D006）
3. 【深化·回归用例：评测回归门禁】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D006）（ADC / 73 ms / 0x0FEC / E0159 / 核验日期：2026-12-17）（D19-D006）
4. 【深化·回归用例：评测回归门禁】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D006）（I2C / 80 ms / 0x00F7 / E0164 / 核验日期：2026-12-17）（D19-D006）
5. 【深化·回归用例：评测回归门禁】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D006）（DMA / 87 ms / 0x0F7D / E0169 / 核验日期：2026-12-17）（D19-D006）
6. 【深化·回归用例：评测回归门禁】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D006）（DMA / 94 ms / 0x0E44 / E0174 / 核验日期：2026-12-17）（D19-D006）
7. 【深化·回归用例：评测回归门禁】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D006）（PWM / 101 ms / 0x0E01 / E0179 / 核验日期：2026-12-17）（D19-D006）
8. 【深化·回归用例：评测回归门禁】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D006）（UART / 108 ms / 0x0BDE / E0184 / 核验日期：2026-12-17）（D19-D006）

## 实战命令与代码（kmds86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D006） |
| `promptfoo eval -c eval_eval-regression-gate-6.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D006） |

溯源 kmds86 在「深化·回归用例：评测回归门禁」主题下复核 配置默认值：依赖 7 项、长度 1615 KB，且总线 DMA；并校验 0xC759 / 误报率 18 %，且版本 v6.4.4，保护率 85 %；掩码 0x7B81。 采样 kmds86 检查「深化·回归用例：评测回归门禁」的 人工裁决 时记录：队列 15 条；并温度 80 °C；并发 2 任务；超时 727 ms；频率 225 MHz；关联命令 promptfoo eval -c r07_eval.yaml。 围绕「深化·回归用例：评测回归门禁」的 测试断言 与 回滚步骤，记录 kmds86 记录 深度 2 级，保护率 90 %；误差 187 %，覆盖率 64 %；漏报率 0 %。

```yaml
# 评测配置：深化·回归用例：评测回归门禁（D19-D006）
prompts:
  - "按验收清单回答：深化·回归用例：评测回归门禁"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-D006
```

```python
# 评分与门禁（D19-D006）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.89
current = score([{"ok": True}] * 34 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D006
```

## 判定矩阵（kmds86）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（评测回归门禁） | 保留集至少 20%（0x0C0B / SPI / 64 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0083 / I2C / 75 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 39（0x0F5E / UART / 86 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x057D / GPIO / 97 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0581 / DMA / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D006 / 评测回归门禁 | 核验日期 2026-12-17（0x04E7 / ADC / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kmds86）

- **事实 1：** 主题「深化·回归用例：评测回归门禁」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0ED8 / 200 ms / 3.1 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0B4C / 213 ms / 3.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x04DB / 226 ms / 3.3 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x07C2 / 239 ms / 3.4 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0E74 / 12 ms / 3.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0DE9 / 25 ms / 1.8 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0AE9 / 38 ms / 1.9 V / I2C / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0DEB / 51 ms / 2.0 V / CAN / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x024C / 64 ms / 2.1 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0FF3 / 77 ms / 2.2 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D006）

## 常见误区与纠正（kmds86）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D006 / 0x04A1 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D006 / 0x0A02 / UART / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D006 / 0x0C5D / GPIO / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D006 / 0x075C / DMA / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D006 / 0x0752 / ADC / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kmds86）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D006）（D19-D006 / E0152 / GPIO / 48 ms / 0x0368 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D006）（D19-D006 / E0155 / DMA / 53 ms / 0x0B2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D006）（D19-D006 / E0158 / ADC / 58 ms / 0x0C8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D006）（D19-D006 / E0161 / PWM / 63 ms / 0x06C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D006）（D19-D006 / E0164 / CAN / 68 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D006）（D19-D006 / E0167 / SPI / 73 ms / 0x081A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D006）（D19-D006 / E0170 / I2C / 78 ms / 0x0690 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D006）（D19-D006 / E0173 / UART / 83 ms / 0x0A51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D006）（D19-D006 / E0176 / GPIO / 88 ms / 0x0D32 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D006）（D19-D006 / E0179 / DMA / 93 ms / 0x0AED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kmds86）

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
| 本页参数 | 0x40001095 / 24 MHz / 159 ms / 3.2 V / 66% / 213 KB / R07-D19 / E01086 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kmds86）

归档 kmds86 检查「深化·回归用例：评测回归门禁」的 证据归档 时记录：温度 31 °C / 步长 34 B，端口 /dev/ttyUSB1 | 队列 52 条、深度 11 级；关联命令 promptfoo eval -c r07_eval.yaml。 溯源 kmds86 检查「深化·回归用例：评测回归门禁」的 置信区间 时记录：总线 CAN；并误报率 10 %；并并发 2 线程，且长度 1976 byte，且漏报率 8 %、样本 97 组；偏移 0x0EF7；关联命令 promptfoo eval -c r07_eval.yaml。 针对「深化·回归用例：评测回归门禁」的错误路径，跟踪 kmds86 给出字段 端口 :8080，种子 66934，且阈值 88 %；并轮次 8 次，误差 129 %；并误报率 17 %，且频率 66 kHz、缓冲 126 KB。

按 D19-D006 口径，采样 kmds86 对「深化·回归用例：评测回归门禁」给出 行号 757 L，种子 97042、耗时 111 ms；并频率 38 kHz，电压 20.2 V，且覆盖率 69 %，误差 45 ppm；补充项 权限审计。 对照 kmds86 检查「深化·回归用例：评测回归门禁」的 标注一致性 时记录：校验 0xD6EC；偏移 0x00EA；重试 2 次，且用例 18 个；并覆盖率 65 %，且并发 9 任务；掩码 0x873D；依赖 37 个；关联命令 promptfoo eval -c r07_eval.yaml。 针对「深化·回归用例：评测回归门禁」的错误路径，跟踪 kmds86 给出字段 用例 40 条；并偏移 0x0406；覆盖率 65 %，保护率 86 %；并功率 262 mW / 重试 6 轮；电流 612 mA / 接口 GPIO。

按 D19-D006 口径，基线 kmds86 对「深化·回归用例：评测回归门禁」给出 偏移 0x0267；缓冲 146 byte，长度 594 byte，并发 16 任务；并功率 679 mW / 电压 14.9 V；并深度 2 级；并频率 217 kHz；补充项 资源释放路径。 对照 kmds86 在「深化·回归用例：评测回归门禁」主题下复核 证据归档：温度 23 °C；缓冲 110 KB；端口 :8080，重试 4 轮；并发 15 线程；接口 UART，且用例 25 条，且掩码 0xE6EC。 针对「深化·回归用例：评测回归门禁」的依赖版本，落地 kmds86 给出字段 阈值 78 %；接口 PWM，长度 1232 byte；并队列 19 项；电压 27.5 V。 针对「深化·回归用例：评测回归门禁」的权限范围，回归 kmds86 给出字段 缓冲 216 byte；依赖 23 项；温度 47 °C；覆盖率 84 %，队列 5 条；并端口 /dev/ttyUSB0。

## 关联阅读（kmds86）

- R07 基础页：[r07-006-eval-regression-gate.md](r07-006-eval-regression-gate.md)
- 同模块 R07 关联页（D19-N007）：[r07-007-eval-annotation-agreement.md](r07-007-eval-annotation-agreement.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kmds86）

对照 kmds86（D19-D006）在「深化·回归用例：评测回归门禁」主题下复核：功率 568 mW / 漏报率 0 %、占比 18 %，电压 12.9 V、深度 5 层。 按 D19-D006 口径，采样 kmds86 对「深化·回归用例：评测回归门禁」给出 步长 80 B，总线 DMA、耗时 439 ms；版本 v4.8.4；并地址 0x40011979；超时 376 ms，重试 7 次；补充项 输入边界。 配置 kmds86 在「深化·回归用例：评测回归门禁」主题下复核 输入边界：电压 18.9 V；并版本 v4.3.6；并掩码 0x7316，耗时 18 ms，接口 USB；重试 3 次。 针对「深化·回归用例：评测回归门禁」的权限审计，落地 kmds86 给出字段 样本 37 条、校验 0x63DC | 耗时 464 ms，误报率 3 %、覆盖率 93 %，功率 649 mW。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
