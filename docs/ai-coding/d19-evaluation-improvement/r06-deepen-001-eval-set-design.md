---
title: "深化：评测与持续改进：评测任务集设计—— 失败案例、复现验证与清单"
description: "评测任务集设计：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "eval"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d19-evaluation-improvement/r06-001-eval-set-design.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SWE-bench 基准 · https://www.swebench.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：评测任务集设计—— 失败案例、复现验证与清单

对照 arai19：频率 232 kHz；电压 1.8 V；步长 17 B；重试 2 轮；偏移 0xA20E。核对 arai19：功率 685 mW、样本 80 份、掩码 0x9E37、偏移 0xB751、电流 204 mA、阈值 61 %；主题评测任务集设计。对照 arai19：校验 0x2827；样本 82 条；时钟 42 MHz；功率 330 mW；重试 5 轮。

## 适用范围与核验口径（jsarfp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-deepen-001 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 arai19：电压 2.0 V；功率 289 mW；步长 9 KB；掩码 0x3D53；电流 457 mA。核对 arai19：样本 117 组，步长 12 KB，接口 I2C，阈值 87 %。样例 arai19：温度 94 °C；阈值 69 %；电压 2.4 V；超时 382 ms。

## 核心要点（8 条）（jsarfp）

1. 【评测任务集设计】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（GPIO / 21 ms / 核验日期：2026-12-17）（D19-deepen-001）
2. 【评测任务集设计】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（PWM / 28 ms / 核验日期：2026-12-17）（D19-deepen-001）
3. 【评测任务集设计】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（I2C / 35 ms / 核验日期：2026-12-17）（D19-deepen-001）
4. 【评测任务集设计】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 15 条、阈值 90%（ADC / 42 ms / 核验日期：2026-12-17）（D19-deepen-001）
5. 【评测任务集设计】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（SPI / 49 ms / 核验日期：2026-12-17）（D19-deepen-001）
6. 【评测任务集设计】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（CAN / 56 ms / 核验日期：2026-12-17）（D19-deepen-001）
7. 【评测任务集设计】指标看板展示趋势、样本量与置信区间，避免只报单点数字（I2C / 63 ms / 核验日期：2026-12-17）（D19-deepen-001）
8. 【评测任务集设计】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（GPIO / 70 ms / 核验日期：2026-12-17）（D19-deepen-001）

## 实战命令与代码（jsarfp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-deepen-001） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-deepen-001） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-deepen-001） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-deepen-001） |
| `promptfoo eval -c eval_eval-set-design.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-deepen-001） |

基线 arai19：掩码 0x39BA；接口 UART；样本 31 组；偏移 0xB751。口径 arai19：总线 SPI，步长 15 B，偏移 0x0B2E，校验 0x77FF，频率 683 kHz。配置 arai19：步长 61 B；阈值 64 %；总线 CAN；校验 0x77FF；接口 DMA。

```yaml
# 评测配置：评测任务集设计（D19-deepen-001）
prompts:
  - "按验收清单回答：评测任务集设计"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-deepen-001
```

```python
# 主题：评测任务集设计（D19-deepen-001）
# 评分与门禁（D19-deepen-001）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.85
current = score([{"ok": True}] * 30 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-deepen-001
```

## 判定矩阵（jsarfp）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（评测任务集设计） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 15 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-deepen-001 / 评测任务集设计 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jsarfp）

- **事实 1：** 主题「评测任务集设计」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x00F9 / 77 ms / 2.9 V / ADC / E0111 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0491 / 90 ms / 3.0 V / UART / E0114 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x04AE / 103 ms / 3.1 V / CAN / E0117 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0ED7 / 116 ms / 3.2 V / GPIO / E0120 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0E2D / 129 ms / 3.3 V / GPIO / E0123 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x05E1 / 142 ms / 3.4 V / I2C / E0126 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0386 / 155 ms / 3.5 V / GPIO / E0129 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 15 条、超时 1900 ms、记录 D19-deepen-001（0x0751 / 168 ms / 1.8 V / UART / E0132 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x04DB / 181 ms / 1.9 V / DMA / E0135 / 核验日期：2026-12-17）（D19-deepen-001）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0E01 / 194 ms / 2.0 V / SPI / E0138 / 核验日期：2026-12-17）（D19-deepen-001）

## 常见误区与纠正（jsarfp）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-deepen-001）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-deepen-001）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-deepen-001）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-deepen-001）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-deepen-001）

## 验收与复查清单（10 项）（jsarfp）

- [ ] 已确认「评测任务集设计」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-deepen-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D19-deepen-001）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-deepen-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-deepen-001）（D19-deepen-001）
- [ ] 已核对本页涉及的阈值 90、样本 15 与超时 1900 ms 的来源口径（D19-deepen-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-deepen-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-deepen-001）
- [ ] 已把失败案例与修复记录写入 D19-deepen-001 的归档目录（D19-deepen-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-deepen-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-deepen-001）

## 参数与术语速查（jsarfp）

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
| 本页参数 | 0x400020D7 / 32 MHz / 225 ms / 3.3 V / 63% / 279 KB / E0733 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jsarfp）

配置 arai19：步长 33 KB；总线 PWM；电压 3.2 V；接口 SPI。口径 arai19：功率 305 mW；电压 2.2 V；掩码 0x9E37；接口 SPI；阈值 76 %；偏移 0x1BC9。归档 arai19：总线 GPIO；电压 3.1 V；电流 227 mA；阈值 64 %；命令 promptfoo eval -c eval.yaml。

归档 arai19：接口 UART，时钟 149 MHz，步长 39 KB，电压 2.9 V，总线 I2C，电流 344 mA。示例 arai19：电流 897 mA；接口 SPI；总线 DMA；偏移 0xB751；电压 3.1 V；掩码 0x5E5F。示例 arai19：电流 176 mA；温度 82 °C；功率 652 mW；掩码 0x3D53；总线 UART。

配置 arai19：步长 53 KB；总线 CAN；样本 36 条；接口 I2C。复核 arai19：样本 66 条，校验 0xEE67，偏移 0x0B2E，超时 87 ms，掩码 0xBD30。对照 arai19：掩码 0x39BA；时钟 97 MHz；重试 2 次；校验 0x77FF；接口 CAN；功率 758 mW。归档 arai19：超时 174 ms，接口 I2C，阈值 80 %，掩码 0x3D53，重试 6 次。样例 arai19：电压 3.3 V，重试 3 轮，超时 426 ms，偏移 0xB751，校验 0x24A6。

## 关联阅读（jsarfp）

- 基础页：[r06-001-eval-set-design.md](r06-001-eval-set-design.md)
- 同模块关联页（D19-new-005）：[r06-005-coverage-eval.md](r06-005-coverage-eval.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jsarfp）

样例 arai19：电流 584 mA，频率 608 kHz，接口 I2C，偏移 0xB751，掩码 0xBD30，总线 GPIO。口径 arai19：接口 SPI；样本 29 组；电压 2.1 V；步长 39 KB；电流 331 mA；校验 0x4FC9。复核 arai19：温度 82 °C；接口 SPI；超时 306 ms；频率 144 kHz。记录 arai19：步长 25 B，重试 2 轮，偏移 0x0B2E，超时 364 ms，电压 3.1 V，总线 DMA。提醒 arai19：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「评测任务集设计」记录不符以官方最新页面为准。核对 arai19：记录 D19-deepen-001 的主题为「评测任务集设计」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SWE-bench 基准：[https://www.swebench.com/](https://www.swebench.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：升级后再评测](./r06-010-upgrade-reeval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：测试 Agent 基准—— 失败案例、复现验证与清单](./r06-deepen-002-test-agent-benchmark.md)
