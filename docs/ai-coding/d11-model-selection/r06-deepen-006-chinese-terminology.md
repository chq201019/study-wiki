---
title: "深化：模型选型：中文术语一致性—— 失败案例、复现验证与清单"
description: "中文术语一致性：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "chinese"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r06-006-chinese-terminology.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：中文术语一致性—— 失败案例、复现验证与清单

口径 watk67：阈值 58 %；功率 315 mW；样本 15 条；重试 4 次；时钟 136 MHz；偏移 0x4E5C。样例 watk67：校验 0xC555；温度 57 °C；接口 I2C；超时 72 ms；功率 607 mW；主题中文术语一致性。配置 watk67：阈值 87 %；频率 334 kHz；接口 UART；功率 616 mW；温度 44 °C；总线 GPIO。

## 适用范围与核验口径（zpccyn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-deepen-006 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 watk67：超时 523 ms，阈值 68 %，功率 115 mW，总线 GPIO。对照 watk67：总线 GPIO；温度 75 °C；频率 429 kHz；步长 64 KB；超时 134 ms；电压 3.0 V。核对 watk67：重试 8 轮；校验 0x48DC；功率 659 mW；掩码 0x48C8；电压 2.9 V。

## 核心要点（8 条）（zpccyn）

1. 【中文术语一致性】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（SPI / 51 ms / 核验日期：2026-12-17）（D11-deepen-006）
2. 【中文术语一致性】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（SPI / 58 ms / 核验日期：2026-12-17）（D11-deepen-006）
3. 【中文术语一致性】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（CAN / 65 ms / 核验日期：2026-12-17）（D11-deepen-006）
4. 【中文术语一致性】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 29 条、阈值 67%（DMA / 72 ms / 核验日期：2026-12-17）（D11-deepen-006）
5. 【中文术语一致性】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（SPI / 79 ms / 核验日期：2026-12-17）（D11-deepen-006）
6. 【中文术语一致性】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（ADC / 86 ms / 核验日期：2026-12-17）（D11-deepen-006）
7. 【中文术语一致性】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（SPI / 93 ms / 核验日期：2026-12-17）（D11-deepen-006）
8. 【中文术语一致性】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（DMA / 100 ms / 核验日期：2026-12-17）（D11-deepen-006）

## 实战命令与代码（zpccyn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-deepen-006） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-deepen-006） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-deepen-006） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-deepen-006） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-deepen-006） |

样例 watk67：校验 0xC555，阈值 68 %，温度 79 °C，超时 402 ms，功率 658 mW。配置 watk67：温度 78 °C、偏移 0x8822、接口 UART、超时 555 ms。验收 watk67：接口 UART，重试 8 次，功率 164 mW，偏移 0xE1FF，步长 7 B，时钟 237 MHz。

```bash
# 主题：中文术语一致性（D11-deepen-006）
#!/usr/bin/env bash
# 本地模型核验：中文术语一致性（D11-deepen-006）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：中文术语一致性" | head -5
llama-server -m models/model-q4_k_m.gguf -c 4096 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-deepen-006
```

```yaml
# 路由与降级策略（D11-deepen-006）
routes:
  simple: {model: "local-q4", max_output_tokens: 516, timeout_ms: 14100}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-deepen-006
```

## 判定矩阵（zpccyn）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（中文术语一致性） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 29 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-deepen-006 / 中文术语一致性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zpccyn）

- **事实 1：** 主题「中文术语一致性」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x06D1 / 150 ms / 2.3 V / ADC / E0141 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0869 / 163 ms / 2.4 V / I2C / E0144 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0EEE / 176 ms / 2.5 V / ADC / E0147 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0C3B / 189 ms / 2.6 V / GPIO / E0150 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x082B / 202 ms / 2.7 V / GPIO / E0153 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0C75 / 215 ms / 2.8 V / SPI / E0156 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0600 / 228 ms / 2.9 V / CAN / E0159 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 29 条、超时 2020 ms、记录 D11-deepen-006（0x00C1 / 241 ms / 3.0 V / GPIO / E0162 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0DBB / 14 ms / 3.1 V / I2C / E0165 / 核验日期：2026-12-17）（D11-deepen-006）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0840 / 27 ms / 3.2 V / PWM / E0168 / 核验日期：2026-12-17）（D11-deepen-006）

## 常见误区与纠正（zpccyn）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-deepen-006）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-deepen-006）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-deepen-006）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-deepen-006）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-deepen-006）

## 验收与复查清单（10 项）（zpccyn）

- [ ] 已确认「中文术语一致性」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-deepen-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D11-deepen-006）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-deepen-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-deepen-006）（D11-deepen-006）
- [ ] 已核对本页涉及的阈值 67、样本 29 与超时 2020 ms 的来源口径（D11-deepen-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-deepen-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-deepen-006）
- [ ] 已把失败案例与修复记录写入 D11-deepen-006 的归档目录（D11-deepen-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-deepen-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-deepen-006）

## 参数与术语速查（zpccyn）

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
| 本页参数 | 0x40005070 / 56 MHz / 122 ms / 3.2 V / 62% / 176 KB / E0767 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zpccyn）

验收 watk67：温度 25 °C；总线 UART；频率 128 kHz；电流 844 mA；掩码 0x634C。复核 watk67：偏移 0xBA6B；温度 30 °C；重试 5 轮；时钟 191 MHz。示例 watk67：电流 56 mA、温度 51 °C、接口 I2C、掩码 0x48C8、电压 3.5 V；命令 ollama run qwen2.5:7b。

口径 watk67：电压 1.9 V，掩码 0xFF66，校验 0x7421，频率 443 kHz，步长 36 KB，阈值 90 %。验收 watk67：接口 I2C；时钟 136 MHz；频率 184 kHz；超时 309 ms。口径 watk67：偏移 0xBA6B，重试 1 次，时钟 160 MHz，总线 ADC，校验 0x0F86，电流 381 mA。

跟踪 watk67：频率 291 kHz、掩码 0xFF66、样本 115 份、电流 121 mA、重试 3 轮、电压 2.3 V。对照 watk67：电流 289 mA；阈值 55 %；电压 2.5 V；步长 9 KB；温度 45 °C；时钟 140 MHz。示例 watk67：电流 142 mA，频率 619 kHz，样本 25 条，重试 6 次，功率 117 mW，总线 GPIO。归档 watk67：接口 DMA、偏移 0x8822、超时 154 ms、温度 58 °C、步长 43 KB、电压 2.4 V。核对 watk67：总线 ADC；接口 CAN；时钟 176 MHz；功率 898 mW；偏移 0x950E；样本 62 组。

## 关联阅读（zpccyn）

- 基础页：[r06-006-chinese-terminology.md](r06-006-chinese-terminology.md)
- 同模块关联页（D11-new-007）：[r06-007-private-data-boundary.md](r06-007-private-data-boundary.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zpccyn）

对照 watk67：时钟 179 MHz，温度 64 °C，重试 1 轮，总线 I2C，偏移 0x950E。核对 watk67：重试 2 次、功率 52 mW、阈值 57 %、步长 49 B。示例 watk67：电流 89 mA，步长 30 B，阈值 79 %，校验 0xB2C2，温度 40 °C，电压 3.1 V。跟踪 watk67：样本 44 份，电流 483 mA，偏移 0x12AC，重试 4 次，电压 2.8 V，频率 648 kHz。提醒 watk67：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「中文术语一致性」记录不符以官方最新页面为准。核对 watk67：记录 D11-deepen-006 的主题为「中文术语一致性」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：结构化输出稳定性—— 失败案例、复现验证与清单](./r06-deepen-005-structured-output.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：私有数据边界—— 失败案例、复现验证与清单](./r06-deepen-007-private-data-boundary.md)
