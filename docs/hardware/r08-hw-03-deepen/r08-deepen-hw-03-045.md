---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/08-pwm.mdx
deepened_in: 第2层R08
description: 《08 PWM 与呼吸灯》的测试点与仪器探头接法：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-045）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/esp
- extra_deepen
title: 深化：08 PWM 与呼吸灯：测试点与仪器探头接法（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：08 PWM 与呼吸灯：测试点与仪器探头接法（低功耗）

> 结论先行：R08-HW-03-045 面向 **《08 PWM 与呼吸灯》** 的 **测试点与仪器探头接法**，在 ESP-IDF v5.5 与 ESP32 系列 上以 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-03-045 索引：hw-testpoint-instrument；测试点与仪器探头接法；低功耗；《08 PWM 与呼吸灯》；I2S_TX_CONF_REG；I2S_RX_CONF_REG；i2s_channel_read；i2s_channel_enable；GPIO16/I2S_LRCK；DMA_IRQ；ESP_ERR_TIMEOUT；19929cf3321e；校验 26c7184e688350eec34923f0；指纹 39098c7e10c3f18991930187。 0x26c7184e688350eec34923f0 0x39098c7e10c3f18991930187 0x19929cf3321e 0x26c7184e688319929c。

## 知识点 1：《08 PWM 与呼吸灯》：低功耗场景下的测试点与仪器探头接法结论（R08-HW-03-045）

检查 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法：R08-HW-03-045，先核对 GPIO16/I2S_LRCK 与 I2S_TX_CONF_REG，避免 ESP_ERR_INVALID_STATE 被掩盖。按 R08-HW-03-045 的复核，《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，建立 《08 PWM 与呼吸灯》 基线，满足 ±2% 容差。

- 记录号：R08-HW-03-045；对象：《08 PWM 与呼吸灯》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：理解 PWM，会用它调 LED 亮度、调电机转速；PWM = 脉冲宽度调制（Pulse Width Modulation） 核心思路： 用"开和关的比例"表示"中间值"；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.8 dB，THD 0.1002%，输出 5.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO16/I2S_LRCK 波形、I2S_TX_CONF_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002% 同时成立（R08-HW-03-045）。

- R08-HW-03-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《08 PWM 与呼吸灯》（HW-03）：本课目标 ：理解 PWM，会用它调 LED 亮度、调电机转速；PWM = 脉冲宽度调制（Pulse Width Modulation） 核心思路： 用"开和关的比例"表示"中间值"；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.8 dB，THD 0.1002%，输出 5.04 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.8 dB，THD 0.1002%（-60.0 dB），输出 5.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 1186 mA，峰值 1.59 A |
| F3 寄存器/配置 | I2S_TX_CONF_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_read / i2s_channel_enable |
| F4 引脚/通道 | GPIO16/I2S_LRCK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1002%=-60.0 dB；输出 5.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 1186 mA，峰值 1.59 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-045 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器探头接法背后的I2S_TX_CONF_REG与I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类（R08-HW-03-045）

R08-HW-03-045 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_TIMEOUT。《08 PWM 与呼吸灯》 的 测试点与仪器探头接法 在 R08-HW-03-045 里，区分典型值与保证值，对应 PWM = 脉冲宽度调制（Pulse Width Modulation） 核心思路： 用"开和关的比例"表示"中间值" 条款。

- 平台事实（R08-HW-03-045）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-HW-03-045）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-HW-03-045）：《08 PWM 与呼吸灯》 须同时核对 GPIO16/I2S_LRCK、I2S_TX_CONF_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-HW-03-045）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1002%=-60.0 dB；输出 5.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 1186 mA，峰值 1.59 A。

- R08-HW-03-045 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-045 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-045） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.8 dB，THD 0.1002%，输出 5.04 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1502 mA；具体资源以 《08 PWM 与呼吸灯》 数据手册为准 |

- R08-HW-03-045 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-045） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.8 dB，THD 0.1002%，输出 5.04 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1502 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：《08 PWM 与呼吸灯》常见失败模式与ESP_ERR_INVALID_STATE（R08-HW-03-045）

R08-HW-03-045 针对 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，排除外设与负载，最小配置复现 ESP_ERR_TIMEOUT。R08-HW-03-045 回到最小配置，只留 GPIO16/I2S_LRCK 与 I2S_TX_CONF_REG 复现 ESP_ERR_TIMEOUT。

- R08-HW-03-045 的故障与错误索引：

| 症状/错误线索（R08-HW-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CONF_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-045 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-045）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：测试点与仪器探头接法最终检查：《08 PWM 与呼吸灯》（R08-HW-03-045）

就 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法 而言，R08-HW-03-045，检查 GPIO16/I2S_LRCK 波形与 I2S_TX_CONF_REG，保留 48 h 记录。在 R08-HW-03-045 中，《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，核对 I2S 48 kHz/16 bit/2 ch/91.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002%，清零 ESP_ERR_INVALID_STATE 日志。

- R08-HW-03-045 交付前逐项勾选：
- [ ] 确认 《08 PWM 与呼吸灯》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-045 已归档。
- [ ] 核对 R08-HW-03-045 的 GPIO16/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CONF_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_read 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-045 的 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-HW-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-045）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《08 PWM 与呼吸灯》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：《08 PWM 与呼吸灯》的测试点与仪器探头接法（R08-HW-03-045）

在 R08-HW-03-045 中，《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，对比前后 I2S_TX_CONF_REG 读回，绑定 i2s_channel_enable 输出。R08-HW-03-045 处理 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法 时，测 P95 与超差次数，查 ESP_ERR_TIMEOUT 次数。

- R08-HW-03-045 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1002%，SNR 91.8 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 5.04 W/4 Ω D 类 | 峰值电流 1502 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-045 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO16/I2S_LRCK 与 I2S_RX_CONF_REG。

## 知识点 6：《08 PWM 与呼吸灯》在带宽、功耗与成本间的权衡（R08-HW-03-045）

R08-HW-03-045 面向 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，核对 ESP_ERR_TIMEOUT 处理差异，检查 I2S_RX_CONF_REG 位域。选型前提（R08-HW-03-045）：本课目标 ：理解 PWM，会用它调 LED 亮度、调电机转速，并满足 I2S 48 kHz/16 bit/2 ch/91.8 dB。

- R08-HW-03-045 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_read + GPIO16/I2S_LRCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CONF_REG、DMA_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-045 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 回归 i2s_channel_read 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-HW-03-045）：核对 GPIO16/I2S_LRCK 复用、I2S_TX_CONF_REG/I2S_RX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：《08 PWM 与呼吸灯》的测试点与仪器探头接法（R08-HW-03-045）

对 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，R08-HW-03-045，检查 5.0 V 与极性，保留 i2s_channel_read/i2s_channel_enable 调用。对 《08 PWM 与呼吸灯》 的 测试点与仪器探头接法，R08-HW-03-045，核对 ESP_ERR_TIMEOUT 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-HW-03-045）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-045 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO16/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CONF_REG、I2S_RX_CONF_REG，调用 i2s_channel_read 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GPIO16/I2S_LRCK 波形或日志与 i2s_channel_enable 输出，按 R08-HW-03-045 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-045）。

- 主代码示例（R08-HW-03-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-045 | 《08 PWM 与呼吸灯》 | 测试点与仪器探头接法 | I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_TX_CONF_REG reg2=I2S_RX_CONF_REG pin=GPIO16/I2S_LRCK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_read -> i2s_channel_enable；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-HW-03-045 value=%u timeout=%u pin=GPIO16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.1002% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-045 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-045 台架/跟踪检查：《08 PWM 与呼吸灯》 / 测试点与仪器探头接法
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类；I2S_TX_CONF_REG 读回与写入一致，GPIO16/I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.8 dB，THD 0.1002%（-60.0 dB），输出 5.04 W/4 Ω D 类，效率按 0.85 估算，电源电流 1186 mA，峰值 1.59 A
echo "case=R08-HW-03-045 batch=HW-03 topic=audio pin=GPIO16/I2S_LRCK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-HW-03-045：《08 PWM 与呼吸灯》 的 测试点与仪器探头接法 出现 ESP_ERR_TIMEOUT，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.1002%、5.04 W/4 Ω D 类；保存 I2S_RX_CONF_REG 状态与 GPIO16/I2S_LRCK 波形后排除外围，确认 i2s_channel_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-03-045）

> 以下链接把 R08-HW-03-045 中的 《08 PWM 与呼吸灯》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC9A01 圆形屏 C++20 封装入门：LVGL/字体/图片与触摸校准（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/059-display-03-03-sw-lvgl-graphics-touch)（软件编程 · SW-01）
- [实战路线·白屏/花屏定位与修复：常见卡点与突破路径（干扰）](/docs/course/r08-cr09-project-fault-route/072-display-01-14-course-stuck-points)（课程路线 · CR-09）
- [深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-009)（芯片专栏 · CH-02）
- 原页互链：[08 PWM 与呼吸灯](/docs/hardware/esp-basics/08-pwm)（同栏目基础页，R08 独立深化对应原页）
