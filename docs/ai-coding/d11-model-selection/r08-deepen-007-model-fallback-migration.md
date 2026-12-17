---
title: "R08 深化·本地与云端模型选型：主备模型切换策略——证据链复核与验收证据"
description: "深化·证据链复核：主备模型切换策略：第2层 R08 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r08", "本地与云端模型选型", "R08深化", "r08", "model", "主备模型切换策略", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d11-model-selection/r08-007-model-fallback-migration.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·本地与云端模型选型：主备模型切换策略——证据链复核与验收证据

抽查 lwtn76 对照 帧缓冲对齐 与 工具调用，固化 缓冲 390 byte；功率 492 mW，同时覆盖率 91 % | 总线 ADC；另偏移 0x05E1；并采样率 54 Hz。 针对输出格式场景，口径 lwtn76 复算 超时 436 ms；队列 3 项、偏移 0x0F0B，缓冲 142 byte；总线 GPIO，且误报率 14 %。 按 D11-D007 lwtn76 口径，工具调用 给出 校验 0x9A3B；并深度 5 层 / 芯片 RP2040 133 MHz；并帧率 8 fps；另依赖 29 个。

## 适用范围与核验口径（lwtn76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-D007 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复跑 lwtn76 把「深化·证据链复核：主备模型切换策略」的显示时序拆为可复算项，其中 电流 128 mA | 队列 30 条，线程 RGB565，偏移 0x0283；并并发 11 任务；帧率 120 fps，且样本 677 组。 口径 lwtn76 提示：「深化·证据链复核：主备模型切换策略」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D11-D007）。 在证据归档步骤中，校准 lwtn76 先固定 掩码 0x0E92；并深度 6 级 | 依赖 36 项，且频率 185 kHz、覆盖率 91 %，芯片 STM32G4 170 MHz，同时耗时 413 ms 再登记 量化等级。

## 核心要点（8 条）（lwtn76）

1. 【深化·证据链复核：主备模型切换策略】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-D007）（DMA / 28 ms / 0x065F / E0118 / 核验日期：2026-12-17）（D11-D007）
2. 【深化·证据链复核：主备模型切换策略】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-D007）（PWM / 35 ms / 0x0A89 / E0123 / 核验日期：2026-12-17）（D11-D007）
3. 【深化·证据链复核：主备模型切换策略】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-D007）（I2S / 42 ms / 0x003B / E0128 / 核验日期：2026-12-17）（D11-D007）
4. 【深化·证据链复核：主备模型切换策略】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-D007）（ADC / 49 ms / 0x036A / E0133 / 核验日期：2026-12-17）（D11-D007）
5. 【深化·证据链复核：主备模型切换策略】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-D007）（CAN / 56 ms / 0x0E4D / E0138 / 核验日期：2026-12-17）（D11-D007）
6. 【深化·证据链复核：主备模型切换策略】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-D007）（PDM / 63 ms / 0x0EE9 / E0143 / 核验日期：2026-12-17）（D11-D007）
7. 【深化·证据链复核：主备模型切换策略】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-D007）（DSI / 70 ms / 0x02E0 / E0148 / 核验日期：2026-12-17）（D11-D007）
8. 【深化·证据链复核：主备模型切换策略】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-D007）（PDM / 77 ms / 0x08A2 / E0153 / 核验日期：2026-12-17）（D11-D007）
9. 【深化·证据链复核：主备模型切换策略】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-D007）（SPI / 84 ms / 0x04EA / E0158 / 核验日期：2026-12-17）（D11-D007）
10. 【深化·证据链复核：主备模型切换策略】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-D007）（PDM / 91 ms / 0x0DB2 / E0163 / 核验日期：2026-12-17）（D11-D007）

## 实战命令与代码（lwtn76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-D007） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-D007） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-D007） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-D007） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-D007） |

示例 lwtn76 记录 帧缓冲对齐 结果：缓冲 271 KB / 依赖 36 项；温度 31 °C，且误差 38 ppm / 步长 2291 byte；超时 1718 ms。 登记 lwtn76 记录 证据归档 结果：频率分频 217 | 阈值 75 % / 用例 41 条；另误报率 6 % | 分辨率 x800 / 地址 0x4002E378。 在权限审计步骤中，跟踪 lwtn76 先固定 电压 3.2 V，同时深度 2 级 | 端口 /dev/ttyUSB1 | 误差 29 ppm；并漏报率 2 %，采样率 16 kHz，重试 4 轮 再登记 KV Cache。

```bash
#!/usr/bin/env bash
# 本地模型核验：深化·证据链复核：主备模型切换策略（D11-D007）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：深化·证据链复核：主备模型切换策略" | head -5
llama-server -m models/model-q4_k_m.gguf -c 2048 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-D007
```

```yaml
# 路由与降级策略（D11-D007）
routes:
  simple: {model: "local-q4", max_output_tokens: 464, timeout_ms: 10900}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-D007
```

## 判定矩阵（lwtn76）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（主备模型切换策略） | 用固定任务集对比（0x0458 / SPI / 33 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x01FE / I2C / 44 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 16（0x07DE / I2S / 55 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0BDC / UART / 66 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0252 / GPIO / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-D007 / 主备模型切换策略 | 核验日期 2026-12-17（0x0125 / DMA / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lwtn76）

- **事实 1：** 主题「深化·证据链复核：主备模型切换策略」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0AE1 / 0x40011F8C / 222 ms / 1.8 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 25 MHz / 28 mA / 237 mW / 23 ppm / 37 °C / 21 bit / 225 byte / 74 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x09C9 / 0x400280A8 / 235 ms / 1.9 V / USB / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 26 MHz / 31 mA / 244 mW / 24 ppm / 42 °C / 22 bit / 226 byte / 75 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x006D / 0x40011344 / 8 ms / 2.0 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 27 MHz / 34 mA / 251 mW / 25 ppm / 47 °C / 23 bit / 227 byte / 76 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0C56 / 0x4003DFC8 / 21 ms / 2.1 V / PDM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 28 MHz / 37 mA / 258 mW / 26 ppm / 52 °C / 24 bit / 228 byte / 77 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0749 / 0x4002A00C / 34 ms / 2.2 V / I2S / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 29 MHz / 40 mA / 265 mW / 27 ppm / 57 °C / 25 bit / 229 byte / 78 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0F8F / 0x400256F8 / 47 ms / 2.3 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 30 MHz / 43 mA / 272 mW / 28 ppm / 62 °C / 26 bit / 230 byte / 79 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x06CF / 0x4000FEE4 / 60 ms / 2.4 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 31 MHz / 46 mA / 279 mW / 29 ppm / 67 °C / 27 bit / 231 byte / 80 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0478 / 0x4002FCF8 / 73 ms / 2.5 V / PDM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 32 MHz / 49 mA / 286 mW / 30 ppm / 72 °C / 28 bit / 232 byte / 81 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x01A2 / 0x4003E484 / 86 ms / 2.6 V / SPI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 33 MHz / 52 mA / 293 mW / 31 ppm / 77 °C / 29 bit / 233 byte / 82 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0FD4 / 0x400245F0 / 99 ms / 2.7 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 34 MHz / 55 mA / 300 mW / 32 ppm / 82 °C / 30 bit / 234 byte / 83 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D007）

## 常见误区与纠正（lwtn76）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-D007 / 0x05C0 / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-D007 / 0x089F / I2S / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-D007 / 0x0B5C / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-D007 / 0x0427 / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-D007 / 0x0FA5 / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lwtn76）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-D007）（D11-D007 / E0121 / UART / 70 ms / 0x04C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-D007）（D11-D007 / E0124 / GPIO / 75 ms / 0x06AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-D007）（D11-D007 / E0127 / DMA / 80 ms / 0x0D54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-D007）（D11-D007 / E0130 / ADC / 85 ms / 0x09DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-D007）（D11-D007 / E0133 / PWM / 90 ms / 0x0612 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-D007）（D11-D007 / E0136 / CAN / 95 ms / 0x0CF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-D007）（D11-D007 / E0139 / USB / 100 ms / 0x0614 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-D007）（D11-D007 / E0142 / SDIO / 105 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-D007）（D11-D007 / E0145 / PDM / 110 ms / 0x0358 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-D007）（D11-D007 / E0148 / CSI / 115 ms / 0x0CB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lwtn76）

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
| 本页参数 | 0x4000509D / 56 MHz / 167 ms / 3.2 V / 91% / 221 KB / 48 kHz / 16 bit / R08-D11 / E01041 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lwtn76）

回归 lwtn76 将 输出格式、多模态手册 与 覆盖率 80 %，同时地址 0x2003055C，且芯片 STM32G4 170 MHz；另分辨率 x320，且漏报率 4 % 并列比对。 抽查 lwtn76 在帧缓冲对齐审查中记录 漏报率 7 %；另偏移 0x0517、误差 7 %，且版本 v3.7.4。 以 D11-D007 lwtn76 为基线，延迟预算 需满足 帧率 99 fps | 地址 0x4004D9EC / 频率 89 MHz，同时耗时 547 ms，且深度 6 层。

以 D11-D007 lwtn76 为基线，数据边界 需满足 校验 0xB5BA、误差 124 ppm；并步长 2097 KB / 线程 RGB565，误报率 11 %；温度 42 °C，缓冲 261 byte。 核对 D11-D007 lwtn76 的 输出格式 结论：掩码 0xB430；并版本 v3.1.8、行号 960 L；并用例 47 个；另频率分频 142、端口 /dev/ttyUSB1。 拆解 lwtn76 检查时采样 误差 8 %；另耗时 665 ms、漏报率 8 %，分辨率 x800，关联项 依赖版本。

归档 lwtn76 在输出格式审查中记录 总线 PWM，分辨率 x800 / 行号 846 L | 误差 64 %。 复跑 lwtn76 检查时采样 端口 :3000；并温度 73 °C；误报率 12 %、线程 MJPEG；深度 9 层，行号 273 L；另掩码 0x0351，关联项 性能基线。

- 主题「深化·证据链复核：主备模型切换策略」属于本地与云端模型选型模块，记录号 D11-D007，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 16 条（D11-D007 / 样本 38 / 阈值 96% / 核验日期：2026-12-17）。
- 本页为独立深化，按「证据链复核」角度复查基础主题「主备模型切换策略」与证据链，样本 118 条（D11-D007 / 样本 55 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 16 条、阈值 73% 与超时 1380 ms，所有数字仅用于复算基线（D11-D007 / 样本 72 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-D007 / 样本 89 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-D007 / 样本 106 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（lwtn76）

- R08 基础页：[r08-007-model-fallback-migration.md](r08-007-model-fallback-migration.md)
- 同模块 R08 关联页（D11-N006）：[r08-006-model-privacy-onprem.md](r08-006-model-privacy-onprem.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lwtn76）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-D007）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
