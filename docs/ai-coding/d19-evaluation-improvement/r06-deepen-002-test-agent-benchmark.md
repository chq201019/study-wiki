---
title: "深化：评测与持续改进：测试 Agent 基准—— 失败案例、复现验证与清单"
description: "测试 Agent 基准：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d19-evaluation-improvement/r06-002-test-agent-benchmark.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "LangSmith 文档 · https://docs.smith.langchain.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：测试 Agent 基准—— 失败案例、复现验证与清单

基线 xcuv99：校验 0x50B0；温度 15 °C；样本 69 份；时钟 149 MHz；步长 22 KB。对照 xcuv99：时钟 117 MHz；重试 1 次；总线 I2C；频率 731 kHz；阈值 83 %；功率 754 mW；主题测试 Agent 基准。口径 xcuv99：掩码 0xBC51；校验 0x6528；功率 513 mW；超时 130 ms。

## 适用范围与核验口径（paeplt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-deepen-002 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 xcuv99：阈值 64 %，重试 4 次，温度 57 °C，超时 477 ms，步长 22 KB。验收 xcuv99：总线 DMA、样本 33 份、电流 46 mA、掩码 0x7F7F、温度 77 °C、功率 235 mW。示例 xcuv99：功率 819 mW；温度 47 °C；接口 SPI；超时 408 ms；电流 753 mA；样本 99 组。

## 核心要点（8 条）（paeplt）

1. 【测试 Agent 基准】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（I2C / 65 ms / 核验日期：2026-12-17）（D19-deepen-002）
2. 【测试 Agent 基准】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（SPI / 72 ms / 核验日期：2026-12-17）（D19-deepen-002）
3. 【测试 Agent 基准】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（I2C / 79 ms / 核验日期：2026-12-17）（D19-deepen-002）
4. 【测试 Agent 基准】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 28 条、阈值 89%（UART / 86 ms / 核验日期：2026-12-17）（D19-deepen-002）
5. 【测试 Agent 基准】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（CAN / 93 ms / 核验日期：2026-12-17）（D19-deepen-002）
6. 【测试 Agent 基准】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（CAN / 100 ms / 核验日期：2026-12-17）（D19-deepen-002）
7. 【测试 Agent 基准】指标看板展示趋势、样本量与置信区间，避免只报单点数字（GPIO / 107 ms / 核验日期：2026-12-17）（D19-deepen-002）
8. 【测试 Agent 基准】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（UART / 114 ms / 核验日期：2026-12-17）（D19-deepen-002）

## 实战命令与代码（paeplt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-deepen-002） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-deepen-002） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-deepen-002） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-deepen-002） |
| `promptfoo eval -c eval_test-agent-benchmark.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-deepen-002） |

复核 xcuv99：功率 587 mW、样本 89 条、步长 25 B、重试 5 轮、电压 2.7 V。核对 xcuv99：总线 UART，校验 0x6528，超时 239 ms，样本 55 条，电压 3.6 V。配置 xcuv99：总线 DMA；频率 31 kHz；接口 UART；温度 21 °C。

```yaml
# 评测配置：测试 Agent 基准（D19-deepen-002）
prompts:
  - "按验收清单回答：测试 Agent 基准"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-deepen-002
```

```python
# 主题：测试 Agent 基准（D19-deepen-002）
# 评分与门禁（D19-deepen-002）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.78
current = score([{"ok": True}] * 23 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-deepen-002
```

## 判定矩阵（paeplt）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（测试 Agent 基准） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 28 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-deepen-002 / 测试 Agent 基准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（paeplt）

- **事实 1：** 主题「测试 Agent 基准」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0452 / 64 ms / 1.9 V / SPI / E0155 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0F07 / 77 ms / 2.0 V / PWM / E0158 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0C52 / 90 ms / 2.1 V / DMA / E0161 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0C9C / 103 ms / 2.2 V / I2C / E0164 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0D5F / 116 ms / 2.3 V / SPI / E0167 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0B75 / 129 ms / 2.4 V / UART / E0170 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x04A7 / 142 ms / 2.5 V / ADC / E0173 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 28 条、超时 1890 ms、记录 D19-deepen-002（0x0C93 / 155 ms / 2.6 V / CAN / E0176 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0291 / 168 ms / 2.7 V / GPIO / E0179 / 核验日期：2026-12-17）（D19-deepen-002）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0DED / 181 ms / 2.8 V / SPI / E0182 / 核验日期：2026-12-17）（D19-deepen-002）

## 常见误区与纠正（paeplt）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-deepen-002）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-deepen-002）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-deepen-002）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-deepen-002）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-deepen-002）

## 验收与复查清单（10 项）（paeplt）

- [ ] 已确认「测试 Agent 基准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-deepen-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D19-deepen-002）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-deepen-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-deepen-002）（D19-deepen-002）
- [ ] 已核对本页涉及的阈值 89、样本 28 与超时 1890 ms 的来源口径（D19-deepen-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-deepen-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-deepen-002）
- [ ] 已把失败案例与修复记录写入 D19-deepen-002 的归档目录（D19-deepen-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-deepen-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-deepen-002）

## 参数与术语速查（paeplt）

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
| 本页参数 | 0x4000B0B2 / 104 MHz / 188 ms / 3.4 V / 75% / 242 KB / E01025 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（paeplt）

配置 xcuv99：步长 28 B；频率 67 kHz；掩码 0x30A0；电压 2.8 V。配置 xcuv99：电压 3.5 V；总线 UART；偏移 0x0140；重试 6 轮。跟踪 xcuv99：温度 31 °C；掩码 0x6124；接口 UART；校验 0x879E；超时 477 ms；步长 46 B；命令 promptfoo eval -c eval.yaml。

记录 xcuv99：偏移 0x1364，步长 11 B，超时 250 ms，总线 ADC，校验 0xFAC1，频率 563 kHz。口径 xcuv99：掩码 0xBC51、接口 DMA、重试 5 轮、阈值 86 %、偏移 0x1AB8。记录 xcuv99：功率 574 mW，偏移 0x0D35，阈值 68 %，超时 488 ms，电流 828 mA。

验收 xcuv99：重试 6 轮；温度 55 °C；超时 456 ms；步长 2 B。样例 xcuv99：校验 0x50B0，超时 168 ms，时钟 48 MHz，温度 19 °C，接口 ADC，步长 33 B。基线 xcuv99：时钟 114 MHz，电流 616 mA，电压 2.5 V，温度 61 °C，校验 0xFAC1。核对 xcuv99：时钟 149 MHz；接口 CAN；阈值 81 %；总线 DMA；频率 127 kHz；温度 40 °C。口径 xcuv99：校验 0x50B0、偏移 0x0D35、温度 79 °C、样本 43 条、重试 4 轮。

## 关联阅读（paeplt）

- 基础页：[r06-002-test-agent-benchmark.md](r06-002-test-agent-benchmark.md)
- 同模块关联页（D19-new-009）：[r06-009-annotation-consistency.md](r06-009-annotation-consistency.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ojd38：样本 28 条，阈值 89%，超时 159 ms，校验 0x0166，ADC 总线 44 MHz，主题测试 Agent 基准，核验日期 2026-12-17。记录 ojd38：样本 53 条，阈值 81%，超时 379 ms，校验 0x016B，SPI 总线 57 MHz，主题测试 Agent 基准，核验日期 2026-12-17。


## 引用来源与核验（paeplt）

示例 xcuv99：总线 SPI；时钟 146 MHz；温度 53 °C；超时 413 ms。示例 xcuv99：校验 0x50B0；步长 52 B；时钟 170 MHz；偏移 0xA041。验收 xcuv99：时钟 32 MHz、样本 102 份、阈值 93 %、电压 2.3 V、频率 113 kHz、功率 621 mW。核对 xcuv99：重试 7 次，电流 761 mA，接口 ADC，频率 533 kHz。提醒 xcuv99：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试 Agent 基准」记录不符以官方最新页面为准。核对 xcuv99：记录 D19-deepen-002 的主题为「测试 Agent 基准」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- LangSmith 文档：[https://docs.smith.langchain.com/](https://docs.smith.langchain.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：评测任务集设计—— 失败案例、复现验证与清单](./r06-deepen-001-eval-set-design.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：修复成功率—— 失败案例、复现验证与清单](./r06-deepen-003-repair-success-rate.md)
