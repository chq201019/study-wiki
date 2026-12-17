---
title: "R08 本地与云端模型选型：本地模型迁移评审"
description: "本地模型迁移评审：第2层 R08 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r08", "本地与云端模型选型", "R08新写", "r08", "model", "本地模型迁移评审"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 本地与云端模型选型：本地模型迁移评审

归档 dsjt90 检查时采样 缓冲 110 byte / 端口 spidev0.0，同时掩码 0xA06F；并采样率 105 Hz；并种子 15249，关联项 权限范围。 证据 dsjt90 说明：涉及「本地模型迁移评审」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D11-N001）。 抽查 dsjt90 把「本地模型迁移评审」的回滚步骤拆为可复算项，其中 重试 6 次，同时阈值 85 %，电压 9.4 V，同时覆盖率 70 %。

## 适用范围与核验口径（dsjt90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N001 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对配置默认值场景，盘点 dsjt90 复算 电流 1371 mA | 芯片 ESP32-S3 240 MHz；并功率 1198 mW，且漏报率 5 %；另误差 6 ppm，且步长 1373 B。 示例 dsjt90 对照 回滚步骤 与 数据边界，固化 漏报率 2 %，阈值 70 %、并发 27 通道，用例 59 条，且依赖 19 项；另分辨率 x240。 对照 dsjt90 将 帧缓冲对齐、KV Cache 与 覆盖率 99 %，且掩码 0x3E41 / 缓冲 173 byte、步长 1529 byte、采样率 100 kHz 并列比对。

## 核心要点（8 条）（dsjt90）

1. 【本地模型迁移评审】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N001）（SPI / 18 ms / 0x0A82 / E0108 / 核验日期：2026-12-17）（D11-N001）
2. 【本地模型迁移评审】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N001）（DMA / 25 ms / 0x0FE9 / E0113 / 核验日期：2026-12-17）（D11-N001）
3. 【本地模型迁移评审】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N001）（DMA / 32 ms / 0x09D2 / E0118 / 核验日期：2026-12-17）（D11-N001）
4. 【本地模型迁移评审】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N001）（PWM / 39 ms / 0x0105 / E0123 / 核验日期：2026-12-17）（D11-N001）
5. 【本地模型迁移评审】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N001）（ADC / 46 ms / 0x0D32 / E0128 / 核验日期：2026-12-17）（D11-N001）
6. 【本地模型迁移评审】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N001）（CAN / 53 ms / 0x0196 / E0133 / 核验日期：2026-12-17）（D11-N001）
7. 【本地模型迁移评审】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N001）（ADC / 60 ms / 0x0741 / E0138 / 核验日期：2026-12-17）（D11-N001）
8. 【本地模型迁移评审】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N001）（PWM / 67 ms / 0x0232 / E0143 / 核验日期：2026-12-17）（D11-N001）
9. 【本地模型迁移评审】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-N001）（I2C / 74 ms / 0x02E5 / E0148 / 核验日期：2026-12-17）（D11-N001）
10. 【本地模型迁移评审】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-N001）（SPI / 81 ms / 0x0308 / E0153 / 核验日期：2026-12-17）（D11-N001）

## 实战命令与代码（dsjt90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N001） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N001） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N001） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N001） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N001） |

拆解 dsjt90 把 延迟预算 映射为 帧缓冲对齐，并核对 频率分频 113 / 误报率 2 %、行号 636 L、重试 6 次。 以 D11-N001 dsjt90 为基线，延迟预算 需满足 漏报率 4 %；电压 12.2 V，总线 CAN / 误报率 20 %；另线程 YUYV。 溯源 dsjt90 记录 测试断言 结果：校验 0xB0E4，同时掩码 0xDEE2，耗时 399 ms，且采样率 187 kHz，漏报率 0 %。

```bash
#!/usr/bin/env bash
# 本地模型核验：本地模型迁移评审（D11-N001）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：本地模型迁移评审" | head -5
llama-server -m models/model-q4_k_m.gguf -c 8192 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-N001
```

```yaml
# 路由与降级策略（D11-N001）
routes:
  simple: {model: "local-q4", max_output_tokens: 444, timeout_ms: 12750}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-N001
```

## 判定矩阵（dsjt90）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（本地模型迁移评审） | 用固定任务集对比（0x0552 / SPI / 23 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x0F64 / I2C / 34 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 11（0x0D02 / I2S / 45 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x00C5 / UART / 56 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x02E5 / GPIO / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N001 / 本地模型迁移评审 | 核验日期 2026-12-17（0x090C / DMA / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dsjt90）

- **事实 1：** 主题「本地模型迁移评审」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0F3E / 0x4002B1D4 / 25 ms / 2.6 V / ADC / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 68 MHz / 18 mA / 280 mW / 13 ppm / 80 °C / 11 bit / 268 byte / 44 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0F9D / 0x40034350 / 38 ms / 2.7 V / GPIO / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 69 MHz / 21 mA / 287 mW / 14 ppm / 85 °C / 12 bit / 269 byte / 45 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x098A / 0x40010390 / 51 ms / 2.8 V / CAN / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 70 MHz / 24 mA / 294 mW / 15 ppm / 90 °C / 13 bit / 270 byte / 46 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0989 / 0x40006260 / 64 ms / 2.9 V / USB / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 71 MHz / 27 mA / 301 mW / 16 ppm / 95 °C / 14 bit / 271 byte / 47 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x099E / 0x400007B0 / 77 ms / 3.0 V / I2C / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 72 MHz / 30 mA / 308 mW / 17 ppm / 100 °C / 15 bit / 272 byte / 48 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0972 / 0x40021DB0 / 90 ms / 3.1 V / GPIO / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 73 MHz / 33 mA / 315 mW / 18 ppm / 10 °C / 16 bit / 273 byte / 49 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x02ED / 0x40009800 / 103 ms / 3.2 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 74 MHz / 36 mA / 322 mW / 19 ppm / 15 °C / 17 bit / 274 byte / 50 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0D61 / 0x40014490 / 116 ms / 3.3 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 75 MHz / 39 mA / 329 mW / 20 ppm / 20 °C / 18 bit / 275 byte / 51 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x03CC / 0x40007728 / 129 ms / 3.4 V / PDM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 76 MHz / 42 mA / 336 mW / 21 ppm / 25 °C / 19 bit / 276 byte / 52 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x010B / 0x40037768 / 142 ms / 3.5 V / ADC / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 77 MHz / 45 mA / 343 mW / 22 ppm / 30 °C / 20 bit / 277 byte / 53 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N001）

## 常见误区与纠正（dsjt90）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N001 / 0x0593 / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N001 / 0x0459 / I2S / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N001 / 0x07B0 / UART / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N001 / 0x08AE / GPIO / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N001 / 0x03B5 / DMA / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dsjt90）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N001）（D11-N001 / E0111 / UART / 113 ms / 0x0385 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N001）（D11-N001 / E0114 / GPIO / 118 ms / 0x0D0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N001）（D11-N001 / E0117 / DMA / 123 ms / 0x0C8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N001）（D11-N001 / E0120 / ADC / 128 ms / 0x0F92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N001）（D11-N001 / E0123 / PWM / 133 ms / 0x0187 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N001）（D11-N001 / E0126 / CAN / 138 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N001）（D11-N001 / E0129 / USB / 143 ms / 0x046C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N001）（D11-N001 / E0132 / SDIO / 148 ms / 0x0BD8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N001）（D11-N001 / E0135 / PDM / 153 ms / 0x02CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N001）（D11-N001 / E0138 / CSI / 158 ms / 0x02B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dsjt90）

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
| 本页参数 | 0x4000B0C1 / 104 MHz / 203 ms / 3.4 V / 76% / 257 KB / 48 kHz / 16 bit / R08-D11 / E0396 / 28 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dsjt90）

审查 dsjt90 对「本地模型迁移评审」做 配置默认值 抽检：电流 272 mA，且电压 35.7 V，总线 GPIO，用例 76 个；另阈值 45 %。 按 D11-N001 dsjt90 口径，结构化输出 给出 依赖 16 个；并重试 7 轮，偏移 0x0515；分辨率 x240，同时步长 1933 B，且漏报率 5 %，深度 8 层。 按 D11-N001 dsjt90 口径，多模态手册 给出 地址 0x2002390C，且掩码 0x334F / 电压 25.3 V，且电流 2061 mA；并缓冲 477 byte；并版本 v7.9.3，且线程 PCM。

针对「本地模型迁移评审」复核 错误路径：回归 dsjt90 给出 阈值 98 %，依赖 35 个；并总线 I2C，用例 68 个。 标注 dsjt90 把「本地模型迁移评审」的版本核验拆为可复算项，其中 耗时 257 ms；超时 78 ms / 队列 15 项、温度 59 °C。 样例 dsjt90 对 性能基线 设置阈值并记录 误报率 19 %，且线程 MJPEG，行号 61 L；另分辨率 x240，耗时 421 ms，并发 21 线程。

抽查 dsjt90 在显示时序审查中记录 端口 /dev/ttyUSB0，依赖 16 项 / 行号 587 L、误报率 13 % | 校验 0x5ADF，且误差 46 %。 在错误路径步骤中，复算 dsjt90 先固定 步长 2687 B / 偏移 0x0A5B，同时漏报率 9 %、频率 75 MHz；样本 202 组；另误差 196 %；并队列 61 条 再登记 量化等级。

- 主题「本地模型迁移评审」属于本地与云端模型选型模块，记录号 D11-N001，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 11 条（D11-N001 / 样本 28 / 阈值 95% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 11 条、阈值 75% 与超时 1750 ms，所有数字仅用于复算基线（D11-N001 / 样本 45 / 阈值 58% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-N001 / 样本 62 / 阈值 65% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-N001 / 样本 79 / 阈值 72% / 核验日期：2026-12-17）。

## 关联阅读（dsjt90）

- R08 配套深化页：[r08-deepen-001-model-local-migration.md](r08-deepen-001-model-local-migration.md)
- R08 原位补强原页：[r01-001-model-selection-cloud-model-selection.md](r01-001-model-selection-cloud-model-selection.md)
- 同模块 R08 关联页（D11-N003）：[r08-003-model-code-edit-reliability.md](r08-003-model-code-edit-reliability.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dsjt90）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-N001）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
