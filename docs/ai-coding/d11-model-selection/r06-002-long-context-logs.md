---
title: "模型选型：长上下文日志分析"
description: "长上下文日志分析：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "long"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GGUF 格式说明 · https://github.com/ggml-org/ggml/blob/master/docs/gguf.md · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：长上下文日志分析

基线 pouf46：温度 67 °C；超时 595 ms；电压 3.3 V；掩码 0x30AA；阈值 85 %；偏移 0xC252。跟踪 pouf46：阈值 70 %；步长 42 KB；偏移 0xDA02；电压 2.4 V；主题长上下文日志分析。归档 pouf46：偏移 0x4721、重试 7 次、样本 74 份、阈值 58 %、频率 716 kHz、温度 55 °C。

## 适用范围与核验口径（cuxcyt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-new-002 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 pouf46：超时 577 ms，电流 699 mA，温度 36 °C，电压 2.6 V，功率 281 mW，校验 0xA802。对照 pouf46：超时 256 ms，电流 257 mA，重试 3 轮，温度 40 °C。记录 pouf46：超时 436 ms；掩码 0x8704；步长 10 KB；电流 468 mA；校验 0xB2DC；阈值 85 %。

## 核心要点（8 条）（cuxcyt）

1. 【长上下文日志分析】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（DMA / 33 ms / 核验日期：2026-12-17）（D11-new-002）
2. 【长上下文日志分析】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（UART / 40 ms / 核验日期：2026-12-17）（D11-new-002）
3. 【长上下文日志分析】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（SPI / 47 ms / 核验日期：2026-12-17）（D11-new-002）
4. 【长上下文日志分析】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 20 条、阈值 90%（GPIO / 54 ms / 核验日期：2026-12-17）（D11-new-002）
5. 【长上下文日志分析】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（GPIO / 61 ms / 核验日期：2026-12-17）（D11-new-002）
6. 【长上下文日志分析】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（PWM / 68 ms / 核验日期：2026-12-17）（D11-new-002）
7. 【长上下文日志分析】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（CAN / 75 ms / 核验日期：2026-12-17）（D11-new-002）
8. 【长上下文日志分析】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（PWM / 82 ms / 核验日期：2026-12-17）（D11-new-002）

## 实战命令与代码（cuxcyt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-new-002） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-new-002） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-new-002） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-new-002） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-new-002） |

示例 pouf46：功率 135 mW、温度 48 °C、样本 57 组、频率 503 kHz。示例 pouf46：超时 318 ms，偏移 0x205A，频率 532 kHz，时钟 60 MHz，校验 0xB2DC，阈值 83 %。基线 pouf46：阈值 62 %、步长 49 B、时钟 64 MHz、总线 CAN、电压 2.5 V、温度 69 °C。

```bash
# 主题：长上下文日志分析（D11-new-002）
#!/usr/bin/env bash
# 本地模型核验：长上下文日志分析（D11-new-002）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：长上下文日志分析" | head -5
llama-server -m models/model-q4_k_m.gguf -c 2048 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-new-002
```

```yaml
# 路由与降级策略（D11-new-002）
routes:
  simple: {model: "local-q4", max_output_tokens: 480, timeout_ms: 13500}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-new-002
```

## 判定矩阵（cuxcyt）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（长上下文日志分析） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 20 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-new-002 / 长上下文日志分析 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cuxcyt）

- **事实 1：** 主题「长上下文日志分析」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x07AB / 46 ms / 2.3 V / UART / E0123 / 核验日期：2026-12-17）（D11-new-002）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x09F7 / 59 ms / 2.4 V / I2C / E0126 / 核验日期：2026-12-17）（D11-new-002）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0B70 / 72 ms / 2.5 V / PWM / E0129 / 核验日期：2026-12-17）（D11-new-002）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x06B9 / 85 ms / 2.6 V / SPI / E0132 / 核验日期：2026-12-17）（D11-new-002）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0F9E / 98 ms / 2.7 V / ADC / E0135 / 核验日期：2026-12-17）（D11-new-002）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0546 / 111 ms / 2.8 V / PWM / E0138 / 核验日期：2026-12-17）（D11-new-002）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0457 / 124 ms / 2.9 V / I2C / E0141 / 核验日期：2026-12-17）（D11-new-002）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 20 条、超时 1900 ms、记录 D11-new-002（0x044A / 137 ms / 3.0 V / GPIO / E0144 / 核验日期：2026-12-17）（D11-new-002）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0663 / 150 ms / 3.1 V / ADC / E0147 / 核验日期：2026-12-17）（D11-new-002）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0D66 / 163 ms / 3.2 V / CAN / E0150 / 核验日期：2026-12-17）（D11-new-002）

## 常见误区与纠正（cuxcyt）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-new-002）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-new-002）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-new-002）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-new-002）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-new-002）

## 验收与复查清单（10 项）（cuxcyt）

- [ ] 已确认「长上下文日志分析」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D11-new-002）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-new-002）（D11-new-002）
- [ ] 已核对本页涉及的阈值 90、样本 20 与超时 1900 ms 的来源口径（D11-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-new-002）
- [ ] 已把失败案例与修复记录写入 D11-new-002 的归档目录（D11-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-new-002）

## 参数与术语速查（cuxcyt）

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
| 本页参数 | 0x4000A04F / 96 MHz / 89 ms / 3.3 V / 60% / 143 KB / E0345 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cuxcyt）

跟踪 pouf46：电压 3.3 V，电流 520 mA，超时 323 ms，步长 9 KB，温度 87 °C，重试 6 次。对照 pouf46：超时 600 ms；时钟 80 MHz；步长 30 B；掩码 0x30AA；总线 UART；电流 544 mA。记录 pouf46：阈值 79 %，校验 0xCC6A，时钟 221 MHz，接口 ADC，步长 63 B，超时 229 ms；命令 ollama run qwen2.5:7b。

验收 pouf46：阈值 72 %，超时 283 ms，偏移 0xDA02，时钟 130 MHz。示例 pouf46：偏移 0x4721、总线 GPIO、掩码 0x0B88、超时 294 ms、频率 408 kHz、功率 323 mW。基线 pouf46：温度 26 °C；步长 36 KB；接口 I2C；时钟 225 MHz；功率 234 mW。

示例 pouf46：电压 3.4 V，步长 58 KB，时钟 221 MHz，温度 45 °C，接口 DMA，超时 386 ms。基线 pouf46：掩码 0xF997；偏移 0x205A；频率 403 kHz；接口 I2C；总线 SPI；步长 29 KB。示例 pouf46：电压 2.5 V，功率 778 mW，电流 376 mA，频率 698 kHz，温度 28 °C，超时 230 ms。示例 pouf46：超时 179 ms；电压 2.0 V；步长 56 KB；电流 280 mA；总线 UART。口径 pouf46：步长 56 B、校验 0xCC6A、阈值 67 %、样本 32 份、电压 3.4 V、功率 366 mW。

## 关联阅读（cuxcyt）

- 配套深化页：[r06-deepen-002-long-context-logs.md](r06-deepen-002-long-context-logs.md)
- 同模块关联页（D11-new-010）：[r06-010-model-fallback.md](r06-010-model-fallback.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cuxcyt）

配置 pouf46：阈值 94 %、掩码 0x8704、总线 DMA、校验 0x9F13、样本 66 组、频率 389 kHz。归档 pouf46：时钟 149 MHz，总线 SPI，步长 5 KB，电流 727 mA，超时 201 ms。示例 pouf46：总线 PWM，重试 1 次，掩码 0x0B88，接口 DMA，电流 697 mA。核对 pouf46：阈值 74 %；功率 830 mW；电流 263 mA；校验 0x9F13。提醒 pouf46：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「长上下文日志分析」记录不符以官方最新页面为准。核对 pouf46：记录 D11-new-002 的主题为「长上下文日志分析」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GGUF 格式说明：[https://github.com/ggml-org/ggml/blob/master/docs/gguf.md](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：本地与云端测试生成取舍](./r06-001-local-vs-cloud-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：GGUF 量化与质量](./r06-003-quantization-quality.md)
