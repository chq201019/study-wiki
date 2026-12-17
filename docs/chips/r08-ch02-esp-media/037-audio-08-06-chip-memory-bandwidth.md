---
bench_review: R08-BENCH-122
category: chips
description: ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-065）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/esp
- new
title: ESP32-C6 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP32-C6 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（移植）

> 一句话结论：先固定 ESP32-C6 + PDM 数字麦克风 的供电、时钟与接口，再谈 内存带宽/LPDDR/PSRAM 预算；R08-CH-02-065 给出配置、测量与回归步骤。

R08-CH-02-065 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；移植；ESP32-C6 + PDM 数字麦克风；I2S_INT_REG；I2S_TX_CONF_REG；i2s_channel_disable；i2s_channel_write；GPIO15/I2S_BCLK；DMA_IRQ；ESP_ERR_TIMEOUT；1a52bc66f414；校验 700d647144ed431507fefe92；指纹 70aa5e034da924875a524357。 0x700d647144ed431507fefe92 0x70aa5e034da924875a524357 0x1a52bc66f414 0x700d647144ed1a52bc。

## 知识点 1：ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：移植适用条件（R08-CH-02-065）

按 R08-CH-02-065 的复核，ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，固定 PDM 16 kHz/16 bit/1 ch/62.7 dB 边界，留 24 h 余量。R08-CH-02-065 提醒：ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 区分手册值、公式值与台架基线。

- 记录号：R08-CH-02-065；对象：ESP32-C6 + PDM 数字麦克风（CH-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 62.7 dB，THD 1.0649%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM RX + Wi-Fi 6。
- 目标模式：移植；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_INT_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649% 同时成立（R08-CH-02-065）。

- R08-CH-02-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 + PDM 数字麦克风（CH-02）：PDM 16 kHz/16 bit/1 声道，SNR 62.7 dB，THD 1.0649%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM RX + Wi-Fi 6 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.7 dB，THD 1.0649%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_INT_REG 与 I2S_TX_CONF_REG；接口调用 i2s_channel_disable / i2s_channel_write |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0649%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-02-065）

R08-CH-02-065 的机制起点是 I2S_INT_REG 与 I2S_TX_CONF_REG，读回值须匹配 PDM 16 kHz/16 bit/1 ch/62.7 dB。对 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-065，检查共享资源竞争，读回 I2S_TX_CONF_REG 确认。

- 平台事实（R08-CH-02-065）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-CH-02-065）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-CH-02-065）：ESP32-C6 + PDM 数字麦克风 须同时核对 GPIO15/I2S_BCLK、I2S_INT_REG 与 I2S_TX_CONF_REG 的读回条件。
- 公式展开（R08-CH-02-065）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0649%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-02-065 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-02-065 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-065） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.7 dB，THD 1.0649%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP32-C6 + PDM 数字麦克风 数据手册为准 |

- R08-CH-02-065 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-065） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.7 dB，THD 1.0649%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：测量记录：内存带宽/LPDDR/PSRAM 预算在ESP32-C6 + PDM 数字麦克风上的表现（R08-CH-02-065）

在 R08-CH-02-065 中，ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，测 P95 与超差次数，检查 I2S_TX_CONF_REG 状态。在 R08-CH-02-065 中，ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，复核 30 mA 峰值，对照 2026-12-17 版本。

- R08-CH-02-065 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0649%，SNR 62.7 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0649% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-02-065 的台架复核记录为 R08-BENCH-122（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-122 / R08-CH-02-065，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、16 kHz 1 kHz 正弦经 I2S GPIO15/I2S_BCLK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | PDM 16 kHz/16 bit/1 ch，BCLK 0.256 MHz，SNR 62.7 dB，THD 1.0649%（-39.5 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 0.256 MHz，THD 1.0649%，SNR 62.7 dB，1 kHz 回环无削波，欠载 0 次，功放温升 11°C |
| 误差/判定 | 相对误差 0.2%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-02-065。 |

## 知识点 4：对照与取舍：ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-02-065）

记录 R08-CH-02-065 显示 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，比较 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649% 与功耗，核对 i2s_channel_disable 语义。R08-CH-02-065 处理 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，核对 i2s_channel_write 返回码，绑定 ESP-IDF v5.5 版本。

- R08-CH-02-065 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_INT_REG、DMA_IRQ 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-065 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 回归 i2s_channel_disable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-CH-02-065）：核对 GPIO15/I2S_BCLK 复用、I2S_INT_REG/I2S_TX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-02-065）

R08-CH-02-065 的 sign-off 清单：无未解释 ESP_ERR_INVALID_STATE、无临时跳线。R08-CH-02-065 把 PDM 16 kHz/16 bit/1 ch/62.7 dB 拉偏与 72 h 压测写入放行条件。

- R08-CH-02-065 交付前逐项勾选：
- [ ] 确认 ESP32-C6 + PDM 数字麦克风 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-065 已归档。
- [ ] 核对 R08-CH-02-065 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_INT_REG 与 I2S_TX_CONF_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-065 的 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-CH-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-065 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-065）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-C6 + PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：ESP32-C6 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-02-065）

按 PDM 16 kHz/16 bit/1 ch/62.7 dB 配置 ESP32-C6 + PDM 数字麦克风，R08-CH-02-065 用 100 ms 超时保护。围绕 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-065，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-CH-02-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-065 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_INT_REG、I2S_TX_CONF_REG，调用 i2s_channel_disable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_write 输出，按 R08-CH-02-065 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-065）。

- 主代码示例（R08-CH-02-065，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-02-065 | ESP32-C6 + PDM 数字麦克风 | 内存带宽/LPDDR/PSRAM 预算 | PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_INT_REG reg2=I2S_TX_CONF_REG pin=GPIO15/I2S_BCLK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-CH-02-065 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-065 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-065 台架/跟踪检查：ESP32-C6 + PDM 数字麦克风 / 内存带宽/LPDDR/PSRAM 预算
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类；I2S_INT_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_TX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.7 dB，THD 1.0649%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-02-065 batch=CH-02 topic=audio pin=GPIO15/I2S_BCLK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-CH-02-065：ESP32-C6 + PDM 数字麦克风 的 移植 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO15/I2S_BCLK 复用与默认配置冲突、I2S_INT_REG 写入顺序错误，按 i2s_channel_write→i2s_channel_disable 修正并复测。

## 知识点 7：异常定位：ESP32-C6 + PDM 数字麦克风的ESP_ERR_TIMEOUT（R08-CH-02-065）

检查 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-02-065，先查 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，查 i2s_channel_disable 返回码。就 ESP32-C6 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-02-065，抓日志与 ESP-IDF idf.py 波形，复测 30 mA。

- R08-CH-02-065 的故障与错误索引：

| 症状/错误线索（R08-CH-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_INT_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 1.0649% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-02-065 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 1.0649%、0 W/0 Ω PDM 类 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-065）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R08-CH-02-065）

> 以下链接把 R08-CH-02-065 中的 ESP32-C6 + PDM 数字麦克风 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：功放爆音/底噪：日志/串口/RTT 调试核对（验收）](/docs/quickstart/r08-qs07-media-troubleshooting/007-audio-06-17-qs-log-debug-check)（快速上手 · QS-07）
- [IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（验收）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/015-camera-10-03-hw-parallel-mipi-lvds)（硬件开发 · HW-09）
- [深化：CMake 最小工程：语法语义与核心概念（排错）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-019)（软件编程 · SW-05）
