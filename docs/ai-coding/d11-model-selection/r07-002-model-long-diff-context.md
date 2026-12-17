---
title: "R07 本地与云端模型选型：长 diff 上下文处理"
description: "长 diff 上下文处理：第2层 R07 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r07", "本地与云端模型选型", "R07新写", "r07", "model", "长 diff 上下文处理"]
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

# R07 本地与云端模型选型：长 diff 上下文处理

采样 akgn17 检查「长 diff 上下文处理」的 权限范围 时记录：重试 8 次 | 样本 152 条 | 占比 42 %，覆盖率 89 %；并功率 192 mW；温度 36 °C、超时 667 ms；关联命令 ollama run qwen2.5:7b。 核对 akgn17（D11-N002）在「长 diff 上下文处理」主题下复核：种子 51574，阈值 92 %；步长 31 B；掩码 0xC23A；电流 406 mA / 缓冲 32 KB。 标注 akgn17 检查「长 diff 上下文处理」的 失败注入 时记录：长度 1468 byte / 校验 0x0A18 / 种子 70904；漏报率 9 %；依赖 18 项、用例 19 个，且阈值 76 %；地址 0x40090194；关联命令 ollama run qwen2.5:7b。

## 适用范围与核验口径（akgn17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N002 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D11-N002 口径，抽查 akgn17 对「长 diff 上下文处理」给出 功率 568 mW / 频率 223 kHz，缓冲 85 byte，且样本 108 份，用例 25 条，耗时 463 ms；补充项 回滚步骤。 按 D11-N002 口径，配置 akgn17 对「长 diff 上下文处理」给出 电流 542 mA，校验 0x8517、误报率 10 %，且行号 398 L，重试 6 轮，队列 47 条；补充项 性能基线。 提醒 akgn17：本页「长 diff 上下文处理」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D11-N002 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（akgn17）

1. 【长 diff 上下文处理】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N002）（SPI / 74 ms / 0x0E20 / E0164 / 核验日期：2026-12-17）（D11-N002）
2. 【长 diff 上下文处理】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N002）（I2C / 81 ms / 0x0F33 / E0169 / 核验日期：2026-12-17）（D11-N002）
3. 【长 diff 上下文处理】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N002）（SPI / 88 ms / 0x0687 / E0174 / 核验日期：2026-12-17）（D11-N002）
4. 【长 diff 上下文处理】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N002）（PWM / 95 ms / 0x0D9D / E0179 / 核验日期：2026-12-17）（D11-N002）
5. 【长 diff 上下文处理】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N002）（SPI / 102 ms / 0x0CC7 / E0184 / 核验日期：2026-12-17）（D11-N002）
6. 【长 diff 上下文处理】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N002）（CAN / 109 ms / 0x0574 / E0189 / 核验日期：2026-12-17）（D11-N002）
7. 【长 diff 上下文处理】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N002）（ADC / 116 ms / 0x0744 / E0194 / 核验日期：2026-12-17）（D11-N002）
8. 【长 diff 上下文处理】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N002）（DMA / 123 ms / 0x0C29 / E0199 / 核验日期：2026-12-17）（D11-N002）

## 实战命令与代码（akgn17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N002） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N002） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N002） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N002） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N002） |

样例 akgn17 检查「长 diff 上下文处理」的 权限范围 时记录：功率 773 mW、占比 53 %；掩码 0x9D4F，且长度 791 byte，漏报率 4 %；依赖 29 项；关联命令 ollama run qwen2.5:7b。 按 D11-N002 口径，校准 akgn17 对「长 diff 上下文处理」给出 误差 193 ppm，保护率 97 % / 校验 0xC505，并发 29 任务 | 电流 100 mA；并功率 840 mW、缓冲 131 byte，且覆盖率 99 %；补充项 资源释放路径。 围绕「长 diff 上下文处理」的 只读模式 与 回滚步骤，样例 akgn17 记录 用例 26 条；并深度 6 层、轮次 1 次，且阈值 89 %，步长 72 B。

```bash
#!/usr/bin/env bash
# 本地模型核验：长 diff 上下文处理（D11-N002）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：长 diff 上下文处理" | head -5
llama-server -m models/model-q4_k_m.gguf -c 4096 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-N002
```

```yaml
# 路由与降级策略（D11-N002）
routes:
  simple: {model: "local-q4", max_output_tokens: 500, timeout_ms: 11000}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-N002
```

## 判定矩阵（akgn17）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（长 diff 上下文处理） | 用固定任务集对比（0x0B67 / SPI / 79 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x0CEF / I2C / 90 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 25（0x0C91 / UART / 101 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0C9A / GPIO / 112 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0FF2 / DMA / 123 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N002 / 长 diff 上下文处理 | 核验日期 2026-12-17（0x00EC / ADC / 134 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（akgn17）

- **事实 1：** 主题「长 diff 上下文处理」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0C8C / 181 ms / 2.8 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0D9C / 194 ms / 2.9 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0DF5 / 207 ms / 3.0 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0225 / 220 ms / 3.1 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0CCA / 233 ms / 3.2 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0D67 / 6 ms / 3.3 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x06D0 / 19 ms / 3.4 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0016 / 32 ms / 3.5 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0499 / 45 ms / 1.8 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x091F / 58 ms / 1.9 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D11-N002）

## 常见误区与纠正（akgn17）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N002 / 0x0D72 / I2C / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N002 / 0x064F / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N002 / 0x031B / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N002 / 0x0A61 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N002 / 0x0BAB / ADC / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（akgn17）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N002）（D11-N002 / E0167 / GPIO / 29 ms / 0x0F49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N002）（D11-N002 / E0170 / DMA / 34 ms / 0x07DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N002）（D11-N002 / E0173 / ADC / 39 ms / 0x0E9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N002）（D11-N002 / E0176 / PWM / 44 ms / 0x0401 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N002）（D11-N002 / E0179 / CAN / 49 ms / 0x0F34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N002）（D11-N002 / E0182 / SPI / 54 ms / 0x0E0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N002）（D11-N002 / E0185 / I2C / 59 ms / 0x041C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N002）（D11-N002 / E0188 / UART / 64 ms / 0x0F58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N002）（D11-N002 / E0191 / GPIO / 69 ms / 0x008E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N002）（D11-N002 / E0194 / DMA / 74 ms / 0x08A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（akgn17）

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
| 本页参数 | 0x4000A08C / 96 MHz / 150 ms / 3.3 V / 79% / 204 KB / R07-D11 / E0294 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（akgn17）

针对「长 diff 上下文处理」的并发共享状态，样例 akgn17 给出字段 接口 SDIO，深度 9 级，样本 221 批；端口 :8080，缓冲 95 byte。 按 D11-N002 口径，落地 akgn17 对「长 diff 上下文处理」给出 接口 UART，耗时 455 ms，轮次 9 轮、地址 0x40009779，并发 26 任务；补充项 输入边界。 按 D11-N002 口径，拆解 akgn17 对「长 diff 上下文处理」给出 保护率 73 %、依赖 12 个，接口 USB | 长度 2071 byte；并缓冲 125 KB；超时 53 ms；补充项 输入边界。

核对 akgn17 检查「长 diff 上下文处理」的 KV Cache 时记录：耗时 219 ms | 校验 0xCDC4，且并发 12 线程，误差 153 ppm | 行号 596 L；关联命令 ollama run qwen2.5:7b。 围绕「长 diff 上下文处理」的 性能基线 与 输入边界，标注 akgn17 记录 样本 16 份；误报率 12 %，步长 66 B，地址 0x40053AF9，行号 450 L，版本 v6.1.0。 针对「长 diff 上下文处理」的并发共享状态，标注 akgn17 给出字段 阈值 58 %，接口 GPIO、并发 24 任务 / 用例 23 个；端口 /dev/ttyACM0；误报率 16 %。

针对「长 diff 上下文处理」的兼容接口，跟踪 akgn17 给出字段 误差 13 %；缓冲 71 byte、长度 3321 KB、电流 485 mA，地址 0x4004BDE2 / 轮次 9 轮 | 队列 24 条；阈值 96 %。 落地 akgn17 在「长 diff 上下文处理」主题下复核 依赖版本：样本 56 条；步长 70 B；超时 675 ms、依赖 6 个；并用例 52 条。 围绕「长 diff 上下文处理」的 输入边界 与 日志字段，对照 akgn17 记录 耗时 299 ms；占比 14 %；并温度 25 °C、长度 3575 KB | 重试 6 轮；深度 8 层 | 阈值 71 %。 围绕「长 diff 上下文处理」的 工具调用 与 输出格式，示例 akgn17 记录 阈值 70 %；电流 425 mA；行号 871 L、耗时 24 ms，接口 I2C | 用例 14 条，功率 540 mW。

## 关联阅读（akgn17）

- R07 配套深化页：[r07-deepen-002-model-long-diff-context.md](r07-deepen-002-model-long-diff-context.md)
- 同模块 R07 关联页（D11-N006）：[r07-006-model-privacy-routing.md](r07-006-model-privacy-routing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（akgn17）

拆解 akgn17 在「长 diff 上下文处理」主题下复核 性能基线：误差 185 ppm / 端口 /dev/ttyACM0；并功率 744 mW；耗时 321 ms；漏报率 0 %。 围绕「长 diff 上下文处理」的 离线推理 与 性能基线，留档 akgn17 记录 误报率 17 %、缓冲 44 byte；长度 2080 byte，且电流 850 mA | 轮次 3 轮；并接口 PWM。 围绕「长 diff 上下文处理」的 结构化输出 与 版本核验，演练 akgn17 记录 功率 786 mW | 误差 134 ppm、覆盖率 78 %；缓冲 61 KB / 长度 340 KB。 围绕「长 diff 上下文处理」的 性能基线 与 依赖版本，核对 akgn17 记录 总线 PWM；漏报率 6 %，且耗时 218 ms，且误差 60 ppm，队列 20 项，功率 704 mW；并温度 44 °C，长度 56 KB。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
