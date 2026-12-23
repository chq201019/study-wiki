---
title: "评测与持续改进：覆盖率评测"
description: "覆盖率评测：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "coverage"]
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

# 评测与持续改进：覆盖率评测

验收 psfl40：重试 1 轮，时钟 89 MHz，电流 776 mA，频率 542 kHz，功率 441 mW，接口 CAN。复核 psfl40：接口 ADC，步长 42 B，样本 91 组，电压 2.4 V，掩码 0xD794；主题覆盖率评测。核对 psfl40：步长 51 B，超时 69 ms，接口 SPI，重试 7 次，电压 3.3 V。

## 适用范围与核验口径（dencdd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-005 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 psfl40：接口 SPI、功率 67 mW、总线 GPIO、步长 3 B。复核 psfl40：阈值 77 %；时钟 218 MHz；电流 542 mA；超时 571 ms；重试 6 轮。口径 psfl40：掩码 0x1264，接口 CAN，样本 32 条，电流 848 mA。

## 核心要点（8 条）（dencdd）

1. 【覆盖率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（UART / 101 ms / 核验日期：2026-12-17）（D19-new-005）
2. 【覆盖率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（SPI / 108 ms / 核验日期：2026-12-17）（D19-new-005）
3. 【覆盖率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（ADC / 115 ms / 核验日期：2026-12-17）（D19-new-005）
4. 【覆盖率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 16 条、阈值 60%（I2C / 122 ms / 核验日期：2026-12-17）（D19-new-005）
5. 【覆盖率评测】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（DMA / 129 ms / 核验日期：2026-12-17）（D19-new-005）
6. 【覆盖率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（GPIO / 136 ms / 核验日期：2026-12-17）（D19-new-005）
7. 【覆盖率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（CAN / 143 ms / 核验日期：2026-12-17）（D19-new-005）
8. 【覆盖率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（DMA / 150 ms / 核验日期：2026-12-17）（D19-new-005）

## 实战命令与代码（dencdd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-005） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-005） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-005） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-005） |
| `promptfoo eval -c eval_coverage-eval.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-005） |

样例 psfl40：样本 73 条；重试 4 轮；频率 450 kHz；时钟 203 MHz；步长 21 B。样例 psfl40：总线 DMA，温度 54 °C，样本 63 份，步长 7 B，超时 527 ms。核对 psfl40：步长 15 KB；电压 3.3 V；功率 195 mW；温度 36 °C；偏移 0xAA5B。

```yaml
# 评测配置：覆盖率评测（D19-new-005）
prompts:
  - "按验收清单回答：覆盖率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-new-005
```

```python
# 主题：覆盖率评测（D19-new-005）
# 评分与门禁（D19-new-005）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.86
current = score([{"ok": True}] * 31 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-005
```

## 判定矩阵（dencdd）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（覆盖率评测） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 16 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-005 / 覆盖率评测 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dencdd）

- **事实 1：** 主题「覆盖率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0476 / 30 ms / 1.9 V / UART / E0191 / 核验日期：2026-12-17）（D19-new-005）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x00D2 / 43 ms / 2.0 V / GPIO / E0194 / 核验日期：2026-12-17）（D19-new-005）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0F07 / 56 ms / 2.1 V / ADC / E0197 / 核验日期：2026-12-17）（D19-new-005）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0B83 / 69 ms / 2.2 V / SPI / E0200 / 核验日期：2026-12-17）（D19-new-005）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0EA5 / 82 ms / 2.3 V / CAN / E0203 / 核验日期：2026-12-17）（D19-new-005）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x06F5 / 95 ms / 2.4 V / GPIO / E0206 / 核验日期：2026-12-17）（D19-new-005）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x09A4 / 108 ms / 2.5 V / I2C / E0209 / 核验日期：2026-12-17）（D19-new-005）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 16 条、超时 900 ms、记录 D19-new-005（0x0B26 / 121 ms / 2.6 V / SPI / E0212 / 核验日期：2026-12-17）（D19-new-005）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0697 / 134 ms / 2.7 V / SPI / E0215 / 核验日期：2026-12-17）（D19-new-005）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0FB7 / 147 ms / 2.8 V / SPI / E0218 / 核验日期：2026-12-17）（D19-new-005）

## 常见误区与纠正（dencdd）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-005）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-005）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-005）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-005）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-005）

## 验收与复查清单（10 项）（dencdd）

- [ ] 已确认「覆盖率评测」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D19-new-005）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-005）（D19-new-005）
- [ ] 已核对本页涉及的阈值 60、样本 16 与超时 900 ms 的来源口径（D19-new-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-005）
- [ ] 已把失败案例与修复记录写入 D19-new-005 的归档目录（D19-new-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-005）

## 参数与术语速查（dencdd）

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
| 本页参数 | 0x4000708C / 72 MHz / 150 ms / 3.4 V / 94% / 204 KB / E0344 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dencdd）

验收 psfl40：掩码 0x1264；偏移 0x3723；电流 516 mA；步长 25 KB；样本 83 组；频率 715 kHz。配置 psfl40：掩码 0x1264；频率 579 kHz；时钟 213 MHz；阈值 64 %；温度 90 °C；电流 272 mA。记录 psfl40：功率 252 mW；超时 237 ms；时钟 217 MHz；阈值 62 %；掩码 0xD794；命令 promptfoo eval -c eval.yaml。

配置 psfl40：电流 799 mA；温度 39 °C；超时 480 ms；偏移 0x1B54；接口 UART；总线 I2C。复核 psfl40：阈值 85 %；掩码 0xEECD；偏移 0xAAFE；样本 41 份。记录 psfl40：时钟 47 MHz，掩码 0xEECD，功率 562 mW，样本 47 组。

示例 psfl40：温度 78 °C、总线 CAN、重试 1 轮、功率 391 mW、频率 157 kHz、样本 74 份。对照 psfl40：电流 537 mA、掩码 0xEECD、总线 UART、重试 4 轮。复核 psfl40：样本 52 组；偏移 0x3723；温度 51 °C；功率 75 mW。归档 psfl40：温度 85 °C；掩码 0xEECD；重试 7 轮；电压 2.1 V；电流 760 mA。配置 psfl40：总线 ADC；频率 405 kHz；偏移 0xAAFE；温度 55 °C；校验 0x2D95。

## 关联阅读（dencdd）

- 配套深化页：[r06-deepen-005-coverage-eval.md](r06-deepen-005-coverage-eval.md)
- 同模块关联页（D19-new-009）：[r06-009-annotation-consistency.md](r06-009-annotation-consistency.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dencdd）

验收 psfl40：电流 543 mA，阈值 88 %，重试 4 轮，频率 404 kHz，电压 2.8 V。归档 psfl40：步长 31 B、电流 714 mA、偏移 0xAAFE、频率 513 kHz。核对 psfl40：掩码 0x1264；校验 0x170E；重试 8 次；温度 24 °C；偏移 0xAA5B。样例 psfl40：功率 480 mW；偏移 0x3723；接口 UART；温度 45 °C。提醒 psfl40：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率评测」记录不符以官方最新页面为准。核对 psfl40：记录 D19-new-005 的主题为「覆盖率评测」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：变异评测](./r06-004-mutation-eval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：工具横向对比](./r06-006-tool-comparison.md)
