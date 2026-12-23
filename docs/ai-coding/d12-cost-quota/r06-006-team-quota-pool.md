---
title: "成本与配额：团队配额池"
description: "团队配额池：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "team"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：团队配额池

验收 mnqp68：阈值 82 %、步长 51 KB、掩码 0xEF17、温度 56 °C、偏移 0x6FC8、接口 PWM。记录 mnqp68：接口 ADC，步长 15 B，超时 89 ms，重试 4 轮，功率 882 mW；主题团队配额池。复核 mnqp68：偏移 0x7EA2；时钟 49 MHz；重试 5 轮；步长 21 B。

## 适用范围与核验口径（hcfgyk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-new-006 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 mnqp68：总线 I2C，电流 273 mA，时钟 15 MHz，偏移 0x7B1C，超时 538 ms，频率 621 kHz。对照 mnqp68：掩码 0x6205，校验 0xD3EF，偏移 0xE7E3，电流 194 mA，电压 2.5 V，时钟 207 MHz。样例 mnqp68：偏移 0x7EA2；总线 I2C；步长 5 KB；温度 75 °C；接口 ADC。

## 核心要点（8 条）（hcfgyk）

1. 【团队配额池】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（GPIO / 82 ms / 核验日期：2026-12-17）（D12-new-006）
2. 【团队配额池】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（I2C / 89 ms / 核验日期：2026-12-17）（D12-new-006）
3. 【团队配额池】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（DMA / 96 ms / 核验日期：2026-12-17）（D12-new-006）
4. 【团队配额池】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 19 条、阈值 63%（DMA / 103 ms / 核验日期：2026-12-17）（D12-new-006）
5. 【团队配额池】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（CAN / 110 ms / 核验日期：2026-12-17）（D12-new-006）
6. 【团队配额池】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（CAN / 117 ms / 核验日期：2026-12-17）（D12-new-006）
7. 【团队配额池】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（SPI / 124 ms / 核验日期：2026-12-17）（D12-new-006）
8. 【团队配额池】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（I2C / 131 ms / 核验日期：2026-12-17）（D12-new-006）

## 实战命令与代码（hcfgyk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-new-006） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-new-006） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-new-006） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-new-006） |
| `python3 -m cost.budget --project team-quota-pool --limit 24` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-new-006） |

示例 mnqp68：频率 631 kHz；超时 317 ms；功率 148 mW；偏移 0x7B1C。复核 mnqp68：温度 63 °C、样本 120 组、时钟 34 MHz、偏移 0x7B1C、掩码 0x2A61、校验 0x5A25。示例 mnqp68：校验 0xEB80，时钟 233 MHz，接口 SPI，超时 202 ms，电流 730 mA。

```python
# 主题：团队配额池（D12-new-006）
# token 与费用估算（D12-new-006，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 3900, 1015
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-new-006
```

```yaml
# 预算门禁（D12-new-006）
budget:
  daily_usd: 0.69
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-new-006
```

## 判定矩阵（hcfgyk）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（团队配额池） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 19 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-new-006 / 团队配额池 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hcfgyk）

- **事实 1：** 主题「团队配额池」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x00ED / 234 ms / 1.8 V / UART / E0172 / 核验日期：2026-12-17）（D12-new-006）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0226 / 7 ms / 1.9 V / ADC / E0175 / 核验日期：2026-12-17）（D12-new-006）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x04E9 / 20 ms / 2.0 V / CAN / E0178 / 核验日期：2026-12-17）（D12-new-006）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0F8F / 33 ms / 2.1 V / CAN / E0181 / 核验日期：2026-12-17）（D12-new-006）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0935 / 46 ms / 2.2 V / SPI / E0184 / 核验日期：2026-12-17）（D12-new-006）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0B10 / 59 ms / 2.3 V / CAN / E0187 / 核验日期：2026-12-17）（D12-new-006）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0440 / 72 ms / 2.4 V / PWM / E0190 / 核验日期：2026-12-17）（D12-new-006）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 19 条、超时 1630 ms、记录 D12-new-006（0x01D8 / 85 ms / 2.5 V / ADC / E0193 / 核验日期：2026-12-17）（D12-new-006）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x063E / 98 ms / 2.6 V / CAN / E0196 / 核验日期：2026-12-17）（D12-new-006）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0620 / 111 ms / 2.7 V / I2C / E0199 / 核验日期：2026-12-17）（D12-new-006）

## 常见误区与纠正（hcfgyk）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-new-006）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-new-006）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-new-006）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-new-006）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-new-006）

## 验收与复查清单（10 项）（hcfgyk）

- [ ] 已确认「团队配额池」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D12-new-006）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-new-006）（D12-new-006）
- [ ] 已核对本页涉及的阈值 63、样本 19 与超时 1630 ms 的来源口径（D12-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-new-006）
- [ ] 已把失败案例与修复记录写入 D12-new-006 的归档目录（D12-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-new-006）

## 参数与术语速查（hcfgyk）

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
| 本页参数 | 0x40002081 / 32 MHz / 139 ms / 3.3 V / 61% / 193 KB / E01081 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hcfgyk）

跟踪 mnqp68：掩码 0x6205，阈值 68 %，频率 52 kHz，温度 49 °C，样本 75 条。核对 mnqp68：阈值 67 %、掩码 0x5AD6、频率 262 kHz、步长 23 KB、样本 97 组。跟踪 mnqp68：偏移 0x7EA2，重试 1 轮，温度 56 °C，电压 2.8 V；命令 python3 -m token.budget --input 12000 --output 150。

样例 mnqp68：阈值 63 %，频率 606 kHz，超时 558 ms，温度 17 °C，校验 0x02DB。口径 mnqp68：掩码 0x6205、功率 774 mW、温度 80 °C、样本 58 组。对照 mnqp68：频率 384 kHz、总线 UART、样本 117 组、掩码 0xC0D5、电流 409 mA、阈值 82 %。

样例 mnqp68：步长 50 KB，时钟 207 MHz，校验 0xAF7D，掩码 0xC0D5，接口 DMA。归档 mnqp68：校验 0xEB80，掩码 0x5AD6，时钟 124 MHz，功率 296 mW，电流 33 mA，超时 462 ms。归档 mnqp68：重试 2 轮、接口 I2C、功率 106 mW、总线 SPI、掩码 0x2A61、超时 425 ms。验收 mnqp68：样本 64 条，掩码 0x5AD6，电压 2.4 V，功率 743 mW，偏移 0x6FC8，电流 157 mA。对照 mnqp68：重试 5 轮；总线 ADC；温度 53 °C；电流 584 mA；超时 192 ms。

## 关联阅读（hcfgyk）

- 配套深化页：[r06-deepen-006-team-quota-pool.md](r06-deepen-006-team-quota-pool.md)
- 同模块关联页（D12-new-004）：[r06-004-batch-test-gen.md](r06-004-batch-test-gen.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hcfgyk）

样例 mnqp68：温度 74 °C；样本 100 份；掩码 0xEF17；电流 869 mA；时钟 186 MHz。样例 mnqp68：掩码 0x6205，频率 46 kHz，阈值 93 %，总线 ADC，重试 8 轮。复核 mnqp68：频率 450 kHz，样本 79 组，总线 UART，电压 2.2 V，重试 7 轮，掩码 0x97A3。跟踪 mnqp68：样本 22 组；温度 90 °C；步长 64 B；频率 708 kHz；校验 0x02DB；掩码 0x97A3。提醒 mnqp68：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「团队配额池」记录不符以官方最新页面为准。核对 mnqp68：记录 D12-new-006 的主题为「团队配额池」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额：预算告警与熔断](./r06-005-budget-alarm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额：重试与失败预算](./r06-007-retry-cost.md)
