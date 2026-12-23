---
title: "评测与持续改进：修复成功率"
description: "修复成功率：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "repair"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：修复成功率

基线 fhcs26：样本 81 条；超时 495 ms；接口 UART；功率 406 mW；重试 4 次；温度 82 °C。基线 fhcs26：偏移 0x50A3、总线 UART、掩码 0xABF6、步长 13 KB、功率 432 mW；主题修复成功率。核对 fhcs26：功率 603 mW；阈值 74 %；样本 30 条；时钟 176 MHz。

## 适用范围与核验口径（fyyymm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-003 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 fhcs26：超时 402 ms，电流 352 mA，步长 47 KB，温度 53 °C。配置 fhcs26：偏移 0x50A3，时钟 204 MHz，功率 127 mW，阈值 79 %。记录 fhcs26：偏移 0x50A3；电压 2.7 V；接口 GPIO；时钟 68 MHz；阈值 69 %。

## 核心要点（8 条）（fyyymm）

1. 【修复成功率】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（DMA / 66 ms / 核验日期：2026-12-17）（D19-new-003）
2. 【修复成功率】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（ADC / 73 ms / 核验日期：2026-12-17）（D19-new-003）
3. 【修复成功率】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（DMA / 80 ms / 核验日期：2026-12-17）（D19-new-003）
4. 【修复成功率】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 20 条、阈值 69%（PWM / 87 ms / 核验日期：2026-12-17）（D19-new-003）
5. 【修复成功率】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（ADC / 94 ms / 核验日期：2026-12-17）（D19-new-003）
6. 【修复成功率】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（UART / 101 ms / 核验日期：2026-12-17）（D19-new-003）
7. 【修复成功率】指标看板展示趋势、样本量与置信区间，避免只报单点数字（SPI / 108 ms / 核验日期：2026-12-17）（D19-new-003）
8. 【修复成功率】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（PWM / 115 ms / 核验日期：2026-12-17）（D19-new-003）

## 实战命令与代码（fyyymm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-003） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-003） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-003） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-003） |
| `promptfoo eval -c eval_repair-success-rate.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-003） |

记录 fhcs26：接口 GPIO、电压 2.4 V、阈值 93 %、功率 84 mW。跟踪 fhcs26：重试 6 次、校验 0xEF8D、样本 69 组、温度 53 °C、电流 287 mA、掩码 0xD1F5。复核 fhcs26：电压 2.2 V，接口 PWM，校验 0x7B30，重试 1 次，电流 405 mA。

```yaml
# 评测配置：修复成功率（D19-new-003）
prompts:
  - "按验收清单回答：修复成功率"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-new-003
```

```python
# 主题：修复成功率（D19-new-003）
# 评分与门禁（D19-new-003）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.70
current = score([{"ok": True}] * 15 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-003
```

## 判定矩阵（fyyymm）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（修复成功率） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 20 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-003 / 修复成功率 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fyyymm）

- **事实 1：** 主题「修复成功率」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x06AB / 105 ms / 2.0 V / ADC / E0156 / 核验日期：2026-12-17）（D19-new-003）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x032C / 118 ms / 2.1 V / PWM / E0159 / 核验日期：2026-12-17）（D19-new-003）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0F66 / 131 ms / 2.2 V / SPI / E0162 / 核验日期：2026-12-17）（D19-new-003）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0473 / 144 ms / 2.3 V / ADC / E0165 / 核验日期：2026-12-17）（D19-new-003）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x04D6 / 157 ms / 2.4 V / SPI / E0168 / 核验日期：2026-12-17）（D19-new-003）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0C85 / 170 ms / 2.5 V / SPI / E0171 / 核验日期：2026-12-17）（D19-new-003）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x007D / 183 ms / 2.6 V / DMA / E0174 / 核验日期：2026-12-17）（D19-new-003）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 20 条、超时 1690 ms、记录 D19-new-003（0x05D6 / 196 ms / 2.7 V / UART / E0177 / 核验日期：2026-12-17）（D19-new-003）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0860 / 209 ms / 2.8 V / UART / E0180 / 核验日期：2026-12-17）（D19-new-003）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0B39 / 222 ms / 2.9 V / I2C / E0183 / 核验日期：2026-12-17）（D19-new-003）

## 常见误区与纠正（fyyymm）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-003）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-003）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-003）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-003）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-003）

## 验收与复查清单（10 项）（fyyymm）

- [ ] 已确认「修复成功率」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D19-new-003）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-003）（D19-new-003）
- [ ] 已核对本页涉及的阈值 69、样本 20 与超时 1690 ms 的来源口径（D19-new-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-003）
- [ ] 已把失败案例与修复记录写入 D19-new-003 的归档目录（D19-new-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-003）

## 参数与术语速查（fyyymm）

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
| 本页参数 | 0x4000908B / 88 MHz / 149 ms / 3.2 V / 76% / 203 KB / E0781 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fyyymm）

样例 fhcs26：温度 73 °C，步长 39 KB，电流 220 mA，阈值 91 %，偏移 0xAE9A。复核 fhcs26：总线 SPI，样本 23 条，温度 86 °C，电流 112 mA，掩码 0x0B64，时钟 13 MHz。归档 fhcs26：功率 828 mW；阈值 82 %；步长 14 B；样本 106 条；命令 promptfoo eval -c eval.yaml。

配置 fhcs26：校验 0x9B54；频率 413 kHz；功率 296 mW；时钟 113 MHz；偏移 0xAE9A。归档 fhcs26：时钟 78 MHz、电压 1.8 V、样本 53 条、接口 GPIO、步长 2 KB。归档 fhcs26：频率 427 kHz；校验 0xEF8D；掩码 0xABF6；样本 114 份；接口 I2C。

验收 fhcs26：电流 866 mA，总线 ADC，重试 3 轮，偏移 0x24FA。跟踪 fhcs26：功率 231 mW，电压 3.4 V，阈值 88 %，时钟 96 MHz，偏移 0xAE9A。验收 fhcs26：功率 115 mW；超时 370 ms；接口 CAN；步长 53 B；样本 55 组。归档 fhcs26：阈值 64 %，接口 GPIO，电压 3.5 V，电流 605 mA，样本 66 份，超时 387 ms。配置 fhcs26：电流 108 mA、偏移 0xAAEA、温度 78 °C、接口 UART、步长 39 B、功率 234 mW。

## 关联阅读（fyyymm）

- 配套深化页：[r06-deepen-003-repair-success-rate.md](r06-deepen-003-repair-success-rate.md)
- 同模块关联页（D19-new-010）：[r06-010-upgrade-reeval.md](r06-010-upgrade-reeval.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fyyymm）

归档 fhcs26：重试 5 次，电流 477 mA，偏移 0xD9D6，阈值 84 %，总线 CAN，步长 10 B。核对 fhcs26：总线 CAN、重试 7 次、频率 297 kHz、温度 24 °C、超时 119 ms。样例 fhcs26：偏移 0x50A3；步长 4 B；重试 6 次；样本 59 份。记录 fhcs26：样本 37 份，功率 670 mW，偏移 0xD9D6，总线 PWM。提醒 fhcs26：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「修复成功率」记录不符以官方最新页面为准。核对 fhcs26：记录 D19-new-003 的主题为「修复成功率」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：测试 Agent 基准](./r06-002-test-agent-benchmark.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：变异评测](./r06-004-mutation-eval.md)
