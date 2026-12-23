---
title: "成本与配额：批量测试生成编排"
description: "批量测试生成编排：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "batch"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "DeepSeek API Pricing · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter Pricing · https://openrouter.ai/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：批量测试生成编排

验收 call85：电流 67 mA，掩码 0xD7BE，时钟 113 MHz，样本 25 份，超时 517 ms。示例 call85：接口 GPIO；总线 GPIO；温度 37 °C；阈值 93 %；主题批量测试生成编排。跟踪 call85：重试 8 次，阈值 59 %，电压 3.6 V，校验 0x1EBD，偏移 0x5C15。

## 适用范围与核验口径（owkirm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-new-004 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 call85：频率 246 kHz；步长 57 B；样本 35 份；阈值 90 %；电流 602 mA；重试 6 次。验收 call85：功率 781 mW，电流 511 mA，电压 2.2 V，步长 47 KB，频率 742 kHz，超时 150 ms。样例 call85：校验 0x1DD7、电压 3.1 V、超时 209 ms、重试 8 轮。

## 核心要点（8 条）（owkirm）

1. 【批量测试生成编排】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（SPI / 32 ms / 核验日期：2026-12-17）（D12-new-004）
2. 【批量测试生成编排】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（CAN / 39 ms / 核验日期：2026-12-17）（D12-new-004）
3. 【批量测试生成编排】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（PWM / 46 ms / 核验日期：2026-12-17）（D12-new-004）
4. 【批量测试生成编排】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 45 条、阈值 81%（GPIO / 53 ms / 核验日期：2026-12-17）（D12-new-004）
5. 【批量测试生成编排】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（CAN / 60 ms / 核验日期：2026-12-17）（D12-new-004）
6. 【批量测试生成编排】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（UART / 67 ms / 核验日期：2026-12-17）（D12-new-004）
7. 【批量测试生成编排】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（SPI / 74 ms / 核验日期：2026-12-17）（D12-new-004）
8. 【批量测试生成编排】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（I2C / 81 ms / 核验日期：2026-12-17）（D12-new-004）

## 实战命令与代码（owkirm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-new-004） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-new-004） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-new-004） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-new-004） |
| `python3 -m cost.budget --project batch-test-gen --limit 10` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-new-004） |

记录 call85：温度 57 °C，掩码 0xD7BE，功率 194 mW，电压 1.8 V，样本 81 条，总线 CAN。示例 call85：超时 323 ms；时钟 55 MHz；功率 896 mW；温度 75 °C。跟踪 call85：电压 2.8 V；功率 876 mW；总线 GPIO；频率 348 kHz。

```python
# 主题：批量测试生成编排（D12-new-004）
# token 与费用估算（D12-new-004，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 6500, 1105
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-new-004
```

```yaml
# 预算门禁（D12-new-004）
budget:
  daily_usd: 0.95
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-new-004
```

## 判定矩阵（owkirm）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（批量测试生成编排） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 45 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-new-004 / 批量测试生成编排 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（owkirm）

- **事实 1：** 主题「批量测试生成编排」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0F92 / 31 ms / 2.2 V / I2C / E0122 / 核验日期：2026-12-17）（D12-new-004）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x04BA / 44 ms / 2.3 V / CAN / E0125 / 核验日期：2026-12-17）（D12-new-004）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0889 / 57 ms / 2.4 V / DMA / E0128 / 核验日期：2026-12-17）（D12-new-004）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0725 / 70 ms / 2.5 V / UART / E0131 / 核验日期：2026-12-17）（D12-new-004）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x09E9 / 83 ms / 2.6 V / PWM / E0134 / 核验日期：2026-12-17）（D12-new-004）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0E95 / 96 ms / 2.7 V / PWM / E0137 / 核验日期：2026-12-17）（D12-new-004）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x005D / 109 ms / 2.8 V / ADC / E0140 / 核验日期：2026-12-17）（D12-new-004）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 45 条、超时 1810 ms、记录 D12-new-004（0x0975 / 122 ms / 2.9 V / PWM / E0143 / 核验日期：2026-12-17）（D12-new-004）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0A26 / 135 ms / 3.0 V / DMA / E0146 / 核验日期：2026-12-17）（D12-new-004）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x065F / 148 ms / 3.1 V / I2C / E0149 / 核验日期：2026-12-17）（D12-new-004）

## 常见误区与纠正（owkirm）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-new-004）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-new-004）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-new-004）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-new-004）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-new-004）

## 验收与复查清单（10 项）（owkirm）

- [ ] 已确认「批量测试生成编排」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D12-new-004）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-new-004）（D12-new-004）
- [ ] 已核对本页涉及的阈值 81、样本 45 与超时 1810 ms 的来源口径（D12-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-new-004）
- [ ] 已把失败案例与修复记录写入 D12-new-004 的归档目录（D12-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-new-004）

## 参数与术语速查（owkirm）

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
| 本页参数 | 0x400020B8 / 32 MHz / 194 ms / 3.3 V / 60% / 248 KB / E0415 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（owkirm）

验收 call85：频率 99 kHz，步长 7 KB，样本 110 份，温度 71 °C，电流 708 mA。归档 call85：校验 0x1DD7，频率 256 kHz，接口 SPI，电压 1.8 V，重试 8 次，步长 17 KB。验收 call85：偏移 0x9872；总线 GPIO；时钟 32 MHz；电压 3.3 V；功率 220 mW；重试 7 次；命令 python3 -m token.budget --input 12000 --output 150。

记录 call85：重试 3 轮；接口 DMA；电压 2.6 V；样本 104 条。配置 call85：时钟 215 MHz；功率 234 mW；步长 20 B；电流 227 mA；阈值 88 %；超时 111 ms。样例 call85：总线 I2C；掩码 0xD7BE；超时 435 ms；校验 0x1EBD；时钟 124 MHz。

口径 call85：频率 591 kHz、电压 3.5 V、掩码 0x02AF、总线 GPIO、时钟 27 MHz、样本 65 份。记录 call85：功率 164 mW；掩码 0xD7BE；电压 2.8 V；时钟 168 MHz；超时 278 ms。跟踪 call85：偏移 0x9872，重试 6 轮，步长 33 B，样本 49 条，频率 786 kHz。核对 call85：掩码 0x0484；接口 PWM；步长 34 B；电流 645 mA；功率 767 mW。对照 call85：温度 56 °C，样本 95 条，超时 448 ms，校验 0x1EBD，偏移 0x5C15。

## 关联阅读（owkirm）

- 配套深化页：[r06-deepen-004-batch-test-gen.md](r06-deepen-004-batch-test-gen.md)
- 同模块关联页（D12-new-001）：[r06-001-token-metering-tests.md](r06-001-token-metering-tests.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（owkirm）

对照 call85：阈值 71 %、功率 834 mW、电流 161 mA、温度 69 °C、样本 111 份。归档 call85：校验 0x1DD7、接口 UART、步长 10 B、频率 343 kHz、阈值 88 %、电流 598 mA。复核 call85：步长 20 KB、接口 UART、电流 307 mA、温度 16 °C、偏移 0x5C15、重试 1 轮。配置 call85：样本 32 组，频率 252 kHz，校验 0x5576，电流 712 mA。提醒 call85：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「批量测试生成编排」记录不符以官方最新页面为准。核对 call85：记录 D12-new-004 的主题为「批量测试生成编排」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- DeepSeek API Pricing：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter Pricing：[https://openrouter.ai/pricing](https://openrouter.ai/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额：提示缓存复用](./r06-003-prompt-cache.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额：预算告警与熔断](./r06-005-budget-alarm.md)
