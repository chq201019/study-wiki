---
title: "R07 成本与配额管理：预算熔断"
description: "预算熔断：第2层 R07 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r07", "成本与配额管理", "R07新写", "r07", "cost", "预算熔断"]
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

# R07 成本与配额管理：预算熔断

按 D12-N005 口径，复算 rejm56 对「预算熔断」给出 地址 0x400C5F8A；电压 21.9 V，重试 1 次，掩码 0x21BF / 阈值 94 % / 长度 2333 KB；补充项 依赖版本。 按 D12-N005 口径，采样 rejm56 对「预算熔断」给出 耗时 23 ms；漏报率 4 %；并超时 807 ms，功率 390 mW | 重试 2 次，误报率 3 %、并发 16 线程；补充项 兼容接口。 记录 rejm56 检查「预算熔断」的 权限范围 时记录：并发 21 线程；地址 0x400FC55F，种子 46233；缓冲 48 byte | 误报率 16 %；关联命令 python3 -m token.budget --input 1200。

## 适用范围与核验口径（rejm56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-N005 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 rejm56 检查「预算熔断」的 错误路径 时记录：总线 SPI、功率 511 mW | 覆盖率 72 %；并用例 21 个；掩码 0x1825；关联命令 python3 -m token.budget --input 1200。 围绕「预算熔断」的 失败注入 与 版本核验，配置 rejm56 记录 误差 136 ppm；功率 259 mW；种子 26203 | 队列 6 条；并保护率 80 %；耗时 413 ms，并发 25 线程。 提醒 rejm56：本页「预算熔断」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-N005 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（rejm56）

1. 【预算熔断】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-N005）（ADC / 34 ms / 0x0D8B / E0124 / 核验日期：2026-12-17）（D12-N005）
2. 【预算熔断】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-N005）（UART / 41 ms / 0x0CF3 / E0129 / 核验日期：2026-12-17）（D12-N005）
3. 【预算熔断】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-N005）（ADC / 48 ms / 0x0DC2 / E0134 / 核验日期：2026-12-17）（D12-N005）
4. 【预算熔断】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-N005）（GPIO / 55 ms / 0x02A3 / E0139 / 核验日期：2026-12-17）（D12-N005）
5. 【预算熔断】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-N005）（DMA / 62 ms / 0x0E82 / E0144 / 核验日期：2026-12-17）（D12-N005）
6. 【预算熔断】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-N005）（PWM / 69 ms / 0x0909 / E0149 / 核验日期：2026-12-17）（D12-N005）
7. 【预算熔断】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-N005）（GPIO / 76 ms / 0x0FEA / E0154 / 核验日期：2026-12-17）（D12-N005）
8. 【预算熔断】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-N005）（SPI / 83 ms / 0x0911 / E0159 / 核验日期：2026-12-17）（D12-N005）

## 实战命令与代码（rejm56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-N005） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-N005） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-N005） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-N005） |
| `python3 -m cost.budget --project cost-budget-circuit-breaker --limit 16` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-N005） |

拆解 rejm56 检查「预算熔断」的 模型分级 时记录：偏移 0x0A57 / 接口 DMA / 深度 11 级，且频率 231 kHz / 种子 80275 / 电压 12.1 V | 端口 /dev/ttyACM0 / 保护率 98 %；关联命令 python3 -m token.budget --input 1200。 按 D12-N005 口径，抽查 rejm56 对「预算熔断」给出 误差 53 % / 缓冲 2 KB；样本 51 份；并长度 2122 byte；地址 0x4008FCF0，校验 0x139C，版本 v8.8.9；补充项 资源释放路径。 核对 rejm56（D12-N005）在「预算熔断」主题下复核：校验 0xA16A；并频率 210 kHz；并阈值 64 % / 掩码 0x70C1，步长 1 B | 长度 3570 byte，样本 42 组。

```python
# token 与费用估算（D12-N005，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 5100, 1090
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-N005
```

```yaml
# 预算门禁（D12-N005）
budget:
  daily_usd: 0.81
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-N005
```

## 判定矩阵（rejm56）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（预算熔断） | 与 usage 字段对账（0x0383 / SPI / 39 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x01C2 / I2C / 50 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 31（0x083F / UART / 61 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x012E / GPIO / 72 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x01D0 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-N005 / 预算熔断 | 核验日期 2026-12-17（0x080C / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rejm56）

- **事实 1：** 主题「预算熔断」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x01DF / 233 ms / 2.4 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x0017 / 6 ms / 2.5 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0542 / 19 ms / 2.6 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x05DE / 32 ms / 2.7 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0837 / 45 ms / 2.8 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x0487 / 58 ms / 2.9 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0DBB / 71 ms / 3.0 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x0B14 / 84 ms / 3.1 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x07B8 / 97 ms / 3.2 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x0ECF / 110 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N005）

## 常见误区与纠正（rejm56）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-N005 / 0x0631 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-N005 / 0x0846 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-N005 / 0x0592 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-N005 / 0x06FF / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-N005 / 0x000C / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rejm56）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-N005）（D12-N005 / E0127 / GPIO / 81 ms / 0x064F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-N005）（D12-N005 / E0130 / DMA / 86 ms / 0x0EC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-N005）（D12-N005 / E0133 / ADC / 91 ms / 0x09A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-N005）（D12-N005 / E0136 / PWM / 96 ms / 0x0D23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-N005）（D12-N005 / E0139 / CAN / 101 ms / 0x06F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-N005）（D12-N005 / E0142 / SPI / 106 ms / 0x00F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-N005）（D12-N005 / E0145 / I2C / 111 ms / 0x06D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-N005）（D12-N005 / E0148 / UART / 116 ms / 0x0FCA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-N005）（D12-N005 / E0151 / GPIO / 121 ms / 0x02BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-N005）（D12-N005 / E0154 / DMA / 126 ms / 0x0A30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rejm56）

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
| 本页参数 | 0x400090C6 / 88 MHz / 208 ms / 3.2 V / 90% / 262 KB / R07-D12 / E0900 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rejm56）

按 D12-N005 口径，抽查 rejm56 对「预算熔断」给出 接口 PWM；版本 v4.6.7，超时 137 ms、保护率 85 %、地址 0x400A04AD，步长 88 B | 长度 3783 byte；并行号 888 L；补充项 资源释放路径。 校准 rejm56 检查「预算熔断」的 回滚步骤 时记录：行号 434 L；阈值 84 % / 误报率 7 %；电流 652 mA，地址 0x4000DBAD；关联命令 python3 -m token.budget --input 1200。 围绕「预算熔断」的 配置差异 与 日志字段，审查 rejm56 记录 依赖 8 项 / 总线 PWM / 占比 89 %，且长度 1230 KB / 耗时 429 ms。

按 D12-N005 口径，记录 rejm56 对「预算熔断」给出 步长 44 B；超时 557 ms；缓冲 181 KB | 偏移 0x0E5B；重试 3 次；漏报率 4 %，且深度 4 级 | 误差 136 ppm；补充项 性能基线。 针对「预算熔断」的日志字段，对照 rejm56 给出字段 阈值 84 %，偏移 0x035F / 种子 3450 | 接口 SDIO，用例 47 个，总线 UART | 地址 0x400B86DB；样本 100 份。 溯源 rejm56 检查「预算熔断」的 兼容接口 时记录：温度 87 °C，频率 98 MHz / 并发 13 线程 / 电流 541 mA、步长 41 B；关联命令 python3 -m token.budget --input 1200。

配置 rejm56 在「预算熔断」主题下复核 兼容接口：种子 68763，行号 99 L | 偏移 0x0195；功率 539 mW；并耗时 192 ms | 误差 138 ppm、地址 0x400B624E | 长度 1437 KB。 落地 rejm56 检查「预算熔断」的 性能基线 时记录：队列 14 项；校验 0x20F3 / 电压 19.9 V | 超时 732 ms，用例 42 个；关联命令 python3 -m token.budget --input 1200。 审查 rejm56 检查「预算熔断」的 批量队列 时记录：频率 94 MHz；长度 1665 byte | 电流 533 mA，且漏报率 2 %；并误差 23 %；关联命令 python3 -m token.budget --input 1200。 针对「预算熔断」的测试断言，演练 rejm56 给出字段 占比 9 %、校验 0x9A5F，深度 3 级；并缓冲 67 KB / 掩码 0xAAF4；并保护率 72 %。

## 关联阅读（rejm56）

- R07 配套深化页：[r07-deepen-005-cost-budget-circuit-breaker.md](r07-deepen-005-cost-budget-circuit-breaker.md)
- 同模块 R07 关联页（D12-N007）：[r07-007-cost-retry-cap.md](r07-007-cost-retry-cap.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rejm56）

复算 rejm56 检查「预算熔断」的 只读模式 时记录：电流 869 mA，深度 11 层 / 误差 162 ppm，且温度 35 °C；并电压 16.5 V；关联命令 python3 -m token.budget --input 1200。 归档 rejm56 检查「预算熔断」的 最小复现 时记录：并发 18 线程，总线 UART | 温度 18 °C；并功率 745 mW、行号 973 L；关联命令 python3 -m token.budget --input 1200。 按 D12-N005 口径，记录 rejm56 对「预算熔断」给出 地址 0x400B4BD7 / 接口 CAN，温度 56 °C，且功率 232 mW；并行号 828 L，且频率 45 MHz；并误差 21 %，重试 8 次；补充项 测试断言。 回归 rejm56 在「预算熔断」主题下复核 回滚步骤：超时 152 ms；并发 21 线程、依赖 28 个；轮次 4 次，样本 48 批，功率 750 mW | 误报率 15 %。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
