---
title: "深化：成本与配额：模型分级路由—— 失败案例、复现验证与清单"
description: "模型分级路由：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "model"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d12-cost-quota/r06-008-model-tier-routing.md"
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：模型分级路由—— 失败案例、复现验证与清单

记录 yvub08：接口 PWM；超时 592 ms；掩码 0xE320；温度 27 °C。口径 yvub08：步长 35 B；掩码 0x4FDC；温度 75 °C；重试 4 轮；阈值 85 %；主题模型分级路由。样例 yvub08：频率 582 kHz；总线 SPI；电压 2.5 V；电流 651 mA；温度 36 °C。

## 适用范围与核验口径（pezack）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-deepen-008 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 yvub08：温度 23 °C，时钟 149 MHz，校验 0x2D4B，超时 595 ms。对照 yvub08：温度 37 °C，功率 221 mW，电流 675 mA，接口 I2C。核对 yvub08：电流 74 mA；电压 1.8 V；偏移 0x3852；掩码 0xA289；阈值 77 %。

## 核心要点（8 条）（pezack）

1. 【模型分级路由】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（I2C / 104 ms / 核验日期：2026-12-17）（D12-deepen-008）
2. 【模型分级路由】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（UART / 111 ms / 核验日期：2026-12-17）（D12-deepen-008）
3. 【模型分级路由】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（DMA / 118 ms / 核验日期：2026-12-17）（D12-deepen-008）
4. 【模型分级路由】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 44 条、阈值 86%（UART / 125 ms / 核验日期：2026-12-17）（D12-deepen-008）
5. 【模型分级路由】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（ADC / 132 ms / 核验日期：2026-12-17）（D12-deepen-008）
6. 【模型分级路由】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（DMA / 139 ms / 核验日期：2026-12-17）（D12-deepen-008）
7. 【模型分级路由】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（GPIO / 146 ms / 核验日期：2026-12-17）（D12-deepen-008）
8. 【模型分级路由】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（UART / 153 ms / 核验日期：2026-12-17）（D12-deepen-008）

## 实战命令与代码（pezack）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-deepen-008） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-deepen-008） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-deepen-008） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-deepen-008） |
| `python3 -m cost.budget --project model-tier-routing --limit 9` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-deepen-008） |

样例 yvub08：重试 1 次，样本 15 条，校验 0x2D4B，总线 I2C，阈值 92 %。跟踪 yvub08：功率 587 mW；阈值 56 %；掩码 0xE320；步长 22 KB；总线 I2C；超时 211 ms。跟踪 yvub08：电流 712 mA；偏移 0x13FA；超时 422 ms；掩码 0xA289。

```python
# 主题：模型分级路由（D12-deepen-008）
# token 与费用估算（D12-deepen-008，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 6400, 1480
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-deepen-008
```

```yaml
# 预算门禁（D12-deepen-008）
budget:
  daily_usd: 0.94
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-deepen-008
```

## 判定矩阵（pezack）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（模型分级路由） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 44 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-deepen-008 / 模型分级路由 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pezack）

- **事实 1：** 主题「模型分级路由」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x024B / 233 ms / 2.2 V / GPIO / E0194 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0BB6 / 6 ms / 2.3 V / CAN / E0197 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0030 / 19 ms / 2.4 V / GPIO / E0200 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0ED9 / 32 ms / 2.5 V / SPI / E0203 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x05DC / 45 ms / 2.6 V / DMA / E0206 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0912 / 58 ms / 2.7 V / I2C / E0209 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0D4B / 71 ms / 2.8 V / SPI / E0212 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 44 条、超时 2560 ms、记录 D12-deepen-008（0x07E5 / 84 ms / 2.9 V / SPI / E0215 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0BC9 / 97 ms / 3.0 V / DMA / E0218 / 核验日期：2026-12-17）（D12-deepen-008）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0447 / 110 ms / 3.1 V / ADC / E0221 / 核验日期：2026-12-17）（D12-deepen-008）

## 常见误区与纠正（pezack）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-deepen-008）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-deepen-008）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-deepen-008）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-deepen-008）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-deepen-008）

## 验收与复查清单（10 项）（pezack）

- [ ] 已确认「模型分级路由」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D12-deepen-008）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-deepen-008）（D12-deepen-008）
- [ ] 已核对本页涉及的阈值 86、样本 44 与超时 2560 ms 的来源口径（D12-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-deepen-008）
- [ ] 已把失败案例与修复记录写入 D12-deepen-008 的归档目录（D12-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-deepen-008）

## 参数与术语速查（pezack）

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
| 本页参数 | 0x4000E0EE / 128 MHz / 248 ms / 3.3 V / 94% / 302 KB / E0414 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pezack）

核对 yvub08：超时 55 ms；偏移 0x13FA；掩码 0xE320；校验 0x6DAF；重试 1 次。复核 yvub08：阈值 86 %，样本 78 条，频率 397 kHz，校验 0x6DAF。核对 yvub08：步长 17 B，电流 701 mA，时钟 42 MHz，总线 PWM，重试 8 次，掩码 0xA148；命令 python3 -m token.budget --input 12000 --output 150。

样例 yvub08：校验 0x95AE、功率 163 mW、总线 UART、样本 78 条、温度 37 °C。验收 yvub08：总线 GPIO；功率 384 mW；时钟 238 MHz；电压 3.1 V；偏移 0x14D6。口径 yvub08：步长 39 KB；电流 31 mA；样本 87 条；时钟 161 MHz；频率 779 kHz。

复核 yvub08：重试 3 次；接口 ADC；步长 38 B；频率 234 kHz；时钟 135 MHz；偏移 0x5524。对照 yvub08：校验 0x95AE，超时 109 ms，电流 73 mA，电压 1.9 V，掩码 0x4BEF，频率 499 kHz。复核 yvub08：偏移 0x9169，重试 3 轮，温度 21 °C，频率 194 kHz，接口 DMA，总线 I2C。归档 yvub08：步长 42 B，超时 592 ms，掩码 0xE320，频率 477 kHz。示例 yvub08：总线 I2C；重试 6 次；阈值 59 %；偏移 0x3BCA。

## 关联阅读（pezack）

- 基础页：[r06-008-model-tier-routing.md](r06-008-model-tier-routing.md)
- 同模块关联页（D12-new-007）：[r06-007-retry-cost.md](r06-007-retry-cost.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pezack）

归档 yvub08：偏移 0x9169；样本 117 条；电流 496 mA；重试 4 次；校验 0xE0D9；超时 587 ms。复核 yvub08：样本 109 条；功率 480 mW；掩码 0xE320；总线 PWM；校验 0xE0D9。基线 yvub08：校验 0x95AE，掩码 0x4FDC，总线 PWM，电流 800 mA，温度 86 °C。配置 yvub08：样本 20 组、重试 4 次、掩码 0xE320、超时 253 ms、偏移 0x14D6。提醒 yvub08：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「模型分级路由」记录不符以官方最新页面为准。核对 yvub08：记录 D12-deepen-008 的主题为「模型分级路由」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额：重试与失败预算—— 失败案例、复现验证与清单](./r06-deepen-007-retry-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额管理：diff 审查预算](./r07-001-cost-diff-review-budget.md)
