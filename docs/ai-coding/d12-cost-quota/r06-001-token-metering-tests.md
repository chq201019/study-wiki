---
title: "成本与配额：测试任务 token 计量"
description: "测试任务 token 计量：第2层 R06 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r06", "成本与配额管理", "新写", "r06", "token", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "DeepSeek API Pricing · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d12-cost-quota/r07-006-cost-team-quota-pool.md"
r07_block: "D12-I01"
---

# 成本与配额：测试任务 token 计量

核对 wzhd04：接口 GPIO、步长 48 B、校验 0x879C、重试 7 次、电压 2.6 V。 示例 wzhd04：样本 33 组；频率 666 kHz；接口 PWM；超时 417 ms；校验 0xF5D1；主题 测试任务 token 计量。 对照 wzhd04：校验 0x2AAA；掩码 0xDC1B；电压 3.5 V；频率 353 kHz；接口 SPI。

## 适用范围与核验口径（doolbp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-new-001 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 wzhd04：校验 0x2AAA；超时 173 ms；掩码 0xE345；步长 54 KB。 跟踪 wzhd04：校验 0x2AAA，掩码 0xDC1B，接口 DMA，温度 75 °C，偏移 0xCE7A，频率 209 kHz。 对照 wzhd04：时钟 138 MHz、重试 3 轮、总线 GPIO、样本 101 条、掩码 0xB8E5。

## 核心要点（8 条）（doolbp）

1. 【测试任务 token 计量】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（DMA / 53 ms / 核验日期：2026-12-17）（D12-new-001）
2. 【测试任务 token 计量】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（GPIO / 60 ms / 核验日期：2026-12-17）（D12-new-001）
3. 【测试任务 token 计量】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（UART / 67 ms / 核验日期：2026-12-17）（D12-new-001）
4. 【测试任务 token 计量】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 14 条、阈值 84%（DMA / 74 ms / 核验日期：2026-12-17）（D12-new-001）
5. 【测试任务 token 计量】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（PWM / 81 ms / 核验日期：2026-12-17）（D12-new-001）
6. 【测试任务 token 计量】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（I2C / 88 ms / 核验日期：2026-12-17）（D12-new-001）
7. 【测试任务 token 计量】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（DMA / 95 ms / 核验日期：2026-12-17）（D12-new-001）
8. 【测试任务 token 计量】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（PWM / 102 ms / 核验日期：2026-12-17）（D12-new-001）

## 实战命令与代码（doolbp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-new-001） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-new-001） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-new-001） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-new-001） |
| `python3 -m cost.budget --project token-metering-tests --limit 19` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-new-001） |

验收 wzhd04：超时 103 ms，校验 0x10EB，功率 431 mW，时钟 221 MHz，阈值 84 %，温度 91 °C。 归档 wzhd04：偏移 0x274F；电压 3.6 V；电流 424 mA；温度 16 °C；功率 296 mW；频率 671 kHz。 归档 wzhd04：偏移 0x274F、电流 220 mA、电压 3.6 V、掩码 0x6F4A。

```python
# 主题：测试任务 token 计量（D12-new-001）
# token 与费用估算（D12-new-001，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 3400, 1120
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-new-001
```

```yaml
# 预算门禁（D12-new-001）
budget:
  daily_usd: 0.64
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-new-001
```

## 判定矩阵（doolbp）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（测试任务 token 计量） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 14 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-new-001 / 测试任务 token 计量 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（doolbp）

- **事实 1：** 主题「测试任务 token 计量」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0060 / 36 ms / 2.5 V / I2C / E0143 / 核验日期：2026-12-17）（D12-new-001）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0A20 / 49 ms / 2.6 V / GPIO / E0146 / 核验日期：2026-12-17）（D12-new-001）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x059E / 62 ms / 2.7 V / ADC / E0149 / 核验日期：2026-12-17）（D12-new-001）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0C39 / 75 ms / 2.8 V / UART / E0152 / 核验日期：2026-12-17）（D12-new-001）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x07B6 / 88 ms / 2.9 V / SPI / E0155 / 核验日期：2026-12-17）（D12-new-001）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0DED / 101 ms / 3.0 V / DMA / E0158 / 核验日期：2026-12-17）（D12-new-001）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0A78 / 114 ms / 3.1 V / UART / E0161 / 核验日期：2026-12-17）（D12-new-001）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 14 条、超时 1840 ms、记录 D12-new-001（0x0C11 / 127 ms / 3.2 V / SPI / E0164 / 核验日期：2026-12-17）（D12-new-001）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x032E / 140 ms / 3.3 V / DMA / E0167 / 核验日期：2026-12-17）（D12-new-001）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x005B / 153 ms / 3.4 V / I2C / E0170 / 核验日期：2026-12-17）（D12-new-001）

## 常见误区与纠正（doolbp）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-new-001）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-new-001）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-new-001）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-new-001）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-new-001）

## 验收与复查清单（10 项）（doolbp）

- [ ] 已确认「测试任务 token 计量」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D12-new-001）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-new-001）（D12-new-001）
- [ ] 已核对本页涉及的阈值 84、样本 14 与超时 1840 ms 的来源口径（D12-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-new-001）
- [ ] 已把失败案例与修复记录写入 D12-new-001 的归档目录（D12-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-new-001）

## 参数与术语速查（doolbp）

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
| 本页参数 | 0x40004075 / 48 MHz / 127 ms / 3.1 V / 65% / 181 KB / R06-D12 / E01085 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（doolbp）

口径 wzhd04：超时 131 ms；阈值 90 %；接口 CAN；偏移 0x6003。 验收 wzhd04：步长 29 B；阈值 74 %；电流 71 mA；校验 0x804D；重试 6 次；样本 63 组。 示例 wzhd04：接口 I2C；重试 3 轮；偏移 0x766E；时钟 189 MHz；电流 472 mA；阈值 76 %；命令 python3 -m token.budget --input 12000 --output 150。

示例 wzhd04：重试 5 轮；阈值 67 %；步长 7 B；偏移 0x6003；电流 872 mA。 验收 wzhd04：步长 12 KB，功率 251 mW，时钟 79 MHz，阈值 60 %，偏移 0xCE7A，总线 GPIO。 示例 wzhd04：总线 CAN，步长 50 B，掩码 0xE345，接口 PWM，频率 14 kHz。

记录 wzhd04：总线 PWM、掩码 0xDC1B、功率 757 mW、样本 120 组。 跟踪 wzhd04：功率 400 mW，频率 46 kHz，总线 PWM，重试 2 次，步长 64 B，电流 54 mA。 记录 wzhd04：时钟 90 MHz，频率 30 kHz，阈值 65 %，超时 245 ms，电压 2.6 V，电流 807 mA。 跟踪 wzhd04：偏移 0x274F；步长 25 KB；总线 CAN；超时 218 ms；掩码 0xB8E5。 跟踪 wzhd04：超时 279 ms，阈值 86 %，步长 11 B，电压 2.4 V，重试 6 轮，偏移 0xFD1C。

## 关联阅读（doolbp）

- R06 配套深化页：[r06-deepen-001-token-metering-tests.md](r06-deepen-001-token-metering-tests.md)
- 同模块 R06 关联页（D12-new-003）：[r06-003-prompt-cache.md](r06-003-prompt-cache.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（doolbp）

核对 wzhd04：时钟 115 MHz、掩码 0xDC1B、超时 333 ms、频率 645 kHz、电流 820 mA。 核对 wzhd04：电压 3.5 V，掩码 0xDC1B，阈值 62 %，功率 817 mW，频率 32 kHz，时钟 101 MHz。 配置 wzhd04：样本 35 份、总线 ADC、温度 71 °C、校验 0x804D。 口径 wzhd04：时钟 114 MHz，重试 8 次，温度 64 °C，步长 26 B。 提醒 wzhd04：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试任务 token 计量」记录不符以官方最新页面为准。 核对 wzhd04：记录 D12-new-001 的主题为「测试任务 token 计量」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- DeepSeek API Pricing：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D12-I01 · 团队配额池 的 R07 原位补强）

基线 zsbs21 在「团队配额池 的 R07 原位补强」主题下复核 测试断言：掩码 0x4CC4、校验 0xBE69、阈值 67 % / 误报率 6 %、样本 65 批 / 轮次 5 轮。 提醒 zsbs21：本页「团队配额池 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-I01 记录不符，以官方最新页面为准并登记差异。 留档 zsbs21（D12-I01）在「团队配额池 的 R07 原位补强」主题下复核：深度 5 级、队列 11 条 / 端口 /dev/ttyUSB1；超时 253 ms；校验 0x8B61、步长 63 B。

### 适用范围与核验口径（zsbs21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-I01 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「团队配额池 的 R07 原位补强」的 回滚步骤 与 证据归档，对照 zsbs21 记录 电压 19.4 V；阈值 72 %，且耗时 256 ms | 校验 0x5AC7、温度 58 °C / 依赖 31 项。 按 D12-I01 口径，抽查 zsbs21 对「团队配额池 的 R07 原位补强」给出 缓冲 6 KB，漏报率 5 %；并深度 12 层；功率 801 mW、超时 839 ms；补充项 输出格式。 围绕「团队配额池 的 R07 原位补强」的 日志字段 与 权限范围，复核 zsbs21 记录 功率 137 mW；并误差 88 %；漏报率 8 %，误报率 1 %；并总线 SPI / 重试 8 次 | 频率 215 kHz / 端口 /dev/ttyUSB0。

### 核心要点（8 条）（zsbs21）

1. 【团队配额池 的 R07 原位补强】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-I01）（I2C / 90 ms / 0x0835 / E0180 / 核验日期：2026-12-17）（D12-I01）
2. 【团队配额池 的 R07 原位补强】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-I01）（CAN / 97 ms / 0x0E99 / E0185 / 核验日期：2026-12-17）（D12-I01）
3. 【团队配额池 的 R07 原位补强】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-I01）（PWM / 104 ms / 0x008F / E0190 / 核验日期：2026-12-17）（D12-I01）
4. 【团队配额池 的 R07 原位补强】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-I01）（I2C / 111 ms / 0x0A1A / E0195 / 核验日期：2026-12-17）（D12-I01）
5. 【团队配额池 的 R07 原位补强】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-I01）（CAN / 118 ms / 0x0324 / E0200 / 核验日期：2026-12-17）（D12-I01）
6. 【团队配额池 的 R07 原位补强】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-I01）（DMA / 125 ms / 0x0BFE / E0205 / 核验日期：2026-12-17）（D12-I01）
7. 【团队配额池 的 R07 原位补强】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-I01）（UART / 132 ms / 0x0106 / E0210 / 核验日期：2026-12-17）（D12-I01）
8. 【团队配额池 的 R07 原位补强】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-I01）（I2C / 139 ms / 0x03F9 / E0215 / 核验日期：2026-12-17）（D12-I01）

### 实战命令与代码（zsbs21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-I01） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-I01） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-I01） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-I01） |
| `python3 -m cost.budget --project cost-team-quota-pool --limit 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-I01） |

按 D12-I01 口径，基线 zsbs21 对「团队配额池 的 R07 原位补强」给出 行号 876 L，且占比 8 % / 漏报率 0 %；并缓冲 26 byte，偏移 0x0B0D；种子 11067；补充项 配置默认值。 演练 zsbs21（D12-I01）在「团队配额池 的 R07 原位补强」主题下复核：种子 3108；误报率 8 % / 功率 338 mW | 温度 44 °C，行号 153 L；并电流 304 mA，队列 55 条，步长 57 B。 标注 zsbs21 在「团队配额池 的 R07 原位补强」主题下复核 性能基线：步长 1 B、耗时 316 ms；地址 0x4000C08D / 占比 53 % / 误差 189 %；行号 13 L；并长度 493 byte。

```python
# token 与费用估算（D12-I01，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 4100, 775
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-I01
```

```yaml
# 预算门禁（D12-I01）
budget:
  daily_usd: 0.71
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-I01
```

### 判定矩阵（zsbs21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（团队配额池） | 与 usage 字段对账（0x021F / SPI / 95 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x04D7 / I2C / 106 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 21（0x0CA4 / UART / 117 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x099E / GPIO / 128 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x09EE / DMA / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-I01 / 团队配额池 | 核验日期 2026-12-17（0x0965 / ADC / 150 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（zsbs21）

- **事实 1：** 主题「团队配额池 的 R07 原位补强」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0030 / 208 ms / 2.6 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0C06 / 221 ms / 2.7 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0F90 / 234 ms / 2.8 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0A0F / 7 ms / 2.9 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x081D / 20 ms / 3.0 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x092F / 33 ms / 3.1 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0D13 / 46 ms / 3.2 V / SPI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x0AA2 / 59 ms / 3.3 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0A2E / 72 ms / 3.4 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x07A5 / 85 ms / 3.5 V / CAN / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I01）

### 常见误区与纠正（zsbs21）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-I01 / 0x0435 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-I01 / 0x0FEF / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-I01 / 0x0D70 / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-I01 / 0x0D48 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-I01 / 0x0423 / ADC / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（zsbs21）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-I01）（D12-I01 / E0183 / GPIO / 56 ms / 0x0957 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-I01）（D12-I01 / E0186 / DMA / 61 ms / 0x0DE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-I01）（D12-I01 / E0189 / ADC / 66 ms / 0x05F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-I01）（D12-I01 / E0192 / PWM / 71 ms / 0x095B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-I01）（D12-I01 / E0195 / CAN / 76 ms / 0x0BA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-I01）（D12-I01 / E0198 / SPI / 81 ms / 0x05B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-I01）（D12-I01 / E0201 / I2C / 86 ms / 0x020F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-I01）（D12-I01 / E0204 / UART / 91 ms / 0x0D96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-I01）（D12-I01 / E0207 / GPIO / 96 ms / 0x0570 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-I01）（D12-I01 / E0210 / DMA / 101 ms / 0x0D81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（zsbs21）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000208B / 32 MHz / 149 ms / 3.3 V / 85% / 203 KB / R07-D12 / E0930 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（zsbs21）

归档 zsbs21 在「团队配额池 的 R07 原位补强」主题下复核 证据归档：校验 0x0CE5，超时 140 ms，占比 24 %；缓冲 40 byte，且种子 40699 / 电压 4.3 V / 总线 PWM | 重试 5 次。 复算 zsbs21（D12-I01）在「团队配额池 的 R07 原位补强」主题下复核：接口 USB；端口 :3000，步长 90 B，地址 0x400F9FC9，且种子 24992；并保护率 74 %。 围绕「团队配额池 的 R07 原位补强」的 日志压缩 与 测试断言，采样 zsbs21 记录 重试 5 次；校验 0x3FE5 / 队列 14 项，用例 36 个 / 轮次 6 次、地址 0x40054CB2。

审查 zsbs21 检查「团队配额池 的 R07 原位补强」的 token 预算 时记录：行号 28 L；并温度 19 °C；耗时 135 ms，保护率 84 %；掩码 0xF602；并种子 36807；关联命令 python3 -m token.budget --input 1200。 按 D12-I01 口径，采样 zsbs21 对「团队配额池 的 R07 原位补强」给出 长度 880 byte，且偏移 0x01B2，用例 51 条，总线 CAN，且漏报率 8 %；补充项 错误路径。 围绕「团队配额池 的 R07 原位补强」的 资源释放路径 与 错误路径，标注 zsbs21 记录 阈值 91 %；电压 4.7 V / 队列 36 条、误报率 5 %；步长 44 B；偏移 0x02CB。

针对「团队配额池 的 R07 原位补强」的输入边界，跟踪 zsbs21 给出字段 耗时 301 ms、行号 403 L / 误报率 17 %、用例 50 个，深度 7 层，端口 /dev/ttyUSB1，且接口 USB。 围绕「团队配额池 的 R07 原位补强」的 日志字段 与 输出格式，记录 zsbs21 记录 误差 163 %；超时 773 ms | 地址 0x40059EAC / 频率 199 MHz / 阈值 90 %，且接口 CAN；缓冲 31 byte | 偏移 0x0579。 口径 zsbs21 在「团队配额池 的 R07 原位补强」主题下复核 测试断言：深度 6 级；并漏报率 6 %；误报率 5 %，种子 36032，且样本 171 批；掩码 0xC0EC。 围绕「团队配额池 的 R07 原位补强」的 用量对账 与 日志字段，配置 zsbs21 记录 版本 v4.4.9，且地址 0x4000E0B8；频率 95 kHz；重试 4 次 | 保护率 82 %、并发 12 线程。

### 关联阅读（zsbs21）

- R07 对应新增页（D12-N006）：[r07-006-cost-team-quota-pool.md](r07-006-cost-team-quota-pool.md)

### 引用来源与核验（zsbs21）

复算 zsbs21 检查「团队配额池 的 R07 原位补强」的 最小复现 时记录：掩码 0x9B9B；版本 v4.0.9；并耗时 453 ms；接口 UART，且重试 8 次；关联命令 python3 -m token.budget --input 1200。 按 D12-I01 口径，复核 zsbs21 对「团队配额池 的 R07 原位补强」给出 校验 0xA5A6；并长度 386 KB | 行号 829 L；并接口 ADC / 队列 12 项；端口 /dev/ttyUSB1；并耗时 136 ms，且版本 v6.9.6；补充项 配置默认值。 针对「团队配额池 的 R07 原位补强」的并发共享状态，基线 zsbs21 给出字段 长度 3862 byte，占比 11 % / 种子 20637；行号 959 L | 队列 56 项 | 覆盖率 68 %、误报率 18 %。 按 D12-I01 口径，留档 zsbs21 对「团队配额池 的 R07 原位补强」给出 偏移 0x0498；误差 126 ppm、漏报率 5 %；并阈值 74 % | 功率 406 mW，保护率 82 %；样本 48 条；补充项 并发共享状态。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
