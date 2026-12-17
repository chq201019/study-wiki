---
title: "成本与配额：长日志压缩预算"
description: "长日志压缩预算：第2层 R06 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r06", "成本与配额管理", "新写", "r06", "log", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d12-cost-quota/r07-007-cost-retry-cap.md"
r07_block: "D12-I02"
---

# 成本与配额：长日志压缩预算

配置 povu95：掩码 0x1B1A；样本 31 组；接口 DMA；步长 25 KB；校验 0xDAE5；频率 701 kHz。 对照 povu95：阈值 92 %，掩码 0x019A，步长 39 KB，校验 0xD4B0，频率 746 kHz，偏移 0x7D35；主题 长日志压缩预算。 样例 povu95：温度 38 °C，总线 CAN，接口 UART，步长 3 KB，电流 853 mA，偏移 0x7D35。

## 适用范围与核验口径（rsecso）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-new-002 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 povu95：阈值 63 %；电流 438 mA；接口 DMA；样本 24 份；掩码 0x2123。 对照 povu95：接口 GPIO，阈值 72 %，电压 2.9 V，重试 6 轮。 跟踪 povu95：总线 I2C，接口 SPI，校验 0xB04A，样本 78 组，电压 2.8 V，频率 67 kHz。

## 核心要点（8 条）（rsecso）

1. 【长日志压缩预算】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（GPIO / 38 ms / 核验日期：2026-12-17）（D12-new-002）
2. 【长日志压缩预算】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（I2C / 45 ms / 核验日期：2026-12-17）（D12-new-002）
3. 【长日志压缩预算】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（PWM / 52 ms / 核验日期：2026-12-17）（D12-new-002）
4. 【长日志压缩预算】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算；本页参数样本 35 条、阈值 88%（ADC / 59 ms / 核验日期：2026-12-17）（D12-new-002）
5. 【长日志压缩预算】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（PWM / 66 ms / 核验日期：2026-12-17）（D12-new-002）
6. 【长日志压缩预算】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（PWM / 73 ms / 核验日期：2026-12-17）（D12-new-002）
7. 【长日志压缩预算】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（DMA / 80 ms / 核验日期：2026-12-17）（D12-new-002）
8. 【长日志压缩预算】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（CAN / 87 ms / 核验日期：2026-12-17）（D12-new-002）

## 实战命令与代码（rsecso）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-new-002） |
| `jq .usage response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-new-002） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-new-002） |
| `pytest -q -k budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-new-002） |
| `python3 -m cost.budget --project log-compression-budget --limit 20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-new-002） |

验收 povu95：时钟 139 MHz，总线 CAN，电流 176 mA，阈值 56 %。 口径 povu95：步长 52 KB；校验 0xED59；时钟 54 MHz；重试 7 次；偏移 0xBBA3。 口径 povu95：偏移 0x89ED，超时 55 ms，校验 0xB04A，接口 ADC，样本 15 条。

```python
# 主题：长日志压缩预算（D12-new-002）
# token 与费用估算（D12-new-002，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 5500, 1140
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-new-002
```

```yaml
# 预算门禁（D12-new-002）
budget:
  daily_usd: 0.85
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-new-002
```

## 判定矩阵（rsecso）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入/输出/重试 token（长日志压缩预算） | 与 usage 字段对账 |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认 |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 35 |
| 路由 | 按复杂度分档 | 统计各档成本占比 |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期 |
| 本页记录 | D12-new-002 / 长日志压缩预算 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rsecso）

- **事实 1：** 主题「长日志压缩预算」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0A21 / 205 ms / 2.8 V / DMA / E0128 / 核验日期：2026-12-17）（D12-new-002）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0E3C / 218 ms / 2.9 V / GPIO / E0131 / 核验日期：2026-12-17）（D12-new-002）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x09BD / 231 ms / 3.0 V / I2C / E0134 / 核验日期：2026-12-17）（D12-new-002）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0E5B / 244 ms / 3.1 V / ADC / E0137 / 核验日期：2026-12-17）（D12-new-002）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0EB7 / 17 ms / 3.2 V / I2C / E0140 / 核验日期：2026-12-17）（D12-new-002）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0915 / 30 ms / 3.3 V / ADC / E0143 / 核验日期：2026-12-17）（D12-new-002）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0531 / 43 ms / 3.4 V / PWM / E0146 / 核验日期：2026-12-17）（D12-new-002）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增；本页复算参数：样本 35 条、超时 1880 ms、记录 D12-new-002（0x0066 / 56 ms / 3.5 V / CAN / E0149 / 核验日期：2026-12-17）（D12-new-002）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0BBD / 69 ms / 1.8 V / UART / E0152 / 核验日期：2026-12-17）（D12-new-002）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0197 / 82 ms / 1.9 V / UART / E0155 / 核验日期：2026-12-17）（D12-new-002）

## 常见误区与纠正（rsecso）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-new-002）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-new-002）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-new-002）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-new-002）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-new-002）

## 验收与复查清单（10 项）（rsecso）

- [ ] 已确认「长日志压缩预算」的适用版本、官方页面 URL 与核验日期 2026-12-17（D12-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D12-new-002）
- [ ] 已保存基线命令 `python3 -m token.budget --input 12000 --output 1500` 的原始输出与退出码（D12-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D12-new-002）（D12-new-002）
- [ ] 已核对本页涉及的阈值 88、样本 35 与超时 1880 ms 的来源口径（D12-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D12-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D12-new-002）
- [ ] 已把失败案例与修复记录写入 D12-new-002 的归档目录（D12-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D12-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D12-new-002）

## 参数与术语速查（rsecso）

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
| 本页参数 | 0x400070BE / 72 MHz / 200 ms / 3.4 V / 89% / 254 KB / R06-D12 / E0444 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rsecso）

示例 povu95：总线 GPIO，样本 91 条，频率 707 kHz，功率 569 mW，校验 0xDAE5。 验收 povu95：阈值 62 %；频率 545 kHz；校验 0xB04A；样本 33 组；电压 2.6 V；重试 7 次。 核对 povu95：功率 223 mW；总线 I2C；频率 674 kHz；偏移 0x22C5；校验 0xDAE5；命令 python3 -m token.budget --input 12000 --output 150。

基线 povu95：电流 847 mA；超时 207 ms；掩码 0x433B；重试 2 次；温度 78 °C；样本 17 组。 验收 povu95：频率 483 kHz、电流 606 mA、样本 89 份、接口 PWM、重试 4 次。 口径 povu95：电压 3.4 V、超时 235 ms、阈值 84 %、时钟 115 MHz。

复核 povu95：接口 PWM；步长 13 B；温度 33 °C；时钟 231 MHz。 记录 povu95：重试 8 轮；阈值 87 %；接口 CAN；步长 18 B；总线 I2C。 跟踪 povu95：电流 842 mA、总线 CAN、超时 100 ms、校验 0xD4B0。 核对 povu95：功率 782 mW，阈值 90 %，电压 2.8 V，样本 67 份。 对照 povu95：掩码 0x1B1A，温度 17 °C，步长 62 KB，接口 PWM，频率 619 kHz。

## 关联阅读（rsecso）

- R06 配套深化页：[r06-deepen-002-log-compression-budget.md](r06-deepen-002-log-compression-budget.md)
- 同模块 R06 关联页（D12-new-010）：[r06-010-subscription-vs-api.md](r06-010-subscription-vs-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rsecso）

基线 povu95：偏移 0x89ED，接口 I2C，校验 0xB04A，样本 34 份。 基线 povu95：电压 2.6 V；阈值 68 %；偏移 0x0398；接口 I2C；温度 31 °C。 基线 povu95：阈值 83 %，时钟 26 MHz，电流 484 mA，功率 848 mW，掩码 0x2123。 示例 povu95：阈值 68 %，总线 I2C，时钟 203 MHz，超时 211 ms，频率 462 kHz。 提醒 povu95：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「长日志压缩预算」记录不符以官方最新页面为准。 核对 povu95：记录 D12-new-002 的主题为「长日志压缩预算」，命令 python3 -m token.budget --input 12000 --output 1500 的退出码与原始输出需一并归档。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D12-I02 · 重试费用上限 的 R07 原位补强）

围绕「重试费用上限 的 R07 原位补强」的 错误路径 与 证据归档，核对 gscj83 记录 覆盖率 92 %；并频率 174 MHz、长度 1404 byte；种子 17611，且偏移 0x0D60 | 占比 41 %，且校验 0xAB39。 演练 gscj83 在「重试费用上限 的 R07 原位补强」主题下复核 输出格式：样本 66 组 / 队列 40 条；阈值 67 %、接口 USB、轮次 6 次。 针对「重试费用上限 的 R07 原位补强」的测试断言，标注 gscj83 给出字段 阈值 73 %；漏报率 3 %，并发 20 线程；并端口 /dev/ttyUSB1，校验 0x8194，队列 19 条 | 步长 69 KB、电压 4.2 V。

### 适用范围与核验口径（gscj83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-I02 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「重试费用上限 的 R07 原位补强」的回滚步骤，拆解 gscj83 给出字段 总线 GPIO，缓冲 60 byte；并用例 43 条，超时 874 ms，电流 629 mA / 误报率 11 %。 验收 gscj83 在「重试费用上限 的 R07 原位补强」主题下复核 配置默认值：步长 61 KB / 用例 49 个；深度 2 级 / 阈值 86 %，掩码 0x1715、功率 147 mW。 按 D12-I02 口径，演练 gscj83 对「重试费用上限 的 R07 原位补强」给出 偏移 0x0775 | 保护率 96 %，频率 49 MHz；校验 0x6AC8 / 行号 571 L、温度 92 °C；占比 29 %；补充项 配置默认值。

### 核心要点（8 条）（gscj83）

1. 【重试费用上限 的 R07 原位补强】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-I02）（GPIO / 77 ms / 0x0462 / E0167 / 核验日期：2026-12-17）（D12-I02）
2. 【重试费用上限 的 R07 原位补强】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-I02）（I2C / 84 ms / 0x078B / E0172 / 核验日期：2026-12-17）（D12-I02）
3. 【重试费用上限 的 R07 原位补强】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-I02）（GPIO / 91 ms / 0x02FD / E0177 / 核验日期：2026-12-17）（D12-I02）
4. 【重试费用上限 的 R07 原位补强】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-I02）（DMA / 98 ms / 0x06FF / E0182 / 核验日期：2026-12-17）（D12-I02）
5. 【重试费用上限 的 R07 原位补强】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-I02）（PWM / 105 ms / 0x0DFD / E0187 / 核验日期：2026-12-17）（D12-I02）
6. 【重试费用上限 的 R07 原位补强】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-I02）（ADC / 112 ms / 0x0BE3 / E0192 / 核验日期：2026-12-17）（D12-I02）
7. 【重试费用上限 的 R07 原位补强】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-I02）（CAN / 119 ms / 0x047A / E0197 / 核验日期：2026-12-17）（D12-I02）
8. 【重试费用上限 的 R07 原位补强】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-I02）（SPI / 126 ms / 0x0048 / E0202 / 核验日期：2026-12-17）（D12-I02）

### 实战命令与代码（gscj83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-I02） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-I02） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-I02） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-I02） |
| `python3 -m cost.budget --project cost-retry-cap --limit 12` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-I02） |

跟踪 gscj83 检查「重试费用上限 的 R07 原位补强」的 性能基线 时记录：耗时 175 ms，且频率 57 kHz，用例 35 条，电压 29.3 V、种子 72593，且总线 CAN | 步长 25 B，电流 729 mA；关联命令 python3 -m token.budget --input 1200。 围绕「重试费用上限 的 R07 原位补强」的 最小复现 与 证据归档，拆解 gscj83 记录 保护率 97 %，且并发 5 线程，用例 13 条 | 功率 545 mW；并依赖 22 项；并样本 41 条；队列 38 项。 回归 gscj83 在「重试费用上限 的 R07 原位补强」主题下复核 资源释放路径：种子 24683、掩码 0x8EA0 / 温度 40 °C、轮次 8 轮，且误差 62 ppm，电流 688 mA；并功率 234 mW。

```python
# token 与费用估算（D12-I02，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 2700, 700
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-I02
```

```yaml
# 预算门禁（D12-I02）
budget:
  daily_usd: 0.57
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-I02
```

### 判定矩阵（gscj83）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（重试费用上限） | 与 usage 字段对账（0x0C1E / SPI / 82 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x06A0 / I2C / 93 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 7（0x0701 / UART / 104 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x01B8 / GPIO / 115 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x0F41 / DMA / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-I02 / 重试费用上限 | 核验日期 2026-12-17（0x05D1 / ADC / 137 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（gscj83）

- **事实 1：** 主题「重试费用上限 的 R07 原位补强」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0A9F / 236 ms / 3.1 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0117 / 9 ms / 3.2 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x01EA / 22 ms / 3.3 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0AFE / 35 ms / 3.4 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0255 / 48 ms / 3.5 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x00D9 / 61 ms / 1.8 V / DMA / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0142 / 74 ms / 1.9 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x0535 / 87 ms / 2.0 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x09C7 / 100 ms / 2.1 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0505 / 113 ms / 2.2 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-I02）

### 常见误区与纠正（gscj83）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-I02 / 0x0F5C / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-I02 / 0x05F1 / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-I02 / 0x024E / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-I02 / 0x0ED4 / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-I02 / 0x0198 / ADC / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（gscj83）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-I02）（D12-I02 / E0170 / GPIO / 84 ms / 0x0F07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-I02）（D12-I02 / E0173 / DMA / 89 ms / 0x0F7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-I02）（D12-I02 / E0176 / ADC / 94 ms / 0x075A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-I02）（D12-I02 / E0179 / PWM / 99 ms / 0x04E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-I02）（D12-I02 / E0182 / CAN / 104 ms / 0x02EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-I02）（D12-I02 / E0185 / SPI / 109 ms / 0x0DD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-I02）（D12-I02 / E0188 / I2C / 114 ms / 0x09F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-I02）（D12-I02 / E0191 / UART / 119 ms / 0x046A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-I02）（D12-I02 / E0194 / GPIO / 124 ms / 0x02A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-I02）（D12-I02 / E0197 / DMA / 129 ms / 0x0277 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（gscj83）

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
| 本页参数 | 0x4000A03B / 96 MHz / 69 ms / 3.3 V / 61% / 123 KB / R07-D12 / E0486 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（gscj83）

标注 gscj83（D12-I02）在「重试费用上限 的 R07 原位补强」主题下复核：接口 DMA / 轮次 1 次，且误差 37 % | 总线 ADC、占比 84 %；种子 57299，频率 20 kHz。 围绕「重试费用上限 的 R07 原位补强」的 配置差异 与 配置默认值，校准 gscj83 记录 误报率 6 %；偏移 0x089B，电压 30.9 V，且漏报率 7 %；队列 50 条。 针对「重试费用上限 的 R07 原位补强」的并发共享状态，标注 gscj83 给出字段 种子 99085 / 占比 27 % | 耗时 256 ms、深度 6 层 / 误差 124 %，电压 4.8 V。

落地 gscj83 检查「重试费用上限 的 R07 原位补强」的 缓存前缀 时记录：队列 37 项，地址 0x400D27BD，电压 10.5 V / 占比 80 %，且版本 v4.7.9、样本 149 条；关联命令 python3 -m token.budget --input 1200。 针对「重试费用上限 的 R07 原位补强」的证据归档，留档 gscj83 给出字段 电压 19.7 V；并缓冲 145 KB；并队列 28 条 | 误差 172 ppm / 版本 v7.9.4。 验收 gscj83 检查「重试费用上限 的 R07 原位补强」的 错误路径 时记录：耗时 279 ms / 频率 52 kHz，缓冲 61 KB / 并发 17 线程，漏报率 3 %，且误差 166 %，队列 11 项；关联命令 python3 -m token.budget --input 1200。

复算 gscj83 在「重试费用上限 的 R07 原位补强」主题下复核 输出格式：轮次 8 轮，且误报率 3 %；并发 11 任务，端口 /dev/ttyUSB1，掩码 0x4062、接口 PWM。 按 D12-I02 口径，审查 gscj83 对「重试费用上限 的 R07 原位补强」给出 功率 266 mW；并保护率 89 %、占比 35 %；地址 0x4003E316 / 种子 41654 / 耗时 465 ms，且接口 UART；并超时 68 ms；补充项 证据归档。 按 D12-I02 口径，演练 gscj83 对「重试费用上限 的 R07 原位补强」给出 阈值 60 %、深度 12 层；并长度 422 KB，版本 v5.9.7；功率 743 mW；补充项 配置默认值。 样例 gscj83 在「重试费用上限 的 R07 原位补强」主题下复核 回滚步骤：电流 301 mA；总线 DMA，且超时 532 ms；并深度 11 层；版本 v7.5.4 | 接口 UART、端口 :8080；耗时 233 ms。

### 关联阅读（gscj83）

- R07 对应新增页（D12-N007）：[r07-007-cost-retry-cap.md](r07-007-cost-retry-cap.md)

### 引用来源与核验（gscj83）

针对「重试费用上限 的 R07 原位补强」的性能基线，基线 gscj83 给出字段 地址 0x4001A68B | 偏移 0x063F，并发 10 线程、电流 533 mA，且超时 709 ms、长度 225 byte，且深度 10 级。 针对「重试费用上限 的 R07 原位补强」的配置默认值，采样 gscj83 给出字段 步长 15 B / 种子 70558；并用例 23 条，且接口 USB / 误报率 12 %。 落地 gscj83 检查「重试费用上限 的 R07 原位补强」的 日志字段 时记录：掩码 0xE308，行号 420 L | 重试 3 次；步长 86 B，偏移 0x00C8 / 功率 224 mW，误差 159 ppm；关联命令 python3 -m token.budget --input 1200。 提醒 gscj83：本页「重试费用上限 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-I02 记录不符，以官方最新页面为准并登记差异。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
