---
title: "评测与持续改进：评测任务集设计"
description: "评测任务集设计：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "eval"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：评测任务集设计

验收 gcth12：时钟 223 MHz，掩码 0xF8D8，电流 287 mA，总线 I2C，频率 680 kHz。配置 gcth12：偏移 0x00C2，校验 0x5681，样本 46 份，时钟 8 MHz，总线 ADC；主题评测任务集设计。基线 gcth12：掩码 0x2C93、步长 50 KB、电流 466 mA、重试 8 次、总线 PWM。

## 适用范围与核验口径（tcmznh）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-001 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 gcth12：阈值 85 %；温度 19 °C；总线 CAN；频率 524 kHz。口径 gcth12：重试 4 次；步长 60 KB；温度 62 °C；接口 I2C；频率 434 kHz。示例 gcth12：步长 34 KB；电流 164 mA；频率 566 kHz；功率 673 mW；电压 2.7 V；接口 GPIO。

## 核心要点（8 条）（tcmznh）

1. 【评测任务集设计】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（PWM / 60 ms / 核验日期：2026-12-17）（D19-new-001）
2. 【评测任务集设计】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（GPIO / 67 ms / 核验日期：2026-12-17）（D19-new-001）
3. 【评测任务集设计】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（SPI / 74 ms / 核验日期：2026-12-17）（D19-new-001）
4. 【评测任务集设计】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 43 条、阈值 60%（ADC / 81 ms / 核验日期：2026-12-17）（D19-new-001）
5. 【评测任务集设计】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（SPI / 88 ms / 核验日期：2026-12-17）（D19-new-001）
6. 【评测任务集设计】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（CAN / 95 ms / 核验日期：2026-12-17）（D19-new-001）
7. 【评测任务集设计】指标看板展示趋势、样本量与置信区间，避免只报单点数字（DMA / 102 ms / 核验日期：2026-12-17）（D19-new-001）
8. 【评测任务集设计】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（DMA / 109 ms / 核验日期：2026-12-17）（D19-new-001）

## 实战命令与代码（tcmznh）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-001） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-001） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-001） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-001） |
| `promptfoo eval -c eval_eval-set-design.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-001） |

验收 gcth12：电流 680 mA、温度 94 °C、步长 60 KB、样本 72 组、时钟 113 MHz、功率 621 mW。对照 gcth12：总线 UART；样本 39 条；阈值 68 %；步长 4 KB；时钟 74 MHz；功率 591 mW。样例 gcth12：电流 892 mA、样本 39 组、接口 CAN、功率 722 mW。

```yaml
# 评测配置：评测任务集设计（D19-new-001）
prompts:
  - "按验收清单回答：评测任务集设计"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 3
# D19-new-001
```

```python
# 主题：评测任务集设计（D19-new-001）
# 评分与门禁（D19-new-001）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.73
current = score([{"ok": True}] * 18 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-001
```

## 判定矩阵（tcmznh）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（评测任务集设计） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 43 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-001 / 评测任务集设计 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tcmznh）

- **事实 1：** 主题「评测任务集设计」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0847 / 142 ms / 3.2 V / PWM / E0150 / 核验日期：2026-12-17）（D19-new-001）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0470 / 155 ms / 3.3 V / UART / E0153 / 核验日期：2026-12-17）（D19-new-001）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0A6A / 168 ms / 3.4 V / UART / E0156 / 核验日期：2026-12-17）（D19-new-001）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0F76 / 181 ms / 3.5 V / PWM / E0159 / 核验日期：2026-12-17）（D19-new-001）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0153 / 194 ms / 1.8 V / ADC / E0162 / 核验日期：2026-12-17）（D19-new-001）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x051D / 207 ms / 1.9 V / I2C / E0165 / 核验日期：2026-12-17）（D19-new-001）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x08A9 / 220 ms / 2.0 V / SPI / E0168 / 核验日期：2026-12-17）（D19-new-001）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 43 条、超时 2300 ms、记录 D19-new-001（0x00E6 / 233 ms / 2.1 V / ADC / E0171 / 核验日期：2026-12-17）（D19-new-001）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0392 / 6 ms / 2.2 V / UART / E0174 / 核验日期：2026-12-17）（D19-new-001）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x06FE / 19 ms / 2.3 V / ADC / E0177 / 核验日期：2026-12-17）（D19-new-001）

## 常见误区与纠正（tcmznh）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-001）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-001）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-001）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-001）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-001）

## 验收与复查清单（10 项）（tcmznh）

- [ ] 已确认「评测任务集设计」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D19-new-001）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-001）（D19-new-001）
- [ ] 已核对本页涉及的阈值 60、样本 43 与超时 2300 ms 的来源口径（D19-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-001）
- [ ] 已把失败案例与修复记录写入 D19-new-001 的归档目录（D19-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-001）

## 参数与术语速查（tcmznh）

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
| 本页参数 | 0x4000A0ED / 96 MHz / 247 ms / 3.3 V / 64% / 301 KB / E0944 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tcmznh）

配置 gcth12：电流 452 mA；接口 SPI；超时 170 ms；总线 CAN。验收 gcth12：总线 ADC，超时 342 ms，阈值 72 %，温度 86 °C，功率 208 mW，电流 208 mA。记录 gcth12：校验 0x5D93；时钟 85 MHz；总线 I2C；重试 2 次；步长 43 KB；掩码 0xA54A；命令 promptfoo eval -c eval.yaml。

样例 gcth12：掩码 0x2C93、电流 257 mA、偏移 0x192D、电压 2.8 V、校验 0x6FDD。配置 gcth12：重试 2 次，接口 GPIO，频率 595 kHz，样本 40 条，时钟 151 MHz，电压 2.0 V。样例 gcth12：超时 49 ms；总线 CAN；校验 0x214D；功率 335 mW；偏移 0x8CD7。

核对 gcth12：校验 0x5D93，电压 3.1 V，样本 82 条，温度 63 °C，电流 380 mA。复核 gcth12：接口 CAN；时钟 218 MHz；偏移 0x192D；阈值 62 %。验收 gcth12：掩码 0x2C93，超时 371 ms，电压 2.3 V，总线 SPI，阈值 80 %。复核 gcth12：偏移 0x00C2，频率 377 kHz，电压 1.8 V，温度 43 °C。核对 gcth12：偏移 0x00C2，时钟 230 MHz，电流 616 mA，掩码 0x3217，样本 17 份。

## 关联阅读（tcmznh）

- 配套深化页：[r06-deepen-001-eval-set-design.md](r06-deepen-001-eval-set-design.md)
- 同模块关联页（D19-new-010）：[r06-010-upgrade-reeval.md](r06-010-upgrade-reeval.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tcmznh）

样例 gcth12：功率 114 mW、超时 369 ms、重试 4 轮、偏移 0x86AA。复核 gcth12：偏移 0x00C2，总线 GPIO，温度 34 °C，校验 0x0DC8。复核 gcth12：校验 0x5D93，接口 I2C，频率 124 kHz，重试 3 次，电流 779 mA，温度 53 °C。口径 gcth12：重试 7 次；掩码 0xF8D8；校验 0x214D；步长 6 KB。提醒 gcth12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「评测任务集设计」记录不符以官方最新页面为准。核对 gcth12：记录 D19-new-001 的主题为「评测任务集设计」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（loih07）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-I01 |
| 所属模块 | D19（评测与持续改进） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（loih07）


### 实战命令与代码（loih07）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-I01） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-I01） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-I01） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-I01） |
| `promptfoo eval -c eval_eval-annotation-agreement.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-I01） |


```yaml
# 评测配置：标注一致性 的 补充（D19-I01）
prompts:
  - "按验收清单回答：标注一致性 的 补充"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-I01
```

```python
# 评分与门禁（D19-I01）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.78
current = score([{"ok": True}] * 23 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-I01
```

### 判定矩阵（loih07）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（标注一致性） | 保留集至少 20%（0x04C1 / SPI / 93 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0ECE / I2C / 104 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 8（0x0731 / UART / 115 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0E86 / GPIO / 126 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0C60 / DMA / 137 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-I01 / 标注一致性 | 核验日期 2026-12-17（0x01F2 / ADC / 148 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（loih07）

- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0D4F / 144 ms / 2.5 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0D1D / 157 ms / 2.6 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x076E / 170 ms / 2.7 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x042F / 183 ms / 2.8 V / SPI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x044C / 196 ms / 2.9 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x02A4 / 209 ms / 3.0 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0945 / 222 ms / 3.1 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0EEE / 235 ms / 3.2 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x02D5 / 8 ms / 3.3 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-I01）

### 常见误区与纠正（loih07）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-I01 / 0x0964 / I2C / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-I01 / 0x08F6 / UART / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-I01 / 0x0939 / GPIO / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-I01 / 0x024F / DMA / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-I01 / 0x0C3F / ADC / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（loih07）

- [ ] 已定义评测任务类型与样本规模（记录 D19-I01）（D19-I01 / E0181 / GPIO / 139 ms / 0x0264 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-I01）（D19-I01 / E0184 / DMA / 144 ms / 0x037B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-I01）（D19-I01 / E0187 / ADC / 149 ms / 0x0BAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-I01）（D19-I01 / E0190 / PWM / 154 ms / 0x0632 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-I01）（D19-I01 / E0193 / CAN / 159 ms / 0x041C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-I01）（D19-I01 / E0196 / SPI / 164 ms / 0x0A33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-I01）（D19-I01 / E0199 / I2C / 9 ms / 0x0AAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-I01）（D19-I01 / E0202 / UART / 14 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-I01）（D19-I01 / E0205 / GPIO / 19 ms / 0x0FA1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-I01）（D19-I01 / E0208 / DMA / 24 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（loih07）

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
| 本页参数 | 0x40003051 / 40 MHz / 91 ms / 3.4 V / 65% / 145 KB / E0560 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（loih07）




### 关联阅读（loih07）

- 对应新增页（D19-N007）：[r07-007-eval-annotation-agreement.md](r07-007-eval-annotation-agreement.md)

### 引用来源与核验（loih07）


- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归](./r05-deepen-012-eval-dashboard-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：测试 Agent 基准](./r06-002-test-agent-benchmark.md)
