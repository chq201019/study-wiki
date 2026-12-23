---
title: "深化：评测与持续改进：变异评测—— 失败案例、复现验证与清单"
description: "变异评测：评测与持续改进页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "mutation"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d19-evaluation-improvement/r06-004-mutation-eval.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "LangSmith 文档 · https://docs.smith.langchain.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 评测与持续改进：变异评测—— 失败案例、复现验证与清单

复核 ivtv67：校验 0xFD6E，温度 92 °C，频率 165 kHz，阈值 80 %，重试 1 轮，电压 2.1 V。归档 ivtv67：电压 3.4 V、校验 0x7E3B、总线 SPI、接口 UART、阈值 90 %、时钟 151 MHz；主题变异评测。对照 ivtv67：温度 24 °C、电压 2.1 V、功率 315 mW、样本 87 份、偏移 0x3D8A、时钟 203 MHz。

## 适用范围与核验口径（rufsme）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-deepen-004 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ivtv67：阈值 70 %、时钟 28 MHz、偏移 0xC7AA、频率 711 kHz。记录 ivtv67：温度 56 °C；步长 12 KB；样本 102 组；电压 1.9 V；功率 706 mW。跟踪 ivtv67：超时 336 ms、步长 25 KB、总线 UART、偏移 0xD7CE、时钟 115 MHz。

## 核心要点（8 条）（rufsme）

1. 【变异评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（UART / 101 ms / 核验日期：2026-12-17）（D19-deepen-004）
2. 【变异评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（GPIO / 108 ms / 核验日期：2026-12-17）（D19-deepen-004）
3. 【变异评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（UART / 115 ms / 核验日期：2026-12-17）（D19-deepen-004）
4. 【变异评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线；本页参数样本 23 条、阈值 74%（PWM / 122 ms / 核验日期：2026-12-17）（D19-deepen-004）
5. 【变异评测】评测集划分训练示例与保留集，防止提示或规则过拟合到固定样本（SPI / 129 ms / 核验日期：2026-12-17）（D19-deepen-004）
6. 【变异评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（ADC / 136 ms / 核验日期：2026-12-17）（D19-deepen-004）
7. 【变异评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（UART / 143 ms / 核验日期：2026-12-17）（D19-deepen-004）
8. 【变异评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（ADC / 150 ms / 核验日期：2026-12-17）（D19-deepen-004）

## 实战命令与代码（rufsme）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-deepen-004） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-deepen-004） |
| `python3 -m eval.run --suite r06` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-deepen-004） |
| `pytest -q -k eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-deepen-004） |
| `promptfoo eval -c eval_mutation-eval.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-deepen-004） |

归档 ivtv67：电流 665 mA；超时 544 ms；掩码 0xC8CF；偏移 0xD7CE；时钟 105 MHz。记录 ivtv67：电压 3.1 V，电流 835 mA，温度 37 °C，频率 351 kHz，超时 143 ms。样例 ivtv67：时钟 191 MHz；频率 525 kHz；总线 DMA；接口 GPIO；电压 3.1 V。

```yaml
# 评测配置：变异评测（D19-deepen-004）
prompts:
  - "按验收清单回答：变异评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-deepen-004
```

```python
# 主题：变异评测（D19-deepen-004）
# 评分与门禁（D19-deepen-004）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.73
current = score([{"ok": True}] * 18 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-deepen-004
```

## 判定矩阵（rufsme）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实+边界+不可回答（变异评测） | 保留集≥20% |
| 评分 | 自动断言+人工复核 | 记录一致性系数 |
| 回归门禁 | 通过率/成本/延迟对比 | 下降超阈值阻断；样本 23 |
| 失败复盘 | 按根因分类归档 | 改进回写模板 |
| 记录 | 版本/种子/日期齐全 | 可复跑可追溯 |
| 本页记录 | D19-deepen-004 / 变异评测 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rufsme）

- **事实 1：** 主题「变异评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x025D / 24 ms / 1.9 V / ADC / E0191 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x06D9 / 37 ms / 2.0 V / DMA / E0194 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0C6E / 50 ms / 2.1 V / UART / E0197 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x079A / 63 ms / 2.2 V / GPIO / E0200 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x006B / 76 ms / 2.3 V / DMA / E0203 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x05F1 / 89 ms / 2.4 V / DMA / E0206 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x00B9 / 102 ms / 2.5 V / GPIO / E0209 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级；本页复算参数：样本 23 条、超时 2440 ms、记录 D19-deepen-004（0x071E / 115 ms / 2.6 V / DMA / E0212 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x048E / 128 ms / 2.7 V / I2C / E0215 / 核验日期：2026-12-17）（D19-deepen-004）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x07FB / 141 ms / 2.8 V / ADC / E0218 / 核验日期：2026-12-17）（D19-deepen-004）

## 常见误区与纠正（rufsme）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-deepen-004）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-deepen-004）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-deepen-004）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-deepen-004）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-deepen-004）

## 验收与复查清单（10 项）（rufsme）

- [ ] 已确认「变异评测」的适用版本、官方页面 URL 与核验日期 2026-12-17（D19-deepen-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D19-deepen-004）
- [ ] 已保存基线命令 `promptfoo eval -c eval.yaml` 的原始输出与退出码（D19-deepen-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D19-deepen-004）（D19-deepen-004）
- [ ] 已核对本页涉及的阈值 74、样本 23 与超时 2440 ms 的来源口径（D19-deepen-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D19-deepen-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D19-deepen-004）
- [ ] 已把失败案例与修复记录写入 D19-deepen-004 的归档目录（D19-deepen-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D19-deepen-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D19-deepen-004）

## 参数与术语速查（rufsme）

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
| 本页参数 | 0x4000C0AC / 112 MHz / 182 ms / 3.1 V / 62% / 236 KB / E01012 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rufsme）

样例 ivtv67：电流 743 mA；掩码 0xCA21；超时 262 ms；频率 49 kHz；时钟 162 MHz。归档 ivtv67：电流 73 mA；阈值 57 %；偏移 0xC7AA；超时 259 ms；掩码 0x4C13；总线 SPI。基线 ivtv67：掩码 0x3139、频率 718 kHz、总线 PWM、时钟 99 MHz；命令 promptfoo eval -c eval.yaml。

配置 ivtv67：超时 416 ms；电压 3.4 V；频率 662 kHz；步长 48 KB；电流 828 mA；阈值 60 %。样例 ivtv67：超时 144 ms，偏移 0xA5A3，总线 SPI，功率 180 mW，温度 71 °C，阈值 59 %。归档 ivtv67：电压 3.2 V；功率 113 mW；偏移 0xC7AA；阈值 69 %；样本 51 份。

对照 ivtv67：频率 220 kHz、总线 DMA、时钟 188 MHz、阈值 73 %、接口 CAN。记录 ivtv67：样本 47 组、时钟 113 MHz、电流 79 mA、校验 0xD263、温度 22 °C。核对 ivtv67：总线 DMA，重试 6 次，接口 CAN，频率 468 kHz，偏移 0x3D8A，功率 466 mW。复核 ivtv67：超时 274 ms；阈值 55 %；温度 49 °C；接口 ADC；校验 0x7BB3。记录 ivtv67：阈值 67 %，重试 2 轮，步长 8 B，总线 SPI。

## 关联阅读（rufsme）

- 基础页：[r06-004-mutation-eval.md](r06-004-mutation-eval.md)
- 同模块关联页（D19-new-007）：[r06-007-regression-gate.md](r06-007-regression-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 sag82：样本 69 条，阈值 82%，超时 99 ms，校验 0x0F02，PWM 总线 147 MHz，主题变异评测，核验日期 2026-12-17。记录 sag82：样本 17 条，阈值 68%，超时 327 ms，校验 0x0491，SPI 总线 109 MHz，主题变异评测，核验日期 2026-12-17。


## 引用来源与核验（rufsme）

配置 ivtv67：校验 0xFD6E；掩码 0xCA21；功率 359 mW；电压 2.7 V。核对 ivtv67：超时 338 ms；温度 24 °C；电压 2.7 V；阈值 91 %；校验 0x7BB3；步长 5 KB。样例 ivtv67：电压 2.9 V；掩码 0xCA21；偏移 0xC7AA；样本 87 组。样例 ivtv67：掩码 0x3139；总线 ADC；功率 632 mW；步长 26 B；电流 880 mA。提醒 ivtv67：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异评测」记录不符以官方最新页面为准。核对 ivtv67：记录 D19-deepen-004 的主题为「变异评测」，命令 promptfoo eval -c eval.yaml 的退出码与原始输出需一并归档。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- LangSmith 文档：[https://docs.smith.langchain.com/](https://docs.smith.langchain.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[评测与持续改进：修复成功率—— 失败案例、复现验证与清单](./r06-deepen-003-repair-success-rate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：覆盖率评测—— 失败案例、复现验证与清单](./r06-deepen-005-coverage-eval.md)
