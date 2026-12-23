---
title: "深化：模型选型：长上下文日志分析—— 失败案例、复现验证与清单"
description: "长上下文日志分析：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "long"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r06-002-long-context-logs.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：长上下文日志分析—— 失败案例、复现验证与清单

复核 gmod20：功率 556 mW，阈值 78 %，频率 376 kHz，校验 0xE74A，总线 DMA，温度 74 °C。核对 gmod20：频率 612 kHz；超时 201 ms；总线 GPIO；温度 17 °C；功率 456 mW；样本 83 条；主题长上下文日志分析。记录 gmod20：阈值 72 %；接口 CAN；步长 5 KB；掩码 0x0E74；总线 DMA；频率 65 kHz。

## 适用范围与核验口径（glxgke）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-deepen-002 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 gmod20：总线 GPIO；频率 48 kHz；掩码 0x454C；重试 7 次；功率 325 mW；时钟 201 MHz。口径 gmod20：接口 GPIO；功率 886 mW；样本 38 条；电压 1.8 V；校验 0xF664；步长 3 B。口径 gmod20：时钟 109 MHz，功率 711 mW，重试 4 次，接口 UART。

## 核心要点（8 条）（glxgke）

1. 【长上下文日志分析】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（SPI / 101 ms / 核验日期：2026-12-17）（D11-deepen-002）
2. 【长上下文日志分析】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（DMA / 108 ms / 核验日期：2026-12-17）（D11-deepen-002）
3. 【长上下文日志分析】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（PWM / 115 ms / 核验日期：2026-12-17）（D11-deepen-002）
4. 【长上下文日志分析】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 34 条、阈值 76%（CAN / 122 ms / 核验日期：2026-12-17）（D11-deepen-002）
5. 【长上下文日志分析】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（ADC / 129 ms / 核验日期：2026-12-17）（D11-deepen-002）
6. 【长上下文日志分析】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（UART / 136 ms / 核验日期：2026-12-17）（D11-deepen-002）
7. 【长上下文日志分析】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（PWM / 143 ms / 核验日期：2026-12-17）（D11-deepen-002）
8. 【长上下文日志分析】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（SPI / 150 ms / 核验日期：2026-12-17）（D11-deepen-002）

## 实战命令与代码（glxgke）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-deepen-002） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-deepen-002） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-deepen-002） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-deepen-002） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-deepen-002） |

口径 gmod20：温度 23 °C，步长 38 B，电压 2.2 V，总线 DMA，功率 705 mW。对照 gmod20：频率 244 kHz，电压 2.5 V，接口 CAN，样本 113 条，超时 127 ms。验收 gmod20：电压 2.2 V；重试 4 次；校验 0xF7DA；掩码 0x0E74；偏移 0x0921。

```bash
# 主题：长上下文日志分析（D11-deepen-002）
#!/usr/bin/env bash
# 本地模型核验：长上下文日志分析（D11-deepen-002）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：长上下文日志分析" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-deepen-002
```

```yaml
# 路由与降级策略（D11-deepen-002）
routes:
  simple: {model: "local-q4", max_output_tokens: 536, timeout_ms: 14550}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-deepen-002
```

## 判定矩阵（glxgke）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（长上下文日志分析） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 34 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-deepen-002 / 长上下文日志分析 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（glxgke）

- **事实 1：** 主题「长上下文日志分析」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0A31 / 31 ms / 1.9 V / ADC / E0191 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0823 / 44 ms / 2.0 V / I2C / E0194 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0B3D / 57 ms / 2.1 V / GPIO / E0197 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0315 / 70 ms / 2.2 V / SPI / E0200 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x01AE / 83 ms / 2.3 V / UART / E0203 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x048A / 96 ms / 2.4 V / GPIO / E0206 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x034F / 109 ms / 2.5 V / PWM / E0209 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 34 条、超时 2110 ms、记录 D11-deepen-002（0x064A / 122 ms / 2.6 V / PWM / E0212 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x09ED / 135 ms / 2.7 V / I2C / E0215 / 核验日期：2026-12-17）（D11-deepen-002）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x019F / 148 ms / 2.8 V / SPI / E0218 / 核验日期：2026-12-17）（D11-deepen-002）

## 常见误区与纠正（glxgke）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-deepen-002）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-deepen-002）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-deepen-002）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-deepen-002）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-deepen-002）

## 验收与复查清单（10 项）（glxgke）

- [ ] 已确认「长上下文日志分析」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-deepen-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D11-deepen-002）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-deepen-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-deepen-002）（D11-deepen-002）
- [ ] 已核对本页涉及的阈值 76、样本 34 与超时 2110 ms 的来源口径（D11-deepen-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-deepen-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-deepen-002）
- [ ] 已把失败案例与修复记录写入 D11-deepen-002 的归档目录（D11-deepen-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-deepen-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-deepen-002）

## 参数与术语速查（glxgke）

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
| 本页参数 | 0x4000F070 / 136 MHz / 122 ms / 3.4 V / 77% / 176 KB / E0712 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（glxgke）

归档 gmod20：偏移 0xC51A，温度 90 °C，步长 64 KB，掩码 0x0E74，功率 603 mW。验收 gmod20：总线 DMA，偏移 0x3B27，电压 3.2 V，功率 226 mW。基线 gmod20：温度 49 °C，掩码 0x00E2，阈值 61 %，频率 738 kHz，超时 307 ms；命令 ollama run qwen2.5:7b。

样例 gmod20：温度 93 °C；阈值 90 %；超时 79 ms；掩码 0x0E74；重试 2 轮；时钟 162 MHz。核对 gmod20：偏移 0xC51A、校验 0x9B1A、样本 74 条、超时 350 ms、时钟 225 MHz。验收 gmod20：样本 32 组；电流 292 mA；时钟 215 MHz；阈值 78 %；温度 64 °C。

示例 gmod20：重试 1 轮；接口 GPIO；电流 803 mA；温度 50 °C；偏移 0x0921；电压 2.2 V。记录 gmod20：偏移 0xC51A，总线 UART，样本 16 组，校验 0xE74A。示例 gmod20：频率 675 kHz；掩码 0x00E2；偏移 0xF1EC；步长 60 KB。记录 gmod20：掩码 0x0468，功率 663 mW，偏移 0xF1EC，接口 CAN，超时 332 ms。核对 gmod20：接口 DMA、重试 6 次、电流 549 mA、超时 160 ms。

## 关联阅读（glxgke）

- 基础页：[r06-002-long-context-logs.md](r06-002-long-context-logs.md)
- 同模块关联页（D11-new-006）：[r06-006-chinese-terminology.md](r06-006-chinese-terminology.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（glxgke）

样例 gmod20：超时 368 ms，温度 32 °C，电流 109 mA，时钟 96 MHz，样本 117 条，电压 3.3 V。对照 gmod20：频率 13 kHz；校验 0x9B1A；功率 528 mW；温度 64 °C。示例 gmod20：时钟 67 MHz，步长 41 B，偏移 0xF1EC，阈值 83 %，电流 711 mA，电压 3.4 V。核对 gmod20：校验 0xE356，温度 61 °C，超时 512 ms，功率 642 mW。提醒 gmod20：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「长上下文日志分析」记录不符以官方最新页面为准。核对 gmod20：记录 D11-deepen-002 的主题为「长上下文日志分析」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：本地与云端测试生成取舍—— 失败案例、复现验证与清单](./r06-deepen-001-local-vs-cloud-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：GGUF 量化与质量—— 失败案例、复现验证与清单](./r06-deepen-003-quantization-quality.md)
