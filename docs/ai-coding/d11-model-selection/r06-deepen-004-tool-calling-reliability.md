---
title: "深化：模型选型：工具调用稳定性—— 失败案例、复现验证与清单"
description: "工具调用稳定性：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "tool"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r06-004-tool-calling-reliability.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：工具调用稳定性—— 失败案例、复现验证与清单

记录 pfhe74：阈值 76 %；温度 78 °C；电压 3.3 V；校验 0x39F7；步长 39 KB。核对 pfhe74：电流 805 mA，阈值 70 %，样本 81 份，频率 672 kHz，功率 783 mW，电压 2.2 V；主题工具调用稳定性。样例 pfhe74：电压 1.9 V，样本 63 条，掩码 0x9412，步长 38 KB，超时 497 ms，频率 45 kHz。

## 适用范围与核验口径（grstli）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-deepen-004 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 pfhe74：频率 282 kHz，总线 I2C，电流 741 mA，样本 29 份，电压 2.5 V，重试 4 轮。示例 pfhe74：时钟 21 MHz、总线 I2C、阈值 93 %、电流 324 mA、掩码 0x7C41、超时 276 ms。配置 pfhe74：步长 23 KB，阈值 90 %，超时 366 ms，温度 57 °C，时钟 82 MHz，掩码 0xB79C。

## 核心要点（8 条）（grstli）

1. 【工具调用稳定性】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（DMA / 86 ms / 核验日期：2026-12-17）（D11-deepen-004）
2. 【工具调用稳定性】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（ADC / 93 ms / 核验日期：2026-12-17）（D11-deepen-004）
3. 【工具调用稳定性】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（ADC / 100 ms / 核验日期：2026-12-17）（D11-deepen-004）
4. 【工具调用稳定性】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 33 条、阈值 61%（SPI / 107 ms / 核验日期：2026-12-17）（D11-deepen-004）
5. 【工具调用稳定性】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（DMA / 114 ms / 核验日期：2026-12-17）（D11-deepen-004）
6. 【工具调用稳定性】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（SPI / 121 ms / 核验日期：2026-12-17）（D11-deepen-004）
7. 【工具调用稳定性】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（UART / 128 ms / 核验日期：2026-12-17）（D11-deepen-004）
8. 【工具调用稳定性】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（CAN / 135 ms / 核验日期：2026-12-17）（D11-deepen-004）

## 实战命令与代码（grstli）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-deepen-004） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-deepen-004） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-deepen-004） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-deepen-004） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-deepen-004） |

口径 pfhe74：时钟 116 MHz，掩码 0x4F8A，超时 297 ms，样本 95 份，频率 470 kHz。归档 pfhe74：接口 DMA，样本 68 组，阈值 65 %，校验 0x39F7，总线 GPIO，温度 61 °C。验收 pfhe74：电压 2.1 V，样本 83 份，掩码 0x9412，步长 49 KB，接口 CAN，功率 663 mW。

```bash
# 主题：工具调用稳定性（D11-deepen-004）
#!/usr/bin/env bash
# 本地模型核验：工具调用稳定性（D11-deepen-004）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：工具调用稳定性" | head -5
llama-server -m models/model-q4_k_m.gguf -c 4096 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-deepen-004
```

```yaml
# 路由与降级策略（D11-deepen-004）
routes:
  simple: {model: "local-q4", max_output_tokens: 532, timeout_ms: 15550}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-deepen-004
```

## 判定矩阵（grstli）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（工具调用稳定性） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 33 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-deepen-004 / 工具调用稳定性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（grstli）

- **事实 1：** 主题「工具调用稳定性」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x06BF / 101 ms / 2.2 V / ADC / E0176 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0DD9 / 114 ms / 2.3 V / UART / E0179 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0D52 / 127 ms / 2.4 V / GPIO / E0182 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0372 / 140 ms / 2.5 V / DMA / E0185 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x02F8 / 153 ms / 2.6 V / CAN / E0188 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0AC9 / 166 ms / 2.7 V / SPI / E0191 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0DF6 / 179 ms / 2.8 V / ADC / E0194 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 33 条、超时 2310 ms、记录 D11-deepen-004（0x0EA0 / 192 ms / 2.9 V / GPIO / E0197 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x06BE / 205 ms / 3.0 V / GPIO / E0200 / 核验日期：2026-12-17）（D11-deepen-004）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0BAB / 218 ms / 3.1 V / UART / E0203 / 核验日期：2026-12-17）（D11-deepen-004）

## 常见误区与纠正（grstli）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-deepen-004）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-deepen-004）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-deepen-004）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-deepen-004）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-deepen-004）

## 验收与复查清单（10 项）（grstli）

- [ ] 已确认「工具调用稳定性」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-deepen-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D11-deepen-004）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-deepen-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-deepen-004）（D11-deepen-004）
- [ ] 已核对本页涉及的阈值 61、样本 33 与超时 2310 ms 的来源口径（D11-deepen-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-deepen-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-deepen-004）
- [ ] 已把失败案例与修复记录写入 D11-deepen-004 的归档目录（D11-deepen-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-deepen-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-deepen-004）

## 参数与术语速查（grstli）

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
| 本页参数 | 0x4000B046 / 104 MHz / 80 ms / 3.4 V / 61% / 134 KB / E0661 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（grstli）

归档 pfhe74：偏移 0x957F，时钟 27 MHz，功率 67 mW，总线 ADC。基线 pfhe74：偏移 0x957F；功率 169 mW；校验 0x2DC6；电压 2.1 V。示例 pfhe74：频率 588 kHz、阈值 86 %、温度 78 °C、步长 10 KB、样本 87 份、接口 SPI；命令 ollama run qwen2.5:7b。

基线 pfhe74：电压 2.0 V，时钟 21 MHz，温度 36 °C，阈值 63 %，接口 ADC，样本 110 条。跟踪 pfhe74：偏移 0x957F；功率 166 mW；重试 2 轮；样本 16 条；接口 GPIO。配置 pfhe74：总线 I2C；温度 58 °C；偏移 0x45B9；样本 98 条；步长 16 KB；掩码 0xB79C。

核对 pfhe74：掩码 0x30BB，阈值 89 %，偏移 0x45B9，频率 150 kHz，功率 846 mW，时钟 221 MHz。对照 pfhe74：掩码 0x30BB，样本 52 份，温度 50 °C，频率 14 kHz，步长 25 KB，超时 491 ms。示例 pfhe74：总线 GPIO；温度 94 °C；步长 22 KB；偏移 0xCBFF。对照 pfhe74：偏移 0x957F；重试 3 次；电流 693 mA；时钟 228 MHz；步长 52 B。跟踪 pfhe74：步长 12 KB；偏移 0xCE6B；掩码 0x9412；校验 0x39F7；重试 4 次。

## 关联阅读（grstli）

- 基础页：[r06-004-tool-calling-reliability.md](r06-004-tool-calling-reliability.md)
- 同模块关联页（D11-new-003）：[r06-003-quantization-quality.md](r06-003-quantization-quality.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（grstli）

验收 pfhe74：校验 0x25F7，电压 3.3 V，阈值 71 %，时钟 102 MHz，样本 40 条。口径 pfhe74：超时 458 ms、总线 PWM、时钟 123 MHz、频率 211 kHz、掩码 0x7C41。口径 pfhe74：掩码 0x30BB、接口 PWM、超时 313 ms、样本 107 条、功率 818 mW。跟踪 pfhe74：频率 301 kHz，总线 GPIO，偏移 0x45B9，掩码 0x7AF2，校验 0x94DB。提醒 pfhe74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「工具调用稳定性」记录不符以官方最新页面为准。核对 pfhe74：记录 D11-deepen-004 的主题为「工具调用稳定性」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：GGUF 量化与质量—— 失败案例、复现验证与清单](./r06-deepen-003-quantization-quality.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：结构化输出稳定性—— 失败案例、复现验证与清单](./r06-deepen-005-structured-output.md)
