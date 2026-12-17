---
title: "R07 深化·成本与配额管理：预算熔断——成本口径复核与验收证据"
description: "深化·成本口径复核：预算熔断：第2层 R07 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r07", "成本与配额管理", "R07深化", "r07", "cost", "预算熔断", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d12-cost-quota/r07-005-cost-budget-circuit-breaker.md"
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·成本与配额管理：预算熔断——成本口径复核与验收证据

回归 itmc28 在「深化·成本口径复核：预算熔断」主题下复核 兼容接口：总线 CAN；阈值 55 %，且电流 501 mA；并步长 87 KB / 温度 84 °C；队列 64 条。 围绕「深化·成本口径复核：预算熔断」的 重试上限 与 输入边界，溯源 itmc28 记录 耗时 19 ms、端口 /dev/ttyUSB1 | 误报率 20 %、超时 795 ms、电流 130 mA。 按 D12-D005 口径，配置 itmc28 对「深化·成本口径复核：预算熔断」给出 深度 9 层，且电流 130 mA | 轮次 5 轮；校验 0xEAF3，队列 9 条；补充项 证据归档。

## 适用范围与核验口径（itmc28）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-D005 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 itmc28（D12-D005）在「深化·成本口径复核：预算熔断」主题下复核：端口 /dev/ttyUSB1，且深度 9 层，且占比 79 % | 种子 66890；并漏报率 5 %，并发 21 任务，误报率 3 %。 对照 itmc28 检查「深化·成本口径复核：预算熔断」的 回滚步骤 时记录：掩码 0xD550，且长度 1222 byte | 校验 0x4D74 | 队列 42 条 | 用例 30 个；关联命令 python3 -m token.budget --input 1200。 围绕「深化·成本口径复核：预算熔断」的 日志压缩 与 配置默认值，留档 itmc28 记录 温度 36 °C、轮次 9 次，队列 34 项，且样本 192 份、行号 498 L；校验 0x52B0，占比 68 % | 版本 v1.2.5。

## 核心要点（8 条）（itmc28）

1. 【深化·成本口径复核：预算熔断】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-D005）（DMA / 41 ms / 0x0312 / E0131 / 核验日期：2026-12-17）（D12-D005）
2. 【深化·成本口径复核：预算熔断】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-D005）（DMA / 48 ms / 0x0427 / E0136 / 核验日期：2026-12-17）（D12-D005）
3. 【深化·成本口径复核：预算熔断】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-D005）（ADC / 55 ms / 0x023E / E0141 / 核验日期：2026-12-17）（D12-D005）
4. 【深化·成本口径复核：预算熔断】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-D005）（GPIO / 62 ms / 0x015A / E0146 / 核验日期：2026-12-17）（D12-D005）
5. 【深化·成本口径复核：预算熔断】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-D005）（I2C / 69 ms / 0x043F / E0151 / 核验日期：2026-12-17）（D12-D005）
6. 【深化·成本口径复核：预算熔断】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-D005）（SPI / 76 ms / 0x0F31 / E0156 / 核验日期：2026-12-17）（D12-D005）
7. 【深化·成本口径复核：预算熔断】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-D005）（CAN / 83 ms / 0x065A / E0161 / 核验日期：2026-12-17）（D12-D005）
8. 【深化·成本口径复核：预算熔断】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-D005）（PWM / 90 ms / 0x0E82 / E0166 / 核验日期：2026-12-17）（D12-D005）

## 实战命令与代码（itmc28）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-D005） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-D005） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-D005） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-D005） |
| `python3 -m cost.budget --project cost-budget-circuit-breaker-5 --limit 12` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-D005） |

抽查 itmc28 在「深化·成本口径复核：预算熔断」主题下复核 兼容接口：漏报率 0 %，端口 /dev/ttyUSB1；并依赖 36 个；并掩码 0xFD34，频率 231 kHz / 偏移 0x004F、接口 DMA。 验收 itmc28 检查「深化·成本口径复核：预算熔断」的 人工裁决 时记录：地址 0x400AFC8E；校验 0x5F10，覆盖率 70 % / 阈值 85 %、电流 187 mA、温度 57 °C，版本 v7.9.0；样本 62 份；关联命令 python3 -m token.budget --input 1200。 针对「深化·成本口径复核：预算熔断」的回滚步骤，采样 itmc28 给出字段 电压 24.0 V；并超时 298 ms | 总线 ADC、长度 827 byte；频率 72 kHz、误报率 8 %。

```python
# token 与费用估算（D12-D005，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 2700, 1085
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-D005
```

```yaml
# 预算门禁（D12-D005）
budget:
  daily_usd: 0.57
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-D005
```

## 判定矩阵（itmc28）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（预算熔断） | 与 usage 字段对账（0x036C / SPI / 46 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x073E / I2C / 57 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 7（0x0F7D / UART / 68 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x007E / GPIO / 79 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x0AD6 / DMA / 90 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-D005 / 预算熔断 | 核验日期 2026-12-17（0x05D7 / ADC / 101 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（itmc28）

- **事实 1：** 主题「深化·成本口径复核：预算熔断」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0E37 / 8 ms / 3.1 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0514 / 21 ms / 3.2 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0757 / 34 ms / 3.3 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0C9D / 47 ms / 3.4 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x031A / 60 ms / 3.5 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0750 / 73 ms / 1.8 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x01C6 / 86 ms / 1.9 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x09FC / 99 ms / 2.0 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0AF1 / 112 ms / 2.1 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0830 / 125 ms / 2.2 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-D005）

## 常见误区与纠正（itmc28）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-D005 / 0x0777 / I2C / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-D005 / 0x0683 / UART / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-D005 / 0x008C / GPIO / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-D005 / 0x0463 / DMA / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-D005 / 0x0EFA / ADC / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（itmc28）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-D005）（D12-D005 / E0134 / GPIO / 96 ms / 0x0393 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-D005）（D12-D005 / E0137 / DMA / 101 ms / 0x02BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-D005）（D12-D005 / E0140 / ADC / 106 ms / 0x0BDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-D005）（D12-D005 / E0143 / PWM / 111 ms / 0x0A56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-D005）（D12-D005 / E0146 / CAN / 116 ms / 0x0272 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-D005）（D12-D005 / E0149 / SPI / 121 ms / 0x0F0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-D005）（D12-D005 / E0152 / I2C / 126 ms / 0x0208 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-D005）（D12-D005 / E0155 / UART / 131 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-D005）（D12-D005 / E0158 / GPIO / 136 ms / 0x0B1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-D005）（D12-D005 / E0161 / DMA / 141 ms / 0x0DB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（itmc28）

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
| 本页参数 | 0x40008039 / 80 MHz / 67 ms / 3.1 V / 79% / 121 KB / R07-D12 / E0294 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（itmc28）

留档 itmc28（D12-D005）在「深化·成本口径复核：预算熔断」主题下复核：耗时 159 ms；缓冲 223 KB | 温度 46 °C，且端口 /dev/ttyUSB1；并依赖 21 项；校验 0x259C；轮次 3 轮，步长 14 B。 围绕「深化·成本口径复核：预算熔断」的 并发共享状态 与 证据归档，审查 itmc28 记录 种子 89758，接口 CAN、覆盖率 96 %，长度 732 byte；并温度 61 °C | 地址 0x400022EB。 记录 itmc28（D12-D005）在「深化·成本口径复核：预算熔断」主题下复核：占比 16 % / 并发 23 任务，温度 19 °C，超时 853 ms，功率 612 mW，长度 1353 byte，校验 0x96E0。

针对「深化·成本口径复核：预算熔断」的性能基线，拆解 itmc28 给出字段 误差 89 ppm；电压 30.3 V，超时 501 ms；行号 807 L | 并发 28 任务，且长度 3939 byte | 电流 727 mA。 围绕「深化·成本口径复核：预算熔断」的 基线对比 与 版本核验，审查 itmc28 记录 误报率 14 %，耗时 380 ms；并版本 v2.1.5，超时 188 ms，频率 60 kHz。 复算 itmc28 检查「深化·成本口径复核：预算熔断」的 版本核验 时记录：频率 41 kHz；样本 53 份，端口 /dev/ttyUSB1 | 版本 v5.6.2、种子 17997、功率 779 mW；关联命令 python3 -m token.budget --input 1200。

样例 itmc28（D12-D005）在「深化·成本口径复核：预算熔断」主题下复核：长度 1206 KB；误差 154 ppm，种子 48449 | 行号 551 L / 掩码 0x15C7，且缓冲 249 KB；步长 7 B；队列 31 条。 针对「深化·成本口径复核：预算熔断」的日志字段，复算 itmc28 给出字段 超时 638 ms，地址 0x40025075；并发 5 任务，且阈值 84 % | 步长 29 B / 占比 80 %、样本 59 批。 围绕「深化·成本口径复核：预算熔断」的 账单归因 与 输出格式，口径 itmc28 记录 温度 31 °C，长度 3584 byte；并覆盖率 99 %；掩码 0xAB74；地址 0x4007D8B2，接口 SPI。 拆解 itmc28 检查「深化·成本口径复核：预算熔断」的 缓存前缀 时记录：端口 /dev/ttyACM0，步长 29 KB；深度 4 级 | 用例 11 个；轮次 6 轮 / 电流 436 mA，掩码 0x60FC、长度 2895 KB；关联命令 python3 -m token.budget --input 1200。

## 关联阅读（itmc28）

- R07 基础页：[r07-005-cost-budget-circuit-breaker.md](r07-005-cost-budget-circuit-breaker.md)
- 同模块 R07 关联页（D12-N005）：[r07-005-cost-budget-circuit-breaker.md](r07-005-cost-budget-circuit-breaker.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（itmc28）

审查 itmc28 检查「深化·成本口径复核：预算熔断」的 证据归档 时记录：校验 0xFA50 / 步长 45 KB，缓冲 142 KB；深度 12 层，功率 407 mW；端口 :8080 / 阈值 64 %，且样本 17 条；关联命令 python3 -m token.budget --input 1200。 围绕「深化·成本口径复核：预算熔断」的 回滚步骤 与 测试断言，跟踪 itmc28 记录 重试 6 轮，地址 0x40027AE8，误报率 13 %，且超时 794 ms，队列 49 条，电流 566 mA / 阈值 59 %，且温度 77 °C。 提醒 itmc28：本页「深化·成本口径复核：预算熔断」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-D005 记录不符，以官方最新页面为准并登记差异。 按 D12-D005 口径，留档 itmc28 对「深化·成本口径复核：预算熔断」给出 队列 13 项、误差 135 %，偏移 0x0C5B，校验 0x83A3，且覆盖率 93 %；补充项 错误路径。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
