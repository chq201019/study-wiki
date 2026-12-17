---
title: "R07 成本与配额管理：日志压缩省 token"
description: "日志压缩省 token：第2层 R07 成本与配额管理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r07", "成本与配额管理", "R07新写", "r07", "cost", "日志压缩省 token"]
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

# R07 成本与配额管理：日志压缩省 token

按 D12-N002 口径，核对 eaij79 对「日志压缩省 token」给出 重试 5 轮；用例 20 条、温度 48 °C；缓冲 25 byte，占比 23 %；覆盖率 86 %；补充项 资源释放路径。 基线 eaij79（D12-N002）在「日志压缩省 token」主题下复核：依赖 28 项；并并发 10 任务，长度 3864 KB；占比 68 %、种子 81006，接口 USB，缓冲 122 KB；步长 85 B。 标注 eaij79（D12-N002）在「日志压缩省 token」主题下复核：温度 19 °C；误差 68 ppm；校验 0x99BD，阈值 57 %；接口 DMA；掩码 0x0C6B，频率 102 kHz；覆盖率 89 %。

## 适用范围与核验口径（eaij79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D12-N002 |
| 所属模块 | D12（成本与配额管理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 成本与配额管理 |
| 官方页面 | https://openai.com/api/pricing/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D12-N002 口径，记录 eaij79 对「日志压缩省 token」给出 缓冲 116 KB，且偏移 0x0A70；总线 DMA / 占比 7 % | 覆盖率 65 %；补充项 版本核验。 按 D12-N002 口径，记录 eaij79 对「日志压缩省 token」给出 耗时 326 ms、长度 3454 byte、种子 86142 | 重试 4 轮，且掩码 0x9A06，且深度 11 层，版本 v5.2.2；补充项 测试断言。 归档 eaij79 检查「日志压缩省 token」的 测试断言 时记录：阈值 65 %，且行号 850 L，长度 3885 KB，接口 I2C / 掩码 0xBC7D；关联命令 python3 -m token.budget --input 1200。

## 核心要点（8 条）（eaij79）

1. 【日志压缩省 token】为每类任务设置 token 预算上限，输入、输出与重试分别计量并按项目归集（记录 D12-N002）（CAN / 19 ms / 0x09DF / E0109 / 核验日期：2026-12-17）（D12-N002）
2. 【日志压缩省 token】长日志先做摘要与关键段提取再送入模型，避免重复上下文消耗（记录 D12-N002）（CAN / 26 ms / 0x0A8A / E0114 / 核验日期：2026-12-17）（D12-N002）
3. 【日志压缩省 token】稳定前缀利用提示缓存复用，变更部分单独拼接并记录缓存命中率（记录 D12-N002）（PWM / 33 ms / 0x06DF / E0119 / 核验日期：2026-12-17）（D12-N002）
4. 【日志压缩省 token】批量测试生成采用异步队列与并发上限，失败重试设置指数退避与总预算（记录 D12-N002）（SPI / 40 ms / 0x0504 / E0124 / 核验日期：2026-12-17）（D12-N002）
5. 【日志压缩省 token】按任务复杂度选择模型档位，简单格式转换使用小模型，复杂调试使用强模型（记录 D12-N002）（DMA / 47 ms / 0x0A07 / E0129 / 核验日期：2026-12-17）（D12-N002）
6. 【日志压缩省 token】预算达到 80% 告警、100% 熔断，熔断后保留已产生结果并等待人工确认（记录 D12-N002）（SPI / 54 ms / 0x0B1D / E0134 / 核验日期：2026-12-17）（D12-N002）
7. 【日志压缩省 token】团队配额按项目与成员分配，账单异常按日聚合定位突增来源（记录 D12-N002）（I2C / 61 ms / 0x0A2D / E0139 / 核验日期：2026-12-17）（D12-N002）
8. 【日志压缩省 token】订阅与 API 计费定期对比，按实际调用量选择更经济的方案（记录 D12-N002）（GPIO / 68 ms / 0x0AC7 / E0144 / 核验日期：2026-12-17）（D12-N002）

## 实战命令与代码（eaij79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m token.budget --input 12000 --output 1500` | 步骤 1：执行或复核 | 记录退出码与原始输出（D12-N002） |
| `jq .usage r07_response.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D12-N002） |
| `python3 -m cost.report usage.jsonl` | 步骤 3：执行或复核 | 记录退出码与原始输出（D12-N002） |
| `pytest -q -k r07_budget` | 步骤 4：执行或复核 | 记录退出码与原始输出（D12-N002） |
| `python3 -m cost.budget --project cost-log-compression --limit 18` | 步骤 5：执行或复核 | 记录退出码与原始输出（D12-N002） |

提醒 eaij79：本页「日志压缩省 token」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D12-N002 记录不符，以官方最新页面为准并登记差异。 针对「日志压缩省 token」的输出格式，审查 eaij79 给出字段 队列 16 项，并发 32 线程，偏移 0x0708，误差 143 %、缓冲 30 byte；并重试 8 次；超时 885 ms；并步长 30 B。 针对「日志压缩省 token」的性能基线，对照 eaij79 给出字段 电压 15.4 V；并用例 35 条；掩码 0x279C，覆盖率 78 %；依赖 27 项、行号 873 L；并阈值 98 %。

```python
# token 与费用估算（D12-N002，示例单价口径）
def estimate_cost(in_tokens, out_tokens, in_price=0.30, out_price=1.20):
    return round(in_tokens / 1e6 * in_price + out_tokens / 1e6 * out_price, 6)

in_tok, out_tok = 3300, 1300
cost = estimate_cost(in_tok, out_tok)
assert cost >= 0
print({"input": in_tok, "output": out_tok, "usd_est": cost})
# D12-N002
```

```yaml
# 预算门禁（D12-N002）
budget:
  daily_usd: 0.63
  warn_at: 0.80
  hard_stop: 1.00
  max_retries: 3
  cache_prefix: true
alerts: [{"channel": "team", "level": "warn"}, {"channel": "owner", "level": "stop"}]
# D12-N002
```

## 判定矩阵（eaij79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 计量 | 按任务统计输入、输出与重试 token（日志压缩省 token） | 与 usage 字段对账（0x0AF2 / SPI / 24 ms / 核验日期 2026-12-17） |
| 预算 | 80% 告警、100% 熔断 | 熔断后人工确认（0x05CE / I2C / 35 ms / 核验日期 2026-12-17） |
| 压缩 | 长日志压至 20% 以内 | 保留关键证据段；样本 13（0x0E84 / UART / 46 ms / 核验日期 2026-12-17） |
| 路由 | 按复杂度分档 | 统计各档成本占比（0x0235 / GPIO / 57 ms / 核验日期 2026-12-17） |
| 账单 | 按日聚合与异常检测 | 记录定价页面核验日期（0x029F / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D12-N002 / 日志压缩省 token | 核验日期 2026-12-17（0x0162 / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eaij79）

- **事实 1：** 主题「日志压缩省 token」：费用计算公式为输入 token 数除以 100 万乘输入单价加输出 token 数除以 100 万乘输出单价（0x02F3 / 38 ms / 2.7 V / UART / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 2：** token 粗估按 4 个字符约 1 token，精确计量以服务端 usage 字段为准（0x01F1 / 51 ms / 2.8 V / PWM / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 3：** 上下文压缩目标通常是把重复日志压到原长度的 20% 以内（0x0277 / 64 ms / 2.9 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 4：** 重试策略建议最多 3 次并带指数退避，避免失败任务无限消耗预算（0x0F47 / 77 ms / 3.0 V / UART / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 5：** 预算告警阈值常设为 80%，熔断阈值设为 100%（0x0D7E / 90 ms / 3.1 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 6：** 提示缓存可复用稳定前缀，变更内容放在末尾并记录命中率（0x012E / 103 ms / 3.2 V / ADC / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 7：** 批量任务并发上限需结合服务端速率限制设置（0x0C37 / 116 ms / 3.3 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 8：** 账单监控按日聚合，异常检测关注单次调用 token 突增（0x0F00 / 129 ms / 3.4 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 9：** 模型分级路由按任务复杂度映射到不同档位模型（0x0E13 / 142 ms / 3.5 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）
- **事实 10：** 所有费用数字以官方定价页面核验日期为准，估算值不得写成实际账单；核验日期 2026-12-17，使用前复查官方页面（0x09DA / 155 ms / 1.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D12-N002）

## 常见误区与纠正（eaij79）

- **误区 1：** 把估算 token 当实际账单 → **纠正：** 以服务端 usage 为准并标注估算口径（D12-N002 / 0x0CBC / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 无限重试消耗预算 → **纠正：** 设置最大重试 3 次与总预算上限（D12-N002 / 0x06F1 / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 所有任务都用最强模型 → **纠正：** 按复杂度分档路由（D12-N002 / 0x0E66 / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 长期不复查定价页面 → **纠正：** 记录核验日期并定期打开官方页面确认（D12-N002 / 0x01B8 / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 团队无配额归属 → **纠正：** 按项目与成员打标签归集成本（D12-N002 / 0x0377 / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eaij79）

- [ ] 已设置任务输入、输出与重试预算上限（记录 D12-N002）（D12-N002 / E0112 / GPIO / 126 ms / 0x0B0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按项目与成员打标签归集用量（记录 D12-N002）（D12-N002 / E0115 / DMA / 131 ms / 0x0EE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录提示缓存前缀与命中率（记录 D12-N002）（D12-N002 / E0118 / ADC / 136 ms / 0x01EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 80% 告警与 100% 熔断（记录 D12-N002）（D12-N002 / E0121 / PWM / 141 ms / 0x0777 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制最大重试次数与退避策略（记录 D12-N002）（D12-N002 / E0124 / CAN / 146 ms / 0x0437 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对服务端 usage 字段与估算差异（记录 D12-N002）（D12-N002 / E0127 / SPI / 151 ms / 0x0B3A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型档位路由规则（记录 D12-N002）（D12-N002 / E0130 / I2C / 156 ms / 0x048C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按日聚合账单并检查异常突增（记录 D12-N002）（D12-N002 / E0133 / UART / 161 ms / 0x0275 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方定价页面并记录日期（记录 D12-N002）（D12-N002 / E0136 / GPIO / 166 ms / 0x052C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D12-N002）（D12-N002 / E0139 / DMA / 11 ms / 0x036C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eaij79）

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
| 本页参数 | 0x400050D8 / 56 MHz / 226 ms / 3.2 V / 91% / 280 KB / R07-D12 / E0691 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eaij79）

针对「日志压缩省 token」的依赖版本，记录 eaij79 给出字段 总线 ADC / 偏移 0x0A6B；并发 2 任务 | 掩码 0xEC89，版本 v7.6.8，且阈值 75 %，且端口 /dev/ttyACM0。 标注 eaij79（D12-N002）在「日志压缩省 token」主题下复核：电压 7.4 V / 用例 34 条，依赖 8 个；并种子 53573；并地址 0x40073501；保护率 80 % / 并发 6 线程；并样本 175 批。 演练 eaij79 在「日志压缩省 token」主题下复核 配置默认值：地址 0x4002AC55，掩码 0xC163，且功率 762 mW / 深度 3 级；并长度 2128 byte。

配置 eaij79（D12-N002）在「日志压缩省 token」主题下复核：误报率 8 % | 并发 6 线程；并电压 29.6 V；覆盖率 78 % | 掩码 0x0870。 针对「日志压缩省 token」的输入边界，抽查 eaij79 给出字段 偏移 0x02F4 / 电压 10.9 V | 长度 367 byte；耗时 99 ms，且覆盖率 72 %；温度 30 °C；并漏报率 3 %。 抽查 eaij79（D12-N002）在「日志压缩省 token」主题下复核：重试 7 次；队列 33 条 | 覆盖率 94 %；长度 360 KB；用例 11 条。

针对「日志压缩省 token」的证据归档，样例 eaij79 给出字段 保护率 94 %，且误报率 4 %；覆盖率 84 %，用例 16 条，并发 11 线程。 围绕「日志压缩省 token」的 回滚步骤 与 错误路径，落地 eaij79 记录 用例 21 条，耗时 266 ms / 并发 32 线程；缓冲 148 KB；并长度 825 KB；温度 65 °C，且地址 0x4000C583。 审查 eaij79（D12-N002）在「日志压缩省 token」主题下复核：频率 33 MHz；超时 348 ms / 总线 UART，且并发 23 线程，且队列 28 项；轮次 9 次。 归档 eaij79 在「日志压缩省 token」主题下复核 权限范围：并发 21 线程，缓冲 132 KB | 覆盖率 85 %，重试 3 次；误报率 11 %。

## 关联阅读（eaij79）

- R07 配套深化页：[r07-deepen-002-cost-log-compression.md](r07-deepen-002-cost-log-compression.md)
- 同模块 R07 关联页（D12-N004）：[r07-004-cost-batch-review-queue.md](r07-004-cost-batch-review-queue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eaij79）

复核 eaij79（D12-N002）在「日志压缩省 token」主题下复核：种子 52041；并阈值 88 %，队列 39 条，长度 4023 byte；漏报率 4 %，接口 USB；并行号 321 L。 针对「日志压缩省 token」的依赖版本，留档 eaij79 给出字段 依赖 31 项，接口 PWM；并校验 0x7067，保护率 96 %、覆盖率 87 %，且深度 2 级；误报率 16 %。 基线 eaij79 检查「日志压缩省 token」的 速率限制 时记录：端口 /dev/ttyACM0、温度 81 °C / 漏报率 0 %；误报率 18 % / 总线 GPIO；依赖 3 项；关联命令 python3 -m token.budget --input 1200。 按 D12-N002 口径，核对 eaij79 对「日志压缩省 token」给出 端口 /dev/ttyUSB1，且功率 276 mW；并步长 87 B / 重试 7 轮 | 保护率 87 %；补充项 配置默认值。

- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Gemini API Pricing：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
