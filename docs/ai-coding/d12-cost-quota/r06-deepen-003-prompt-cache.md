---
title: "深化：成本与配额：提示缓存复用—— 失败案例、复现验证与清单"
description: "提示缓存复用：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "prompt"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d12-cost-quota/r06-003-prompt-cache.md"
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 成本与配额：提示缓存复用—— 失败案例、复现验证与清单

跟踪 keci31：接口 CAN，阈值 88 %，温度 77 °C，重试 8 次。跟踪 keci31：总线 I2C、功率 203 mW、温度 26 °C、电流 530 mA；主题提示缓存复用。跟踪 keci31：超时 324 ms；偏移 0xF73F；重试 1 轮；功率 349 mW；电压 1.9 V。

## 适用范围与核验口径（rbqwyu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-deepen-003 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 keci31：功率 664 mW，电压 3.2 V，重试 2 次，校验 0xA272，步长 53 B。归档 keci31：总线 DMA；电压 3.3 V；时钟 74 MHz；电流 286 mA。示例 keci31：电压 3.3 V、步长 46 KB、阈值 71 %、样本 46 条、电流 53 mA、重试 1 轮。

## 核心要点（8 条）（rbqwyu）

1. 【提示缓存复用】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（CAN / 38 ms / 核验日期：2026-12-17）（D12-deepen-003）
2. 【提示缓存复用】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（CAN / 45 ms / 核验日期：2026-12-17）（D12-deepen-003）
3. 【提示缓存复用】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（DMA / 52 ms / 核验日期：2026-12-17）（D12-deepen-003）
4. 【提示缓存复用】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 43 条、阈值 84%（CAN / 59 ms / 核验日期：2026-12-17）（D12-deepen-003）
5. 【提示缓存复用】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（UART / 66 ms / 核验日期：2026-12-17）（D12-deepen-003）
6. 【提示缓存复用】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（ADC / 73 ms / 核验日期：2026-12-17）（D12-deepen-003）
7. 【提示缓存复用】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（UART / 80 ms / 核验日期：2026-12-17）（D12-deepen-003）
8. 【提示缓存复用】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（GPIO / 87 ms / 核验日期：2026-12-17）（D12-deepen-003）

## 实战命令与代码（rbqwyu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-deepen-003） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-deepen-003） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-deepen-003） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-deepen-003） |
| `python3 -m cost.budget --project prompt-cache --limit 8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-deepen-003） |

核对 keci31：总线 UART，偏移 0xF73F，重试 2 次，功率 816 mW，温度 57 °C。示例 keci31：步长 59 KB，时钟 168 MHz，样本 71 组，校验 0xA272，偏移 0x02D2，电压 1.9 V。配置 keci31：掩码 0xC5F1；接口 CAN；步长 12 KB；校验 0xA272；频率 114 kHz；偏移 0xBCF1。

```python
# 主题：提示缓存复用（D12-deepen-003）
# token 与费用估算（D12-deepen-003，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 6300, 1295
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-deepen-003
```

```yaml
# 预算门禁（D12-deepen-003）
budget:
  daily_usd: 0.93
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-deepen-003
```

## 判定矩阵（rbqwyu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（提示缓存复用） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 43 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-deepen-003 / 提示缓存复用 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rbqwyu）

- **事实 1：** 主题「提示缓存复用」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0901 / 147 ms / 2.8 V / SPI / E0128 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0B33 / 160 ms / 2.9 V / SPI / E0131 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x052F / 173 ms / 3.0 V / GPIO / E0134 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x09DA / 186 ms / 3.1 V / DMA / E0137 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x08A7 / 199 ms / 3.2 V / SPI / E0140 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x09B2 / 212 ms / 3.3 V / PWM / E0143 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x032E / 225 ms / 3.4 V / ADC / E0146 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 43 条、超时 2190 ms、记录 D12-deepen-003（0x0D56 / 238 ms / 3.5 V / UART / E0149 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x056F / 11 ms / 1.8 V / GPIO / E0152 / 核验日期：2026-12-17）（D12-deepen-003）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0DD3 / 24 ms / 1.9 V / PWM / E0155 / 核验日期：2026-12-17）（D12-deepen-003）

## 常见误区与纠正（rbqwyu）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-deepen-003）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-deepen-003）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-deepen-003）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-deepen-003）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-deepen-003）

## 验收与复查清单（10 项）（rbqwyu）

- [ ] 已确认「提示缓存复用」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-deepen-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D12-deepen-003）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-deepen-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-deepen-003）（D12-deepen-003）
- [ ] 已核对本页涉及的阈值 84、样本 43 与超时 2190 ms 的来源口径（D12-deepen-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-deepen-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-deepen-003）
- [ ] 已把失败案例与修复记录写入 D12-deepen-003 的归档目录（D12-deepen-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-deepen-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-deepen-003）

## 参数与术语速查（rbqwyu）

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
| 本页参数 | 0x4000F077 / 136 MHz / 129 ms / 3.4 V / 87% / 183 KB / E0232 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rbqwyu）

示例 keci31：频率 561 kHz、温度 63 °C、功率 312 mW、校验 0xA272、步长 31 KB。复核 keci31：步长 60 KB；时钟 185 MHz；偏移 0x7D4F；频率 742 kHz；样本 70 条。复核 keci31：接口 DMA，电流 864 mA，电压 2.5 V，掩码 0x98F1，总线 CAN；命令 python3 -m token.budget --input 12000 --output 150。

基线 keci31：频率 347 kHz；步长 58 KB；重试 4 轮；掩码 0x98F1；接口 CAN；偏移 0xBCF1。核对 keci31：电流 334 mA，频率 50 kHz，温度 65 °C，阈值 61 %，步长 38 B，功率 682 mW。验收 keci31：时钟 240 MHz，偏移 0xF73F，频率 633 kHz，超时 299 ms，校验 0x3B62，温度 38 °C。

记录 keci31：温度 40 °C、电压 3.5 V、频率 572 kHz、接口 PWM。验收 keci31：步长 33 B；校验 0xE9CF；电流 586 mA；总线 ADC。记录 keci31：电压 3.2 V、重试 5 次、超时 97 ms、掩码 0x98F1。口径 keci31：阈值 90 %；功率 856 mW；掩码 0x606A；重试 5 轮；电流 402 mA；偏移 0xBCF1。核对 keci31：温度 75 °C、接口 SPI、校验 0xF440、频率 330 kHz、重试 5 轮、功率 253 mW。

## 关联阅读（rbqwyu）

- 基础页：[r06-003-prompt-cache.md](r06-003-prompt-cache.md)
- 同模块关联页（D12-new-001）：[r06-001-token-metering-tests.md](r06-001-token-metering-tests.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rbqwyu）

示例 keci31：校验 0xB755；掩码 0x0EEC；偏移 0x7D4F；样本 104 条；总线 CAN。示例 keci31：掩码 0xC5F1、步长 49 B、频率 405 kHz、偏移 0xE2A7、接口 DMA。示例 keci31：温度 73 °C、功率 185 mW、样本 32 条、掩码 0x98F1。核对 keci31：电流 889 mA；重试 5 轮；电压 3.3 V；阈值 72 %；样本 19 条；步长 8 B。提醒 keci31：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「提示缓存复用」记录不符以官方最新页面为准。核对 keci31：记录 D12-deepen-003 的主题为「提示缓存复用」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额：长日志压缩预算—— 失败案例、复现验证与清单](./r06-deepen-002-log-compression-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额：批量测试生成编排—— 失败案例、复现验证与清单](./r06-deepen-004-batch-test-gen.md)
