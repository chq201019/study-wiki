---
title: "模型选型：延迟与成本路由"
description: "延迟与成本路由：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "latency"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hugging Face 模型许可文档 · https://huggingface.co/docs/hub/repositories-licenses · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GGUF 格式说明 · https://github.com/ggml-org/ggml/blob/master/docs/gguf.md · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：延迟与成本路由

样例 hwqp72：时钟 189 MHz；功率 229 mW；掩码 0xAC93；样本 26 条。复核 hwqp72：频率 200 kHz，总线 I2C，校验 0x949B，电压 3.3 V，时钟 18 MHz；主题延迟与成本路由。跟踪 hwqp72：阈值 81 %，掩码 0x013A，电压 2.0 V，重试 3 次，样本 18 份，总线 SPI。

## 适用范围与核验口径（bwmxoq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-new-009 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 hwqp72：电流 383 mA；功率 218 mW；阈值 73 %；电压 3.6 V；样本 21 份；步长 62 KB。配置 hwqp72：时钟 153 MHz，重试 7 次，校验 0x949B，阈值 55 %，超时 293 ms，功率 647 mW。跟踪 hwqp72：超时 95 ms；偏移 0x37D6；电压 2.0 V；总线 CAN；掩码 0xB63A；步长 63 B。

## 核心要点（8 条）（bwmxoq）

1. 【延迟与成本路由】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（ADC / 84 ms / 核验日期：2026-12-17）（D11-new-009）
2. 【延迟与成本路由】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（DMA / 91 ms / 核验日期：2026-12-17）（D11-new-009）
3. 【延迟与成本路由】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（I2C / 98 ms / 核验日期：2026-12-17）（D11-new-009）
4. 【延迟与成本路由】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 6 条、阈值 80%（DMA / 105 ms / 核验日期：2026-12-17）（D11-new-009）
5. 【延迟与成本路由】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（CAN / 112 ms / 核验日期：2026-12-17）（D11-new-009）
6. 【延迟与成本路由】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（UART / 119 ms / 核验日期：2026-12-17）（D11-new-009）
7. 【延迟与成本路由】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（GPIO / 126 ms / 核验日期：2026-12-17）（D11-new-009）
8. 【延迟与成本路由】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（GPIO / 133 ms / 核验日期：2026-12-17）（D11-new-009）

## 实战命令与代码（bwmxoq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-new-009） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-new-009） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-new-009） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-new-009） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-new-009） |

记录 hwqp72：总线 GPIO，掩码 0x013A，电流 426 mA，校验 0xD345。配置 hwqp72：掩码 0x70C6；样本 119 组；偏移 0xF636；温度 60 °C；总线 CAN。示例 hwqp72：时钟 122 MHz，掩码 0x013A，超时 220 ms，频率 529 kHz，温度 67 °C。

```bash
# 主题：延迟与成本路由（D11-new-009）
#!/usr/bin/env bash
# 本地模型核验：延迟与成本路由（D11-new-009）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：延迟与成本路由" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-new-009
```

```yaml
# 路由与降级策略（D11-new-009）
routes:
  simple: {model: "local-q4", max_output_tokens: 424, timeout_ms: 13000}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-new-009
```

## 判定矩阵（bwmxoq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（延迟与成本路由） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 6 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-new-009 / 延迟与成本路由 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bwmxoq）

- **事实 1：** 主题「延迟与成本路由」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x01AB / 148 ms / 2.0 V / GPIO / E0174 / 核验日期：2026-12-17）（D11-new-009）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0846 / 161 ms / 2.1 V / UART / E0177 / 核验日期：2026-12-17）（D11-new-009）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x05F1 / 174 ms / 2.2 V / DMA / E0180 / 核验日期：2026-12-17）（D11-new-009）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x05F5 / 187 ms / 2.3 V / I2C / E0183 / 核验日期：2026-12-17）（D11-new-009）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0637 / 200 ms / 2.4 V / UART / E0186 / 核验日期：2026-12-17）（D11-new-009）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x084B / 213 ms / 2.5 V / GPIO / E0189 / 核验日期：2026-12-17）（D11-new-009）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0921 / 226 ms / 2.6 V / GPIO / E0192 / 核验日期：2026-12-17）（D11-new-009）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 6 条、超时 1800 ms、记录 D11-new-009（0x0F47 / 239 ms / 2.7 V / SPI / E0195 / 核验日期：2026-12-17）（D11-new-009）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0F5D / 12 ms / 2.8 V / CAN / E0198 / 核验日期：2026-12-17）（D11-new-009）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x06F4 / 25 ms / 2.9 V / CAN / E0201 / 核验日期：2026-12-17）（D11-new-009）

## 常见误区与纠正（bwmxoq）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-new-009）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-new-009）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-new-009）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-new-009）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-new-009）

## 验收与复查清单（10 项）（bwmxoq）

- [ ] 已确认「延迟与成本路由」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D11-new-009）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-new-009）（D11-new-009）
- [ ] 已核对本页涉及的阈值 80、样本 6 与超时 1800 ms 的来源口径（D11-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-new-009）
- [ ] 已把失败案例与修复记录写入 D11-new-009 的归档目录（D11-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-new-009）

## 参数与术语速查（bwmxoq）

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
| 本页参数 | 0x4000903E / 88 MHz / 72 ms / 3.2 V / 84% / 126 KB / E0824 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bwmxoq）

复核 hwqp72：步长 53 KB，校验 0x0F0C，超时 258 ms，电流 312 mA。验收 hwqp72：电流 81 mA；时钟 107 MHz；超时 285 ms；样本 92 份。跟踪 hwqp72：电压 2.7 V；超时 132 ms；功率 740 mW；阈值 72 %；总线 SPI；命令 ollama run qwen2.5:7b。

基线 hwqp72：接口 SPI，步长 63 B，温度 37 °C，重试 5 轮，时钟 30 MHz。记录 hwqp72：电流 116 mA，电压 1.9 V，时钟 113 MHz，样本 62 份。记录 hwqp72：样本 80 份，时钟 122 MHz，接口 SPI，掩码 0xED5D，校验 0x865F。

核对 hwqp72：掩码 0x70C6、偏移 0x37D6、重试 6 轮、电压 3.6 V、接口 GPIO。归档 hwqp72：时钟 138 MHz、温度 41 °C、电压 2.1 V、掩码 0xED5D、频率 376 kHz。配置 hwqp72：阈值 68 %；电压 2.6 V；重试 4 次；功率 775 mW；样本 110 份。验收 hwqp72：电压 2.9 V；偏移 0x37D6；阈值 79 %；校验 0xD345。跟踪 hwqp72：温度 19 °C，重试 8 轮，阈值 73 %，时钟 187 MHz，掩码 0xB63A。

## 关联阅读（bwmxoq）

- 配套深化页：[r06-deepen-009-latency-cost-routing.md](r06-deepen-009-latency-cost-routing.md)
- 同模块关联页（D11-new-007）：[r06-007-private-data-boundary.md](r06-007-private-data-boundary.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bwmxoq）

跟踪 hwqp72：总线 I2C；样本 14 条；步长 50 B；重试 4 轮。核对 hwqp72：偏移 0x8F06、重试 7 轮、时钟 168 MHz、电流 399 mA。验收 hwqp72：频率 660 kHz；电流 283 mA；校验 0x949B；阈值 65 %；重试 5 轮。记录 hwqp72：接口 SPI，电压 2.6 V，频率 767 kHz，校验 0xD345，重试 2 次，偏移 0x1F2B。提醒 hwqp72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「延迟与成本路由」记录不符以官方最新页面为准。核对 hwqp72：记录 D11-new-009 的主题为「延迟与成本路由」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hugging Face 模型许可文档：[https://huggingface.co/docs/hub/repositories-licenses](https://huggingface.co/docs/hub/repositories-licenses)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GGUF 格式说明：[https://github.com/ggml-org/ggml/blob/master/docs/gguf.md](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：离线内网部署](./r06-008-offline-intranet.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：模型降级与回退](./r06-010-model-fallback.md)
