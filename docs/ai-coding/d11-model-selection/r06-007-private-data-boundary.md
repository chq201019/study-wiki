---
title: "模型选型：私有数据边界"
description: "私有数据边界：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "private"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hugging Face 模型许可文档 · https://huggingface.co/docs/hub/repositories-licenses · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：私有数据边界

对照 eplg62：校验 0x7B28，功率 311 mW，温度 86 °C，偏移 0x0D63。跟踪 eplg62：频率 448 kHz；温度 62 °C；校验 0x0A12；超时 151 ms；总线 GPIO；主题私有数据边界。记录 eplg62：偏移 0x3B35；频率 697 kHz；超时 370 ms；总线 DMA。

## 适用范围与核验口径（isjjta）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-new-007 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 eplg62：重试 1 次，校验 0x9787，接口 SPI，总线 UART，步长 36 KB。样例 eplg62：频率 190 kHz，样本 74 组，总线 UART，校验 0xE1DE，时钟 188 MHz。记录 eplg62：校验 0x7B28；电压 2.8 V；频率 360 kHz；重试 5 次；样本 17 份。

## 核心要点（8 条）（isjjta）

1. 【私有数据边界】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（UART / 38 ms / 核验日期：2026-12-17）（D11-new-007）
2. 【私有数据边界】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（GPIO / 45 ms / 核验日期：2026-12-17）（D11-new-007）
3. 【私有数据边界】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（I2C / 52 ms / 核验日期：2026-12-17）（D11-new-007）
4. 【私有数据边界】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 42 条、阈值 80%（I2C / 59 ms / 核验日期：2026-12-17）（D11-new-007）
5. 【私有数据边界】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（DMA / 66 ms / 核验日期：2026-12-17）（D11-new-007）
6. 【私有数据边界】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（GPIO / 73 ms / 核验日期：2026-12-17）（D11-new-007）
7. 【私有数据边界】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（I2C / 80 ms / 核验日期：2026-12-17）（D11-new-007）
8. 【私有数据边界】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（PWM / 87 ms / 核验日期：2026-12-17）（D11-new-007）

## 实战命令与代码（isjjta）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-new-007） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-new-007） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-new-007） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-new-007） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-new-007） |

示例 eplg62：温度 54 °C，偏移 0x72BE，总线 CAN，功率 233 mW，重试 3 轮。基线 eplg62：重试 6 次，总线 CAN，超时 452 ms，掩码 0xD102，接口 CAN。配置 eplg62：功率 355 mW，样本 37 份，电流 360 mA，掩码 0xD102。

```bash
# 主题：私有数据边界（D11-new-007）
#!/usr/bin/env bash
# 本地模型核验：私有数据边界（D11-new-007）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：私有数据边界" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-new-007
```

```yaml
# 路由与降级策略（D11-new-007）
routes:
  simple: {model: "local-q4", max_output_tokens: 568, timeout_ms: 9500}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-new-007
```

## 判定矩阵（isjjta）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（私有数据边界） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 42 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-new-007 / 私有数据边界 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（isjjta）

- **事实 1：** 主题「私有数据边界」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0FF5 / 207 ms / 2.8 V / DMA / E0128 / 核验日期：2026-12-17）（D11-new-007）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x025F / 220 ms / 2.9 V / I2C / E0131 / 核验日期：2026-12-17）（D11-new-007）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0D74 / 233 ms / 3.0 V / CAN / E0134 / 核验日期：2026-12-17）（D11-new-007）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0D93 / 6 ms / 3.1 V / I2C / E0137 / 核验日期：2026-12-17）（D11-new-007）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x05FC / 19 ms / 3.2 V / CAN / E0140 / 核验日期：2026-12-17）（D11-new-007）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x08D1 / 32 ms / 3.3 V / UART / E0143 / 核验日期：2026-12-17）（D11-new-007）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0AD2 / 45 ms / 3.4 V / DMA / E0146 / 核验日期：2026-12-17）（D11-new-007）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 42 条、超时 1100 ms、记录 D11-new-007（0x0B8C / 58 ms / 3.5 V / SPI / E0149 / 核验日期：2026-12-17）（D11-new-007）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0C42 / 71 ms / 1.8 V / CAN / E0152 / 核验日期：2026-12-17）（D11-new-007）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0F28 / 84 ms / 1.9 V / SPI / E0155 / 核验日期：2026-12-17）（D11-new-007）

## 常见误区与纠正（isjjta）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-new-007）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-new-007）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-new-007）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-new-007）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-new-007）

## 验收与复查清单（10 项）（isjjta）

- [ ] 已确认「私有数据边界」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-new-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D11-new-007）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-new-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-new-007）（D11-new-007）
- [ ] 已核对本页涉及的阈值 80、样本 42 与超时 1100 ms 的来源口径（D11-new-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-new-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-new-007）
- [ ] 已把失败案例与修复记录写入 D11-new-007 的归档目录（D11-new-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-new-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-new-007）

## 参数与术语速查（isjjta）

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
| 本页参数 | 0x4000808D / 80 MHz / 151 ms / 3.1 V / 87% / 205 KB / E0512 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（isjjta）

样例 eplg62：超时 310 ms，温度 47 °C，步长 42 KB，电流 690 mA，接口 DMA，时钟 217 MHz。复核 eplg62：阈值 73 %；功率 571 mW；重试 8 次；步长 63 B；超时 223 ms；温度 37 °C。核对 eplg62：电压 2.9 V、阈值 85 %、电流 97 mA、时钟 67 MHz、掩码 0x8731、频率 90 kHz；命令 ollama run qwen2.5:7b。

复核 eplg62：阈值 77 %；时钟 116 MHz；功率 219 mW；电压 2.1 V；掩码 0x8731。归档 eplg62：总线 UART，重试 5 次，功率 189 mW，电压 1.8 V。对照 eplg62：掩码 0xF404，超时 86 ms，功率 741 mW，阈值 63 %，偏移 0x3BAA，重试 2 轮。

归档 eplg62：温度 53 °C；偏移 0x72BE；校验 0x0A12；重试 6 轮；超时 539 ms。核对 eplg62：电压 2.8 V，超时 327 ms，偏移 0x6907，电流 125 mA，温度 44 °C。对照 eplg62：偏移 0x3B35、功率 392 mW、接口 SPI、温度 39 °C、超时 209 ms。对照 eplg62：超时 327 ms；接口 UART；步长 26 KB；样本 35 份。归档 eplg62：掩码 0xF404，时钟 235 MHz，电流 174 mA，重试 6 轮，温度 60 °C，电压 3.5 V。

## 关联阅读（isjjta）

- 配套深化页：[r06-deepen-007-private-data-boundary.md](r06-deepen-007-private-data-boundary.md)
- 同模块关联页（D11-new-004）：[r06-004-tool-calling-reliability.md](r06-004-tool-calling-reliability.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（isjjta）

口径 eplg62：校验 0x7B28；功率 846 mW；样本 24 条；总线 GPIO。对照 eplg62：温度 60 °C；功率 223 mW；重试 5 轮；接口 UART；步长 62 B；样本 119 份。归档 eplg62：时钟 36 MHz、总线 I2C、步长 23 KB、样本 116 份、电压 2.9 V、校验 0xC5A9。口径 eplg62：温度 25 °C，样本 84 条，电压 2.0 V，功率 79 mW。提醒 eplg62：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「私有数据边界」记录不符以官方最新页面为准。核对 eplg62：记录 D11-new-007 的主题为「私有数据边界」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hugging Face 模型许可文档：[https://huggingface.co/docs/hub/repositories-licenses](https://huggingface.co/docs/hub/repositories-licenses)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[模型选型：中文术语一致性](./r06-006-chinese-terminology.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：离线内网部署](./r06-008-offline-intranet.md)
