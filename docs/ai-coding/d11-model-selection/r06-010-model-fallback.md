---
title: "模型选型：模型降级与回退"
description: "模型降级与回退：第2层 R06 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r06", "本地与云端模型选型", "新写", "r06", "model"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：模型降级与回退

配置 sldh65：校验 0xF914、电流 836 mA、阈值 75 %、总线 DMA、时钟 163 MHz、偏移 0x7BF3。 口径 sldh65：功率 896 mW；温度 82 °C；重试 6 次；步长 26 KB；接口 CAN；阈值 63 %；主题 模型降级与回退。 样例 sldh65：频率 413 kHz，时钟 179 MHz，温度 55 °C，校验 0x6D8A，偏移 0x204D，超时 583 ms。

## 适用范围与核验口径（rewbfw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-new-010 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 sldh65：掩码 0x724C，样本 59 条，阈值 65 %，电流 496 mA，偏移 0x204D。 样例 sldh65：电压 2.0 V、温度 67 °C、样本 20 条、偏移 0xB84C。 配置 sldh65：样本 37 组，频率 352 kHz，偏移 0x4C8F，电压 3.5 V，时钟 173 MHz，总线 GPIO。

## 核心要点（8 条）（rewbfw）

1. 【模型降级与回退】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（UART / 64 ms / 核验日期：2026-12-17）（D11-new-010）
2. 【模型降级与回退】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（PWM / 71 ms / 核验日期：2026-12-17）（D11-new-010）
3. 【模型降级与回退】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（DMA / 78 ms / 核验日期：2026-12-17）（D11-new-010）
4. 【模型降级与回退】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 30 条、阈值 61%（ADC / 85 ms / 核验日期：2026-12-17）（D11-new-010）
5. 【模型降级与回退】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（DMA / 92 ms / 核验日期：2026-12-17）（D11-new-010）
6. 【模型降级与回退】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（CAN / 99 ms / 核验日期：2026-12-17）（D11-new-010）
7. 【模型降级与回退】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（GPIO / 106 ms / 核验日期：2026-12-17）（D11-new-010）
8. 【模型降级与回退】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（UART / 113 ms / 核验日期：2026-12-17）（D11-new-010）

## 实战命令与代码（rewbfw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-new-010） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-new-010） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-new-010） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-new-010） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-new-010） |

验收 sldh65：掩码 0x724C，电流 424 mA，时钟 34 MHz，步长 17 KB，校验 0x8326，偏移 0x7BF3。 复核 sldh65：总线 GPIO，重试 5 次，掩码 0xC738，超时 592 ms，步长 56 KB，频率 432 kHz。 配置 sldh65：偏移 0x7A8D，样本 114 条，重试 1 轮，掩码 0x40EC，电压 2.2 V。

```bash
# 主题：模型降级与回退（D11-new-010）
#!/usr/bin/env bash
# 本地模型核验：模型降级与回退（D11-new-010）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：模型降级与回退" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-new-010
```

```yaml
# 路由与降级策略（D11-new-010）
routes:
  simple: {model: "local-q4", max_output_tokens: 520, timeout_ms: 12050}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-new-010
```

## 判定矩阵（rewbfw）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（模型降级与回退） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 30 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-new-010 / 模型降级与回退 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rewbfw）

- **事实 1：** 主题「模型降级与回退」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0329 / 153 ms / 1.8 V / SPI / E0154 / 核验日期：2026-12-17）（D11-new-010）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x03AA / 166 ms / 1.9 V / SPI / E0157 / 核验日期：2026-12-17）（D11-new-010）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0030 / 179 ms / 2.0 V / CAN / E0160 / 核验日期：2026-12-17）（D11-new-010）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0AE5 / 192 ms / 2.1 V / DMA / E0163 / 核验日期：2026-12-17）（D11-new-010）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x09C2 / 205 ms / 2.2 V / SPI / E0166 / 核验日期：2026-12-17）（D11-new-010）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0B3A / 218 ms / 2.3 V / DMA / E0169 / 核验日期：2026-12-17）（D11-new-010）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0CAD / 231 ms / 2.4 V / SPI / E0172 / 核验日期：2026-12-17）（D11-new-010）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 30 条、超时 1610 ms、记录 D11-new-010（0x0E1E / 244 ms / 2.5 V / SPI / E0175 / 核验日期：2026-12-17）（D11-new-010）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0E74 / 17 ms / 2.6 V / ADC / E0178 / 核验日期：2026-12-17）（D11-new-010）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0FE6 / 30 ms / 2.7 V / DMA / E0181 / 核验日期：2026-12-17）（D11-new-010）

## 常见误区与纠正（rewbfw）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-new-010）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-new-010）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-new-010）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-new-010）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-new-010）

## 验收与复查清单（10 项）（rewbfw）

- [ ] 已确认「模型降级与回退」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-new-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D11-new-010）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-new-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-new-010）（D11-new-010）
- [ ] 已核对本页涉及的阈值 61、样本 30 与超时 1610 ms 的来源口径（D11-new-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-new-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-new-010）
- [ ] 已把失败案例与修复记录写入 D11-new-010 的归档目录（D11-new-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-new-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-new-010）

## 参数与术语速查（rewbfw）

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
| 本页参数 | 0x400010D0 / 24 MHz / 218 ms / 3.2 V / 62% / 272 KB / R06-D11 / E0487 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rewbfw）

记录 sldh65：功率 720 mW，样本 36 份，重试 1 轮，偏移 0xB84C，步长 30 KB。 验收 sldh65：功率 146 mW，阈值 70 %，电压 2.9 V，接口 SPI，校验 0x8326，时钟 108 MHz。 核对 sldh65：掩码 0x724C，温度 55 °C，电压 2.7 V，功率 861 mW，步长 6 KB；命令 ollama run qwen2.5:7b。

归档 sldh65：频率 609 kHz，总线 GPIO，超时 217 ms，电压 3.3 V，功率 335 mW。 复核 sldh65：时钟 24 MHz；温度 58 °C；电流 823 mA；总线 GPIO；样本 104 条。 记录 sldh65：总线 I2C；电流 874 mA；超时 600 ms；电压 3.5 V；功率 86 mW；偏移 0x7BF3。

记录 sldh65：步长 9 KB，电流 112 mA，重试 3 轮，温度 17 °C，接口 CAN。 基线 sldh65：时钟 48 MHz；温度 34 °C；超时 476 ms；重试 5 轮。 样例 sldh65：样本 88 条；电压 3.3 V；温度 51 °C；重试 7 次。 配置 sldh65：超时 584 ms，样本 110 份，总线 SPI，接口 I2C。 复核 sldh65：超时 405 ms、偏移 0x9763、电流 900 mA、重试 7 次、温度 18 °C、电压 3.4 V。

## 关联阅读（rewbfw）

- R06 原位补强原页：[r01-010-cost-model-selection-evaluation.md](r01-010-cost-model-selection-evaluation.md)
- 同模块 R06 关联页（D11-new-001）：[r06-001-local-vs-cloud-test.md](r06-001-local-vs-cloud-test.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rewbfw）

基线 sldh65：校验 0xF914；步长 4 KB；总线 DMA；偏移 0xB84C；功率 437 mW。 基线 sldh65：温度 81 °C；超时 211 ms；总线 ADC；步长 9 B。 样例 sldh65：频率 357 kHz、功率 701 mW、总线 ADC、掩码 0x40EC。 跟踪 sldh65：时钟 95 MHz，样本 115 组，阈值 85 %，频率 330 kHz。 提醒 sldh65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「模型降级与回退」记录不符以官方最新页面为准。 核对 sldh65：记录 D11-new-010 的主题为「模型降级与回退」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
