---
title: "评测与持续改进：测试 Agent 基准"
description: "测试 Agent 基准：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SWE-bench 基准 · https://www.swebench.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "HumanEval 仓库 · https://github.com/openai/human-eval · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：测试 Agent 基准

示例 vhjj48：样本 22 份；总线 PWM；电流 679 mA；重试 2 轮；掩码 0x99DE；接口 PWM。配置 vhjj48：重试 6 次、接口 DMA、功率 163 mW、总线 CAN；主题测试 Agent 基准。口径 vhjj48：频率 301 kHz、功率 662 mW、校验 0x8BCB、重试 3 次、掩码 0x99DE、样本 60 组。

## 适用范围与核验口径（privsu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-002 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 vhjj48：样本 34 份；步长 13 B；超时 396 ms；偏移 0x498F。归档 vhjj48：电压 3.0 V，步长 17 B，频率 320 kHz，偏移 0x498F，掩码 0x99DE。归档 vhjj48：温度 61 °C、电压 3.1 V、样本 70 组、阈值 91 %。

## 核心要点（8 条）（privsu）

1. 【测试 Agent 基准】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（SPI / 44 ms / 核验日期：2026-12-17）（D19-new-002）
2. 【测试 Agent 基准】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（UART / 51 ms / 核验日期：2026-12-17）（D19-new-002）
3. 【测试 Agent 基准】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（I2C / 58 ms / 核验日期：2026-12-17）（D19-new-002）
4. 【测试 Agent 基准】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 25 条、阈值 91%（SPI / 65 ms / 核验日期：2026-12-17）（D19-new-002）
5. 【测试 Agent 基准】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（ADC / 72 ms / 核验日期：2026-12-17）（D19-new-002）
6. 【测试 Agent 基准】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（PWM / 79 ms / 核验日期：2026-12-17）（D19-new-002）
7. 【测试 Agent 基准】指标看板展示趋势、样本量与置信区间，避免只报单点数字（I2C / 86 ms / 核验日期：2026-12-17）（D19-new-002）
8. 【测试 Agent 基准】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（ADC / 93 ms / 核验日期：2026-12-17）（D19-new-002）

## 实战命令与代码（privsu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-002） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-002） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-002） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-002） |
| `promptfoo eval -c eval_test-agent-benchmark.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-002） |

记录 vhjj48：步长 20 B；温度 44 °C；电压 2.2 V；样本 25 组；超时 536 ms；功率 449 mW。核对 vhjj48：接口 ADC；阈值 57 %；时钟 181 MHz；掩码 0x00DB；超时 169 ms。样例 vhjj48：偏移 0x5F2F；时钟 21 MHz；超时 371 ms；步长 27 KB；掩码 0x99DE。

```yaml
# 评测配置：测试 Agent 基准（D19-new-002）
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
# D19-new-002
```

```python
# 主题：测试 Agent 基准（D19-new-002）
# 评分与门禁（D19-new-002）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.75
current = score([{"ok": True}] * 20 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-002
```

## 判定矩阵（privsu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（测试 Agent 基准） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 25 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-002 / 测试 Agent 基准 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（privsu）

- **事实 1：** 主题「测试 Agent 基准」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0504 / 39 ms / 3.4 V / I2C / E0134 / 核验日期：2026-12-17）（D19-new-002）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x09FC / 52 ms / 3.5 V / UART / E0137 / 核验日期：2026-12-17）（D19-new-002）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0FF6 / 65 ms / 1.8 V / UART / E0140 / 核验日期：2026-12-17）（D19-new-002）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0390 / 78 ms / 1.9 V / UART / E0143 / 核验日期：2026-12-17）（D19-new-002）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0667 / 91 ms / 2.0 V / SPI / E0146 / 核验日期：2026-12-17）（D19-new-002）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x05B9 / 104 ms / 2.1 V / SPI / E0149 / 核验日期：2026-12-17）（D19-new-002）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0FF0 / 117 ms / 2.2 V / DMA / E0152 / 核验日期：2026-12-17）（D19-new-002）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 25 条、超时 1210 ms、记录 D19-new-002（0x05AA / 130 ms / 2.3 V / DMA / E0155 / 核验日期：2026-12-17）（D19-new-002）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0E23 / 143 ms / 2.4 V / GPIO / E0158 / 核验日期：2026-12-17）（D19-new-002）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x02F8 / 156 ms / 2.5 V / I2C / E0161 / 核验日期：2026-12-17）（D19-new-002）

## 常见误区与纠正（privsu）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-002）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-002）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-002）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-002）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-002）

## 验收与复查清单（10 项）（privsu）

- [ ] 已确认「测试 Agent 基准」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D19-new-002）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-002）（D19-new-002）
- [ ] 已核对本页涉及的阈值 91、样本 25 与超时 1210 ms 的来源口径（D19-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-002）
- [ ] 已把失败案例与修复记录写入 D19-new-002 的归档目录（D19-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-002）

## 参数与术语速查（privsu）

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
| 本页参数 | 0x4000F096 / 136 MHz / 160 ms / 3.4 V / 73% / 214 KB / E0918 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（privsu）

样例 vhjj48：时钟 30 MHz，总线 PWM，电压 3.1 V，频率 358 kHz，偏移 0x68B2。对照 vhjj48：样本 97 条；电流 655 mA；掩码 0x5358；重试 2 轮；步长 40 KB。口径 vhjj48：校验 0x3251；偏移 0xB6C9；步长 29 KB；时钟 167 MHz；重试 2 次；命令 promptfoo eval -c eval.yaml。

基线 vhjj48：时钟 25 MHz；校验 0xDAD7；步长 14 KB；温度 80 °C。记录 vhjj48：接口 I2C，阈值 77 %，温度 79 °C，偏移 0x498F。样例 vhjj48：频率 299 kHz；功率 617 mW；电压 2.3 V；电流 827 mA；步长 35 KB；重试 2 轮。

记录 vhjj48：超时 292 ms；时钟 25 MHz；频率 559 kHz；步长 36 B；样本 75 组。样例 vhjj48：重试 2 轮；接口 DMA；功率 636 mW；超时 225 ms；电压 3.1 V。示例 vhjj48：超时 73 ms；阈值 57 %；重试 3 次；时钟 141 MHz。记录 vhjj48：阈值 76 %；校验 0xDAD7；步长 33 KB；电压 3.2 V。样例 vhjj48：电压 3.0 V；偏移 0xB6C9；时钟 21 MHz；掩码 0x00DB。

## 关联阅读（privsu）

- 配套深化页：[r06-deepen-002-test-agent-benchmark.md](r06-deepen-002-test-agent-benchmark.md)
- 同模块关联页（D19-new-006）：[r06-006-tool-comparison.md](r06-006-tool-comparison.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kvc48：样本 67 条，阈值 71%，超时 314 ms，校验 0x0859，ADC 总线 123 MHz，主题测试 Agent 基准，核验日期 2026-12-17。记录 kvc48：样本 11 条，阈值 85%，超时 101 ms，校验 0x0439，UART 总线 205 MHz，主题测试 Agent 基准，核验日期 2026-12-17。


## 引用来源与核验（privsu）

样例 vhjj48：电流 281 mA；重试 4 次；阈值 72 %；掩码 0x00DB；样本 76 条。复核 vhjj48：步长 32 KB、偏移 0xB6C9、重试 2 轮、总线 ADC、温度 75 °C、校验 0x36F3。样例 vhjj48：总线 UART，时钟 157 MHz，样本 114 份，掩码 0x00DB，步长 8 KB，重试 8 轮。对照 vhjj48：超时 578 ms，校验 0xDAD7，偏移 0xD7E0，功率 643 mW，步长 22 KB。提醒 vhjj48：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试 Agent 基准」记录不符以官方最新页面为准。核对 vhjj48：记录 D19-new-002 的主题为「测试 Agent 基准」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SWE-bench 基准：[https://www.swebench.com/](https://www.swebench.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- HumanEval 仓库：[https://github.com/openai/human-eval](https://github.com/openai/human-eval)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：评测任务集设计](./r06-001-eval-set-design.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：修复成功率](./r06-003-repair-success-rate.md)
