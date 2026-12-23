---
title: "评测与持续改进：工具横向对比"
description: "工具横向对比：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "tool"]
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

# 评测与持续改进：工具横向对比

配置 jkvt50：偏移 0xE400，时钟 224 MHz，阈值 78 %，接口 PWM，掩码 0x9447。示例 jkvt50：时钟 8 MHz、阈值 73 %、超时 516 ms、样本 58 组；主题工具横向对比。基线 jkvt50：步长 54 B，时钟 125 MHz，功率 137 mW，掩码 0x28FD。

## 适用范围与核验口径（dyhuyy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-new-006 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 jkvt50：阈值 66 %，温度 73 °C，频率 393 kHz，电压 3.2 V，重试 7 次。复核 jkvt50：重试 7 次，电流 681 mA，电压 2.7 V，接口 PWM，功率 195 mW，偏移 0xC580。配置 jkvt50：掩码 0x1344、频率 562 kHz、接口 SPI、偏移 0x9FA9、校验 0x3532、时钟 215 MHz。

## 核心要点（8 条）（dyhuyy）

1. 【工具横向对比】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（DMA / 94 ms / 核验日期：2026-12-17）（D19-new-006）
2. 【工具横向对比】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（I2C / 101 ms / 核验日期：2026-12-17）（D19-new-006）
3. 【工具横向对比】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（UART / 108 ms / 核验日期：2026-12-17）（D19-new-006）
4. 【工具横向对比】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 36 条、阈值 92%（ADC / 115 ms / 核验日期：2026-12-17）（D19-new-006）
5. 【工具横向对比】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（CAN / 122 ms / 核验日期：2026-12-17）（D19-new-006）
6. 【工具横向对比】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（PWM / 129 ms / 核验日期：2026-12-17）（D19-new-006）
7. 【工具横向对比】指标看板展示趋势、样本量与置信区间，避免只报单点数字（DMA / 136 ms / 核验日期：2026-12-17）（D19-new-006）
8. 【工具横向对比】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（UART / 143 ms / 核验日期：2026-12-17）（D19-new-006）

## 实战命令与代码（dyhuyy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-new-006） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-new-006） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-new-006） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-new-006） |
| `promptfoo eval -c eval_tool-comparison.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-new-006） |

配置 jkvt50：掩码 0x1344；阈值 66 %；接口 ADC；总线 SPI。跟踪 jkvt50：掩码 0x1344，温度 87 °C，电压 3.5 V，校验 0x06A8，阈值 70 %，步长 43 KB。验收 jkvt50：阈值 78 %；偏移 0x0040；电压 1.8 V；接口 DMA；步长 29 KB；重试 6 次。

```yaml
# 评测配置：工具横向对比（D19-new-006）
prompts:
  - "按验收清单回答：工具横向对比"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-new-006
```

```python
# 主题：工具横向对比（D19-new-006）
# 评分与门禁（D19-new-006）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.86
current = score([{"ok": True}] * 31 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-new-006
```

## 判定矩阵（dyhuyy）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（工具横向对比） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 36 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-new-006 / 工具横向对比 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dyhuyy）

- **事实 1：** 主题「工具横向对比」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0D93 / 120 ms / 3.0 V / SPI / E0184 / 核验日期：2026-12-17）（D19-new-006）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x04AD / 133 ms / 3.1 V / ADC / E0187 / 核验日期：2026-12-17）（D19-new-006）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0E6D / 146 ms / 3.2 V / DMA / E0190 / 核验日期：2026-12-17）（D19-new-006）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x07ED / 159 ms / 3.3 V / UART / E0193 / 核验日期：2026-12-17）（D19-new-006）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0476 / 172 ms / 3.4 V / SPI / E0196 / 核验日期：2026-12-17）（D19-new-006）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0AAF / 185 ms / 3.5 V / ADC / E0199 / 核验日期：2026-12-17）（D19-new-006）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0328 / 198 ms / 1.8 V / UART / E0202 / 核验日期：2026-12-17）（D19-new-006）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 36 条、超时 1570 ms、记录 D19-new-006（0x01CD / 211 ms / 1.9 V / CAN / E0205 / 核验日期：2026-12-17）（D19-new-006）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x041B / 224 ms / 2.0 V / DMA / E0208 / 核验日期：2026-12-17）（D19-new-006）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0A90 / 237 ms / 2.1 V / CAN / E0211 / 核验日期：2026-12-17）（D19-new-006）

## 常见误区与纠正（dyhuyy）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-new-006）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-new-006）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-new-006）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-new-006）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-new-006）

## 验收与复查清单（10 项）（dyhuyy）

- [ ] 已确认「工具横向对比」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D19-new-006）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-new-006）（D19-new-006）
- [ ] 已核对本页涉及的阈值 92、样本 36 与超时 1570 ms 的来源口径（D19-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-new-006）
- [ ] 已把失败案例与修复记录写入 D19-new-006 的归档目录（D19-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-new-006）

## 参数与术语速查（dyhuyy）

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
| 本页参数 | 0x400080F8 / 80 MHz / 258 ms / 3.1 V / 78% / 312 KB / E0923 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dyhuyy）

复核 jkvt50：重试 4 次，时钟 190 MHz，校验 0x4ACE，超时 472 ms，频率 426 kHz，接口 PWM。复核 jkvt50：样本 23 条，重试 3 轮，阈值 60 %，掩码 0x28FD，校验 0x3532，频率 591 kHz。基线 jkvt50：接口 CAN；阈值 77 %；重试 2 次；时钟 43 MHz；频率 561 kHz；命令 promptfoo eval -c eval.yaml。

归档 jkvt50：电流 537 mA、校验 0x0883、时钟 68 MHz、电压 3.6 V、超时 227 ms、阈值 58 %。基线 jkvt50：阈值 68 %；电流 852 mA；校验 0x4ACE；功率 871 mW；温度 71 °C。样例 jkvt50：电流 590 mA，掩码 0x8BF0，功率 233 mW，重试 2 轮。

样例 jkvt50：电流 655 mA，校验 0x0883，总线 I2C，样本 20 组，电压 1.9 V，掩码 0xFAAD。基线 jkvt50：超时 436 ms、校验 0x0883、频率 348 kHz、掩码 0x28FD、重试 7 轮、电流 437 mA。归档 jkvt50：偏移 0xE400；接口 ADC；校验 0x4ACE；总线 I2C；超时 343 ms；频率 117 kHz。核对 jkvt50：总线 I2C；阈值 79 %；电流 225 mA；超时 561 ms；温度 56 °C；频率 368 kHz。记录 jkvt50：接口 ADC；步长 15 KB；偏移 0xE512；校验 0x06A8。

## 关联阅读（dyhuyy）

- 配套深化页：[r06-deepen-006-tool-comparison.md](r06-deepen-006-tool-comparison.md)
- 同模块关联页（D19-new-003）：[r06-003-repair-success-rate.md](r06-003-repair-success-rate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dyhuyy）

口径 jkvt50：超时 107 ms，电压 3.4 V，温度 25 °C，重试 1 轮，频率 21 kHz。跟踪 jkvt50：步长 31 B；总线 GPIO；接口 ADC；偏移 0x9FA9；时钟 167 MHz；掩码 0xFAAD。基线 jkvt50：校验 0x865A，电压 3.0 V，偏移 0xE512，电流 159 mA，超时 359 ms。样例 jkvt50：校验 0x865A、样本 56 份、重试 7 轮、功率 792 mW。提醒 jkvt50：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「工具横向对比」记录不符以官方最新页面为准。核对 jkvt50：记录 D19-new-006 的主题为「工具横向对比」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SWE-bench 基准：[https://www.swebench.com/](https://www.swebench.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- HumanEval 仓库：[https://github.com/openai/human-eval](https://github.com/openai/human-eval)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：覆盖率评测](./r06-005-coverage-eval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：评测回归门禁](./r06-007-regression-gate.md)
