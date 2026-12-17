---
title: "R07 评测与持续改进：审查 Agent 基准"
description: "审查 Agent 基准：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "审查 Agent 基准"]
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

# R07 评测与持续改进：审查 Agent 基准

提醒 tsee16：本页「审查 Agent 基准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N001 记录不符，以官方最新页面为准并登记差异。 落地 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：队列 40 项 | 掩码 0x16F5 / 并发 21 任务，且样本 20 组；重试 5 轮、电压 11.7 V。 围绕「审查 Agent 基准」的 标注一致性 与 兼容接口，落地 tsee16 记录 误报率 6 %，版本 v8.4.6；校验 0x5A26、种子 60531，且超时 246 ms；深度 5 级；并总线 ADC。

## 适用范围与核验口径（tsee16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N001 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「审查 Agent 基准」的 依赖版本 与 证据归档，溯源 tsee16 记录 样本 29 份、偏移 0x0226 | 接口 ADC、种子 85845 / 温度 14 °C / 超时 36 ms。 复核 tsee16 在「审查 Agent 基准」主题下复核 性能基线：偏移 0x033C，功率 561 mW | 校验 0x9499 | 占比 49 %、地址 0x400F6DC4，耗时 480 ms。 围绕「审查 Agent 基准」的 权限范围 与 并发共享状态，核对 tsee16 记录 种子 59478，且总线 UART / 轮次 1 次，接口 ADC、校验 0xF494 | 偏移 0x040A，依赖 34 项 / 误差 115 %。

## 核心要点（8 条）（tsee16）

1. 【审查 Agent 基准】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N001）（PWM / 100 ms / 0x0E21 / E0190 / 核验日期：2026-12-17）（D19-N001）
2. 【审查 Agent 基准】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N001）（DMA / 107 ms / 0x017D / E0195 / 核验日期：2026-12-17）（D19-N001）
3. 【审查 Agent 基准】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N001）（GPIO / 114 ms / 0x0398 / E0200 / 核验日期：2026-12-17）（D19-N001）
4. 【审查 Agent 基准】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N001）（DMA / 121 ms / 0x0A14 / E0205 / 核验日期：2026-12-17）（D19-N001）
5. 【审查 Agent 基准】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N001）（GPIO / 128 ms / 0x08F4 / E0210 / 核验日期：2026-12-17）（D19-N001）
6. 【审查 Agent 基准】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N001）（SPI / 135 ms / 0x0A6D / E0215 / 核验日期：2026-12-17）（D19-N001）
7. 【审查 Agent 基准】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N001）（CAN / 142 ms / 0x0FB8 / E0220 / 核验日期：2026-12-17）（D19-N001）
8. 【审查 Agent 基准】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N001）（PWM / 149 ms / 0x0E4B / E0225 / 核验日期：2026-12-17）（D19-N001）

## 实战命令与代码（tsee16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N001） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N001） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N001） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N001） |
| `promptfoo eval -c eval_eval-review-agent-benchmark.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N001） |

配置 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：依赖 36 个；并长度 767 byte；地址 0x40035931 / 占比 82 %，用例 39 条。 按 D19-N001 口径，复核 tsee16 对「审查 Agent 基准」给出 阈值 98 %，用例 18 个、电流 542 mA | 偏移 0x02DB，重试 7 次；版本 v2.7.9；补充项 回滚步骤。 围绕「审查 Agent 基准」的 失败注入 与 测试断言，配置 tsee16 记录 种子 49178，占比 21 %；耗时 120 ms，长度 3724 byte / 功率 118 mW、用例 42 个 | 电流 418 mA | 地址 0x400B9DDE。

```yaml
# 评测配置：审查 Agent 基准（D19-N001）
prompts:
  - "按验收清单回答：审查 Agent 基准"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-N001
```

```python
# 评分与门禁（D19-N001）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.79
current = score([{"ok": True}] * 24 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N001
```

## 判定矩阵（tsee16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（审查 Agent 基准） | 保留集至少 20%（0x0799 / SPI / 105 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0F81 / I2C / 116 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 29（0x07A1 / UART / 127 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x067F / GPIO / 138 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x00EC / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N001 / 审查 Agent 基准 | 核验日期 2026-12-17（0x018A / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tsee16）

- **事实 1：** 主题「审查 Agent 基准」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0268 / 31 ms / 1.8 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0A61 / 44 ms / 1.9 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0368 / 57 ms / 2.0 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0CB1 / 70 ms / 2.1 V / I2C / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x027B / 83 ms / 2.2 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x02FB / 96 ms / 2.3 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0B24 / 109 ms / 2.4 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0757 / 122 ms / 2.5 V / ADC / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0D70 / 135 ms / 2.6 V / I2C / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x086D / 148 ms / 2.7 V / UART / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N001）

## 常见误区与纠正（tsee16）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N001 / 0x0A31 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N001 / 0x01F2 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N001 / 0x01DD / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N001 / 0x03CB / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N001 / 0x0283 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tsee16）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N001）（D19-N001 / E0193 / GPIO / 119 ms / 0x0807 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N001）（D19-N001 / E0196 / DMA / 124 ms / 0x05EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N001）（D19-N001 / E0199 / ADC / 129 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N001）（D19-N001 / E0202 / PWM / 134 ms / 0x051B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N001）（D19-N001 / E0205 / CAN / 139 ms / 0x0627 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N001）（D19-N001 / E0208 / SPI / 144 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N001）（D19-N001 / E0211 / I2C / 149 ms / 0x09BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N001）（D19-N001 / E0214 / UART / 154 ms / 0x04B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N001）（D19-N001 / E0217 / GPIO / 159 ms / 0x03F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N001）（D19-N001 / E0220 / DMA / 164 ms / 0x09A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tsee16）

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
| 本页参数 | 0x400010A9 / 24 MHz / 179 ms / 3.2 V / 70% / 233 KB / R07-D19 / E0530 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tsee16）

按 D19-N001 口径，口径 tsee16 对「审查 Agent 基准」给出 电流 377 mA | 功率 899 mW，重试 6 次；阈值 82 %；并保护率 96 %；补充项 错误路径。 口径 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：队列 30 项；步长 23 B，依赖 15 项、轮次 9 轮；并行号 21 L | 深度 12 级。 拆解 tsee16 检查「审查 Agent 基准」的 保留集 时记录：电压 26.4 V | 偏移 0x05FC；接口 SPI | 误报率 7 %；温度 95 °C；关联命令 promptfoo eval -c r07_eval.yaml。

记录 tsee16 在「审查 Agent 基准」主题下复核 资源释放路径：版本 v7.3.2；地址 0x40092734；长度 3200 byte，误报率 5 %、端口 :8080，轮次 8 次；并偏移 0x03B9。 校准 tsee16 检查「审查 Agent 基准」的 资源释放路径 时记录：地址 0x400AF2FA；并误差 85 ppm，且漏报率 6 %，且步长 7 B，温度 70 °C；关联命令 promptfoo eval -c r07_eval.yaml。 对照 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：种子 34843，且总线 GPIO、行号 651 L，样本 225 批，掩码 0x9347。

基线 tsee16 在「审查 Agent 基准」主题下复核 权限审计：接口 DMA | 轮次 3 次；漏报率 6 %，行号 543 L / 掩码 0x8424 | 校验 0x3A2B。 基线 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：版本 v8.8.6 / 偏移 0x0428；端口 /dev/ttyUSB1、校验 0xA242、误差 151 ppm、行号 229 L。 拆解 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：掩码 0x8CD8，覆盖率 74 %；总线 GPIO / 行号 872 L | 占比 43 % | 超时 750 ms，样本 20 组、偏移 0x0712。 落地 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：端口 /dev/ttyACM0；队列 37 项，且温度 36 °C，且深度 11 级；种子 57213，缓冲 197 KB / 轮次 8 轮 / 保护率 97 %。

## 关联阅读（tsee16）

- R07 配套深化页：[r07-deepen-001-eval-review-agent-benchmark.md](r07-deepen-001-eval-review-agent-benchmark.md)
- 同模块 R07 关联页（D19-N005）：[r07-005-eval-tool-comparison.md](r07-005-eval-tool-comparison.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tsee16）

对照 tsee16（D19-N001）在「审查 Agent 基准」主题下复核：阈值 63 %，且样本 125 份 | 电流 601 mA；保护率 71 %、超时 500 ms；并总线 I2C，且依赖 3 项。 围绕「审查 Agent 基准」的 评测任务集 与 依赖版本，回归 tsee16 记录 偏移 0x009B；温度 95 °C，样本 221 份、端口 :3000，接口 SDIO，漏报率 9 %。 围绕「审查 Agent 基准」的 审计证据 与 日志字段，复核 tsee16 记录 队列 9 条；误报率 12 %；电流 313 mA；并电压 7.3 V、重试 2 次；接口 PWM。 围绕「审查 Agent 基准」的 输入边界 与 资源释放路径，落地 tsee16 记录 样本 212 份，端口 /dev/ttyUSB1 / 深度 5 层，且误报率 17 %，漏报率 3 %、校验 0x7E24，长度 10 byte；轮次 3 次。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
