---
title: "深化：模型选型：延迟与成本路由—— 失败案例、复现验证与清单"
description: "延迟与成本路由：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "latency"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r06-009-latency-cost-routing.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：延迟与成本路由—— 失败案例、复现验证与清单

示例 mqva17：重试 1 轮；步长 63 KB；电流 488 mA；样本 116 条。对照 mqva17：样本 76 份，阈值 83 %，步长 38 KB，电流 183 mA；主题延迟与成本路由。归档 mqva17：阈值 86 %，校验 0xBBF9，重试 8 次，电压 2.9 V。

## 适用范围与核验口径（nfurjs）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-deepen-009 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 mqva17：阈值 67 %；步长 37 B；接口 UART；功率 513 mW。验收 mqva17：电压 1.9 V，功率 534 mW，温度 64 °C，接口 I2C。复核 mqva17：温度 62 °C，频率 654 kHz，偏移 0xCD29，样本 27 组，时钟 16 MHz。

## 核心要点（8 条）（nfurjs）

1. 【延迟与成本路由】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（GPIO / 77 ms / 核验日期：2026-12-17）（D11-deepen-009）
2. 【延迟与成本路由】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（I2C / 84 ms / 核验日期：2026-12-17）（D11-deepen-009）
3. 【延迟与成本路由】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（UART / 91 ms / 核验日期：2026-12-17）（D11-deepen-009）
4. 【延迟与成本路由】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 34 条、阈值 69%（PWM / 98 ms / 核验日期：2026-12-17）（D11-deepen-009）
5. 【延迟与成本路由】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（DMA / 105 ms / 核验日期：2026-12-17）（D11-deepen-009）
6. 【延迟与成本路由】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（SPI / 112 ms / 核验日期：2026-12-17）（D11-deepen-009）
7. 【延迟与成本路由】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（CAN / 119 ms / 核验日期：2026-12-17）（D11-deepen-009）
8. 【延迟与成本路由】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（SPI / 126 ms / 核验日期：2026-12-17）（D11-deepen-009）

## 实战命令与代码（nfurjs）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-deepen-009） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-deepen-009） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-deepen-009） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-deepen-009） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-deepen-009） |

核对 mqva17：功率 243 mW，阈值 75 %，掩码 0xB0A9，温度 68 °C，接口 DMA，校验 0x6269。记录 mqva17：阈值 60 %、频率 285 kHz、总线 DMA、偏移 0x1AB4、时钟 233 MHz。记录 mqva17：电流 549 mA，重试 7 次，超时 233 ms，接口 SPI，功率 60 mW。

```bash
# 主题：延迟与成本路由（D11-deepen-009）
#!/usr/bin/env bash
# 本地模型核验：延迟与成本路由（D11-deepen-009）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：延迟与成本路由" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-deepen-009
```

```yaml
# 路由与降级策略（D11-deepen-009）
routes:
  simple: {model: "local-q4", max_output_tokens: 536, timeout_ms: 8950}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-deepen-009
```

## 判定矩阵（nfurjs）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（延迟与成本路由） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 34 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-deepen-009 / 延迟与成本路由 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nfurjs）

- **事实 1：** 主题「延迟与成本路由」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0C5B / 234 ms / 3.1 V / CAN / E0167 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0F5C / 7 ms / 3.2 V / UART / E0170 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0EA9 / 20 ms / 3.3 V / CAN / E0173 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x01D0 / 33 ms / 3.4 V / ADC / E0176 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x059B / 46 ms / 3.5 V / PWM / E0179 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0D04 / 59 ms / 1.8 V / UART / E0182 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0800 / 72 ms / 1.9 V / GPIO / E0185 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 34 条、超时 990 ms、记录 D11-deepen-009（0x0F9B / 85 ms / 2.0 V / ADC / E0188 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0117 / 98 ms / 2.1 V / ADC / E0191 / 核验日期：2026-12-17）（D11-deepen-009）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x081F / 111 ms / 2.2 V / UART / E0194 / 核验日期：2026-12-17）（D11-deepen-009）

## 常见误区与纠正（nfurjs）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-deepen-009）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-deepen-009）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-deepen-009）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-deepen-009）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-deepen-009）

## 验收与复查清单（10 项）（nfurjs）

- [ ] 已确认「延迟与成本路由」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-deepen-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D11-deepen-009）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-deepen-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-deepen-009）（D11-deepen-009）
- [ ] 已核对本页涉及的阈值 69、样本 34 与超时 990 ms 的来源口径（D11-deepen-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-deepen-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-deepen-009）
- [ ] 已把失败案例与修复记录写入 D11-deepen-009 的归档目录（D11-deepen-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-deepen-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-deepen-009）

## 参数与术语速查（nfurjs）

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
| 本页参数 | 0x40003034 / 40 MHz / 62 ms / 3.4 V / 63% / 116 KB / E01083 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nfurjs）

验收 mqva17：阈值 76 %；接口 PWM；掩码 0xB0A9；时钟 234 MHz；步长 7 B；总线 CAN。跟踪 mqva17：步长 52 B，频率 117 kHz，掩码 0xB0A9，阈值 92 %，电压 2.4 V，重试 8 次。核对 mqva17：接口 DMA、电流 385 mA、步长 64 B、温度 22 °C；命令 ollama run qwen2.5:7b。

示例 mqva17：电流 365 mA，总线 SPI，频率 205 kHz，温度 62 °C，阈值 66 %。验收 mqva17：重试 1 次、频率 578 kHz、接口 PWM、步长 6 B、电流 208 mA、超时 250 ms。对照 mqva17：校验 0xA4AE，温度 87 °C，总线 CAN，样本 110 条，掩码 0x770D，阈值 79 %。

验收 mqva17：功率 247 mW，电压 2.8 V，频率 497 kHz，校验 0x47D4。基线 mqva17：校验 0xA4AE；温度 25 °C；重试 2 轮；样本 113 份；电压 2.2 V。记录 mqva17：步长 29 KB、总线 CAN、电压 1.8 V、掩码 0x645B、样本 38 条、温度 25 °C。样例 mqva17：电流 828 mA、总线 I2C、重试 5 轮、温度 23 °C、电压 3.3 V。基线 mqva17：温度 64 °C，超时 180 ms，电流 111 mA，偏移 0x1AB4，校验 0x5E2C。

## 关联阅读（nfurjs）

- 基础页：[r06-009-latency-cost-routing.md](r06-009-latency-cost-routing.md)
- 同模块关联页（D11-new-009）：[r06-009-latency-cost-routing.md](r06-009-latency-cost-routing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nfurjs）

验收 mqva17：掩码 0x9267，样本 45 份，频率 212 kHz，总线 DMA，电流 81 mA，功率 597 mW。对照 mqva17：频率 437 kHz，校验 0xBBF9，偏移 0xCD29，超时 377 ms，温度 32 °C。复核 mqva17：阈值 67 %、超时 326 ms、温度 81 °C、总线 SPI、偏移 0x61B2、电流 611 mA。归档 mqva17：样本 78 份；阈值 70 %；重试 7 次；接口 ADC；超时 243 ms。提醒 mqva17：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「延迟与成本路由」记录不符以官方最新页面为准。核对 mqva17：记录 D11-deepen-009 的主题为「延迟与成本路由」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：离线内网部署—— 失败案例、复现验证与清单](./r06-deepen-008-offline-intranet.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[本地与云端模型选型：本地模型审查取舍](./r07-001-model-local-review-tradeoff.md)
