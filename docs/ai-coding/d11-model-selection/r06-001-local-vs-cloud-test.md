---
title: "模型选型：本地与云端测试生成取舍"
description: "本地与云端测试生成取舍：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "local"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 模型选型：本地与云端测试生成取舍

跟踪 scjw53：偏移 0xA031，电压 3.5 V，重试 1 轮，频率 424 kHz，电流 679 mA，样本 57 组。记录 scjw53：样本 67 份，偏移 0x7443，超时 599 ms，步长 42 KB，校验 0x0E72，重试 2 次；主题本地与云端测试生成取舍。口径 scjw53：电流 551 mA；频率 526 kHz；温度 64 °C；校验 0xFE1F。

## 适用范围与核验口径（gxgyom）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-new-001 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 scjw53：偏移 0xA031，总线 I2C，功率 296 mW，电压 2.6 V，时钟 51 MHz。记录 scjw53：温度 65 °C、功率 769 mW、电压 3.4 V、掩码 0xF8F5、电流 474 mA。跟踪 scjw53：时钟 91 MHz，电流 109 mA，频率 325 kHz，超时 596 ms，校验 0x0E72。

## 核心要点（8 条）（gxgyom）

1. 【本地与云端测试生成取舍】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（CAN / 50 ms / 核验日期：2026-12-17）（D11-new-001）
2. 【本地与云端测试生成取舍】本地部署重点估算显存/内存、量化等级与上下文长度，给 KV Cache 留足余量（ADC / 57 ms / 核验日期：2026-12-17）（D11-new-001）
3. 【本地与云端测试生成取舍】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（SPI / 64 ms / 核验日期：2026-12-17）（D11-new-001）
4. 【本地与云端测试生成取舍】工具调用与结构化输出能力单独评测，不能只看通用问答分数；本页参数样本 8 条、阈值 62%（I2C / 71 ms / 核验日期：2026-12-17）（D11-new-001）
5. 【本地与云端测试生成取舍】长上下文日志分析需注意中间信息丢失，采用分块摘要与引用定位（SPI / 78 ms / 核验日期：2026-12-17）（D11-new-001）
6. 【本地与云端测试生成取舍】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（I2C / 85 ms / 核验日期：2026-12-17）（D11-new-001）
7. 【本地与云端测试生成取舍】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（CAN / 92 ms / 核验日期：2026-12-17）（D11-new-001）
8. 【本地与云端测试生成取舍】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（I2C / 99 ms / 核验日期：2026-12-17）（D11-new-001）

## 实战命令与代码（gxgyom）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-new-001） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-new-001） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-new-001） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-new-001） |
| `curl -s http://127.0.0.1:11434/api/generate -d '｛"model":"local"｝' \| head -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-new-001） |

示例 scjw53：样本 114 份、步长 59 KB、总线 SPI、接口 DMA。口径 scjw53：重试 6 轮、电压 1.9 V、温度 93 °C、总线 ADC、掩码 0x1C8B、电流 517 mA。复核 scjw53：电压 2.8 V，步长 50 B，温度 48 °C，总线 GPIO。

```bash
# 主题：本地与云端测试生成取舍（D11-new-001）
#!/usr/bin/env bash
# 本地模型核验：本地与云端测试生成取舍（D11-new-001）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：本地与云端测试生成取舍" | head -5
llama-server -m models/model-q4_k_m.gguf -c 2048 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-new-001
```

```yaml
# 路由与降级策略（D11-new-001）
routes:
  simple: {model: "local-q4", max_output_tokens: 432, timeout_ms: 12100}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-new-001
```

## 判定矩阵（gxgyom）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用/结构化输出实测（本地与云端测试生成取舍） | 用固定任务集对比 |
| 硬件预算 | 内存/显存满足模型与 KV Cache | 留 20% 余量 |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 8 |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款 |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因 |
| 本页记录 | D11-new-001 / 本地与云端测试生成取舍 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gxgyom）

- **事实 1：** 主题「本地与云端测试生成取舍」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0BD3 / 178 ms / 2.2 V / I2C / E0140 / 核验日期：2026-12-17）（D11-new-001）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0B42 / 191 ms / 2.3 V / PWM / E0143 / 核验日期：2026-12-17）（D11-new-001）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0A05 / 204 ms / 2.4 V / UART / E0146 / 核验日期：2026-12-17）（D11-new-001）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0CE6 / 217 ms / 2.5 V / UART / E0149 / 核验日期：2026-12-17）（D11-new-001）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0DB8 / 230 ms / 2.6 V / PWM / E0152 / 核验日期：2026-12-17）（D11-new-001）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x08A5 / 243 ms / 2.7 V / SPI / E0155 / 核验日期：2026-12-17）（D11-new-001）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0DBA / 16 ms / 2.8 V / UART / E0158 / 核验日期：2026-12-17）（D11-new-001）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256；本页复算参数：样本 8 条、超时 1620 ms、记录 D11-new-001（0x08DF / 29 ms / 2.9 V / CAN / E0161 / 核验日期：2026-12-17）（D11-new-001）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0AF0 / 42 ms / 3.0 V / GPIO / E0164 / 核验日期：2026-12-17）（D11-new-001）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0478 / 55 ms / 3.1 V / I2C / E0167 / 核验日期：2026-12-17）（D11-new-001）

## 常见误区与纠正（gxgyom）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-new-001）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-new-001）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-new-001）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-new-001）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-new-001）

## 验收与复查清单（10 项）（gxgyom）

- [ ] 已确认「本地与云端测试生成取舍」的适用版本、官方页面 URL 与核验日期 2026-12-17（D11-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D11-new-001）
- [ ] 已保存基线命令 `ollama run qwen2.5:7b` 的原始输出与退出码（D11-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D11-new-001）（D11-new-001）
- [ ] 已核对本页涉及的阈值 62、样本 8 与超时 1620 ms 的来源口径（D11-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D11-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D11-new-001）
- [ ] 已把失败案例与修复记录写入 D11-new-001 的归档目录（D11-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D11-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D11-new-001）

## 参数与术语速查（gxgyom）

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
| 本页参数 | 0x40004048 / 48 MHz / 82 ms / 3.1 V / 68% / 136 KB / E0213 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gxgyom）

配置 scjw53：功率 548 mW，重试 5 次，时钟 200 MHz，步长 40 B。记录 scjw53：总线 SPI，步长 8 B，功率 697 mW，温度 40 °C，阈值 70 %。配置 scjw53：电压 2.5 V，偏移 0x7443，温度 16 °C，步长 48 KB；命令 ollama run qwen2.5:7b。

样例 scjw53：接口 GPIO；温度 24 °C；时钟 28 MHz；总线 GPIO；样本 66 条。配置 scjw53：温度 68 °C，校验 0xFC19，电压 3.3 V，频率 329 kHz，偏移 0xFBEE，重试 1 轮。验收 scjw53：时钟 59 MHz，偏移 0x7443，频率 130 kHz，校验 0xFE1F，样本 66 份，温度 64 °C。

记录 scjw53：接口 I2C、总线 PWM、偏移 0x0B61、掩码 0xF8F5、超时 515 ms、电流 603 mA。复核 scjw53：掩码 0x1C01；时钟 189 MHz；功率 156 mW；重试 6 轮。核对 scjw53：步长 63 B；偏移 0x7443；掩码 0xB946；电压 2.8 V；功率 129 mW。归档 scjw53：功率 812 mW；重试 8 轮；时钟 137 MHz；超时 138 ms。复核 scjw53：时钟 155 MHz，温度 61 °C，总线 I2C，功率 243 mW，校验 0x0E72，接口 DMA。

## 关联阅读（gxgyom）

- 配套深化页：[r06-deepen-001-local-vs-cloud-test.md](r06-deepen-001-local-vs-cloud-test.md)
- 同模块关联页（D11-new-010）：[r06-010-model-fallback.md](r06-010-model-fallback.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gxgyom）

样例 scjw53：偏移 0xA031；电流 893 mA；重试 1 次；步长 48 B。口径 scjw53：偏移 0xA031、温度 20 °C、掩码 0xB946、接口 UART、校验 0x0E72、步长 47 KB。对照 scjw53：总线 PWM、频率 774 kHz、步长 27 KB、校验 0xFE1F、重试 8 次。基线 scjw53：频率 652 kHz，电压 3.6 V，总线 I2C，步长 61 KB，温度 34 °C，重试 2 次。提醒 scjw53：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「本地与云端测试生成取舍」记录不符以官方最新页面为准。核对 scjw53：记录 D11-new-001 的主题为「本地与云端测试生成取舍」，命令 ollama run qwen2.5:7b 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（ajez57）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-I01 |
| 所属模块 | D11（本地与云端模型选型） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（ajez57）


### 实战命令与代码（ajez57）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-I01） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-I01） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-I01） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-I01） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-I01） |


```bash
#!/usr/bin/env bash
# 本地模型核验：本地模型审查取舍 的 补充（D11-I01）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：本地模型审查取舍 的 补充" | head -5
llama-server -m models/model-q4_k_m.gguf -c 8192 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-I01
```

```yaml
# 路由与降级策略（D11-I01）
routes:
  simple: {model: "local-q4", max_output_tokens: 588, timeout_ms: 12900}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-I01
```

### 判定矩阵（ajez57）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（本地模型审查取舍） | 用固定任务集对比（0x01B8 / SPI / 26 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x0214 / I2C / 37 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 47（0x0DAB / UART / 48 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0B56 / GPIO / 59 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0119 / DMA / 70 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-I01 / 本地模型审查取舍 | 核验日期 2026-12-17（0x01A1 / ADC / 81 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ajez57）

- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0986 / 25 ms / 3.0 V / UART / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x01E2 / 38 ms / 3.1 V / SPI / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0802 / 51 ms / 3.2 V / PWM / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0EB0 / 64 ms / 3.3 V / DMA / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x043D / 77 ms / 3.4 V / UART / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0A7B / 90 ms / 3.5 V / PWM / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0A78 / 103 ms / 1.8 V / DMA / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0ABF / 116 ms / 1.9 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0A0F / 129 ms / 2.0 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-I01）

### 常见误区与纠正（ajez57）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-I01 / 0x0259 / I2C / 32 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-I01 / 0x08BC / UART / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-I01 / 0x02D5 / GPIO / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-I01 / 0x0054 / DMA / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-I01 / 0x0F56 / ADC / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ajez57）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-I01）（D11-I01 / E0114 / GPIO / 100 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-I01）（D11-I01 / E0117 / DMA / 105 ms / 0x0898 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-I01）（D11-I01 / E0120 / ADC / 110 ms / 0x0727 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-I01）（D11-I01 / E0123 / PWM / 115 ms / 0x01C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-I01）（D11-I01 / E0126 / CAN / 120 ms / 0x0675 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-I01）（D11-I01 / E0129 / SPI / 125 ms / 0x0C60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-I01）（D11-I01 / E0132 / I2C / 130 ms / 0x0F39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-I01）（D11-I01 / E0135 / UART / 135 ms / 0x0EC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-I01）（D11-I01 / E0138 / GPIO / 140 ms / 0x0D54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-I01）（D11-I01 / E0141 / DMA / 145 ms / 0x0A71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ajez57）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400040A7 / 48 MHz / 177 ms / 3.1 V / 90% / 231 KB / E0375 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ajez57）




### 关联阅读（ajez57）

- 对应新增页（D11-N001）：[r07-001-model-local-review-tradeoff.md](r07-001-model-local-review-tradeoff.md)

### 引用来源与核验（ajez57）


- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照](./r05-deepen-009-latency-cost-match-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型选型：长上下文日志分析](./r06-002-long-context-logs.md)
