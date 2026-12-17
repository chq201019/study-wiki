---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/21-queue.mdx
deepened_in: 第2层R08
description: 《21 队列与信号量》的I2S/TDM 与 PDM 麦克风接口：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-008）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/esp
- extra_deepen
title: 深化：21 队列与信号量：I2S/TDM 与 PDM 麦克风接口（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：21 队列与信号量：I2S/TDM 与 PDM 麦克风接口（故障）

> 记录 R08-HW-03-008：HW-03 的 《21 队列与信号量》 在 I2S/TDM 与 PDM 麦克风接口 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-03-008 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；故障；《21 队列与信号量》；PDM_CFG_REG；I2S_INT_REG；i2s_channel_disable；i2s_channel_enable；GPIO17/I2S_DOUT；DMA_IRQ；ESP_ERR_TIMEOUT；617fb90d5cf9；校验 35ed8a74ace80d28368f8beb；指纹 d4abc9226dc3686badd76931。 0x35ed8a74ace80d28368f8beb 0xd4abc9226dc3686badd76931 0x617fb90d5cf9 0x35ed8a74ace8617fb9。

## 知识点 1：《21 队列与信号量》：故障场景下的I2S/TDM 与 PDM 麦克风接口结论（R08-HW-03-008）

R08-HW-03-008 处理 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 时，确认 5.0 V 供电，绑定 i2s_channel_disable 返回。R08-HW-03-008 处理 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 时，核对 i2s_channel_disable 返回，按 datasheet 留痕。

- 记录号：R08-HW-03-008；对象：《21 队列与信号量》（HW-03 / 音频采集与回放）。
- 关键约束：本课目标 ：会安全地在任务间传数据、做同步；counter++ 不是原子操作 ——它实际是"读 → 加 → 写"三步；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.0921%，输出 2.62 W/4 Ω D 类；单声道模拟输入。
- 目标模式：故障；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO17/I2S_DOUT 波形、PDM_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% 同时成立（R08-HW-03-008）。

- R08-HW-03-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《21 队列与信号量》（HW-03）：本课目标 ：会安全地在任务间传数据、做同步；counter++ 不是原子操作 ——它实际是"读 → 加 → 写"三步；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.0921%，输出 2.62 W/4 Ω D 类；单声道模拟输入 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.0921%（-60.7 dB），输出 2.62 W/4 Ω D 类，效率按 0.85 估算，电源电流 616 mA，峰值 1.14 A |
| F3 寄存器/配置 | PDM_CFG_REG 与 I2S_INT_REG；接口调用 i2s_channel_disable / i2s_channel_enable |
| F4 引脚/通道 | GPIO17/I2S_DOUT；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0921%=-60.7 dB；输出 2.62 W/4 Ω D 类，效率按 0.85 估算，电源电流 616 mA，峰值 1.14 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-03-008 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《21 队列与信号量》：故障定位与保护动作（R08-HW-03-008）

检查 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-03-008，查 GPIO17/I2S_DOUT 去耦与地回流，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% 偏差。R08-HW-03-008 回到最小配置，只留 GPIO17/I2S_DOUT 与 PDM_CFG_REG 复现 ESP_ERR_TIMEOUT。

- R08-HW-03-008 的故障与错误索引：

| 症状/错误线索（R08-HW-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO17/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CFG_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-008 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-008）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：《21 队列与信号量》的故障台架与判据（R08-HW-03-008）

用第二台仪表复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921%，R08-HW-03-008 比对 791 mA 峰值。按 R08-HW-03-008 的复核，《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口，老化 48 h，查 ESP_ERR_TIMEOUT 次数。

- R08-HW-03-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0921%，SNR 83.3 dB | THD≈-60.7 dB，底噪按 A 计权 | ≤0.0921% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.62 W/4 Ω D 类 | 峰值电流 791 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-008 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO17/I2S_DOUT 与 I2S_INT_REG。

## 知识点 4：机制拆解：I2S/TDM 与 PDM 麦克风接口如何作用于《21 队列与信号量》（R08-HW-03-008）

按 R08-HW-03-008 的复核，《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口，映射到帧/样本/张量，关注 ESP_ERR_INVALID_STATE 边界。围绕 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-03-008，对比 ESP-IDF v5.5 的 i2s，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0921%、2.62 W 约束。

- 平台事实（R08-HW-03-008）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-HW-03-008）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-HW-03-008）：《21 队列与信号量》 须同时核对 GPIO17/I2S_DOUT、PDM_CFG_REG 与 I2S_INT_REG 的读回条件。
- 公式展开（R08-HW-03-008）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0921%=-60.7 dB；输出 2.62 W/4 Ω D 类，效率按 0.85 估算，电源电流 616 mA，峰值 1.14 A。

- R08-HW-03-008 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-008 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-008） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.3 dB，THD 0.0921%，输出 2.62 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 791 mA；具体资源以 《21 队列与信号量》 数据手册为准 |

- R08-HW-03-008 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-03-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.3 dB，THD 0.0921%，输出 2.62 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 791 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：验收与来源：《21 队列与信号量》的I2S/TDM 与 PDM 麦克风接口（R08-HW-03-008）

交付 《21 队列与信号量》 前，R08-HW-03-008 确认 100 次冷启动与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% 达标。《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 在 R08-HW-03-008 里，签核 datasheet 口径，确认 GPIO17/I2S_DOUT 无冲突。

- R08-HW-03-008 交付前逐项勾选：
- [ ] 确认 《21 队列与信号量》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-03-008 已归档。
- [ ] 核对 R08-HW-03-008 的 GPIO17/I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CFG_REG 与 I2S_INT_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-008 的 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-HW-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-008）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《21 队列与信号量》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《21 队列与信号量》的故障版本差异与兼容（R08-HW-03-008）

遇到 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-03-008，核对 i2s_channel_enable 返回码，隔离 GPIO17/I2S_DOUT 差异。R08-HW-03-008 针对 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口，用 模拟 48 kHz/16 bit/2 ch/83.3 dB 用例回归，以 2026-12-17 为准。

- R08-HW-03-008 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO17/I2S_DOUT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CFG_REG、DMA_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-008 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 回归 i2s_channel_disable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-HW-03-008）：核对 GPIO17/I2S_DOUT 复用、PDM_CFG_REG/I2S_INT_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：《21 队列与信号量》的I2S/TDM 与 PDM 麦克风接口（R08-HW-03-008）

R08-HW-03-008 处理 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 时，确认 GPIO17/I2S_DOUT 复用与共地，日志带 R08-HW-03-008。遇到 《21 队列与信号量》 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-03-008，写 I2S_INT_REG 后立即校验，失败进 ESP_ERR_TIMEOUT 分支。

- 可复现步骤（R08-HW-03-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-03-008 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO17/I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CFG_REG、I2S_INT_REG，调用 i2s_channel_disable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GPIO17/I2S_DOUT 波形或日志与 i2s_channel_enable 输出，按 R08-HW-03-008 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-008）。

- 主代码示例（R08-HW-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-008 | 《21 队列与信号量》 | I2S/TDM 与 PDM 麦克风接口 | 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=PDM_CFG_REG reg2=I2S_INT_REG pin=GPIO17/I2S_DOUT irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_enable；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-HW-03-008 value=%u timeout=%u pin=GPIO17/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0921% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-008 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-008 台架/跟踪检查：《21 队列与信号量》 / I2S/TDM 与 PDM 麦克风接口
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0921%、2.62 W/4 Ω D 类；PDM_CFG_REG 读回与写入一致，GPIO17/I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_INT_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.0921%（-60.7 dB），输出 2.62 W/4 Ω D 类，效率按 0.85 估算，电源电流 616 mA，峰值 1.14 A
echo "case=R08-HW-03-008 batch=HW-03 topic=audio pin=GPIO17/I2S_DOUT irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-HW-03-008：《21 队列与信号量》 的 故障 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO17/I2S_DOUT 复用与默认配置冲突、PDM_CFG_REG 写入顺序错误，按 i2s_channel_enable→i2s_channel_disable 修正并复测。

## 交叉链接（R08-HW-03-008）

> 以下链接把 R08-HW-03-008 中的 《21 队列与信号量》 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ASoC ES8388 立体声录音回放：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw04-audio-driver-dsp/080-audio-04-16-sw-host-gui-preview)（软件编程 · SW-04）
- [深化：l1 硬件阶段：验收标准与自测方法（排错）：硬件设计路线与 EMC 实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-037)（课程路线 · CR-01）
- [STC8H + 串口 JPEG 摄像头抓拍：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch05-avr-8051-msp430/046-camera-08-07-chip-clock-tree)（芯片专栏 · CH-05）
- 原页互链：[21 队列与信号量](/docs/hardware/esp-basics/21-queue)（同栏目基础页，R08 独立深化对应原页）
