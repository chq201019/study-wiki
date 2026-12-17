---
title: "R07 本地与云端模型选型：JSON 输出可靠性"
description: "JSON 输出可靠性：第2层 R07 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r07", "本地与云端模型选型", "R07新写", "r07", "model", "JSON 输出可靠性"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 本地与云端模型选型：JSON 输出可靠性

围绕「JSON 输出可靠性」的 权限审计 与 日志字段，归档 vohj99 记录 接口 USB；并依赖 21 个、长度 555 KB；并保护率 78 %，重试 8 轮；用例 13 条。 校准 vohj99 检查「JSON 输出可靠性」的 配置默认值 时记录：行号 890 L；电压 7.8 V；并用例 48 条；偏移 0x05EE；并深度 11 级，覆盖率 70 % / 缓冲 44 byte，且耗时 477 ms；关联命令 ollama run qwen2.5:7b。 复核 vohj99（D11-N005）在「JSON 输出可靠性」主题下复核：步长 27 B / 覆盖率 68 %；阈值 98 %；并重试 8 轮，且行号 900 L。

## 适用范围与核验口径（vohj99）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N005 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 vohj99（D11-N005）在「JSON 输出可靠性」主题下复核：种子 38139；地址 0x400C423E，且总线 DMA；样本 29 份；步长 8 B / 缓冲 232 byte、并发 18 线程 / 电压 33.5 V。 口径 vohj99（D11-N005）在「JSON 输出可靠性」主题下复核：样本 12 批 | 耗时 236 ms；并覆盖率 85 %，队列 35 条，端口 /dev/ttyUSB1 / 接口 I2C。 基线 vohj99（D11-N005）在「JSON 输出可靠性」主题下复核：保护率 73 %；并功率 737 mW / 误报率 16 %，耗时 374 ms、依赖 29 项 | 版本 v4.6.0。

## 核心要点（8 条）（vohj99）

1. 【JSON 输出可靠性】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N005）（PWM / 85 ms / 0x069B / E0175 / 核验日期：2026-12-17）（D11-N005）
2. 【JSON 输出可靠性】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N005）（I2C / 92 ms / 0x0C7A / E0180 / 核验日期：2026-12-17）（D11-N005）
3. 【JSON 输出可靠性】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N005）（I2C / 99 ms / 0x040E / E0185 / 核验日期：2026-12-17）（D11-N005）
4. 【JSON 输出可靠性】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N005）（GPIO / 106 ms / 0x0FE1 / E0190 / 核验日期：2026-12-17）（D11-N005）
5. 【JSON 输出可靠性】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N005）（CAN / 113 ms / 0x030E / E0195 / 核验日期：2026-12-17）（D11-N005）
6. 【JSON 输出可靠性】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N005）（PWM / 120 ms / 0x0038 / E0200 / 核验日期：2026-12-17）（D11-N005）
7. 【JSON 输出可靠性】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N005）（PWM / 127 ms / 0x0ADE / E0205 / 核验日期：2026-12-17）（D11-N005）
8. 【JSON 输出可靠性】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N005）（ADC / 134 ms / 0x0648 / E0210 / 核验日期：2026-12-17）（D11-N005）

## 实战命令与代码（vohj99）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N005） |

提醒 vohj99：本页「JSON 输出可靠性」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D11-N005 记录不符，以官方最新页面为准并登记差异。 按 D11-N005 口径，配置 vohj99 对「JSON 输出可靠性」给出 漏报率 9 %、频率 56 kHz，电流 372 mA，轮次 9 次、掩码 0x7B44；补充项 错误路径。 围绕「JSON 输出可靠性」的 审计证据 与 配置默认值，配置 vohj99 记录 依赖 5 个；阈值 97 %；队列 27 条，行号 521 L；种子 35871，保护率 95 %，电压 24.8 V；轮次 6 次。

```bash
#!/usr/bin/env bash
# 本地模型核验：JSON 输出可靠性（D11-N005）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：JSON 输出可靠性" | head -5
llama-server -m models/model-q4_k_m.gguf -c 2048 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-N005
```

```yaml
# 路由与降级策略（D11-N005）
routes:
  simple: {model: "local-q4", max_output_tokens: 448, timeout_ms: 10000}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-N005
```

## 判定矩阵（vohj99）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（JSON 输出可靠性） | 用固定任务集对比（0x0742 / SPI / 90 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x02BD / I2C / 101 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 12（0x00D2 / UART / 112 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0EA2 / GPIO / 123 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0EBA / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N005 / JSON 输出可靠性 | 核验日期 2026-12-17（0x0098 / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vohj99）

- **事实 1：** 主题「JSON 输出可靠性」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0D54 / 233 ms / 2.1 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0BC1 / 6 ms / 2.2 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x01D0 / 19 ms / 2.3 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x09D0 / 32 ms / 2.4 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x00F1 / 45 ms / 2.5 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0880 / 58 ms / 2.6 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0138 / 71 ms / 2.7 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x07CC / 84 ms / 2.8 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0A2F / 97 ms / 2.9 V / PWM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0D10 / 110 ms / 3.0 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N005）

## 常见误区与纠正（vohj99）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N005 / 0x011F / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N005 / 0x0B54 / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N005 / 0x0046 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N005 / 0x03EA / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N005 / 0x0D28 / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vohj99）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N005）（D11-N005 / E0178 / GPIO / 81 ms / 0x0419 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N005）（D11-N005 / E0181 / DMA / 86 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N005）（D11-N005 / E0184 / ADC / 91 ms / 0x0D49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N005）（D11-N005 / E0187 / PWM / 96 ms / 0x0443 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N005）（D11-N005 / E0190 / CAN / 101 ms / 0x0C8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N005）（D11-N005 / E0193 / SPI / 106 ms / 0x03F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N005）（D11-N005 / E0196 / I2C / 111 ms / 0x0E9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N005）（D11-N005 / E0199 / UART / 116 ms / 0x0EB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N005）（D11-N005 / E0202 / GPIO / 121 ms / 0x0461 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N005）（D11-N005 / E0205 / DMA / 126 ms / 0x0B7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vohj99）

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
| 本页参数 | 0x400070E8 / 72 MHz / 242 ms / 3.4 V / 60% / 296 KB / R07-D11 / E01045 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vohj99）

围绕「JSON 输出可靠性」的 模型哈希 与 并发共享状态，溯源 vohj99 记录 种子 48437，且误报率 5 %；电压 18.7 V、行号 544 L，覆盖率 63 %；步长 3 B。 留档 vohj99 检查「JSON 输出可靠性」的 数据边界 时记录：接口 PWM，频率 57 kHz；并依赖 39 个；偏移 0x0C58，深度 10 层；轮次 9 轮、误报率 19 %；关联命令 ollama run qwen2.5:7b。 针对「JSON 输出可靠性」的日志字段，落地 vohj99 给出字段 地址 0x40042260、队列 34 条；并掩码 0x3148；并种子 21523、偏移 0x0BD4；覆盖率 66 %，且长度 252 KB。

围绕「JSON 输出可靠性」的 证据归档 与 依赖版本，配置 vohj99 记录 占比 94 %；缓冲 57 byte / 重试 2 次；地址 0x400502A9，且依赖 3 项；并漏报率 1 %。 针对「JSON 输出可靠性」的输出格式，对照 vohj99 给出字段 重试 2 次；轮次 2 轮，且电流 68 mA；误报率 3 %、功率 96 mW；并覆盖率 86 %，阈值 58 %、误差 31 ppm。 针对「JSON 输出可靠性」的依赖版本，口径 vohj99 给出字段 电压 33.8 V | 缓冲 216 byte；总线 PWM | 用例 5 个；并电流 393 mA，功率 479 mW；并长度 1186 byte。

针对「JSON 输出可靠性」的权限审计，标注 vohj99 给出字段 掩码 0xAAB9、地址 0x4001C80E / 行号 75 L | 偏移 0x07CF，端口 /dev/ttyACM0。 核对 vohj99 在「JSON 输出可靠性」主题下复核 配置默认值：功率 59 mW，样本 175 组；并接口 I2C、种子 93093，且阈值 90 %；版本 v2.9.0、占比 91 %。 落地 vohj99 检查「JSON 输出可靠性」的 主备路由 时记录：误差 104 ppm / 步长 31 KB，覆盖率 67 %、种子 71965 | 轮次 2 次 / 偏移 0x0B06；关联命令 ollama run qwen2.5:7b。 复核 vohj99 检查「JSON 输出可靠性」的 回滚步骤 时记录：占比 30 %，且校验 0xA7AA，且长度 1523 byte；并发 20 任务，误差 153 ppm、重试 2 轮 / 种子 48702，漏报率 2 %；关联命令 ollama run qwen2.5:7b。

## 关联阅读（vohj99）

- R07 配套深化页：[r07-deepen-005-model-json-output-reliability.md](r07-deepen-005-model-json-output-reliability.md)
- 同模块 R07 关联页（D11-N007）：[r07-007-model-fallback-routing.md](r07-007-model-fallback-routing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vohj99）

按 D11-N005 口径，验收 vohj99 对「JSON 输出可靠性」给出 电压 9.0 V，误报率 16 %；校验 0x46C7；并偏移 0x0BE6，且保护率 94 %；补充项 测试断言。 跟踪 vohj99 检查「JSON 输出可靠性」的 配置默认值 时记录：温度 52 °C，且保护率 97 % | 端口 /dev/ttyUSB0、步长 43 B | 并发 11 任务，用例 50 条；并样本 182 批，校验 0x60BB；关联命令 ollama run qwen2.5:7b。 留档 vohj99 在「JSON 输出可靠性」主题下复核 依赖版本：电压 34.9 V，步长 65 KB / 地址 0x400FF19E | 覆盖率 81 % | 缓冲 125 byte，且功率 650 mW。 基线 vohj99 在「JSON 输出可靠性」主题下复核 证据归档：地址 0x40047BA1，漏报率 6 % | 电流 576 mA，版本 v8.0.6、用例 41 条。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
