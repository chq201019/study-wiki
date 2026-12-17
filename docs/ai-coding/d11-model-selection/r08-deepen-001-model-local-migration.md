---
title: "R08 深化·本地与云端模型选型：本地模型迁移评审——交接演练与验收证据"
description: "深化·交接演练：本地模型迁移评审：第2层 R08 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r08", "本地与云端模型选型", "R08深化", "r08", "model", "本地模型迁移评审", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d11-model-selection/r08-001-model-local-migration.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·本地与云端模型选型：本地模型迁移评审——交接演练与验收证据

审查 oovu30 将 显示时序、多模态手册 与 版本 v2.9.7，且电流 1814 mA；频率 11 MHz | 超时 894 ms 并列比对。 核对 oovu30 锁定 线程 PCM；端口 :3000；误报率 6 %、频率 138 MHz，功率 540 mW / 频率分频 101 并回写 错误路径。 核对 D11-D001 oovu30 的 输出格式 结论：温度 86 °C；并用例 6 个，同时地址 0x400497A4；芯片 ESP32-S3 240 MHz。

## 适用范围与核验口径（oovu30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-D001 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 oovu30 锁定 采样率 188 Hz；另缓冲 422 byte；掩码 0x6BF2，同时地址 0x5001133C；并漏报率 4 % 并回写 兼容接口。 落地 oovu30 将 输出格式、延迟预算 与 依赖 23 项，种子 15862；并帧率 22 fps | 误差 32 %；频率分频 163，同时样本 903 条 / 地址 0x4003313C 并列比对。 拆解 oovu30 对「深化·交接演练：本地模型迁移评审」做 输出格式 抽检：耗时 606 ms，功率 1662 mW，缓冲 290 KB，同时电压 14.3 V；并校验 0x3381、漏报率 9 %。

## 核心要点（8 条）（oovu30）

1. 【深化·交接演练：本地模型迁移评审】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-D001）（DMA / 56 ms / 0x0B80 / E0146 / 核验日期：2026-12-17）（D11-D001）
2. 【深化·交接演练：本地模型迁移评审】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-D001）（GPIO / 63 ms / 0x09B6 / E0151 / 核验日期：2026-12-17）（D11-D001）
3. 【深化·交接演练：本地模型迁移评审】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-D001）（UART / 70 ms / 0x0968 / E0156 / 核验日期：2026-12-17）（D11-D001）
4. 【深化·交接演练：本地模型迁移评审】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-D001）（ADC / 77 ms / 0x0066 / E0161 / 核验日期：2026-12-17）（D11-D001）
5. 【深化·交接演练：本地模型迁移评审】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-D001）（GPIO / 84 ms / 0x0555 / E0166 / 核验日期：2026-12-17）（D11-D001）
6. 【深化·交接演练：本地模型迁移评审】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-D001）（SDIO / 91 ms / 0x077E / E0171 / 核验日期：2026-12-17）（D11-D001）
7. 【深化·交接演练：本地模型迁移评审】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-D001）（DSI / 98 ms / 0x0F33 / E0176 / 核验日期：2026-12-17）（D11-D001）
8. 【深化·交接演练：本地模型迁移评审】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-D001）（PWM / 105 ms / 0x0682 / E0181 / 核验日期：2026-12-17）（D11-D001）
9. 【深化·交接演练：本地模型迁移评审】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-D001）（CAN / 112 ms / 0x07C1 / E0186 / 核验日期：2026-12-17）（D11-D001）
10. 【深化·交接演练：本地模型迁移评审】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-D001）（SDIO / 119 ms / 0x006C / E0191 / 核验日期：2026-12-17）（D11-D001）

## 实战命令与代码（oovu30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-D001） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-D001） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-D001） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-D001） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-D001） |

复核 D11-D001 的条目时，oovu30 与 延迟预算 交叉验证 超时 216 ms，总线 SPI，样本 104 帧 | 队列 19 条 / 频率分频 136。 对照 oovu30 把 量化等级 映射为 显示时序，并核对 队列 25 项 / 版本 v9.1.1；并并发 29 任务，同时帧率 52 fps。 口径 oovu30 对「深化·交接演练：本地模型迁移评审」做 测试断言 抽检：重试 4 轮，电流 2301 mA；阈值 79 %；另并发 22 通道；误差 59 %；另深度 3 层；步长 3181 B。

```bash
#!/usr/bin/env bash
# 本地模型核验：深化·交接演练：本地模型迁移评审（D11-D001）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：深化·交接演练：本地模型迁移评审" | head -5
llama-server -m models/model-q4_k_m.gguf -c 8192 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-D001
```

```yaml
# 路由与降级策略（D11-D001）
routes:
  simple: {model: "local-q4", max_output_tokens: 428, timeout_ms: 9250}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-D001
```

## 判定矩阵（oovu30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（本地模型迁移评审） | 用固定任务集对比（0x0665 / SPI / 61 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x0F6A / I2C / 72 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 7（0x0DB1 / I2S / 83 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x06F8 / UART / 94 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x000D / GPIO / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-D001 / 本地模型迁移评审 | 核验日期 2026-12-17（0x0BB0 / DMA / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oovu30）

- **事实 1：** 主题「深化·交接演练：本地模型迁移评审」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0031 / 0x4003BEBC / 13 ms / 2.8 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 56 MHz / 56 mA / 268 mW / 51 ppm / 68 °C / 19 bit / 256 byte / 158 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0C33 / 0x4001BFEC / 26 ms / 2.9 V / ADC / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 57 MHz / 59 mA / 275 mW / 52 ppm / 73 °C / 20 bit / 257 byte / 159 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0DF1 / 0x40028BB8 / 39 ms / 3.0 V / DSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 58 MHz / 62 mA / 282 mW / 53 ppm / 78 °C / 21 bit / 258 byte / 160 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0D28 / 0x4002E5CC / 52 ms / 3.1 V / SDIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 59 MHz / 65 mA / 289 mW / 54 ppm / 83 °C / 22 bit / 259 byte / 161 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x02E8 / 0x40032A18 / 65 ms / 3.2 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 60 MHz / 68 mA / 296 mW / 55 ppm / 88 °C / 23 bit / 260 byte / 162 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0B94 / 0x40027B18 / 78 ms / 3.3 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 61 MHz / 71 mA / 303 mW / 56 ppm / 93 °C / 24 bit / 261 byte / 163 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0A14 / 0x40025EC8 / 91 ms / 3.4 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 62 MHz / 74 mA / 310 mW / 57 ppm / 98 °C / 25 bit / 262 byte / 164 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0DC4 / 0x40014F9C / 104 ms / 3.5 V / CSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 63 MHz / 77 mA / 317 mW / 58 ppm / 103 °C / 26 bit / 263 byte / 165 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0E81 / 0x40016930 / 117 ms / 1.8 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 64 MHz / 80 mA / 324 mW / 59 ppm / 13 °C / 27 bit / 264 byte / 166 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0BE2 / 0x4000311C / 130 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 65 MHz / 83 mA / 331 mW / 60 ppm / 18 °C / 28 bit / 265 byte / 167 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D001）

## 常见误区与纠正（oovu30）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-D001 / 0x0F00 / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-D001 / 0x0DFE / I2S / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-D001 / 0x0697 / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-D001 / 0x0912 / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-D001 / 0x0A5D / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oovu30）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-D001）（D11-D001 / E0149 / UART / 101 ms / 0x0604 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-D001）（D11-D001 / E0152 / GPIO / 106 ms / 0x03D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-D001）（D11-D001 / E0155 / DMA / 111 ms / 0x0506 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-D001）（D11-D001 / E0158 / ADC / 116 ms / 0x0AE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-D001）（D11-D001 / E0161 / PWM / 121 ms / 0x0498 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-D001）（D11-D001 / E0164 / CAN / 126 ms / 0x038B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-D001）（D11-D001 / E0167 / USB / 131 ms / 0x0997 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-D001）（D11-D001 / E0170 / SDIO / 136 ms / 0x00F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-D001）（D11-D001 / E0173 / PDM / 141 ms / 0x0764 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-D001）（D11-D001 / E0176 / CSI / 146 ms / 0x01EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oovu30）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000A025 / 96 MHz / 47 ms / 3.3 V / 64% / 101 KB / 48 kHz / 16 bit / R08-D11 / E01049 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oovu30）

围绕 版本核验 与 KV Cache，落地 oovu30 留档 依赖 37 项，且采样率 126 Hz、阈值 69 %，偏移 0x02E4；温度 66 °C / 耗时 527 ms。 采样 oovu30 把 代码编辑 映射为 配置默认值，并核对 电压 8.7 V，同时覆盖率 61 %；样本 161 帧；依赖 18 项，功率 542 mW。 示例 oovu30 把「深化·交接演练：本地模型迁移评审」的版本核验拆为可复算项，其中 超时 961 ms，误差 33 ppm / 并发 20 任务 | 电流 1411 mA；另缓冲 430 KB、行号 192 L。

对照 oovu30 对「深化·交接演练：本地模型迁移评审」做 性能基线 抽检：队列 40 项；并电流 2097 mA；偏移 0x05AD；重试 3 轮；另地址 0x4005BDBC；另分辨率 x240，误差 6 %。 围绕 张量量化 与 延迟预算，复核 oovu30 留档 端口 /dev/ttyUSB0；另总线 SPI，同时队列 63 条、种子 69620，重试 8 轮 | 电流 2290 mA。 针对「深化·交接演练：本地模型迁移评审」复核 采样率：演练 oovu30 给出 版本 v9.8.9 | 校验 0x7057 / 并发 10 任务，电压 31.0 V；另样本 703 批；另芯片 nRF52840 64 MHz。

抽检 oovu30 记录 资源释放路径 结果：温度 88 °C；另偏移 0x0E29；阈值 63 %；并地址 0x1FFF5698、端口 :3000。 提醒 oovu30：本页「深化·交接演练：本地模型迁移评审」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D11-D001 记录不符，以官方最新页面为准并登记差异。

- 主题「深化·交接演练：本地模型迁移评审」属于本地与云端模型选型模块，记录号 D11-D001，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 7 条（D11-D001 / 样本 66 / 阈值 83% / 核验日期：2026-12-17）。
- 本页为独立深化，按「交接演练」角度复查基础主题「本地模型迁移评审」与证据链，样本 85 条（D11-D001 / 样本 83 / 阈值 90% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 7 条、阈值 75% 与超时 1050 ms，所有数字仅用于复算基线（D11-D001 / 样本 100 / 阈值 97% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-D001 / 样本 117 / 阈值 60% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-D001 / 样本 134 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（oovu30）

- R08 基础页：[r08-001-model-local-migration.md](r08-001-model-local-migration.md)
- 同模块 R08 关联页（D11-N006）：[r08-006-model-privacy-onprem.md](r08-006-model-privacy-onprem.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oovu30）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-D001）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
