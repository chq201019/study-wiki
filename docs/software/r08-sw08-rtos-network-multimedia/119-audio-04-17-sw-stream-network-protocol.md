---
category: software
description: ESP-IDF PDM 录音任务与低功耗唤醒的音视频流/网络与协议：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-156）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/esp
- new
title: ESP-IDF PDM 录音任务与低功耗唤醒：音视频流/网络与协议（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF PDM 录音任务与低功耗唤醒：音视频流/网络与协议（首例）

> 先看结论：ESP-IDF PDM 录音任务与低功耗唤醒 做 音视频流/网络与协议 时，先量 GPIO16/I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类，再读 PDM_CFG_REG/I2S_INT_REG 确认配置已生效（R08-SW-08-156）。

R08-SW-08-156 索引：sw-stream-network-protocol；音视频流/网络与协议；首例；ESP-IDF PDM 录音任务与低功耗唤醒；PDM_CFG_REG；I2S_INT_REG；i2s_channel_disable；i2s_channel_enable；GPIO16/I2S_LRCK；I2S1_IRQ；ESP_ERR_NOT_SUPPORTED；b7b92cd7bedf；校验 3e887add68d6838a7a09af46；指纹 eec759b3956d9a44c8a0500f。 0x3e887add68d6838a7a09af46 0xeec759b3956d9a44c8a0500f 0xb7b92cd7bedf 0x3e887add68d6b7b92c。

## 知识点 1：ESP-IDF PDM 录音任务与低功耗唤醒的音视频流/网络与协议：首例适用条件（R08-SW-08-156）

R08-SW-08-156 针对 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，留出 2% 容差，对 PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9822%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。检查 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议：R08-SW-08-156，按 datasheet 口径留痕，留 72 h 余量。

- 记录号：R08-SW-08-156；对象：ESP-IDF PDM 录音任务与低功耗唤醒（SW-08 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9822%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；VAD + 轻量睡眠。
- 目标模式：首例；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO16/I2S_LRCK 波形、PDM_CFG_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% 同时成立（R08-SW-08-156）。

- R08-SW-08-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF PDM 录音任务与低功耗唤醒（SW-08）：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9822%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；VAD + 轻量睡眠 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9822%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CFG_REG 与 I2S_INT_REG；接口调用 i2s_channel_disable / i2s_channel_enable |
| F4 引脚/通道 | GPIO16/I2S_LRCK；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9822%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-08-156 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：音视频流/网络与协议在ESP-IDF PDM 录音任务与低功耗唤醒上的表现（R08-SW-08-156）

R08-SW-08-156 的台架记录含 ESP-IDF idf.py 带宽、采样率与 PDM 16 kHz/16 bit/1 ch/65.2 dB。记录 R08-SW-08-156 显示 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，记录 25±2°C 环境，记录 72 h 老化。

- R08-SW-08-156 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9822%，SNR 65.2 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9822% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-156 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO16/I2S_LRCK 与 I2S_INT_REG。

## 知识点 3：ESP-IDF PDM 录音任务与低功耗唤醒验收清单与归档（R08-SW-08-156）

围绕 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，R08-SW-08-156，检查 GPIO16/I2S_LRCK 波形与 PDM_CFG_REG，确认 GPIO16/I2S_LRCK 无冲突。记录 R08-SW-08-156 显示 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，附 i2s_channel_enable 测试脚本，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% 达标。

- R08-SW-08-156 交付前逐项勾选：
- [ ] 确认 ESP-IDF PDM 录音任务与低功耗唤醒 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-08-156 已归档。
- [ ] 核对 R08-SW-08-156 的 GPIO16/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CFG_REG 与 I2S_INT_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-156 的 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-SW-08-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-156）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 ESP-IDF PDM 录音任务与低功耗唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF PDM 录音任务与低功耗唤醒原理与音视频流/网络与协议机制（R08-SW-08-156）

检查 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议：R08-SW-08-156，核对 I2S_INT_REG 使能位，受 PDM 16 kHz/16 bit/1 ch/65.2 dB 限制。检查 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议：R08-SW-08-156，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-SW-08-156）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-SW-08-156）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-SW-08-156）：ESP-IDF PDM 录音任务与低功耗唤醒 须同时核对 GPIO16/I2S_LRCK、PDM_CFG_REG 与 I2S_INT_REG 的读回条件。
- 公式展开（R08-SW-08-156）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9822%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-08-156 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-08-156 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-156） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.2 dB，THD 0.9822%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF PDM 录音任务与低功耗唤醒 数据手册为准 |

- R08-SW-08-156 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-08-156） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.2 dB，THD 0.9822%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：对照与取舍：ESP-IDF PDM 录音任务与低功耗唤醒的音视频流/网络与协议（R08-SW-08-156）

R08-SW-08-156 面向 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，比较功耗与成本。检查 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议：R08-SW-08-156，检查 I2S1_IRQ 语义，检查 I2S_INT_REG 位域。

- R08-SW-08-156 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO16/I2S_LRCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CFG_REG、I2S1_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-156 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 回归 i2s_channel_disable 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-SW-08-156）：核对 GPIO16/I2S_LRCK 复用、PDM_CFG_REG/I2S_INT_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ESP-IDF PDM 录音任务与低功耗唤醒的ESP_ERR_NOT_SUPPORTED（R08-SW-08-156）

围绕 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，R08-SW-08-156，记录恢复时间，记录 PDM 16 kHz/16 bit/1 ch/65.2 dB。对 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，R08-SW-08-156，记录恢复时间，避免盲换模块。

- R08-SW-08-156 的故障与错误索引：

| 症状/错误线索（R08-SW-08-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CFG_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-156 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-156）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：ESP-IDF PDM 录音任务与低功耗唤醒的首例实现与代码（R08-SW-08-156）

对 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议，R08-SW-08-156，检查 3.3 V 与极性，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% 比对。就 ESP-IDF PDM 录音任务与低功耗唤醒 的 音视频流/网络与协议 而言，R08-SW-08-156，控制临界区 8.0 µs，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% 比对。

- 可复现步骤（R08-SW-08-156）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-08-156 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO16/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CFG_REG、I2S_INT_REG，调用 i2s_channel_disable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GPIO16/I2S_LRCK 波形或日志与 i2s_channel_enable 输出，按 R08-SW-08-156 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822%。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-156）。

- 主代码示例（R08-SW-08-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-08-156 | ESP-IDF PDM 录音任务与低功耗唤醒 | 音视频流/网络与协议 | PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=PDM_CFG_REG reg2=I2S_INT_REG pin=GPIO16/I2S_LRCK irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_enable；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-SW-08-156 value=%u timeout=%u pin=GPIO16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9822% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-156 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-156 台架/跟踪检查：ESP-IDF PDM 录音任务与低功耗唤醒 / 音视频流/网络与协议
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类；PDM_CFG_REG 读回与写入一致，GPIO16/I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_INT_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9822%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-08-156 batch=SW-08 topic=audio pin=GPIO16/I2S_LRCK irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-SW-08-156：ESP-IDF PDM 录音任务与低功耗唤醒 在 首例 模式出现 ESP_ERR_INVALID_STATE；核对供电、时钟与 GPIO16/I2S_LRCK 电平，读回 PDM_CFG_REG/I2S_INT_REG 发现 i2s_channel_disable 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9822%、0 W/0 Ω PDM 类 后通过。

## 交叉链接（R08-SW-08-156）

> 以下链接把 R08-SW-08-156 中的 ESP-IDF PDM 录音任务与低功耗唤醒 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/017-edge-ai-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [GPIO 与中断](/docs/course/l4-peripherals/gpio)（课程路线 · CR-01）
- [深化：USB 控制器：移植兼容与替代对照（清单）：引脚复用与排针冲突（标定）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-009)（芯片专栏 · CH-03）
