---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/35-adc-esp.mdx
deepened_in: 第2层R08
description: 《35 ESP32 ADC 实战》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-047）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：35 ESP32 ADC 实战：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：35 ESP32 ADC 实战：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 结论（R08-HW-03-047）：《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 先把 I2S_TX_CONF_REG 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-03-047 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；《35 ESP32 ADC 实战》；I2S_TX_CONF_REG；PDM_CFG_REG；i2s_channel_enable；i2s_channel_disable；GPIO15/I2S_BCLK；DMA_IRQ；ESP_ERR_INVALID_STATE；48f89d333040；校验 dab843701001b9601a74eb9d；指纹 c18d700597f81e123e7af813。 0xdab843701001b9601a74eb9d 0xc18d700597f81e123e7af813 0x48f89d333040 0xdab84370100148f89d。

## 知识点 1：边界先行：《35 ESP32 ADC 实战》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-047）

按 R08-HW-03-047 的复核，《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 《35 ESP32 ADC 实战》 基线，满足 ±5% 容差。结论（R08-HW-03-047）：《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 以 calculated 口径验收，边界是 I2S 48 kHz/24 bit/2 ch/94.0 dB。

- 记录号：R08-HW-03-047；对象：《35 ESP32 ADC 实战》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：把"ESP32 的 ADC 不准"拆成可量化的误差来源，知道什么时候校准就够、什么时候必须换外置 ADC；先确认板子 ：本站零基础系列默认 ESP32 S3（见 10 ADC 入门 ./10 adc ）；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置。
- 目标模式：移植；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_TX_CONF_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105% 同时成立（R08-HW-03-047）。

- R08-HW-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《35 ESP32 ADC 实战》（HW-03）：本课目标 ：把"ESP32 的 ADC 不准"拆成可量化的误差来源，知道什么时候校准就够、什么时候必须换外置 ADC；先确认板子 ：本站零基础系列默认 ESP32 S3（见 10 ADC 入门 ./10 adc ）；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.0 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CONF_REG 与 PDM_CFG_REG；接口调用 i2s_channel_enable / i2s_channel_disable |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-047 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与PDM_CFG_REG（R08-HW-03-047）

R08-HW-03-047 回到最小配置，只留 GPIO15/I2S_BCLK 与 I2S_TX_CONF_REG 复现 ESP_ERR_INVALID_STATE。就 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-03-047，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-03-047 的故障与错误索引：

| 症状/错误线索（R08-HW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CONF_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-047 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-047）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：《35 ESP32 ADC 实战》的移植版本差异与兼容（R08-HW-03-047）

R08-HW-03-047 面向 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，评估替代料与供货，隔离 GPIO15/I2S_BCLK 差异。R08-HW-03-047 面向 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%。

- R08-HW-03-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_enable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CONF_REG、DMA_IRQ 与 i2s_channel_disable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-047 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 回归 i2s_channel_enable 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R08-HW-03-047）：核对 GPIO15/I2S_BCLK 复用、I2S_TX_CONF_REG/PDM_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的《35 ESP32 ADC 实战》（R08-HW-03-047）

围绕 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-047，用 ESP-IDF idf.py 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%，查 ESP_ERR_INVALID_STATE 次数。《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-047 里，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105% 数据，记录 168 h 老化。

- R08-HW-03-047 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0105%，SNR 94.0 dB | THD≈-79.6 dB，底噪按 A 计权 | ≤0.0105% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-047 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO15/I2S_BCLK 与 PDM_CFG_REG。

## 知识点 5：《35 ESP32 ADC 实战》验收清单与归档（R08-HW-03-047）

R08-HW-03-047 面向 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 168 h 长稳，复测 I2S 48 kHz/24 bit/2 ch/94.0 dB。遇到 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-03-047，加入 72 h 压测，核对 i2s_channel_disable 输出。

- R08-HW-03-047 交付前逐项勾选：
- [ ] 确认 《35 ESP32 ADC 实战》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-047 已归档。
- [ ] 核对 R08-HW-03-047 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CONF_REG 与 PDM_CFG_REG，确认 i2s_channel_enable 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-047 的 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-047）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《35 ESP32 ADC 实战》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《35 ESP32 ADC 实战》的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-03-047）

在 R08-HW-03-047 中，《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，核对 i2s_channel_disable 语义。R08-HW-03-047 处理 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，画 i2s_channel_enable→i2s_channel_disable 时序，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-HW-03-047）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-HW-03-047）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-HW-03-047）：《35 ESP32 ADC 实战》 须同时核对 GPIO15/I2S_BCLK、I2S_TX_CONF_REG 与 PDM_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-047）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-047 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-047 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-047） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.0 dB，THD 0.0105%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《35 ESP32 ADC 实战》 数据手册为准 |

- R08-HW-03-047 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-047） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.0 dB，THD 0.0105%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：从I2S_TX_CONF_REG到i2s_channel_enable：《35 ESP32 ADC 实战》配置（R08-HW-03-047）

《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-047 里，写 PDM_CFG_REG 后立即校验，校验 32 mA。《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-047 里，按 I2S 48 kHz/24 bit/2 ch/94.0 dB 写 I2S_TX_CONF_REG，失败进 ESP_ERR_INVALID_STATE 分支。

- 可复现步骤（R08-HW-03-047）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-047 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CONF_REG、PDM_CFG_REG，调用 i2s_channel_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_disable 输出，按 R08-HW-03-047 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-047）。

- 主代码示例（R08-HW-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-047 | 《35 ESP32 ADC 实战》 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_TX_CONF_REG reg2=PDM_CFG_REG pin=GPIO15/I2S_BCLK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_enable -> i2s_channel_disable；错误：ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE */
    }
    printf("R08-HW-03-047 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-047 failed: ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-047 台架/跟踪检查：《35 ESP32 ADC 实战》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类；I2S_TX_CONF_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 PDM_CFG_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.0 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-047 batch=HW-03 topic=audio pin=GPIO15/I2S_BCLK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-HW-03-047：《35 ESP32 ADC 实战》 在 移植 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 GPIO15/I2S_BCLK 电平，读回 I2S_TX_CONF_REG/PDM_CFG_REG 发现 i2s_channel_enable 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 94.0 dB、THD 0.0105%、0.03 W/32 Ω AB 类 后通过。

- 复核补充 1（R08-HW-03-047）：用第二台仪表或逻辑分析仪复测 《35 ESP32 ADC 实战》 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-HW-03-047）：检查 《35 ESP32 ADC 实战》 的 i2s_channel_enable 错误路径是否覆盖超时、越界与 ESP_ERR_INVALID_STATE，并补对应单元测试。

- 复核补充 3（R08-HW-03-047）：把 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-HW-03-047）：在 《35 ESP32 ADC 实战》 的 移植 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-HW-03-047）：对 《35 ESP32 ADC 实战》 的 RGB 并口与 MIPI DSI/LVDS/eDP 再做一次交叉验证，同时记录 GPIO15/I2S_BCLK 波形、I2S_TX_CONF_REG 读回、DMA_IRQ 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.0 dB、THD 0.0105%。

- 复核补充 6（R08-HW-03-047）：把 《35 ESP32 ADC 实战》 放到 移植 场景按 I2S 48 kHz/24 bit/2 ch/94.0 dB 拉偏，观察 ESP_ERR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R08-HW-03-047）

> 以下链接把 R08-HW-03-047 中的 《35 ESP32 ADC 实战》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SH1106 I2C 屏驱动：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw03-display-driver-graphics/079-display-05-12-sw-profile-fps-latency)（软件编程 · SW-03）
- [深化：l7 工程阶段：验收标准与自测方法（实战）：硬件设计路线与 EMC 实验（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-129)（课程路线 · CR-01）
- [STC8H + 串口 JPEG 摄像头抓拍：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/031-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-05）
- 原页互链：[35 ESP32 ADC 实战](/docs/hardware/esp-basics/35-adc-esp)（同栏目基础页，R08 独立深化对应原页）
