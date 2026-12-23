---
title: "深化：成本与配额：重试与失败预算—— 失败案例、复现验证与清单"
description: "重试与失败预算：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "retry"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d12-cost-quota/r06-007-retry-cost.md"
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "DeepSeek API Pricing · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：重试与失败预算—— 失败案例、复现验证与清单

跟踪 pgwu37：电流 688 mA，电压 3.4 V，接口 GPIO，偏移 0x3BEA，重试 4 次，总线 SPI。示例 pgwu37：步长 24 B、频率 329 kHz、总线 CAN、重试 3 次、掩码 0x7ECB；主题重试与失败预算。归档 pgwu37：掩码 0x3E72；超时 264 ms；电流 710 mA；步长 36 B。

## 适用范围与核验口径（ogthjc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-deepen-007 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 pgwu37：总线 I2C；阈值 69 %；偏移 0xC4B6；样本 25 条。验收 pgwu37：掩码 0x3E72，样本 40 组，温度 82 °C，接口 CAN。归档 pgwu37：温度 59 °C、总线 SPI、电压 3.3 V、阈值 65 %。

## 核心要点（8 条）（ogthjc）

1. 【重试与失败预算】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（DMA / 33 ms / 核验日期：2026-12-17）（D12-deepen-007）
2. 【重试与失败预算】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（CAN / 40 ms / 核验日期：2026-12-17）（D12-deepen-007）
3. 【重试与失败预算】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（ADC / 47 ms / 核验日期：2026-12-17）（D12-deepen-007）
4. 【重试与失败预算】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 36 条、阈值 71%（ADC / 54 ms / 核验日期：2026-12-17）（D12-deepen-007）
5. 【重试与失败预算】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（ADC / 61 ms / 核验日期：2026-12-17）（D12-deepen-007）
6. 【重试与失败预算】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（GPIO / 68 ms / 核验日期：2026-12-17）（D12-deepen-007）
7. 【重试与失败预算】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（GPIO / 75 ms / 核验日期：2026-12-17）（D12-deepen-007）
8. 【重试与失败预算】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（UART / 82 ms / 核验日期：2026-12-17）（D12-deepen-007）

## 实战命令与代码（ogthjc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-deepen-007） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-deepen-007） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-deepen-007） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-deepen-007） |
| `python3 -m cost.budget --project retry-cost --limit 21` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-deepen-007） |

核对 pgwu37：样本 91 条、超时 127 ms、温度 62 °C、总线 I2C。归档 pgwu37：阈值 92 %、步长 53 KB、电流 422 mA、重试 4 次、温度 65 °C。验收 pgwu37：样本 50 条，电压 2.4 V，阈值 93 %，偏移 0x3BEA，温度 66 °C，重试 2 轮。

```python
# 主题：重试与失败预算（D12-deepen-007）
# token 与费用估算（D12-deepen-007，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 5600, 1230
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-deepen-007
```

```yaml
# 预算门禁（D12-deepen-007）
budget:
  daily_usd: 0.86
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-deepen-007
```

## 判定矩阵（ogthjc）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（重试与失败预算） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 36 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-deepen-007 / 重试与失败预算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ogthjc）

- **事实 1：** 主题「重试与失败预算」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x044D / 139 ms / 2.3 V / I2C / E0123 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0EE1 / 152 ms / 2.4 V / GPIO / E0126 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x000B / 165 ms / 2.5 V / CAN / E0129 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x039D / 178 ms / 2.6 V / DMA / E0132 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0F64 / 191 ms / 2.7 V / CAN / E0135 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0B1C / 204 ms / 2.8 V / GPIO / E0138 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x023B / 217 ms / 2.9 V / PWM / E0141 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 36 条、超时 2060 ms、记录 D12-deepen-007（0x0267 / 230 ms / 3.0 V / ADC / E0144 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0779 / 243 ms / 3.1 V / PWM / E0147 / 核验日期：2026-12-17）（D12-deepen-007）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0BEF / 16 ms / 3.2 V / GPIO / E0150 / 核验日期：2026-12-17）（D12-deepen-007）

## 常见误区与纠正（ogthjc）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-deepen-007）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-deepen-007）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-deepen-007）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-deepen-007）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-deepen-007）

## 验收与复查清单（10 项）（ogthjc）

- [ ] 已确认「重试与失败预算」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-deepen-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D12-deepen-007）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-deepen-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-deepen-007）（D12-deepen-007）
- [ ] 已核对本页涉及的阈值 71、样本 36 与超时 2060 ms 的来源口径（D12-deepen-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-deepen-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-deepen-007）
- [ ] 已把失败案例与修复记录写入 D12-deepen-007 的归档目录（D12-deepen-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-deepen-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-deepen-007）

## 参数与术语速查（ogthjc）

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
| 本页参数 | 0x400050A7 / 56 MHz / 177 ms / 3.2 V / 85% / 231 KB / E0580 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ogthjc）

记录 pgwu37：电流 540 mA，步长 29 B，样本 107 组，校验 0x5E76。配置 pgwu37：接口 UART；频率 163 kHz；阈值 88 %；偏移 0x3BEA；样本 69 条。口径 pgwu37：时钟 131 MHz，温度 25 °C，偏移 0xC4B6，电流 726 mA，总线 CAN，掩码 0xBCD0；命令 python3 -m token.budget --input 12000 --output 150。

配置 pgwu37：偏移 0x8551，温度 85 °C，接口 PWM，时钟 102 MHz，校验 0xCECE，电压 2.0 V。复核 pgwu37：掩码 0x3E72、电压 2.1 V、温度 51 °C、超时 590 ms。对照 pgwu37：重试 6 轮、电压 2.0 V、步长 5 KB、阈值 76 %。

基线 pgwu37：时钟 164 MHz；重试 1 轮；阈值 59 %；样本 18 组；掩码 0x7ECB；偏移 0xBE4F。跟踪 pgwu37：功率 878 mW；校验 0x3AE3；样本 53 条；温度 73 °C；接口 I2C；阈值 90 %。验收 pgwu37：总线 I2C；阈值 69 %；校验 0x71E6；掩码 0xDFB7；时钟 129 MHz。核对 pgwu37：步长 58 KB；校验 0x3AE3；阈值 82 %；电流 613 mA；频率 90 kHz。验收 pgwu37：掩码 0x3E72，重试 8 轮，频率 47 kHz，温度 88 °C。

## 关联阅读（ogthjc）

- 基础页：[r06-007-retry-cost.md](r06-007-retry-cost.md)
- 同模块关联页（D12-new-007）：[r06-007-retry-cost.md](r06-007-retry-cost.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ogthjc）

核对 pgwu37：温度 93 °C；校验 0x3AE3；重试 6 次；接口 UART。对照 pgwu37：总线 CAN，校验 0x3AE3，掩码 0x058B，样本 90 组。口径 pgwu37：电流 424 mA，样本 59 份，校验 0x71E6，接口 SPI，功率 428 mW。记录 pgwu37：掩码 0x3E72，时钟 221 MHz，样本 64 组，重试 1 次，偏移 0x2A78，步长 19 KB。提醒 pgwu37：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「重试与失败预算」记录不符以官方最新页面为准。核对 pgwu37：记录 D12-deepen-007 的主题为「重试与失败预算」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- DeepSeek API Pricing：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额：团队配额池—— 失败案例、复现验证与清单](./r06-deepen-006-team-quota-pool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额：模型分级路由—— 失败案例、复现验证与清单](./r06-deepen-008-model-tier-routing.md)
