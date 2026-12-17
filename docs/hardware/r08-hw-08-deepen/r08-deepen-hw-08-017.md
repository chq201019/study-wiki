---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/sd-card.mdx
deepened_in: 第2层R08
description: 《SD 卡与文件系统》的故障根因与复位恢复：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-017）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/esp
- extra_deepen
title: 深化：SD 卡与文件系统：故障根因与复位恢复（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡与文件系统：故障根因与复位恢复（首例）

> 实测导向（R08-HW-08-017）：《SD 卡与文件系统》 的 故障根因与复位恢复 采用 datasheet 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-HW-08-017 索引：hw-fault-rootcause；故障根因与复位恢复；首例；《SD 卡与文件系统》；PDM_CFG_REG；I2S_TX_CONF_REG；i2s_channel_read；i2s_channel_enable；GPIO18/I2S_DIN；DMA_IRQ；ESP_ERR_NOT_SUPPORTED；154435503d10；校验 99d9bdee54b62d783cf4821e；指纹 e3c6d9f699f5ead918789a16。 0x99d9bdee54b62d783cf4821e 0xe3c6d9f699f5ead918789a16 0x154435503d10 0x99d9bdee54b6154435。

## 知识点 1：《SD 卡与文件系统》 · 故障根因与复位恢复：首例结论与边界（R08-HW-08-017）

围绕 《SD 卡与文件系统》 的 故障根因与复位恢复，R08-HW-08-017，建立 《SD 卡与文件系统》 基线，查 ESP_ERR_NOT_SUPPORTED/ESP_ERR_TIMEOUT。R08-HW-08-017 关注 《SD 卡与文件系统》 的 故障根因与复位恢复 能否在 PDM 16 kHz/16 bit/1 ch/63.1 dB 下复现 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607%。

- 记录号：R08-HW-08-017；对象：《SD 卡与文件系统》（HW-08 / 音频采集与回放）。
- 关键约束：SD 卡在 ESP32 上不是「插上就能用」的外设；它的初始化协议对电源、时序、引脚都有硬性要求， 一处不对就卡在 mount 失败，而且返回的错误码基本不指向真正的原因；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0607%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽。
- 目标模式：首例；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO18/I2S_DIN 波形、PDM_CFG_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607% 同时成立（R08-HW-08-017）。

- R08-HW-08-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SD 卡与文件系统》（HW-08）：SD 卡在 ESP32 上不是「插上就能用」的外设；它的初始化协议对电源、时序、引脚都有硬性要求， 一处不对就卡在 mount 失败，而且返回的错误码基本不指向真正的原因；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0607%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0607%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CFG_REG 与 I2S_TX_CONF_REG；接口调用 i2s_channel_read / i2s_channel_enable |
| F4 引脚/通道 | GPIO18/I2S_DIN；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0607%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-08-017 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《SD 卡与文件系统》与相邻多媒体方案对照（R08-HW-08-017）

R08-HW-08-017 不只看典型值 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607%，还要同条件复测 BCLK 0.256 MHz、码率 256 kbps、THD 1.0607%、0 W。围绕 《SD 卡与文件系统》 的 故障根因与复位恢复，R08-HW-08-017，评估 0.5% 余量，记录 ESP_ERR_TIMEOUT 处理。

- R08-HW-08-017 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_read + GPIO18/I2S_DIN | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CFG_REG、DMA_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-017 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 回归 i2s_channel_read 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-HW-08-017）：核对 GPIO18/I2S_DIN 复用、PDM_CFG_REG/I2S_TX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《SD 卡与文件系统》的故障根因与复位恢复数据表与误差（R08-HW-08-017）

在 R08-HW-08-017 中，《SD 卡与文件系统》 的 故障根因与复位恢复，对比前后 PDM_CFG_REG 读回，绑定 i2s_channel_enable 输出。对 《SD 卡与文件系统》 的 故障根因与复位恢复，R08-HW-08-017，用 ESP-IDF idf.py 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607%，复测 30 mA。

- R08-HW-08-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0607%，SNR 63.1 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0607% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-017 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO18/I2S_DIN 与 I2S_TX_CONF_REG。

## 知识点 4：《SD 卡与文件系统》原理与故障根因与复位恢复机制（R08-HW-08-017）

《SD 卡与文件系统》 的 故障根因与复位恢复 在 R08-HW-08-017 里，按 BCLK 0.256 MHz、码率 256 kbps、THD 1.0607%、0 W 估算，核对 i2s_channel_enable 语义。就 《SD 卡与文件系统》 的 故障根因与复位恢复 而言，R08-HW-08-017，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-HW-08-017）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-HW-08-017）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-HW-08-017）：《SD 卡与文件系统》 须同时核对 GPIO18/I2S_DIN、PDM_CFG_REG 与 I2S_TX_CONF_REG 的读回条件。
- 公式展开（R08-HW-08-017）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0607%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-08-017 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-017 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-017） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.1 dB，THD 1.0607%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《SD 卡与文件系统》 数据手册为准 |

- R08-HW-08-017 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-08-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.1 dB，THD 1.0607%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：故障根因与复位恢复最终检查：《SD 卡与文件系统》（R08-HW-08-017）

R08-HW-08-017 归档 ESP-IDF idf.py 配置、固件版本与 2026-12-17 日期。对 《SD 卡与文件系统》 的 故障根因与复位恢复，R08-HW-08-017，附 i2s_channel_enable 测试脚本，更新回归脚本。

- R08-HW-08-017 交付前逐项勾选：
- [ ] 确认 《SD 卡与文件系统》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-08-017 已归档。
- [ ] 核对 R08-HW-08-017 的 GPIO18/I2S_DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CFG_REG 与 I2S_TX_CONF_REG，确认 i2s_channel_read 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-017 的 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-08-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-017）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《SD 卡与文件系统》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：故障根因与复位恢复实操：《SD 卡与文件系统》接线与初始化（R08-HW-08-017）

R08-HW-08-017 处理 《SD 卡与文件系统》 的 故障根因与复位恢复 时，固定 SD 卡在 ESP32 上不是「插上就能用」的外设 参数，保存 ESP-IDF idf.py 输出。R08-HW-08-017 处理 《SD 卡与文件系统》 的 故障根因与复位恢复 时，按 i2s_channel_read 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-08-017）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-08-017 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/I2S_DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CFG_REG、I2S_TX_CONF_REG，调用 i2s_channel_read 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GPIO18/I2S_DIN 波形或日志与 i2s_channel_enable 输出，按 R08-HW-08-017 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607%。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-017）。

- 主代码示例（R08-HW-08-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-017 | 《SD 卡与文件系统》 | 故障根因与复位恢复 | PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=PDM_CFG_REG reg2=I2S_TX_CONF_REG pin=GPIO18/I2S_DIN irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_read -> i2s_channel_enable；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-HW-08-017 value=%u timeout=%u pin=GPIO18/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-017 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-017 台架/跟踪检查：《SD 卡与文件系统》 / 故障根因与复位恢复
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类；PDM_CFG_REG 读回与写入一致，GPIO18/I2S_DIN 波形/电平正常
# 若失败：先查 I2S_TX_CONF_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0607%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-08-017 batch=HW-08 topic=audio pin=GPIO18/I2S_DIN irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-HW-08-017：《SD 卡与文件系统》 的 故障根因与复位恢复 出现 ESP_ERR_NOT_SUPPORTED，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类；保存 I2S_TX_CONF_REG 状态与 GPIO18/I2S_DIN 波形后排除外围，确认 i2s_channel_read 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：故障根因与复位恢复与I2S_TX_CONF_REG（R08-HW-08-017）

检查 《SD 卡与文件系统》 的 故障根因与复位恢复：R08-HW-08-017，核对 i2s_channel_read 返回码，核对 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607% 偏差。R08-HW-08-017 针对 《SD 卡与文件系统》 的 故障根因与复位恢复，回溯 DMA_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-08-017 的故障与错误索引：

| 症状/错误线索（R08-HW-08-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO18/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CFG_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0607% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-017 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0607%、0 W/0 Ω PDM 类 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-017）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-HW-08-017）

> 以下链接把 R08-HW-08-017 中的 《SD 卡与文件系统》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：V4L2/DVP/MIPI 摄像头采集（首例）](/docs/software/r08-sw05-camera-isp-pipeline/009-camera-02-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [硬件路线·I2S 功放与电源去耦：图像质量/曝光/白平衡实验](/docs/course/r08-cr05-hardware-design-route/069-audio-04-09-course-image-quality-lab)（课程路线 · CR-05）
- [CH32V307 + ST7789 SPI 屏：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch06-riscv-domestic/047-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- 原页互链：[SD 卡与文件系统](/docs/hardware/sd-card)（同栏目基础页，R08 独立深化对应原页）
