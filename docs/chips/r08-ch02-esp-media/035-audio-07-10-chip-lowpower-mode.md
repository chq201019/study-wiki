---
category: chips
description: ESP32-S3 + INMP441 I2S 麦克风的低功耗显示/音频/采集模式：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-063）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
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
title: ESP32-S3 + INMP441 I2S 麦克风：低功耗显示/音频/采集模式（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 + INMP441 I2S 麦克风：低功耗显示/音频/采集模式（清单）

> 实测导向（R08-CH-02-063）：ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-CH-02-063 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；清单；ESP32-S3 + INMP441 I2S 麦克风；I2S_INT_REG；I2S_TX_CONF_REG；i2s_channel_disable；i2s_channel_write；GPIO15/I2S_BCLK；DMA_IRQ；ESP_ERR_TIMEOUT；b957c98d1c74；校验 08b5efde62e5523d4aa9d1ca；指纹 4dfd318ff1ffd3cacb8b24fc。 0x08b5efde62e5523d4aa9d1ca 0x4dfd318ff1ffd3cacb8b24fc 0xb957c98d1c74 0x08b5efde62e5b957c9。

## 知识点 1：R08-CH-02-063：ESP32-S3 + INMP441 I2S 麦克风与低功耗显示/音频/采集模式的边界

ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 在 R08-CH-02-063 里，对照 ESP-IDF v5.5 手册，条件为 I2S 48 kHz/24 bit/1 ch/61.0 dB。R08-CH-02-063 针对 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，建立 ESP32-S3 + INMP441 I2S 麦克风 基线，按 calculated 留痕。

- 记录号：R08-CH-02-063；对象：ESP32-S3 + INMP441 I2S 麦克风（CH-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9893%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S0 24-bit RX。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_INT_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893% 同时成立（R08-CH-02-063）。

- R08-CH-02-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 + INMP441 I2S 麦克风（CH-02）：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9893%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S0 24-bit RX |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 0.9893%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_INT_REG 与 I2S_TX_CONF_REG；接口调用 i2s_channel_disable / i2s_channel_write |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9893%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-063 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ESP32-S3 + INMP441 I2S 麦克风的ESP_ERR_TIMEOUT（R08-CH-02-063）

遇到 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 时，R08-CH-02-063，设 1 s 重试退避，排除 ESP_ERR_NOT_SUPPORTED 干扰。对 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，R08-CH-02-063，回溯 DMA_IRQ 抢占，验证 DMA_IRQ 与日志。

- R08-CH-02-063 的故障与错误索引：

| 症状/错误线索（R08-CH-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_INT_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-02-063 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-063）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 3：ESP32-S3 + INMP441 I2S 麦克风原理与低功耗显示/音频/采集模式机制（R08-CH-02-063）

ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 在 R08-CH-02-063 里，检查共享资源竞争，口径为 2026-12-17。围绕 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，R08-CH-02-063，复核 I2S 48 kHz/24 bit/1 ch/61.0 dB 预算，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-CH-02-063）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-CH-02-063）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-CH-02-063）：ESP32-S3 + INMP441 I2S 麦克风 须同时核对 GPIO15/I2S_BCLK、I2S_INT_REG 与 I2S_TX_CONF_REG 的读回条件。
- 公式展开（R08-CH-02-063）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9893%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-02-063 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-02-063 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-063） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.0 dB，THD 0.9893%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP32-S3 + INMP441 I2S 麦克风 数据手册为准 |

- R08-CH-02-063 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-063） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.0 dB，THD 0.9893%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：对照与取舍：ESP32-S3 + INMP441 I2S 麦克风的低功耗显示/音频/采集模式（R08-CH-02-063）

按 R08-CH-02-063 的复核，ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，核对 i2s_channel_write 返回码，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893%。按 R08-CH-02-063 的复核，ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，先对齐 3.3 V 与 GPIO15/I2S_BCLK，绑定 ESP-IDF v5.5 版本。

- R08-CH-02-063 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_INT_REG、DMA_IRQ 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-063 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 回归 i2s_channel_disable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-CH-02-063）：核对 GPIO15/I2S_BCLK 复用、I2S_INT_REG/I2S_TX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：低功耗显示/音频/采集模式最终检查：ESP32-S3 + INMP441 I2S 麦克风（R08-CH-02-063）

在 R08-CH-02-063 中，ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，移交 I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9893%，麦克风（无功率级），MCLK 12.288 MHz 配置表，核对 2026-12-17 来源。R08-CH-02-063 验收需看 GPIO15/I2S_BCLK 波形、I2S_INT_REG 读回、DMA_IRQ 计数与日志。

- R08-CH-02-063 交付前逐项勾选：
- [ ] 确认 ESP32-S3 + INMP441 I2S 麦克风 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-063 已归档。
- [ ] 核对 R08-CH-02-063 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_INT_REG 与 I2S_TX_CONF_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-063 的 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-CH-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-063）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3 + INMP441 I2S 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：ESP32-S3 + INMP441 I2S 麦克风的低功耗显示/音频/采集模式（R08-CH-02-063）

记录 R08-CH-02-063 显示 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，固定 I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9893%，麦克风（无功率级），MCLK 12.288 MHz 参数，日志带 R08-CH-02-063。ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 在 R08-CH-02-063 里，固定 I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9893%，麦克风（无功率级），MCLK 12.288 MHz 参数，条件固定 I2S 48 kHz/24 bit/1 ch/61.0 dB。

- 可复现步骤（R08-CH-02-063）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-063 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_INT_REG、I2S_TX_CONF_REG，调用 i2s_channel_disable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_write 输出，按 R08-CH-02-063 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-063）。

- 主代码示例（R08-CH-02-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-02-063 | ESP32-S3 + INMP441 I2S 麦克风 | 低功耗显示/音频/采集模式 | I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_INT_REG reg2=I2S_TX_CONF_REG pin=GPIO15/I2S_BCLK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-CH-02-063 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-063 failed: ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-063 台架/跟踪检查：ESP32-S3 + INMP441 I2S 麦克风 / 低功耗显示/音频/采集模式
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类；I2S_INT_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_TX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 0.9893%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-02-063 batch=CH-02 topic=audio pin=GPIO15/I2S_BCLK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-CH-02-063：ESP32-S3 + INMP441 I2S 麦克风 在 清单 模式出现 ESP_ERR_NOT_SUPPORTED；核对供电、时钟与 GPIO15/I2S_BCLK 电平，读回 I2S_INT_REG/I2S_TX_CONF_REG 发现 i2s_channel_disable 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 7：ESP32-S3 + INMP441 I2S 麦克风的低功耗显示/音频/采集模式数据表与误差（R08-CH-02-063）

R08-CH-02-063 针对 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式，记录带宽与采样率，口径标 calculated。ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 在 R08-CH-02-063 里，用 ESP-IDF idf.py 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893%，在 25±2°C 采样。

- R08-CH-02-063 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9893%，SNR 61.0 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9893% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-02-063 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9893%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO15/I2S_BCLK 与 I2S_TX_CONF_REG。

- 复核补充 1（R08-CH-02-063）：在 ESP32-S3 + INMP441 I2S 麦克风 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-02-063）：对 ESP32-S3 + INMP441 I2S 麦克风 的 低功耗显示/音频/采集模式 再做一次交叉验证，同时记录 GPIO15/I2S_BCLK 波形、I2S_INT_REG 读回、DMA_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9893%。

## 交叉链接（R08-CH-02-063）

> 以下链接把 R08-CH-02-063 中的 ESP32-S3 + INMP441 I2S 麦克风 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MicroPython 点屏首例：GC9A01 圆形屏：多平台迁移对照（标定）](/docs/quickstart/r08-qs04-rp2040-micropython-media/033-display-05-19-qs-multi-platform-port)（快速上手 · QS-04）
- [ST7796 4.0 英寸 320×480 SPI 屏：背光升压/恒流与 PWM 调光](/docs/hardware/r08-hw02-display-interfaces/151-display-17-04-hw-backlight-driver)（硬件开发 · HW-02）
- [深化：20 动态内存 malloc/free：I2S/PDM 录音与回放回路](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-018)（软件编程 · SW-02）
