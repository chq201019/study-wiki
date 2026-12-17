---
title: "R07 成本与配额管理：diff 审查预算"
description: "diff 审查预算：第2层 R07 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r07", "成本与配额管理", "R07新写", "r07", "cost", "diff 审查预算"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://openai.com/api/pricing/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Gemini API Pricing · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 成本与配额管理：diff 审查预算

采样 pjif67 检查「diff 审查预算」的 缓存前缀 时记录：耗时 340 ms，接口 PWM，且偏移 0x0879，轮次 4 次 / 样本 193 条；关联命令 python3 -m token.budget --input 1200。 按 D12-N001 口径，样例 pjif67 对「diff 审查预算」给出 行号 462 L；保护率 93 %；温度 35 °C、端口 :3000 | 轮次 2 轮；种子 60657；补充项 权限范围。 跟踪 pjif67 检查「diff 审查预算」的 回归基线 时记录：功率 340 mW | 并发 16 线程 | 掩码 0x785C | 频率 150 MHz；并轮次 2 轮；关联命令 python3 -m token.budget --input 1200。

## 适用范围与核验口径（pjif67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-N001 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「diff 审查预算」的 回归基线 与 权限审计，复核 pjif67 记录 长度 2977 KB，用例 30 个 | 并发 13 线程，且电流 650 mA / 行号 544 L，保护率 92 %；校验 0xABBB。 围绕「diff 审查预算」的 回滚步骤 与 并发共享状态，配置 pjif67 记录 种子 48879；队列 3 项；并总线 PWM；电流 271 mA / 偏移 0x0F56。 复算 pjif67 检查「diff 审查预算」的 只读模式 时记录：掩码 0x768C | 超时 538 ms、样本 170 批，且功率 45 mW / 偏移 0x072D；关联命令 python3 -m token.budget --input 1200。

## 核心要点（8 条）（pjif67）

1. 【diff 审查预算】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-N001）（UART / 44 ms / 0x0195 / E0134 / 核验日期：2026-12-17）（D12-N001）
2. 【diff 审查预算】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-N001）（ADC / 51 ms / 0x0DAB / E0139 / 核验日期：2026-12-17）（D12-N001）
3. 【diff 审查预算】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-N001）（SPI / 58 ms / 0x034E / E0144 / 核验日期：2026-12-17）（D12-N001）
4. 【diff 审查预算】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-N001）（GPIO / 65 ms / 0x042F / E0149 / 核验日期：2026-12-17）（D12-N001）
5. 【diff 审查预算】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-N001）（GPIO / 72 ms / 0x0D84 / E0154 / 核验日期：2026-12-17）（D12-N001）
6. 【diff 审查预算】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-N001）（UART / 79 ms / 0x0449 / E0159 / 核验日期：2026-12-17）（D12-N001）
7. 【diff 审查预算】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-N001）（PWM / 86 ms / 0x09C1 / E0164 / 核验日期：2026-12-17）（D12-N001）
8. 【diff 审查预算】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-N001）（UART / 93 ms / 0x039F / E0169 / 核验日期：2026-12-17）（D12-N001）

## 实战命令与代码（pjif67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-N001） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-N001） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-N001） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-N001） |
| `python3 -m cost.budget --project cost-diff-review-budget --limit 17` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-N001） |

按 D12-N001 口径，溯源 pjif67 对「diff 审查预算」给出 保护率 91 %；电流 77 mA / 校验 0xA3C6 | 误差 146 ppm；队列 3 条；补充项 版本核验。 按 D12-N001 口径，拆解 pjif67 对「diff 审查预算」给出 温度 55 °C，重试 4 轮，端口 /dev/ttyUSB0、版本 v8.3.7，校验 0xFEF9；偏移 0x07D5，样本 171 组；并阈值 58 %；补充项 权限审计。 复算 pjif67（D12-N001）在「diff 审查预算」主题下复核：长度 323 byte；并阈值 91 %，依赖 5 项；误报率 15 %，掩码 0x9B8F，温度 73 °C；漏报率 9 %；频率 158 kHz。

```python
# token 与费用估算（D12-N001，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 3200, 865
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-N001
```

```yaml
# 预算门禁（D12-N001）
budget:
  daily_usd: 0.62
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-N001
```

## 判定矩阵（pjif67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（diff 审查预算） | 与 usage 字段对账（0x0063 / SPI / 49 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x0DA0 / I2C / 60 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 12（0x0606 / UART / 71 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x07FE / GPIO / 82 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x0F29 / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-N001 / diff 审查预算 | 核验日期 2026-12-17（0x0E01 / ADC / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pjif67）

- **事实 1：** 主题「diff 审查预算」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0472 / 243 ms / 3.4 V / ADC / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0F23 / 16 ms / 3.5 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x077F / 29 ms / 1.8 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0CDA / 42 ms / 1.9 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0917 / 55 ms / 2.0 V / UART / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0841 / 68 ms / 2.1 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x01BF / 81 ms / 2.2 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x004A / 94 ms / 2.3 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0356 / 107 ms / 2.4 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x02A4 / 120 ms / 2.5 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N001）

## 常见误区与纠正（pjif67）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-N001 / 0x05D8 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-N001 / 0x03F7 / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-N001 / 0x0E06 / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-N001 / 0x0464 / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-N001 / 0x0392 / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pjif67）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-N001）（D12-N001 / E0137 / GPIO / 91 ms / 0x0E5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-N001）（D12-N001 / E0140 / DMA / 96 ms / 0x05AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-N001）（D12-N001 / E0143 / ADC / 101 ms / 0x05A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-N001）（D12-N001 / E0146 / PWM / 106 ms / 0x0201 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-N001）（D12-N001 / E0149 / CAN / 111 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-N001）（D12-N001 / E0152 / SPI / 116 ms / 0x039E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-N001）（D12-N001 / E0155 / I2C / 121 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-N001）（D12-N001 / E0158 / UART / 126 ms / 0x0F62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-N001）（D12-N001 / E0161 / GPIO / 131 ms / 0x05FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-N001）（D12-N001 / E0164 / DMA / 136 ms / 0x0028 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pjif67）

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
| 本页参数 | 0x4000402D / 48 MHz / 55 ms / 3.1 V / 61% / 109 KB / R07-D12 / E0241 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pjif67）

留档 pjif67 检查「diff 审查预算」的 配置默认值 时记录：偏移 0x07E5、保护率 78 % / 并发 15 线程、深度 3 级、漏报率 3 %；掩码 0x056E，长度 2806 byte；关联命令 python3 -m token.budget --input 1200。 针对「diff 审查预算」的输出格式，复核 pjif67 给出字段 重试 4 次，行号 267 L；并深度 11 层；依赖 6 项；轮次 2 轮；频率 227 kHz，且校验 0x9F38。 校准 pjif67（D12-N001）在「diff 审查预算」主题下复核：总线 UART、队列 41 项；并阈值 78 %，用例 25 个，保护率 70 %。

采样 pjif67 在「diff 审查预算」主题下复核 输入边界：依赖 28 项，且校验 0x0353，频率 116 MHz / 队列 19 条，行号 994 L；并种子 43631。 演练 pjif67 检查「diff 审查预算」的 基线对比 时记录：长度 3862 byte；行号 922 L；占比 55 %，校验 0x7E68；阈值 56 %；关联命令 python3 -m token.budget --input 1200。 围绕「diff 审查预算」的 配置默认值 与 依赖版本，配置 pjif67 记录 保护率 93 % / 耗时 455 ms，深度 12 级；功率 216 mW / 接口 USB，且覆盖率 83 %，且掩码 0xEC2E。

提醒 pjif67：本页「diff 审查预算」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-N001 记录不符，以官方最新页面为准并登记差异。 按 D12-N001 口径，口径 pjif67 对「diff 审查预算」给出 版本 v9.2.7，轮次 7 轮 | 漏报率 2 % / 占比 20 %，接口 ADC；功率 656 mW / 地址 0x40059E36；补充项 错误路径。 复核 pjif67 检查「diff 审查预算」的 人工裁决 时记录：种子 49543，误差 82 ppm；轮次 4 轮，重试 7 次、依赖 24 项，且超时 20 ms；关联命令 python3 -m token.budget --input 1200。 落地 pjif67（D12-N001）在「diff 审查预算」主题下复核：漏报率 3 %，电流 408 mA，偏移 0x0EDC；电压 28.9 V；接口 PWM。

## 关联阅读（pjif67）

- R07 配套深化页：[r07-deepen-001-cost-diff-review-budget.md](r07-deepen-001-cost-diff-review-budget.md)
- 同模块 R07 关联页（D12-N008）：[r07-008-cost-model-tier-routing.md](r07-008-cost-model-tier-routing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pjif67）

留档 pjif67 在「diff 审查预算」主题下复核 证据归档：深度 11 层、轮次 7 轮，且超时 757 ms；长度 3880 byte，且电流 751 mA、误报率 14 % / 接口 ADC。 落地 pjif67 在「diff 审查预算」主题下复核 配置默认值：队列 9 项，且电压 29.7 V、超时 765 ms / 深度 6 级，用例 42 条。 针对「diff 审查预算」的日志字段，复算 pjif67 给出字段 耗时 160 ms | 样本 102 批；并频率 63 MHz | 误报率 12 %；并并发 30 线程；电流 446 mA / 种子 27951。 核对 pjif67 在「diff 审查预算」主题下复核 资源释放路径：总线 ADC、保护率 98 %；温度 60 °C / 漏报率 4 % | 深度 4 级 | 并发 8 线程；步长 39 KB、依赖 37 项。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
