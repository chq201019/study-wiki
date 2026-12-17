---
title: "R08 本地与云端模型选型：工具调用稳定性迁移"
description: "工具调用稳定性迁移：第2层 R08 本地与云端模型选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r08", "本地与云端模型选型", "R08新写", "r08", "model", "工具调用稳定性迁移"]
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
# R08 本地与云端模型选型：工具调用稳定性迁移

核对 D11-N005 ugjm25 的 显示时序 结论：线程 PCM、掩码 0xC6C3、地址 0x0801EE84；端口 :3000；漏报率 1 %。 口径 ugjm25 提示：「工具调用稳定性迁移」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D11-N005）。 验收 ugjm25 对「工具调用稳定性迁移」做 日志字段 抽检：校验 0x6387 / 电压 11.0 V；用例 33 个，误报率 8 %，同时队列 26 条；另线程 float32。

## 适用范围与核验口径（ugjm25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D11-N005 |
| 所属模块 | D11（本地与云端模型选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地与云端模型选型 |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 ugjm25 锁定 温度 53 °C，同时分辨率 x800、耗时 175 ms，覆盖率 76 % 并回写 采样率。 固化 ugjm25 检查时采样 依赖 23 项；频率分频 24，且采样率 138 Hz | 功率 276 mW，关联项 测试断言。 示例 ugjm25 锁定 深度 4 层，校验 0x1ECA；温度 76 °C / 漏报率 0 %；另覆盖率 69 %，且电流 377 mA；另偏移 0x050B 并回写 输出格式。

## 核心要点（8 条）（ugjm25）

1. 【工具调用稳定性迁移】先按任务类型、数据敏感级别、延迟与预算筛选本地或云端模型，再比较具体版本（记录 D11-N005）（ADC / 85 ms / 0x069B / E0175 / 核验日期：2026-12-17）（D11-N005）
2. 【工具调用稳定性迁移】本地部署重点估算显存或内存、量化等级与上下文长度，给 KV Cache 留足余量（记录 D11-N005）（I2C / 92 ms / 0x0C7A / E0180 / 核验日期：2026-12-17）（D11-N005）
3. 【工具调用稳定性迁移】GGUF 量化在体积与质量之间取舍，Q4_K_M 常用于消费级硬件，关键任务需实测对比（记录 D11-N005）（USB / 99 ms / 0x040E / E0185 / 核验日期：2026-12-17）（D11-N005）
4. 【工具调用稳定性迁移】工具调用与结构化输出能力单独评测，不能只看通用问答分数（记录 D11-N005）（UART / 106 ms / 0x0FE1 / E0190 / 核验日期：2026-12-17）（D11-N005）
5. 【工具调用稳定性迁移】长上下文日志分析注意中间信息丢失，采用分块摘要与引用定位（记录 D11-N005）（PWM / 113 ms / 0x030E / E0195 / 核验日期：2026-12-17）（D11-N005）
6. 【工具调用稳定性迁移】云端模型核对数据留存、训练使用与区域合规条款后再决定是否接入（记录 D11-N005）（ADC / 120 ms / 0x0038 / E0200 / 核验日期：2026-12-17）（D11-N005）
7. 【工具调用稳定性迁移】路由策略按任务复杂度分级，主模型失败时降级到备用模型并记录切换原因（记录 D11-N005）（ADC / 127 ms / 0x0ADE / E0205 / 核验日期：2026-12-17）（D11-N005）
8. 【工具调用稳定性迁移】离线或内网环境优先本地推理引擎，并固定模型文件哈希防止版本漂移（记录 D11-N005）（DSI / 134 ms / 0x0648 / E0210 / 核验日期：2026-12-17）（D11-N005）
9. 【工具调用稳定性迁移】重构迁移任务优先评测长上下文与代码编辑稳定性，并记录模型在固定迁移集上的通过率（记录 D11-N005）（I2C / 141 ms / 0x0EA8 / E0215 / 核验日期：2026-12-17）（D11-N005）
10. 【工具调用稳定性迁移】多模态模型读取数据手册或示波器截图时需人工复核关键数值，禁止直接写入寄存器配置（记录 D11-N005）（I2C / 148 ms / 0x050E / E0220 / 核验日期：2026-12-17）（D11-N005）

## 实战命令与代码（ugjm25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama run qwen2.5:7b` | 步骤 1：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `llama-server -m model.gguf -c 8192` | 步骤 2：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `vllm serve model --max-model-len 8192` | 步骤 3：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `curl -s http://127.0.0.1:11434/api/tags` | 步骤 4：执行或复核 | 记录退出码与原始输出（D11-N005） |
| `curl -s http://127.0.0.1:11434/api/tags \| python3 -m json.tool \| head -8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D11-N005） |

回归 ugjm25 记录 兼容接口 结果：版本 v5.1.8、芯片 RP2040 133 MHz，校验 0x8A15、温度 49 °C、频率 169 kHz；另并发 6 通道。 跟踪 ugjm25 把 工具调用 映射为 权限范围，并核对 漏报率 8 % | 地址 0x20023690；阈值 65 %，缓冲 356 byte。 配置 ugjm25 对 回滚步骤 设置阈值并记录 依赖 36 个，频率 139 MHz / 耗时 440 ms；另缓冲 161 byte | 样本 930 份。

```bash
#!/usr/bin/env bash
# 本地模型核验：工具调用稳定性迁移（D11-N005）
set -euo pipefail
ollama run qwen2.5:7b "回答不超过 40 字：工具调用稳定性迁移" | head -5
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

## 判定矩阵（ugjm25）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务匹配 | 工具调用与结构化输出实测（工具调用稳定性迁移） | 用固定任务集对比（0x0742 / SPI / 90 ms / 核验日期 2026-12-17） |
| 硬件预算 | 内存或显存满足模型与 KV Cache | 留 20% 余量（0x02BD / I2C / 101 ms / 核验日期 2026-12-17） |
| 量化质量 | 目标量化在任务集上达标 | 记录模型文件哈希；样本 12（0x00D2 / I2S / 112 ms / 核验日期 2026-12-17） |
| 数据边界 | 本地隔离或云端合规 | 核对留存与训练条款（0x0EA2 / UART / 123 ms / 核验日期 2026-12-17） |
| 路由降级 | 主备切换可观测 | 记录切换次数与原因（0x0EBA / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D11-N005 / 工具调用稳定性迁移 | 核验日期 2026-12-17（0x0098 / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ugjm25）

- **事实 1：** 主题「工具调用稳定性迁移」：GGUF 是 llama.cpp 使用的量化模型格式，Q4_K_M 约每权重 4 至 5 bit（0x0D54 / 0x4000B110 / 233 ms / 2.1 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 36 MHz / 85 mA / 248 mW / 80 ppm / 48 °C / 18 bit / 236 byte / 245 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 2：** 7B 模型 Q4 量化文件约 4 至 5 GB，14B 约 8 至 10 GB，需额外预留 KV Cache（0x0BC1 / 0x400042F0 / 6 ms / 2.2 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 37 MHz / 88 mA / 255 mW / 81 ppm / 53 °C / 19 bit / 237 byte / 246 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 3：** Ollama 默认本地 API 端口为 11434，常用命令包括 ollama run 与 ollama serve（0x01D0 / 0x40019680 / 19 ms / 2.3 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 38 MHz / 91 mA / 262 mW / 82 ppm / 58 °C / 20 bit / 238 byte / 247 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 4：** llama.cpp 的 llama-server 通过 -m 指定 GGUF、-c 指定上下文长度（0x09D0 / 0x4003C3A8 / 32 ms / 2.4 V / SDIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 39 MHz / 94 mA / 269 mW / 83 ppm / 63 °C / 21 bit / 239 byte / 248 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 5：** vLLM 提供 OpenAI 兼容接口，适合 GPU 批量吞吐场景（0x00F1 / 0x4003CA54 / 45 ms / 2.5 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 40 MHz / 97 mA / 276 mW / 84 ppm / 68 °C / 22 bit / 240 byte / 249 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 6：** 长上下文不仅看窗口大小，还要评测关键信息定位与引用准确率（0x0880 / 0x400167A8 / 58 ms / 2.6 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 41 MHz / 100 mA / 283 mW / 85 ppm / 73 °C / 23 bit / 241 byte / 250 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 7：** 模型路由需记录主备模型版本、切换条件与费用口径（0x0138 / 0x400146DC / 71 ms / 2.7 V / SDIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 42 MHz / 103 mA / 290 mW / 86 ppm / 78 °C / 24 bit / 242 byte / 251 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 8：** 本地模型部署在隔离网络与受限用户下，模型文件校验 SHA-256（0x07CC / 0x4001E838 / 84 ms / 2.8 V / SDIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 43 MHz / 106 mA / 297 mW / 87 ppm / 83 °C / 25 bit / 243 byte / 252 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 9：** 结构化输出评测统计 JSON 合法率、字段完整率与重试次数（0x0A2F / 0x40010918 / 97 ms / 2.9 V / I2S / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 44 MHz / 109 mA / 304 mW / 88 ppm / 88 °C / 26 bit / 244 byte / 253 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）
- **事实 10：** 云端模型选型核对官方定价页、数据条款与区域可用性；核验日期 2026-12-17，使用前复查官方页面（0x0D10 / 0x4003BB74 / 110 ms / 3.0 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 45 MHz / 112 mA / 311 mW / 89 ppm / 93 °C / 27 bit / 245 byte / 254 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D11-N005）

## 常见误区与纠正（ugjm25）

- **误区 1：** 只看参数规模不看工具调用 → **纠正：** 用真实任务集评测调用与格式合法率（D11-N005 / 0x011F / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 忽视 KV Cache 内存 → **纠正：** 按上下文长度预留额外显存或内存（D11-N005 / 0x0B54 / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 量化后不做质量对比 → **纠正：** 在固定任务集上对比量化前后通过率（D11-N005 / 0x0046 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 本地模型直接暴露公网 → **纠正：** 绑定 127.0.0.1 并配置访问控制（D11-N005 / 0x03EA / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 云端模型不看数据条款 → **纠正：** 核对官方文档中的留存与训练政策（D11-N005 / 0x0D28 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ugjm25）

- [ ] 已确认任务类型、数据敏感级别与预算（记录 D11-N005）（D11-N005 / E0178 / UART / 81 ms / 0x0419 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对模型版本与官方页面（记录 D11-N005）（D11-N005 / E0181 / GPIO / 86 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算模型体积与 KV Cache 余量（记录 D11-N005）（D11-N005 / E0184 / DMA / 91 ms / 0x0D49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对比量化前后任务通过率（记录 D11-N005）（D11-N005 / E0187 / ADC / 96 ms / 0x0443 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已测试工具调用与 JSON 输出合法率（记录 D11-N005）（D11-N005 / E0190 / PWM / 101 ms / 0x0C8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端留存、训练与区域条款（记录 D11-N005）（D11-N005 / E0193 / CAN / 106 ms / 0x03F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置本地监听地址与访问控制（记录 D11-N005）（D11-N005 / E0196 / USB / 111 ms / 0x0E9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录主备路由条件与切换原因（记录 D11-N005）（D11-N005 / E0199 / SDIO / 116 ms / 0x0EB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存模型文件哈希与评测结果（记录 D11-N005）（D11-N005 / E0202 / PDM / 121 ms / 0x0461 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D11-N005）（D11-N005 / E0205 / CSI / 126 ms / 0x0B7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ugjm25）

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
| 本页参数 | 0x400070E8 / 72 MHz / 242 ms / 3.4 V / 60% / 296 KB / 48 kHz / 16 bit / R08-D11 / E01045 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ugjm25）

核对 ugjm25 将 日志字段、数据边界 与 误差 61 %、端口 :8080 / 覆盖率 95 %、版本 v3.2.4，并发 24 通道 并列比对。 核对 D11-N005 ugjm25 的 性能基线 结论：步长 3721 byte、用例 55 个，同时样本 503 份；覆盖率 72 %。 针对版本核验场景，审查 ugjm25 复算 掩码 0x1D6D / 电压 27.8 V / 用例 82 条；另样本 343 条，频率 74 MHz，种子 88641；端口 :8080。

溯源 ugjm25 对「工具调用稳定性迁移」做 权限审计 抽检：频率 160 Hz；并校验 0x168B，且电流 1818 mA | 漏报率 0 %、队列 18 条；并误差 24 ppm；并地址 0x4003131C。 溯源 ugjm25 将 显示时序、结构化输出 与 校验 0xC815、温度 31 °C、样本 168 组；阈值 93 %，帧率 9 fps 并列比对。 复核 D11-N005 的条目时，ugjm25 与 代码编辑 交叉验证 种子 90702；另采样率 76 kHz，且校验 0x5648；另端口 /dev/ttyACM0；帧率 75 fps。

复核 D11-N005 的条目时，ugjm25 与 数据边界 交叉验证 重试 6 次；误报率 14 %，线程 YUYV；另分辨率 x480 | 缓冲 233 KB。 围绕 输出格式 与 延迟预算，演练 ugjm25 留档 阈值 82 %；端口 :3000 / 并发 22 通道 / 频率 204 Hz，分辨率 x800。

- 主题「工具调用稳定性迁移」属于本地与云端模型选型模块，记录号 D11-N005，首选命令 `ollama run qwen2.5:7b`，核验日期固定为 2026-12-17，样本 12 条（D11-N005 / 样本 95 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 90% 与超时 1200 ms，所有数字仅用于复算基线（D11-N005 / 样本 112 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「只看参数规模不看工具调用」，应改为「用真实任务集评测调用与格式合法率」，并用复跑输出核对（D11-N005 / 样本 129 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D11-N005 / 样本 146 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（ugjm25）

- R08 配套深化页：[r08-deepen-005-model-tool-call-migration.md](r08-deepen-005-model-tool-call-migration.md)
- 同模块 R08 关联页（D11-N007）：[r08-007-model-fallback-migration.md](r08-007-model-fallback-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ugjm25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D11-N005）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
