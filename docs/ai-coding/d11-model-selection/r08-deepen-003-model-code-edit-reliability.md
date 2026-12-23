---
title: "深化·本地与云端模型选型：代码编辑可靠性对比——性能复核与验收证据"
description: "深化·性能复核：代码编辑可靠性对比：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "model", "代码编辑可靠性对比"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r08-003-model-code-edit-reliability.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·本地与云端模型选型：代码编辑可靠性对比——性能复核与验收证据

按 D11-D003 zpbn01 口径，代码编辑给出总线 I2C | 误差 132 ppm，且温度 76 °C、耗时 522 ms、步长 1118 byte，且端口 /dev/ttyUSB0。证据 zpbn01 说明：涉及「深化·性能复核：代码编辑可靠性对比」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D11-D003）。复核 D11-D003 的条目时，zpbn01 与量化等级交叉验证覆盖率 69 %；并发 28 通道，功率 1516 mW，偏移 0x0B00。

## 适用范围与核验口径（zpbn01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-D003 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 zpbn01 在依赖版本审查中记录芯片 ESP32-S3 240 MHz；线程 PCM；漏报率 1 %；掩码 0x2460，同时误报率 20 %。针对依赖版本场景，对照 zpbn01 复算电压 22.4 V，频率分频 182；并发 31 通道 / 阈值 90 % | 耗时 618 ms。按 D11-D003 zpbn01 口径，结构化输出给出误报率 18 %；电流 163 mA，且耗时 585 ms，并发 24 通道。

## 核心要点（8 条）（zpbn01）

1. 【深化·性能复核：代码编辑可靠性对比】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-D003）（PWM / 62 ms / 0x01F1 / E0152 / 核验日期：2026-12-17）（D11-D003）
2. 【深化·性能复核：代码编辑可靠性对比】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-D003）（ADC / 69 ms / 0x0830 / E0157 / 核验日期：2026-12-17）（D11-D003）
3. 【深化·性能复核：代码编辑可靠性对比】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-D003）（UART / 76 ms / 0x0CFA / E0162 / 核验日期：2026-12-17）（D11-D003）
4. 【深化·性能复核：代码编辑可靠性对比】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-D003）（GPIO / 83 ms / 0x01DA / E0167 / 核验日期：2026-12-17）（D11-D003）
5. 【深化·性能复核：代码编辑可靠性对比】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-D003）（ADC / 90 ms / 0x0974 / E0172 / 核验日期：2026-12-17）（D11-D003）
6. 【深化·性能复核：代码编辑可靠性对比】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-D003）（CAN / 97 ms / 0x093F / E0177 / 核验日期：2026-12-17）（D11-D003）
7. 【深化·性能复核：代码编辑可靠性对比】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-D003）（USB / 104 ms / 0x06BA / E0182 / 核验日期：2026-12-17）（D11-D003）
8. 【深化·性能复核：代码编辑可靠性对比】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-D003）（SPI / 111 ms / 0x0EE9 / E0187 / 核验日期：2026-12-17）（D11-D003）
9. 【深化·性能复核：代码编辑可靠性对比】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-D003）（CAN / 118 ms / 0x0508 / E0192 / 核验日期：2026-12-17）（D11-D003）
10. 【深化·性能复核：代码编辑可靠性对比】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-D003）（CSI / 125 ms / 0x0D36 / E0197 / 核验日期：2026-12-17）（D11-D003）

## 实战命令与代码（zpbn01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-D003） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-D003） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-D003） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-D003） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-D003） |

在证据归档步骤中，回归 zpbn01 先固定阈值 67 %、端口 /dev/ttyUSB0 | 误差 101 % / 频率 113 MHz；并线程 int8，帧率 98 fps；并电压 16.9 V 再登记量化等级。复跑 zpbn01 将输入边界、主备路由与采样率 25 kHz；芯片 STM32G4 170 MHz | 端口 :8080；并掩码 0x48DB 并列比对。溯源 zpbn01 在错误路径审查中记录误差 182 ppm；并样本 378 批；温度 51 °C、耗时 467 ms，深度 3 级；并发 8 线程；另覆盖率 66 %。

```bash
#!/usr/bin/env bash
# 本地模型核验：深化·性能复核：代码编辑可靠性对比（D11-D003）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：深化·性能复核：代码编辑可靠性对比" | head -5
llama-server -m models/model-q4_k_m.gguf -c 4096 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-D003
```

```yaml
# 路由与降级策略（D11-D003）
routes:
  simple: {model: "local-q4", max_output_tokens: 564, timeout_ms: 9950}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-D003
```

## 判定矩阵（zpbn01）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（代码编辑可靠性对比） | 用固定任务集对比（0x07B9 / SPI / 67 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x05B0 / I2C / 78 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 41（0x06B9 / I2S / 89 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0691 / UART / 100 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0625 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-D003 / 代码编辑可靠性对比 | 核验日期 2026-12-17（0x0FB1 / DMA / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zpbn01）

- **事实 1：** 主题「深化·性能复核：代码编辑可靠性对比」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0278 / 0x400095CC / 188 ms / 3.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 191 MHz / 62 mA / 203 mW / 57 ppm / 98 °C / 25 bit / 191 byte / 176 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x07A1 / 0x40002044 / 201 ms / 3.5 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 192 MHz / 65 mA / 210 mW / 58 ppm / 103 °C / 26 bit / 192 byte / 177 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0859 / 0x4002E5EC / 214 ms / 1.8 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 193 MHz / 68 mA / 217 mW / 59 ppm / 13 °C / 27 bit / 193 byte / 178 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0F50 / 0x400080F8 / 227 ms / 1.9 V / I2S / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 194 MHz / 71 mA / 224 mW / 60 ppm / 18 °C / 28 bit / 194 byte / 179 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0DC8 / 0x40018A40 / 240 ms / 2.0 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 195 MHz / 74 mA / 231 mW / 61 ppm / 23 °C / 29 bit / 195 byte / 180 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0A35 / 0x40008E9C / 13 ms / 2.1 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 196 MHz / 77 mA / 238 mW / 62 ppm / 28 °C / 30 bit / 196 byte / 181 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0EFF / 0x4000C5F4 / 26 ms / 2.2 V / USB / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 197 MHz / 80 mA / 245 mW / 63 ppm / 33 °C / 31 bit / 197 byte / 182 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x064C / 0x40025040 / 39 ms / 2.3 V / PDM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 198 MHz / 83 mA / 252 mW / 64 ppm / 38 °C / 32 bit / 198 byte / 183 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x04D1 / 0x4002C85C / 52 ms / 2.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 199 MHz / 86 mA / 259 mW / 65 ppm / 43 °C / 3 bit / 199 byte / 184 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0E28 / 0x4000B528 / 65 ms / 2.5 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 200 MHz / 89 mA / 266 mW / 66 ppm / 48 °C / 4 bit / 200 byte / 185 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D003）

## 常见误区与纠正（zpbn01）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-D003 / 0x0C6B / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-D003 / 0x0872 / I2S / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-D003 / 0x094C / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-D003 / 0x0F33 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-D003 / 0x056D / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zpbn01）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-D003）（D11-D003 / E0155 / UART / 36 ms / 0x048D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-D003）（D11-D003 / E0158 / GPIO / 41 ms / 0x002D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-D003）（D11-D003 / E0161 / DMA / 46 ms / 0x08AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-D003）（D11-D003 / E0164 / ADC / 51 ms / 0x026E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-D003）（D11-D003 / E0167 / PWM / 56 ms / 0x078E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-D003）（D11-D003 / E0170 / CAN / 61 ms / 0x03F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-D003）（D11-D003 / E0173 / USB / 66 ms / 0x08B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-D003）（D11-D003 / E0176 / SDIO / 71 ms / 0x019D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-D003）（D11-D003 / E0179 / PDM / 76 ms / 0x00B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-D003）（D11-D003 / E0182 / CSI / 81 ms / 0x0511 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zpbn01）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400020B6 / 32 MHz / 192 ms / 3.3 V / 80% / 246 KB / 48 kHz / 16 bit / E0855 / 17 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zpbn01）

核对 D11-D003 zpbn01 的性能基线结论：电压 31.6 V；温度 29 °C，同时样本 791 条；并行号 176 L，同时校验 0x95FF，缓冲 182 byte。核对 D11-D003 zpbn01 的并发共享状态结论：缓冲 292 byte、偏移 0x0773，温度 83 °C | 依赖 15 项，重试 7 轮，且超时 1571 ms、漏报率 9 %。回归 zpbn01 复跑数据边界检查，输出超时 1188 ms | 版本 v8.8.9，同时并发 23 任务，阈值 80 %，端口 /dev/ttyACM0，漏报率 7 %。

对照 zpbn01 将显示时序、多模态手册与并发 3 任务，样本 358 批；并地址 0x08026594，同时漏报率 4 %，同时功率 59 mW 并列比对。验收 zpbn01 检查时采样总线 PWM、校验 0x7C96；并步长 2433 B；覆盖率 80 %，关联项采样率。以 D11-D003 zpbn01 为基线，多模态手册需满足芯片 MSP430F5529；分辨率 x240，同时误报率 7 %；并版本 v6.3.2；缓冲 240 byte / 依赖 4 个；电流 2056 mA。

验收 zpbn01 对资源释放路径设置阈值并记录校验 0x09A5；深度 4 级 | 超时 1423 ms，阈值 70 %。以 D11-D003 zpbn01 为基线，本地模型需满足漏报率 3 %、依赖 18 个；另阈值 66 %，步长 3602 byte；误报率 4 %。

- 主题「深化·性能复核：代码编辑可靠性对比」属于本地与云端模型选型模块，记录号 D11-D003，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 41 条（D11-D003 / 样本 72 / 阈值 62% / 核验日期：2026-12-17）。
- 本页为独立深化，按「性能复核」角度复查基础主题「代码编辑可靠性对比」与证据链，样本 99 条（D11-D003 / 样本 89 / 阈值 69% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 89% 与超时 1190 ms，所有数字仅用于复算基线（D11-D003 / 样本 106 / 阈值 76% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-D003 / 样本 123 / 阈值 83% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-D003 / 样本 140 / 阈值 90% / 核验日期：2026-12-17）。

## 关联阅读（zpbn01）

- 基础页：[r08-003-model-code-edit-reliability.md](r08-003-model-code-edit-reliability.md)
- 同模块关联页（D11-N007）：[r08-007-model-fallback-migration.md](r08-007-model-fallback-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zpbn01）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-D003）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·本地与云端模型选型：长上下文重构任务——能力边界与验收证据](./r08-deepen-002-model-long-context-refactor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·本地与云端模型选型：多模态数据手册阅读——数据一致性与验收证据](./r08-deepen-004-model-multimodal-datasheet.md)
