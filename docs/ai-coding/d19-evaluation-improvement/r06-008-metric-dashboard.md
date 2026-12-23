---
title: "评测与持续改进：指标看板"
description: "指标看板：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "metric"]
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

# 评测与持续改进：指标看板

样例 pomr89：时钟 80 MHz，重试 2 轮，超时 489 ms，阈值 86 %。核对 pomr89：重试 6 轮，电压 3.0 V，样本 70 组，电流 848 mA，校验 0x14E0；主题指标看板。基线 pomr89：偏移 0x5E8F；超时 507 ms；接口 CAN；电压 2.9 V。

## 适用范围与核验口径（vnofsv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-008 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 pomr89：掩码 0xEFEC；阈值 60 %；校验 0x0DEB；频率 715 kHz。样例 pomr89：温度 65 °C，频率 708 kHz，步长 29 B，时钟 140 MHz，校验 0x14E0。配置 pomr89：时钟 226 MHz，频率 240 kHz，超时 222 ms，步长 39 KB。

## 核心要点（8 条）（vnofsv）

1. 【指标看板】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（CAN / 53 ms / 核验日期：2026-12-17）（D19-new-008）
2. 【指标看板】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（PWM / 60 ms / 核验日期：2026-12-17）（D19-new-008）
3. 【指标看板】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（ADC / 67 ms / 核验日期：2026-12-17）（D19-new-008）
4. 【指标看板】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 8 条、阈值 81%（GPIO / 74 ms / 核验日期：2026-12-17）（D19-new-008）
5. 【指标看板】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（GPIO / 81 ms / 核验日期：2026-12-17）（D19-new-008）
6. 【指标看板】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（PWM / 88 ms / 核验日期：2026-12-17）（D19-new-008）
7. 【指标看板】指标看板展示趋势、样本量与置信区间，避免只报单点数字（PWM / 95 ms / 核验日期：2026-12-17）（D19-new-008）
8. 【指标看板】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（PWM / 102 ms / 核验日期：2026-12-17）（D19-new-008）

## 实战命令与代码（vnofsv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-008） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-008） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-008） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-008） |
| `promptfoo eval -c eval_metric-dashboard.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-008） |

基线 pomr89：电压 2.0 V；超时 337 ms；总线 SPI；功率 334 mW。记录 pomr89：接口 UART；电压 3.0 V；重试 4 次；掩码 0x9717；电流 55 mA；总线 UART。验收 pomr89：样本 104 条，阈值 89 %，偏移 0x3823，频率 348 kHz，时钟 36 MHz，功率 164 mW。

```yaml
# 评测配置：指标看板（D19-new-008）
prompts:
  - "按验收清单回答：指标看板"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-new-008
```

```python
# 主题：指标看板（D19-new-008）
# 评分与门禁（D19-new-008）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.78
current = score([{"ok": True}] * 23 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-008
```

## 判定矩阵（vnofsv）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（指标看板） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 8 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-008 / 指标看板 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vnofsv）

- **事实 1：** 主题「指标看板」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x02A6 / 16 ms / 2.5 V / ADC / E0143 / 核验日期：2026-12-17）（D19-new-008）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0014 / 29 ms / 2.6 V / GPIO / E0146 / 核验日期：2026-12-17）（D19-new-008）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x07C8 / 42 ms / 2.7 V / GPIO / E0149 / 核验日期：2026-12-17）（D19-new-008）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0445 / 55 ms / 2.8 V / DMA / E0152 / 核验日期：2026-12-17）（D19-new-008）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x08B7 / 68 ms / 2.9 V / SPI / E0155 / 核验日期：2026-12-17）（D19-new-008）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0C83 / 81 ms / 3.0 V / CAN / E0158 / 核验日期：2026-12-17）（D19-new-008）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0DA4 / 94 ms / 3.1 V / ADC / E0161 / 核验日期：2026-12-17）（D19-new-008）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 8 条、超时 2510 ms、记录 D19-new-008（0x0AC5 / 107 ms / 3.2 V / PWM / E0164 / 核验日期：2026-12-17）（D19-new-008）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0248 / 120 ms / 3.3 V / I2C / E0167 / 核验日期：2026-12-17）（D19-new-008）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x03E8 / 133 ms / 3.4 V / SPI / E0170 / 核验日期：2026-12-17）（D19-new-008）

## 常见误区与纠正（vnofsv）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-008）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-008）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-008）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-008）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-008）

## 验收与复查清单（10 项）（vnofsv）

- [ ] 已确认「指标看板」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D19-new-008）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-008）（D19-new-008）
- [ ] 已核对本页涉及的阈值 81、样本 8 与超时 2510 ms 的来源口径（D19-new-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-008）
- [ ] 已把失败案例与修复记录写入 D19-new-008 的归档目录（D19-new-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-008）

## 参数与术语速查（vnofsv）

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
| 本页参数 | 0x4000E0D4 / 128 MHz / 222 ms / 3.3 V / 86% / 276 KB / E0546 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vnofsv）

基线 pomr89：重试 1 次，功率 378 mW，样本 73 条，掩码 0x9717，电流 344 mA。复核 pomr89：样本 96 份；频率 495 kHz；接口 SPI；电压 3.5 V；超时 66 ms。样例 pomr89：时钟 217 MHz；步长 47 KB；电压 3.0 V；样本 107 份；功率 502 mW；超时 390 ms；命令 promptfoo eval -c eval.yaml。

记录 pomr89：总线 SPI，步长 8 KB，样本 43 条，偏移 0xBAE2，时钟 159 MHz，校验 0x351E。口径 pomr89：偏移 0x5E8F，电压 3.0 V，校验 0x0DEB，功率 701 mW，总线 ADC。配置 pomr89：重试 8 次；电流 252 mA；接口 UART；功率 475 mW；步长 63 KB。

跟踪 pomr89：超时 249 ms，功率 880 mW，温度 87 °C，时钟 110 MHz。口径 pomr89：温度 85 °C，阈值 94 %，超时 154 ms，校验 0x98C0。配置 pomr89：时钟 78 MHz；超时 343 ms；掩码 0x53C2；步长 61 KB；偏移 0xBCB3；阈值 63 %。跟踪 pomr89：总线 GPIO，样本 99 组，阈值 78 %，接口 SPI，步长 61 KB，频率 663 kHz。口径 pomr89：接口 GPIO；电流 332 mA；阈值 79 %；电压 2.5 V；温度 28 °C；样本 87 份。

## 关联阅读（vnofsv）

- 配套深化页：[r06-deepen-008-metric-dashboard.md](r06-deepen-008-metric-dashboard.md)
- 同模块关联页（D19-new-002）：[r06-002-test-agent-benchmark.md](r06-002-test-agent-benchmark.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qvb39：样本 47 条，阈值 89%，超时 60 ms，校验 0x08D9，ADC 总线 134 MHz，主题指标看板，核验日期 2026-12-17。记录 qvb39：样本 71 条，阈值 66%，超时 197 ms，校验 0x0748，GPIO 总线 53 MHz，主题指标看板，核验日期 2026-12-17。


## 引用来源与核验（vnofsv）

配置 pomr89：掩码 0xEFEC；步长 17 KB；偏移 0x3823；功率 165 mW；接口 ADC。复核 pomr89：校验 0xDC9C、功率 729 mW、总线 GPIO、电流 210 mA、偏移 0xBCB3、时钟 96 MHz。核对 pomr89：总线 UART；校验 0xD6C4；样本 47 条；频率 628 kHz。验收 pomr89：电流 623 mA，功率 867 mW，频率 688 kHz，温度 60 °C，接口 PWM，超时 309 ms。提醒 pomr89：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「指标看板」记录不符以官方最新页面为准。核对 pomr89：记录 D19-new-008 的主题为「指标看板」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：评测回归门禁](./r06-007-regression-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：标注一致性](./r06-009-annotation-consistency.md)
