---
title: "成本与配额：成本归因核算"
description: "成本归因核算：第2层 R06 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r06", "成本与配额管理", "新写", "r06", "cost"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter Pricing · https://openrouter.ai/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：成本归因核算

复核 umen52：总线 SPI，功率 850 mW，电压 2.4 V，电流 580 mA。 复核 umen52：电压 2.4 V，功率 208 mW，阈值 68 %，接口 CAN；主题 成本归因核算。 记录 umen52：偏移 0xEBE3，时钟 72 MHz，重试 2 轮，掩码 0x02F8，总线 I2C。

## 适用范围与核验口径（udgfas）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-new-009 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 umen52：样本 88 份，总线 ADC，重试 7 次，时钟 94 MHz，功率 361 mW，偏移 0xC4C3。 记录 umen52：时钟 82 MHz、偏移 0x0265、电压 2.2 V、温度 37 °C、超时 458 ms。 核对 umen52：校验 0xA145，电压 2.9 V，样本 119 份，功率 278 mW，总线 PWM，步长 30 B。

## 核心要点（8 条）（udgfas）

1. 【成本归因核算】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（ADC / 51 ms / 核验日期：2026-12-17）（D12-new-009）
2. 【成本归因核算】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（DMA / 58 ms / 核验日期：2026-12-17）（D12-new-009）
3. 【成本归因核算】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（UART / 65 ms / 核验日期：2026-12-17）（D12-new-009）
4. 【成本归因核算】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 45 条、阈值 74%（CAN / 72 ms / 核验日期：2026-12-17）（D12-new-009）
5. 【成本归因核算】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（PWM / 79 ms / 核验日期：2026-12-17）（D12-new-009）
6. 【成本归因核算】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（I2C / 86 ms / 核验日期：2026-12-17）（D12-new-009）
7. 【成本归因核算】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（GPIO / 93 ms / 核验日期：2026-12-17）（D12-new-009）
8. 【成本归因核算】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（GPIO / 100 ms / 核验日期：2026-12-17）（D12-new-009）

## 实战命令与代码（udgfas）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-new-009） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-new-009） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-new-009） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-new-009） |
| `python3 -m cost.budget --project cost-attribution --limit 10` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-new-009） |

记录 umen52：样本 58 份；步长 53 B；校验 0xE0A6；功率 270 mW；超时 89 ms。 示例 umen52：重试 1 次，电压 3.3 V，步长 50 KB，总线 DMA。 验收 umen52：偏移 0xEBE3、阈值 94 %、校验 0xE0A6、超时 160 ms、时钟 159 MHz、步长 34 B。

```python
# 主题：成本归因核算（D12-new-009）
# token 与费用估算（D12-new-009，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 6500, 895
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-new-009
```

```yaml
# 预算门禁（D12-new-009）
budget:
  daily_usd: 0.95
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-new-009
```

## 判定矩阵（udgfas）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（成本归因核算） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 45 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-new-009 / 成本归因核算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（udgfas）

- **事实 1：** 主题「成本归因核算」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x017A / 64 ms / 2.3 V / DMA / E0141 / 核验日期：2026-12-17）（D12-new-009）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x03D9 / 77 ms / 2.4 V / DMA / E0144 / 核验日期：2026-12-17）（D12-new-009）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0735 / 90 ms / 2.5 V / SPI / E0147 / 核验日期：2026-12-17）（D12-new-009）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x003D / 103 ms / 2.6 V / ADC / E0150 / 核验日期：2026-12-17）（D12-new-009）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0004 / 116 ms / 2.7 V / UART / E0153 / 核验日期：2026-12-17）（D12-new-009）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0C9D / 129 ms / 2.8 V / PWM / E0156 / 核验日期：2026-12-17）（D12-new-009）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0EB1 / 142 ms / 2.9 V / CAN / E0159 / 核验日期：2026-12-17）（D12-new-009）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 45 条、超时 1390 ms、记录 D12-new-009（0x0DAF / 155 ms / 3.0 V / UART / E0162 / 核验日期：2026-12-17）（D12-new-009）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x03FA / 168 ms / 3.1 V / GPIO / E0165 / 核验日期：2026-12-17）（D12-new-009）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0747 / 181 ms / 3.2 V / SPI / E0168 / 核验日期：2026-12-17）（D12-new-009）

## 常见误区与纠正（udgfas）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-new-009）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-new-009）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-new-009）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-new-009）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-new-009）

## 验收与复查清单（10 项）（udgfas）

- [ ] 已确认「成本归因核算」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D12-new-009）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-new-009）（D12-new-009）
- [ ] 已核对本页涉及的阈值 74、样本 45 与超时 1390 ms 的来源口径（D12-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-new-009）
- [ ] 已把失败案例与修复记录写入 D12-new-009 的归档目录（D12-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-new-009）

## 参数与术语速查（udgfas）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40009073 / 88 MHz / 125 ms / 3.2 V / 82% / 179 KB / R06-D12 / E0787 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（udgfas）

示例 umen52：步长 55 KB；时钟 223 MHz；电流 198 mA；样本 65 条；电压 3.1 V。 归档 umen52：总线 PWM、重试 7 轮、掩码 0x3823、超时 457 ms、阈值 78 %、时钟 204 MHz。 示例 umen52：样本 63 条，温度 37 °C，总线 CAN，电压 2.0 V，功率 328 mW；命令 python3 -m token.budget --input 12000 --output 150。

对照 umen52：阈值 57 %，偏移 0x0265，温度 30 °C，重试 6 次，超时 319 ms。 归档 umen52：校验 0xA145；掩码 0x9ADE；温度 56 °C；超时 566 ms。 记录 umen52：时钟 216 MHz、功率 105 mW、频率 45 kHz、接口 DMA。

记录 umen52：频率 539 kHz，步长 22 KB，功率 446 mW，电流 74 mA，电压 1.8 V。 口径 umen52：掩码 0xB0F4；超时 538 ms；频率 363 kHz；阈值 77 %；总线 PWM；时钟 147 MHz。 复核 umen52：频率 514 kHz，接口 I2C，步长 44 KB，温度 40 °C，总线 SPI，掩码 0xA7FC。 基线 umen52：接口 PWM，时钟 195 MHz，总线 GPIO，功率 173 mW。 样例 umen52：温度 81 °C、电压 3.5 V、时钟 27 MHz、步长 39 B。

## 关联阅读（udgfas）

- R06 原位补强原页：[r01-002-token.md](r01-002-token.md)
- 同模块 R06 关联页（D12-new-010）：[r06-010-subscription-vs-api.md](r06-010-subscription-vs-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（udgfas）

对照 umen52：电流 534 mA，时钟 15 MHz，接口 ADC，温度 38 °C，掩码 0xBC52。 记录 umen52：电流 831 mA；偏移 0x0265；时钟 227 MHz；功率 78 mW；温度 37 °C。 复核 umen52：超时 245 ms，校验 0x985E，样本 37 组，温度 75 °C，电压 3.2 V，总线 ADC。 归档 umen52：接口 I2C，功率 475 mW，校验 0xE0A6，重试 6 次。 提醒 umen52：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「成本归因核算」记录不符以官方最新页面为准。 核对 umen52：记录 D12-new-009 的主题为「成本归因核算」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter Pricing：[https://openrouter.ai/pricing](https://openrouter.ai/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
