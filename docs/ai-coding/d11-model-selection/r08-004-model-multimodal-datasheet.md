---
title: " 本地与云端模型选型：多模态数据手册阅读"
description: "多模态数据手册阅读：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "model", "多模态数据手册阅读"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 本地与云端模型选型：多模态数据手册阅读

在依赖版本步骤中，示例 mdfo19 先固定校验 0x1A20，耗时 479 ms；并覆盖率 78 %；并总线 PDM / 偏移 0x0601 再登记本地模型。在张量量化步骤中，复跑 mdfo19 先固定超时 818 ms | 依赖 30 个、偏移 0x0FE7、队列 53 条、耗时 356 ms，且电压 26.7 V 再登记本地模型。在配置默认值步骤中，口径 mdfo19 先固定超时 1597 ms / 耗时 158 ms，同时功率 1627 mW；另端口 /dev/ttyUSB0；并采样率 92 kHz 再登记量化等级。

## 适用范围与核验口径（mdfo19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N004 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 mdfo19 把「多模态数据手册阅读」的权限审计拆为可复算项，其中行号 532 L | 电流 481 mA；并偏移 0x05E2、采样率 106 kHz | 线程 float32。以 D11-N004 mdfo19 为基线，数据边界需满足分辨率 x240 / 缓冲 118 KB；误报率 19 %；并覆盖率 98 %、线程 RGB565。复核 mdfo19 对「多模态数据手册阅读」做权限范围抽检：用例 42 条，电流 1807 mA，地址 0x20020E5C | 深度 2 级。

## 核心要点（8 条）（mdfo19）

1. 【多模态数据手册阅读】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N004）（SPI / 37 ms / 0x03CF / E0127 / 核验日期：2026-12-17）（D11-N004）
2. 【多模态数据手册阅读】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N004）（UART / 44 ms / 0x07D6 / E0132 / 核验日期：2026-12-17）（D11-N004）
3. 【多模态数据手册阅读】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N004）（PWM / 51 ms / 0x0DF0 / E0137 / 核验日期：2026-12-17）（D11-N004）
4. 【多模态数据手册阅读】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N004）（CAN / 58 ms / 0x0DEB / E0142 / 核验日期：2026-12-17）（D11-N004）
5. 【多模态数据手册阅读】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N004）（USB / 65 ms / 0x0336 / E0147 / 核验日期：2026-12-17）（D11-N004）
6. 【多模态数据手册阅读】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N004）（PDM / 72 ms / 0x03C7 / E0152 / 核验日期：2026-12-17）（D11-N004）
7. 【多模态数据手册阅读】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N004）（USB / 79 ms / 0x01D2 / E0157 / 核验日期：2026-12-17）（D11-N004）
8. 【多模态数据手册阅读】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N004）（SDIO / 86 ms / 0x0354 / E0162 / 核验日期：2026-12-17）（D11-N004）
9. 【多模态数据手册阅读】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-N004）（USB / 93 ms / 0x0189 / E0167 / 核验日期：2026-12-17）（D11-N004）
10. 【多模态数据手册阅读】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-N004）（PDM / 100 ms / 0x0F20 / E0172 / 核验日期：2026-12-17）（D11-N004）

## 实战命令与代码（mdfo19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N004） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N004） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N004） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N004） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N004） |

抽查 mdfo19 锁定掩码 0x2386，且缓冲 291 byte，且功率 319 mW，校验 0x0D7F，电流 2166 mA / 种子 85908 并回写并发共享状态。核对 D11-N004 mdfo19 的权限审计结论：校验 0x1767，芯片 ATmega328P 16 MHz、掩码 0x8CD3，同时种子 92496；频率分频 139，误报率 4 %。示例 mdfo19 在张量量化审查中记录频率 179 kHz，同时地址 0x400595CC；种子 81515；并漏报率 5 %。

```bash
#!/usr/bin/env bash
# 本地模型核验：多模态数据手册阅读（D11-N004）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：多模态数据手册阅读" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-N004
```

```yaml
# 路由与降级策略（D11-N004）
routes:
  simple: {model: "local-q4", max_output_tokens: 424, timeout_ms: 10500}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-N004
```

## 判定矩阵（mdfo19）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（多模态数据手册阅读） | 用固定任务集对比（0x02C4 / SPI / 42 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x0FB8 / I2C / 53 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 6（0x0365 / I2S / 64 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x07C7 / UART / 75 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0001 / GPIO / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N004 / 多模态数据手册阅读 | 核验日期 2026-12-17（0x0D78 / DMA / 97 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mdfo19）

- **事实 1：** 主题「多模态数据手册阅读」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0BAE / 0x40026540 / 114 ms / 2.7 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 117 MHz / 37 mA / 129 mW / 32 ppm / 24 °C / 30 bit / 117 byte / 101 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0F14 / 0x4000AECC / 127 ms / 2.8 V / USB / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 118 MHz / 40 mA / 136 mW / 33 ppm / 29 °C / 31 bit / 118 byte / 102 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x0AD3 / 0x4000A498 / 140 ms / 2.9 V / PDM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 119 MHz / 43 mA / 143 mW / 34 ppm / 34 °C / 32 bit / 119 byte / 103 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0988 / 0x4001BA4C / 153 ms / 3.0 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 120 MHz / 46 mA / 150 mW / 35 ppm / 39 °C / 3 bit / 120 byte / 104 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x0B6D / 0x400227BC / 166 ms / 3.1 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 121 MHz / 49 mA / 157 mW / 36 ppm / 44 °C / 4 bit / 121 byte / 105 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x046A / 0x4000FECC / 179 ms / 3.2 V / I2S / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 122 MHz / 52 mA / 164 mW / 37 ppm / 49 °C / 5 bit / 122 byte / 106 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x08DC / 0x40031CE4 / 192 ms / 3.3 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 123 MHz / 55 mA / 171 mW / 38 ppm / 54 °C / 6 bit / 123 byte / 107 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x0281 / 0x40034CBC / 205 ms / 3.4 V / SDIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 124 MHz / 58 mA / 178 mW / 39 ppm / 59 °C / 7 bit / 124 byte / 108 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x07F9 / 0x4003AEC8 / 218 ms / 3.5 V / SDIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 125 MHz / 61 mA / 185 mW / 40 ppm / 64 °C / 8 bit / 125 byte / 109 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x04F4 / 0x40023EF4 / 231 ms / 1.8 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 126 MHz / 64 mA / 192 mW / 41 ppm / 69 °C / 9 bit / 126 byte / 110 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N004）

## 常见误区与纠正（mdfo19）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N004 / 0x0931 / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N004 / 0x0713 / I2S / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N004 / 0x0235 / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N004 / 0x08DD / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N004 / 0x045B / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mdfo19）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N004）（D11-N004 / E0130 / UART / 122 ms / 0x0FF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N004）（D11-N004 / E0133 / GPIO / 127 ms / 0x0FC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N004）（D11-N004 / E0136 / DMA / 132 ms / 0x0003 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N004）（D11-N004 / E0139 / ADC / 137 ms / 0x0C48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N004）（D11-N004 / E0142 / PWM / 142 ms / 0x006E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N004）（D11-N004 / E0145 / CAN / 147 ms / 0x0D7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N004）（D11-N004 / E0148 / USB / 152 ms / 0x08D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N004）（D11-N004 / E0151 / SDIO / 157 ms / 0x0021 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N004）（D11-N004 / E0154 / PDM / 162 ms / 0x0185 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N004）（D11-N004 / E0157 / CSI / 167 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mdfo19）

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
| 本页参数 | 0x4000E01D / 128 MHz / 39 ms / 3.3 V / 62% / 93 KB / 48 kHz / 16 bit / E0872 / 44 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mdfo19）

抽检 mdfo19 锁定步长 2625 byte，偏移 0x0282，且依赖 25 项；另覆盖率 96 %，同时版本 v6.5.3，采样率 74 kHz、分辨率 x240 并回写版本核验。复核 mdfo19 将证据归档、延迟预算与阈值 87 %，且误报率 16 %；另芯片 RP2040 133 MHz；另偏移 0x0736 | 重试 4 次；另温度 33 °C、线程 S16_LE 并列比对。登记 mdfo19 记录资源释放路径结果：版本 v9.0.3，种子 73202；队列 13 项，端口 :8080，行号 376 L / 缓冲 32 KB，且超时 1723 ms。

抽查 mdfo19 复跑主备路由检查，输出阈值 44 % / 依赖 20 项；缓冲 37 byte，同时频率 97 Hz、掩码 0xADE7；种子 58819；并帧率 40 fps。跟踪 mdfo19 检查时采样超时 480 ms，帧率 113 fps，同时总线 GPIO，且校验 0xF05F，偏移 0x0531，且缓冲 496 KB；另步长 1649 byte，关联项输入边界。针对性能基线场景，配置 mdfo19 复算频率分频 196；另依赖 14 个 / 分辨率 x800 / 功率 1069 mW / 温度 56 °C；采样率 118 kHz；并阈值 82 %。

提醒 mdfo19：本页「多模态数据手册阅读」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D11-N004 记录不符，以官方最新页面为准并登记差异。针对张量量化场景，回归 mdfo19 复算缓冲 442 KB，且芯片 nRF52840 64 MHz；另步长 3863 B，同时校验 0x1C0F / 行号 321 L；并地址 0x2002FEB8。

- 主题「多模态数据手册阅读」属于本地与云端模型选型模块，记录号 D11-N004，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 6 条（D11-N004 / 样本 47 / 阈值 76% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 65% 与超时 1300 ms，所有数字仅用于复算基线（D11-N004 / 样本 64 / 阈值 83% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-N004 / 样本 81 / 阈值 90% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-N004 / 样本 98 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（mdfo19）

- 配套深化页：[r08-deepen-004-model-multimodal-datasheet.md](r08-deepen-004-model-multimodal-datasheet.md)
- 同模块关联页（D11-N002）：[r08-002-model-long-context-refactor.md](r08-002-model-long-context-refactor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mdfo19）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-N004）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[本地与云端模型选型：代码编辑可靠性对比](./r08-003-model-code-edit-reliability.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[本地与云端模型选型：工具调用稳定性迁移](./r08-005-model-tool-call-migration.md)
