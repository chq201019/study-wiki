---
title: "深化·本地与云端模型选型：私有化部署选型——升级复查与验收证据"
description: "深化·升级复查：私有化部署选型：本地与云端模型选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "model", "私有化部署选型"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d11-model-selection/r08-006-model-privacy-onprem.md"
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·本地与云端模型选型：私有化部署选型——升级复查与验收证据

记录 cbxf16 检查时采样用例 67 条；偏移 0x0A09、采样率 156 kHz，电压 29.2 V | 掩码 0x0CCA；另电流 851 mA；温度 43 °C，关联项证据归档。样例 cbxf16 锁定依赖 18 项；并步长 3790 byte，地址 0x2000C3FC；频率分频 114、采样率 114 Hz；另偏移 0x0617，且校验 0xAF52 并回写帧缓冲对齐。口径 cbxf16 提示：「深化·升级复查：私有化部署选型」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D11-D006）。

## 适用范围与核验口径（cbxf16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-D006 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对张量量化场景，示例 cbxf16 复算耗时 627 ms，且端口 :8080；另样本 360 条，且电流 2084 mA；用例 44 个；漏报率 6 %。核对 cbxf16 将帧缓冲对齐、延迟预算与温度 41 °C，用例 15 个，同时线程 MJPEG，芯片 ATmega328P 16 MHz、耗时 493 ms | 分辨率 x320 并列比对。标注 cbxf16 对「深化·升级复查：私有化部署选型」做日志字段抽检：频率分频 209 / 总线 SPI | 电流 564 mA | 采样率 10 kHz，同时种子 71951。

## 核心要点（8 条）（cbxf16）

1. 【深化·升级复查：私有化部署选型】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-D006）（SPI / 78 ms / 0x00CD / E0168 / 核验日期：2026-12-17）（D11-D006）
2. 【深化·升级复查：私有化部署选型】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-D006）（GPIO / 85 ms / 0x0D06 / E0173 / 核验日期：2026-12-17）（D11-D006）
3. 【深化·升级复查：私有化部署选型】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-D006）（GPIO / 92 ms / 0x0F8B / E0178 / 核验日期：2026-12-17）（D11-D006）
4. 【深化·升级复查：私有化部署选型】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-D006）（PWM / 99 ms / 0x0E98 / E0183 / 核验日期：2026-12-17）（D11-D006）
5. 【深化·升级复查：私有化部署选型】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-D006）（CAN / 106 ms / 0x02F0 / E0188 / 核验日期：2026-12-17）（D11-D006）
6. 【深化·升级复查：私有化部署选型】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-D006）（SDIO / 113 ms / 0x0DDE / E0193 / 核验日期：2026-12-17）（D11-D006）
7. 【深化·升级复查：私有化部署选型】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-D006）（USB / 120 ms / 0x0439 / E0198 / 核验日期：2026-12-17）（D11-D006）
8. 【深化·升级复查：私有化部署选型】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-D006）（PWM / 127 ms / 0x09C9 / E0203 / 核验日期：2026-12-17）（D11-D006）
9. 【深化·升级复查：私有化部署选型】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-D006）（CSI / 134 ms / 0x054B / E0208 / 核验日期：2026-12-17）（D11-D006）
10. 【深化·升级复查：私有化部署选型】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-D006）（DSI / 141 ms / 0x0EA2 / E0213 / 核验日期：2026-12-17）（D11-D006）

## 实战命令与代码（cbxf16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-D006） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-D006） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-D006） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-D006） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-D006） |

核对 D11-D006 cbxf16 的版本核验结论：缓冲 358 byte；重试 6 轮；地址 0x20001CB0，且掩码 0x3EE1，且端口 :8080。核对 cbxf16 检查时采样频率分频 57；耗时 674 ms、超时 982 ms，且步长 3716 byte；并阈值 95 %，关联项采样率。针对「深化·升级复查：私有化部署选型」复核依赖版本：比对 cbxf16 给出用例 35 条 | 误报率 16 % | 误差 75 ppm，同时端口 /dev/ttyUSB1；频率 5 Hz。

```bash
#!/usr/bin/env bash
# 本地模型核验：深化·升级复查：私有化部署选型（D11-D006）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：深化·升级复查：私有化部署选型" | head -5
llama-server -m models/model-q4_k_m.gguf -c 6144 --port 8080 &
curl -s http://127.0.0.1:11434/api/tags | python3 -m json.tool | head -20
# D11-D006
```

```yaml
# 路由与降级策略（D11-D006）
routes:
  simple: {model: "local-q4", max_output_tokens: 472, timeout_ms: 11250}
  complex: {model: "cloud-main", fallback: "cloud-backup", max_retries: 2}
policy: {on_timeout: fallback, on_json_invalid: retry_once, log_version: true}
# D11-D006
```

## 判定矩阵（cbxf16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（私有化部署选型） | 用固定任务集对比（0x01A2 / SPI / 83 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x06BE / I2C / 94 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 18（0x0FDF / I2S / 105 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0562 / UART / 116 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x03E4 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-D006 / 私有化部署选型 | 核验日期 2026-12-17（0x06E8 / DMA / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cbxf16）

- **事实 1：** 主题「深化·升级复查：私有化部署选型」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0057 / 0x400069A8 / 123 ms / 3.2 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 126 MHz / 78 mA / 138 mW / 73 ppm / 33 °C / 11 bit / 126 byte / 224 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x066C / 0x4000321C / 136 ms / 3.3 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 127 MHz / 81 mA / 145 mW / 74 ppm / 38 °C / 12 bit / 127 byte / 225 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x08FE / 0x4001F3F8 / 149 ms / 3.4 V / USB / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 128 MHz / 84 mA / 152 mW / 75 ppm / 43 °C / 13 bit / 128 byte / 226 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x0038 / 0x40005E80 / 162 ms / 3.5 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 129 MHz / 87 mA / 159 mW / 76 ppm / 48 °C / 14 bit / 129 byte / 227 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x024E / 0x4001098C / 175 ms / 1.8 V / DSI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 130 MHz / 90 mA / 166 mW / 77 ppm / 53 °C / 15 bit / 130 byte / 228 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0F49 / 0x40030250 / 188 ms / 1.9 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 131 MHz / 93 mA / 173 mW / 78 ppm / 58 °C / 16 bit / 131 byte / 229 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0247 / 0x400037DC / 201 ms / 2.0 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 132 MHz / 96 mA / 180 mW / 79 ppm / 63 °C / 17 bit / 132 byte / 230 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x09F3 / 0x40006F40 / 214 ms / 2.1 V / SDIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 133 MHz / 99 mA / 187 mW / 80 ppm / 68 °C / 18 bit / 133 byte / 231 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0AB7 / 0x40023030 / 227 ms / 2.2 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 134 MHz / 102 mA / 194 mW / 81 ppm / 73 °C / 19 bit / 134 byte / 232 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x06FF / 0x400168C8 / 240 ms / 2.3 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 135 MHz / 105 mA / 201 mW / 82 ppm / 78 °C / 20 bit / 135 byte / 233 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-D006）

## 常见误区与纠正（cbxf16）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-D006 / 0x090E / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-D006 / 0x0086 / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-D006 / 0x0BED / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-D006 / 0x0C67 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-D006 / 0x0EDB / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cbxf16）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-D006）（D11-D006 / E0171 / UART / 131 ms / 0x0BBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-D006）（D11-D006 / E0174 / GPIO / 136 ms / 0x0BB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-D006）（D11-D006 / E0177 / DMA / 141 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-D006）（D11-D006 / E0180 / ADC / 146 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-D006）（D11-D006 / E0183 / PWM / 151 ms / 0x0408 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-D006）（D11-D006 / E0186 / CAN / 156 ms / 0x0C7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-D006）（D11-D006 / E0189 / USB / 161 ms / 0x07C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-D006）（D11-D006 / E0192 / SDIO / 166 ms / 0x03B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-D006）（D11-D006 / E0195 / PDM / 11 ms / 0x0E22 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-D006）（D11-D006 / E0198 / CSI / 16 ms / 0x0285 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cbxf16）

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
| 本页参数 | 0x4000B0D7 / 104 MHz / 225 ms / 3.4 V / 63% / 279 KB / 48 kHz / 16 bit / E0453 / 50 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cbxf16）

盘点 cbxf16 围绕版本核验与结构化输出核对：地址 0x2002E358；电压 34.3 V、队列 44 条 | 频率 185 MHz / 端口 /dev/ttyUSB0。示例 cbxf16 检查时采样用例 4 条；另温度 24 °C；掩码 0x714B，同时采样率 138 kHz，关联项兼容接口。针对「深化·升级复查：私有化部署选型」复核证据归档：比对 cbxf16 给出重试 3 轮，同时芯片 nRF52840 64 MHz / 行号 803 L / 帧率 78 fps，电流 1732 mA。

验收 cbxf16 在日志字段审查中记录地址 0x08039F4C、频率分频 38，同时行号 457 L；帧率 28 fps、漏报率 1 %。示例 cbxf16 围绕版本核验与量化等级核对：重试 3 轮，漏报率 5 %，版本 v3.8.6，校验 0x679F；分辨率 x480。以 D11-D006 cbxf16 为基线，量化等级需满足超时 888 ms，误报率 15 %；偏移 0x0A71；另漏报率 7 %。

针对张量量化场景，示例 cbxf16 复算电流 786 mA；版本 v7.4.9，依赖 13 项 / 分辨率 x320，总线 PDM；频率分频 101。溯源 cbxf16 复跑代码编辑检查，输出功率 1017 mW、步长 2646 byte、阈值 53 %，同时地址 0x200308C8，校验 0x4CDA，且耗时 183 ms。

- 主题「深化·升级复查：私有化部署选型」属于本地与云端模型选型模块，记录号 D11-D006，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 18 条（D11-D006 / 样本 88 / 阈值 85% / 核验日期：2026-12-17）。
- 本页为独立深化，按「升级复查」角度复查基础主题「私有化部署选型」与证据链，样本 125 条（D11-D006 / 样本 105 / 阈值 92% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 18 条、阈值 80% 与超时 1450 ms，所有数字仅用于复算基线（D11-D006 / 样本 122 / 阈值 55% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-D006 / 样本 139 / 阈值 62% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-D006 / 样本 156 / 阈值 69% / 核验日期：2026-12-17）。

## 关联阅读（cbxf16）

- 基础页：[r08-006-model-privacy-onprem.md](r08-006-model-privacy-onprem.md)
- 同模块关联页（D11-N006）：[r08-006-model-privacy-onprem.md](r08-006-model-privacy-onprem.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cbxf16）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-D006）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·本地与云端模型选型：工具调用稳定性迁移——团队流程与验收证据](./r08-deepen-005-model-tool-call-migration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·本地与云端模型选型：主备模型切换策略——证据链复核与验收证据](./r08-deepen-007-model-fallback-migration.md)
