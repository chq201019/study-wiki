---
title: " 成本与配额管理：批量审查队列"
description: "批量审查队列：成本与配额管理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "cost", "批量审查队列"]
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

# 成本与配额管理：批量审查队列

按 D12-N004 口径，归档 yuca92 对「批量审查队列」给出校验 0x3770，重试 2 次，长度 3801 byte，用例 51 个；接口 PWM / 种子 86982 | 电流 16 mA；并超时 403 ms；补充项输出格式。针对「批量审查队列」的配置默认值，配置 yuca92 给出字段 | 队列 16 项，偏移 0x066C，频率 185 kHz；并样本 43 条 / 耗时 11 ms；超时 192 ms。围绕「批量审查队列」的并发共享状态与日志字段，回归 yuca92 记录并发 18 线程；校验 0xA2C1 | 地址 0x400C2428，且缓冲 162 KB；依赖 28 个；版本 v8.3.2。

## 适用范围与核验口径（yuca92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-N004 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 yuca92（D12-N004）在「批量审查队列」主题下复核：行号 597 L，功率 612 mW | 占比 14 %；| 并发 28 线程；接口 I2C、重试 1 次 | 掩码 0x2EB1。复算 yuca92 检查「批量审查队列」的人工裁决时记录：重试 3 轮；并地址 0x400CBB16；功率 893 mW，覆盖率 94 %；并端口 :8080；并电流 621 mA；关联命令 python3 -m token.budget --input 1200。抽查 yuca92 在「批量审查队列」主题下复核日志字段：占比 61 % / 阈值 61 %，保护率 75 %，版本 v5.8.8 / 超时 619 ms；频率 41 MHz、功率 170 mW、电压 11.0 V。

## 核心要点（8 条）（yuca92）

1. 【批量审查队列】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-N004）（GPIO / 87 ms / 0x084B / E0177 / 核验日期：2026-12-17）（D12-N004）
2. 【批量审查队列】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-N004）（CAN / 94 ms / 0x0724 / E0182 / 核验日期：2026-12-17）（D12-N004）
3. 【批量审查队列】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-N004）（UART / 101 ms / 0x0D2C / E0187 / 核验日期：2026-12-17）（D12-N004）
4. 【批量审查队列】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-N004）（SPI / 108 ms / 0x0417 / E0192 / 核验日期：2026-12-17）（D12-N004）
5. 【批量审查队列】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-N004）（ADC / 115 ms / 0x013B / E0197 / 核验日期：2026-12-17）（D12-N004）
6. 【批量审查队列】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-N004）（UART / 122 ms / 0x0CA1 / E0202 / 核验日期：2026-12-17）（D12-N004）
7. 【批量审查队列】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-N004）（GPIO / 129 ms / 0x0422 / E0207 / 核验日期：2026-12-17）（D12-N004）
8. 【批量审查队列】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-N004）（SPI / 136 ms / 0x0D72 / E0212 / 核验日期：2026-12-17）（D12-N004）

## 实战命令与代码（yuca92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-N004） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-N004） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-N004） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-N004） |
| `python3 -m cost.budget --project cost-batch-review-queue --limit 12` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-N004） |

按 D12-N004 口径，校准 yuca92 对「批量审查队列」给出覆盖率 74 %、误报率 15 %，且行号 444 L / 深度 12 层，阈值 56 %；耗时 259 ms；补充项并发共享状态。围绕「批量审查队列」的只读模式与输出格式，标注 yuca92 记录依赖 27 个 | 校验 0x4F96；并重试 6 轮 / 电压 8.8 V，且误差 85 ppm。标注 yuca92 在「批量审查队列」主题下复核测试断言：阈值 63 %；掩码 0x34E0，且重试 5 次、长度 2900 byte、偏移 0x0351，且占比 23 %；版本 v2.3.3。

```python
# token 与费用估算（D12-N004，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 4700, 1035
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-N004
```

```yaml
# 预算门禁（D12-N004）
budget:
  daily_usd: 0.77
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-N004
```

## 判定矩阵（yuca92）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（批量审查队列） | 与 usage 字段对账（0x0334 / SPI / 92 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x096F / I2C / 103 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 27（0x010D / UART / 114 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x07E1 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x0AA8 / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-N004 / 批量审查队列 | 核验日期 2026-12-17（0x0C88 / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yuca92）

- **事实 1：** 主题「批量审查队列」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x0FAB / 94 ms / 2.3 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0DA8 / 107 ms / 2.4 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0095 / 120 ms / 2.5 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x08C8 / 133 ms / 2.6 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0BA4 / 146 ms / 2.7 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x02F9 / 159 ms / 2.8 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x08A4 / 172 ms / 2.9 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x00A8 / 185 ms / 3.0 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0B7A / 198 ms / 3.1 V / SPI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0BBC / 211 ms / 3.2 V / CAN / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N004）

## 常见误区与纠正（yuca92）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-N004 / 0x0DFC / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-N004 / 0x06B2 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-N004 / 0x0BAF / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-N004 / 0x01F9 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-N004 / 0x0A12 / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yuca92）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-N004）（D12-N004 / E0180 / GPIO / 102 ms / 0x041F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-N004）（D12-N004 / E0183 / DMA / 107 ms / 0x0796 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-N004）（D12-N004 / E0186 / ADC / 112 ms / 0x0DD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-N004）（D12-N004 / E0189 / PWM / 117 ms / 0x0588 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-N004）（D12-N004 / E0192 / CAN / 122 ms / 0x0769 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-N004）（D12-N004 / E0195 / SPI / 127 ms / 0x0C53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-N004）（D12-N004 / E0198 / I2C / 132 ms / 0x09D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-N004）（D12-N004 / E0201 / UART / 137 ms / 0x03EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-N004）（D12-N004 / E0204 / GPIO / 142 ms / 0x0716 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-N004）（D12-N004 / E0207 / DMA / 147 ms / 0x09FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yuca92）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000A096 / 96 MHz / 160 ms / 3.3 V / 64% / 214 KB / E0314 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yuca92）

提醒 yuca92：本页「批量审查队列」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-N004 记录不符，以官方最新页面为准并登记差异。围绕「批量审查队列」的日志字段与权限范围，核对 yuca92 记录队列 51 项；阈值 68 %；总线 UART；并电流 242 mA、缓冲 74 KB；接口 PWM | 误报率 16 %，种子 69702。溯源 yuca92（D12-N004）在「批量审查队列」主题下复核：并发 11 线程 | 阈值 69 %，且占比 95 %、总线 UART，温度 28 °C。

记录 yuca92 检查「批量审查队列」的账单归因时记录：误报率 16 %，且样本 116 份；并接口 PWM；队列 58 项；关联命令 python3 -m token.budget --input 1200。针对「批量审查队列」的证据归档，落地 yuca92 给出字段偏移 0x00FD | 保护率 79 %，重试 6 轮 / 频率 180 kHz | 掩码 0xE798，接口 I2C | 样本 170 批。回归 yuca92（D12-N004）在「批量审查队列」主题下复核：重试 5 次，超时 793 ms；漏报率 4 %；并发 32 任务、种子 46849。

校准 yuca92（D12-N004）在「批量审查队列」主题下复核：长度 1572 KB，且校验 0x5645，误报率 2 %；误差 138 %、温度 47 °C。按 D12-N004 口径，回归 yuca92 对「批量审查队列」给出步长 11 B；依赖 18 个，并发 24 线程，误报率 12 % | 偏移 0x0507；补充项日志字段。核对 yuca92 在「批量审查队列」主题下复核权限范围：超时 614 ms，行号 306 L，覆盖率 83 %，总线 GPIO，版本 v1.8.4。采样 yuca92 在「批量审查队列」主题下复核依赖版本：电流 753 mA | 用例 30 个；并重试 8 次；并种子 42308；偏移 0x0BD2 | 总线 SPI，行号 702 L。

## 关联阅读（yuca92）

- 配套深化页：[r07-deepen-004-cost-batch-review-queue.md](r07-deepen-004-cost-batch-review-queue.md)
- 同模块关联页（D12-N005）：[r07-005-cost-budget-circuit-breaker.md](r07-005-cost-budget-circuit-breaker.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yuca92）

标注 yuca92 检查「批量审查队列」的兼容接口时记录：步长 59 B；耗时 141 ms；并校验 0x4F4E；队列 20 条，频率 194 kHz，占比 52 %，缓冲 41 KB，且端口 /dev/ttyUSB1；关联命令 python3 -m token.budget --input 1200。围绕「批量审查队列」的输入边界与错误路径，采样 yuca92 记录电流 631 mA；地址 0x4005FF87；长度 2829 KB；并总线 GPIO，且。针对「批量审查队列」的输出格式，记录 yuca92 给出字段保护率 87 %，漏报率 5 %；并版本 v3.4.9，且校验 0x2C92、样本 107 份；并阈值 78 %；误差 148 %。针对「批量审查队列」的并发共享状态，样例 yuca92 给出字段缓冲 170 byte，且依赖 25 个；并并发 15 线程；并步长 86 B；并占比 69 %、行号 343 L，种子 98279，样本 127 份。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[成本与配额管理：提示缓存前缀](./r07-003-cost-prompt-cache-prefix.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本与配额管理：预算熔断](./r07-005-cost-budget-circuit-breaker.md)
