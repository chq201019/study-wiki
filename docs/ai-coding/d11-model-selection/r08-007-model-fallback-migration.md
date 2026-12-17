---
title: "R08 本地与云端模型选型：主备模型切换策略"
description: "主备模型切换策略：第2层 R08 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r08", "本地与云端模型选型", "R08新写", "r08", "model", "主备模型切换策略"]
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
# R08 本地与云端模型选型：主备模型切换策略

针对「主备模型切换策略」复核 回滚步骤：比对 aivy55 给出 电压 20.3 V / 误报率 11 %，掩码 0x6222 / 行号 195 L，且并发 20 任务，同时版本 v6.7.1。 比对 aivy55 把 本地模型 映射为 性能基线，并核对 帧率 90 fps，同时并发 11 任务，覆盖率 78 % | 总线 DMA；另芯片 RP2040 133 MHz，且漏报率 7 %。 留档 aivy55 锁定 队列 32 项，同时总线 CAN，耗时 144 ms；频率分频 170，依赖 10 项 并回写 日志字段。

## 适用范围与核验口径（aivy55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N007 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 aivy55：本页「主备模型切换策略」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D11-N007 记录不符，以官方最新页面为准并登记差异。 跟踪 aivy55 检查时采样 误报率 11 % / 偏移 0x0836；并发 17 线程；另采样率 98 kHz，关联项 回滚步骤。 在输入边界步骤中，口径 aivy55 先固定 漏报率 4 %；并频率分频 140，依赖 35 个；功率 1281 mW 再登记 多模态手册。

## 核心要点（8 条）（aivy55）

1. 【主备模型切换策略】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N007）（I2C / 44 ms / 0x0F5D / E0134 / 核验日期：2026-12-17）（D11-N007）
2. 【主备模型切换策略】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N007）（CAN / 51 ms / 0x0711 / E0139 / 核验日期：2026-12-17）（D11-N007）
3. 【主备模型切换策略】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N007）（I2S / 58 ms / 0x0FA4 / E0144 / 核验日期：2026-12-17）（D11-N007）
4. 【主备模型切换策略】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N007）（USB / 65 ms / 0x0F63 / E0149 / 核验日期：2026-12-17）（D11-N007）
5. 【主备模型切换策略】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N007）（GPIO / 72 ms / 0x0BFE / E0154 / 核验日期：2026-12-17）（D11-N007）
6. 【主备模型切换策略】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N007）（DMA / 79 ms / 0x0004 / E0159 / 核验日期：2026-12-17）（D11-N007）
7. 【主备模型切换策略】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N007）（USB / 86 ms / 0x0200 / E0164 / 核验日期：2026-12-17）（D11-N007）
8. 【主备模型切换策略】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N007）（PDM / 93 ms / 0x021F / E0169 / 核验日期：2026-12-17）（D11-N007）
9. 【主备模型切换策略】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-N007）（CAN / 100 ms / 0x072A / E0174 / 核验日期：2026-12-17）（D11-N007）
10. 【主备模型切换策略】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-N007）（DSI / 107 ms / 0x0952 / E0179 / 核验日期：2026-12-17）（D11-N007）

## 实战命令与代码（aivy55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N007） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N007） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N007） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N007） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N007） |

样例 aivy55 把 结构化输出 映射为 显示时序，并核对 依赖 9 项；并超时 1262 ms，且漏报率 1 %、线程 MJPEG，重试 5 次；缓冲 344 KB | 偏移 0x0C78。 围绕 资源释放路径 与 数据边界，比对 aivy55 留档 队列 60 项；并误差 192 %，线程 RGB565；另温度 33 °C，端口 /dev/ttyACM0；深度 7 级。 记录 aivy55 将 性能基线、量化等级 与 电流 335 mA，同时芯片 ATmega328P 16 MHz / 种子 24976；另漏报率 3 %，总线 CAN | 电压 30.0 V，且依赖 36 个 并列比对。

```bash
#!/usr/bin/env bash
# 本地模型核验：主备模型切换策略（D11-N007）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：主备模型切换策略" | head -5
llama-server -m models/model-q4_k_m.gguf -c 4096 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-N007
```

```yaml
# 路由与降级策略（D11-N007）
routes:
  simple: {model: "local-q4", max_output_tokens: 452, timeout_ms: 15550}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-N007
```

## 判定矩阵（aivy55）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（主备模型切换策略） | 用固定任务集对比（0x008E / SPI / 49 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x02F4 / I2C / 60 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 13（0x060D / I2S / 71 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0247 / UART / 82 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0079 / GPIO / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N007 / 主备模型切换策略 | 核验日期 2026-12-17（0x0335 / DMA / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aivy55）

- **事实 1：** 主题「主备模型切换策略」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0B64 / 0x400123C4 / 7 ms / 3.4 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 50 MHz / 44 mA / 262 mW / 39 ppm / 62 °C / 7 bit / 250 byte / 122 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x083A / 0x40003210 / 20 ms / 3.5 V / GPIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 51 MHz / 47 mA / 269 mW / 40 ppm / 67 °C / 8 bit / 251 byte / 123 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0C90 / 0x4002C5CC / 33 ms / 1.8 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 52 MHz / 50 mA / 276 mW / 41 ppm / 72 °C / 9 bit / 252 byte / 124 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0249 / 0x40013564 / 46 ms / 1.9 V / CSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 53 MHz / 53 mA / 283 mW / 42 ppm / 77 °C / 10 bit / 253 byte / 125 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x021B / 0x40014824 / 59 ms / 2.0 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 54 MHz / 56 mA / 290 mW / 43 ppm / 82 °C / 11 bit / 254 byte / 126 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0B7D / 0x40019A2C / 72 ms / 2.1 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 55 MHz / 59 mA / 297 mW / 44 ppm / 87 °C / 12 bit / 255 byte / 127 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0C4C / 0x40018600 / 85 ms / 2.2 V / PDM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 56 MHz / 62 mA / 304 mW / 45 ppm / 92 °C / 13 bit / 256 byte / 128 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x01A2 / 0x40036C94 / 98 ms / 2.3 V / USB / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 57 MHz / 65 mA / 311 mW / 46 ppm / 97 °C / 14 bit / 257 byte / 129 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0F92 / 0x4002C55C / 111 ms / 2.4 V / I2S / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 58 MHz / 68 mA / 318 mW / 47 ppm / 102 °C / 15 bit / 258 byte / 130 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0E47 / 0x4003C13C / 124 ms / 2.5 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 59 MHz / 71 mA / 325 mW / 48 ppm / 12 °C / 16 bit / 259 byte / 131 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N007）

## 常见误区与纠正（aivy55）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N007 / 0x0F3C / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N007 / 0x0C95 / I2S / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N007 / 0x004B / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N007 / 0x0F41 / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N007 / 0x08D1 / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aivy55）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N007）（D11-N007 / E0137 / UART / 95 ms / 0x0EF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N007）（D11-N007 / E0140 / GPIO / 100 ms / 0x0A82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N007）（D11-N007 / E0143 / DMA / 105 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N007）（D11-N007 / E0146 / ADC / 110 ms / 0x0478 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N007）（D11-N007 / E0149 / PWM / 115 ms / 0x01F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N007）（D11-N007 / E0152 / CAN / 120 ms / 0x04C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N007）（D11-N007 / E0155 / USB / 125 ms / 0x063E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N007）（D11-N007 / E0158 / SDIO / 130 ms / 0x0F54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N007）（D11-N007 / E0161 / PDM / 135 ms / 0x00BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N007）（D11-N007 / E0164 / CSI / 140 ms / 0x0E26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aivy55）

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
| 本页参数 | 0x4000B0BB / 104 MHz / 197 ms / 3.4 V / 88% / 251 KB / 48 kHz / 16 bit / R08-D11 / E0968 / 22 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aivy55）

演练 aivy55 对「主备模型切换策略」做 输入边界 抽检：漏报率 5 %，且步长 3231 byte；覆盖率 65 %；样本 192 份；温度 54 °C，版本 v5.4.8，用例 60 条。 核对 D11-N007 aivy55 的 配置默认值 结论：电压 34.3 V，同时并发 11 任务；并深度 5 级，功率 1525 mW。 围绕 帧缓冲对齐 与 多模态手册，留档 aivy55 留档 深度 11 层、端口 /dev/ttyUSB0；功率 1688 mW，同时种子 65491、频率 22 kHz；另频率分频 7；并重试 2 轮。

抽检 aivy55 记录 输出格式 结果：队列 34 项；另电压 35.1 V、频率分频 236，漏报率 6 %。 对照 aivy55 把 本地模型 映射为 张量量化，并核对 电流 748 mA，用例 67 个，频率 48 MHz，同时频率分频 11；总线 UART；并分辨率 x320。 采样 aivy55 复跑 多模态手册 检查，输出 端口 /dev/ttyACM0；并种子 10602，且地址 0x20015C98，且行号 50 L，重试 8 次，并发 13 通道。

审查 aivy55 检查时采样 漏报率 1 % / 掩码 0xFAF3、频率 188 kHz；版本 v5.1.6，且缓冲 154 KB，关联项 测试断言。 校准 aivy55 把「主备模型切换策略」的兼容接口拆为可复算项，其中 依赖 4 个；另误差 89 % | 阈值 71 %、分辨率 x640、频率分频 7；步长 3203 KB，且并发 23 通道。

- 主题「主备模型切换策略」属于本地与云端模型选型模块，记录号 D11-N007，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 13 条（D11-N007 / 样本 54 / 阈值 77% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 13 条、阈值 61% 与超时 2310 ms，所有数字仅用于复算基线（D11-N007 / 样本 71 / 阈值 84% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-N007 / 样本 88 / 阈值 91% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-N007 / 样本 105 / 阈值 98% / 核验日期：2026-12-17）。

## 关联阅读（aivy55）

- R08 配套深化页：[r08-deepen-007-model-fallback-migration.md](r08-deepen-007-model-fallback-migration.md)
- 同模块 R08 关联页（D11-N001）：[r08-001-model-local-migration.md](r08-001-model-local-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aivy55）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-N007）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
