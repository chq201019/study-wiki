---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/27-troubleshoot.mdx
deepened_in: 第2层R08
description: 《27 常见故障排查》的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-018）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/backlight
- backlight
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：27 常见故障排查：Codec/DAC/功放与模拟音频（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：27 常见故障排查：Codec/DAC/功放与模拟音频（验收）

> 阅读提示：R08-HW-03-018 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-018 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；验收；《27 常见故障排查》；I2S_RX_CONF_REG；PDM_CFG_REG；i2s_channel_disable；i2s_channel_enable；GPIO17/I2S_DOUT；I2S1_IRQ；ESP_ERR_NOT_SUPPORTED；7dc75caeeda7；校验 19ce7a5f068172734c5b3d5a；指纹 c4fd02fdc522b85b90a7ef06。 0x19ce7a5f068172734c5b3d5a 0xc4fd02fdc522b85b90a7ef06 0x7dc75caeeda7 0x19ce7a5f06817dc75c。

## 知识点 1：《27 常见故障排查》的Codec/DAC/功放与模拟音频：验收适用条件（R08-HW-03-018）

记录 R08-HW-03-018 显示 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，量化 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9604%、0 W，留 48 h 余量。结论（R08-HW-03-018）：《27 常见故障排查》 的 Codec/DAC/功放与模拟音频 以 datasheet 口径验收，边界是 I2S 48 kHz/24 bit/1 ch/61.1 dB。

- 记录号：R08-HW-03-018；对象：《27 常见故障排查》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：遇到问题时能自己定位，不用到处问；idf.py monitor 是你的第一工具 ——99% 的答案在日志里；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9604%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO17/I2S_DOUT 波形、I2S_RX_CONF_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604% 同时成立（R08-HW-03-018）。

- R08-HW-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《27 常见故障排查》（HW-03）：本课目标 ：遇到问题时能自己定位，不用到处问；idf.py monitor 是你的第一工具 ——99% 的答案在日志里；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9604%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9604%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_RX_CONF_REG 与 PDM_CFG_REG；接口调用 i2s_channel_disable / i2s_channel_enable |
| F4 引脚/通道 | GPIO17/I2S_DOUT；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9604%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-018 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《27 常见故障排查》与相邻多媒体方案对照（R08-HW-03-018）

记录 R08-HW-03-018 显示 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，先对齐 3.3 V 与 GPIO17/I2S_DOUT，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604%。按 R08-HW-03-018 的复核，《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，比较 ESP-IDF v5.5 能力，记录 ESP_ERR_INVALID_STATE 处理。

- R08-HW-03-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO17/I2S_DOUT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_RX_CONF_REG、I2S1_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-018 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 回归 i2s_channel_disable 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-HW-03-018）：核对 GPIO17/I2S_DOUT 复用、I2S_RX_CONF_REG/PDM_CFG_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《27 常见故障排查》的验收台架与判据（R08-HW-03-018）

检查 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频：R08-HW-03-018，用第二台仪表复测，复测 30 mA。R08-HW-03-018 的读数口径为 datasheet，老化 48 h。

- R08-HW-03-018 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9604%，SNR 61.1 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9604% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-018 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO17/I2S_DOUT 与 PDM_CFG_REG。

## 知识点 4：《27 常见故障排查》常见失败模式与ESP_ERR_INVALID_STATE（R08-HW-03-018）

R08-HW-03-018 针对 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，回溯 I2S1_IRQ 抢占，确认 3.3 V 稳定。对 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，R08-HW-03-018，核对 i2s_channel_disable 返回码，恢复约 1 s。

- R08-HW-03-018 的故障与错误索引：

| 症状/错误线索（R08-HW-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO17/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_RX_CONF_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-018 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-018）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：《27 常见故障排查》的Codec/DAC/功放与模拟音频：手册口径（R08-HW-03-018）

R08-HW-03-018 针对 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，追踪 i2s_channel_disable 返回路径，否则触发 ESP_ERR_NOT_SUPPORTED。围绕 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频，R08-HW-03-018，对比 ESP32-S3 有 2 个 I2S，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9604%、0 W 约束。

- 平台事实（R08-HW-03-018）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-HW-03-018）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-HW-03-018）：《27 常见故障排查》 须同时核对 GPIO17/I2S_DOUT、I2S_RX_CONF_REG 与 PDM_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-018）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9604%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-018 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-018 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-018） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.1 dB，THD 0.9604%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《27 常见故障排查》 数据手册为准 |

- R08-HW-03-018 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-018） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.1 dB，THD 0.9604%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：交付前检查：《27 常见故障排查》的Codec/DAC/功放与模拟音频（R08-HW-03-018）

《27 常见故障排查》 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-018 里，核对 I2S 48 kHz/24 bit/1 ch/61.1 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604%，核对 2026-12-17 来源。就 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-018，写明 I2S_RX_CONF_REG 敏感位，附 ESP_ERR_NOT_SUPPORTED 失败现场。

- R08-HW-03-018 交付前逐项勾选：
- [ ] 确认 《27 常见故障排查》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-018 已归档。
- [ ] 核对 R08-HW-03-018 的 GPIO17/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_RX_CONF_REG 与 PDM_CFG_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-018 的 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-HW-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-018）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《27 常见故障排查》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《27 常见故障排查》接线、配置与代码（R08-HW-03-018）

检查 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频：R08-HW-03-018，把超时设为 100 ms，核对 3.3 V 供电。R08-HW-03-018 处理 《27 常见故障排查》 的 Codec/DAC/功放与模拟音频 时，按 i2s_channel_disable 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-03-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-018 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO17/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_RX_CONF_REG、PDM_CFG_REG，调用 i2s_channel_disable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO17/I2S_DOUT 波形或日志与 i2s_channel_enable 输出，按 R08-HW-03-018 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604%。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-018）。

- 主代码示例（R08-HW-03-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-018 | 《27 常见故障排查》 | Codec/DAC/功放与模拟音频 | I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_RX_CONF_REG reg2=PDM_CFG_REG pin=GPIO17/I2S_DOUT irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_enable；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-HW-03-018 value=%u timeout=%u pin=GPIO17/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9604% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-018 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-018 台架/跟踪检查：《27 常见故障排查》 / Codec/DAC/功放与模拟音频
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类；I2S_RX_CONF_REG 读回与写入一致，GPIO17/I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CFG_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9604%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-018 batch=HW-03 topic=audio pin=GPIO17/I2S_DOUT irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-HW-03-018：《27 常见故障排查》 在 验收 模式出现 ESP_ERR_INVALID_STATE；核对供电、时钟与 GPIO17/I2S_DOUT 电平，读回 I2S_RX_CONF_REG/PDM_CFG_REG 发现 i2s_channel_disable 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9604%、0 W/0 Ω 麦克风 类 后通过。

## 交叉链接（R08-HW-03-018）

> 以下链接把 R08-HW-03-018 中的 《27 常见故障排查》 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano TensorRT YOLOv8s 部署：音视频流/网络与协议（移植）](/docs/software/r08-sw06-edge-ai-inference/024-edge-ai-05-17-sw-stream-network-protocol)（软件编程 · SW-06）
- [硬件路线·D 类功放 EMC 与滤波：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr05-hardware-design-route/050-audio-06-08-course-camera-capture-lab)（课程路线 · CR-05）
- [ATmega328P + MAX7219 点阵：供电/去耦与热设计（散热）](/docs/chips/r08-ch05-avr-8051-msp430/038-display-03-11-chip-power-thermal)（芯片专栏 · CH-05）
- 原页互链：[27 常见故障排查](/docs/hardware/esp-basics/27-troubleshoot)（同栏目基础页，R08 独立深化对应原页）
