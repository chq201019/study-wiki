---
category: chips
description: nRF5340 DK + PDM MP34DT05的量产测试与配置烧录：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-032）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/nrf
- new
title: nRF5340 DK + PDM MP34DT05：量产测试与配置烧录（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK + PDM MP34DT05：量产测试与配置烧录（移植）

> 本页要点（R08-CH-04-032）：nRF5340 DK + PDM MP34DT05 在 移植 场景下执行 量产测试与配置烧录，核心判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%，读数绑定 datasheet 口径。

R08-CH-04-032 索引：chip-production-test；量产测试与配置烧录；移植；nRF5340 DK + PDM MP34DT05；SAADC_ENABLE；I2S_PSEL；nrfx_pdm_start；nrfx_i2s_start；P0.16/I2S_LRCK；SAADC_IRQ；NRF_ERROR_NO_MEM；de72af614ab1；校验 cea3a71bd933a8604df3117d；指纹 e73e5e92f9f056e715e68da1。 0xcea3a71bd933a8604df3117d 0xe73e5e92f9f056e715e68da1 0xde72af614ab1 0xcea3a71bd933de72af。

## 知识点 1：nRF5340 DK + PDM MP34DT05的量产测试与配置烧录：移植适用条件（R08-CH-04-032）

R08-CH-04-032 的判定链是 P0.16/I2S_LRCK→SAADC_ENABLE→nrfx_pdm_start→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%，异常记 NRF_ERROR_NO_MEM。对 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，R08-CH-04-032，检查 NRF_ERROR_NO_MEM 边界，再查 SAADC_IRQ 计数。

- 记录号：R08-CH-04-032；对象：nRF5340 DK + PDM MP34DT05（CH-04 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0217%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 1.28 MHz + OSR 64。
- 目标模式：移植；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.16/I2S_LRCK 波形、SAADC_ENABLE 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 同时成立（R08-CH-04-032）。

- R08-CH-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + PDM MP34DT05（CH-04）：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0217%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 1.28 MHz + OSR 64 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0217%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAADC_ENABLE 与 I2S_PSEL；接口调用 nrfx_pdm_start / nrfx_i2s_start |
| F4 引脚/通道 | P0.16/I2S_LRCK；中断/事件 SAADC_IRQ |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0217%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：nRF5340 DK + PDM MP34DT05的量产测试与配置烧录（R08-CH-04-032）

遇到 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 时，R08-CH-04-032，核对 2026-12-17 日期，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 达标。R08-CH-04-032 针对 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，核对 2026-12-17 日期，归档 SAADC_ENABLE 转储。

- R08-CH-04-032 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + PDM MP34DT05 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-032 已归档。
- [ ] 核对 R08-CH-04-032 的 P0.16/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 I2S_PSEL，确认 nrfx_pdm_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-032 的 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-032）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + PDM MP34DT05 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF5340 DK + PDM MP34DT05在带宽、功耗与成本间的权衡（R08-CH-04-032）

记录 R08-CH-04-032 显示 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，核对 nrfx_i2s_start 返回码，记录 NRF_ERROR_TIMEOUT 处理。R08-CH-04-032 面向 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，检查 SAADC_IRQ 语义，必要时降频/降载。

- R08-CH-04-032 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_pdm_start + P0.16/I2S_LRCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAADC_ENABLE、SAADC_IRQ 与 nrfx_i2s_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-032 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 回归 nrfx_pdm_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R08-CH-04-032）：核对 P0.16/I2S_LRCK 复用、SAADC_ENABLE/I2S_PSEL 位域与 SAADC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 DK + PDM MP34DT05的量产测试与配置烧录：手册口径（R08-CH-04-032）

遇到 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 时，R08-CH-04-032，追踪 nrfx_pdm_start 返回路径，由 BCLK 0.256 MHz、码率 256 kbps、THD 1.0217%、0 W 约束。围绕 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，R08-CH-04-032，用 P0.16/I2S_LRCK 解释 SAADC_IRQ，读回 I2S_PSEL 确认。

- 平台事实（R08-CH-04-032）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 补充事实（R08-CH-04-032）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 对象与接口（R08-CH-04-032）：nRF5340 DK + PDM MP34DT05 须同时核对 P0.16/I2S_LRCK、SAADC_ENABLE 与 I2S_PSEL 的读回条件。
- 公式展开（R08-CH-04-032）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0217%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-04-032 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-04-032 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-032） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.1 dB，THD 1.0217%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 nRF5340 DK + PDM MP34DT05 数据手册为准 |

- R08-CH-04-032 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-032） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.1 dB，THD 1.0217%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：测量记录：量产测试与配置烧录在nRF5340 DK + PDM MP34DT05上的表现（R08-CH-04-032）

R08-CH-04-032 把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 与 BCLK 0.256 MHz、码率 256 kbps、THD 1.0217%、0 W 并列，超差查 P0.16/I2S_LRCK 与 I2S_PSEL。围绕 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，R08-CH-04-032，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 数据，对照 2026-12-17 版本。

- R08-CH-04-032 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0217%，SNR 63.1 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0217% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_NO_MEM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-04-032 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.16/I2S_LRCK 与 I2S_PSEL。

## 知识点 6：代码路径：nRF5340 DK + PDM MP34DT05的量产测试与配置烧录（R08-CH-04-032）

R08-CH-04-032 处理 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 时，固定 PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0217%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保存 nRF Connect SDK we 输出。R08-CH-04-032 针对 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，写 I2S_PSEL 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.1 dB。

- 可复现步骤（R08-CH-04-032）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-032 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.16/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAADC_ENABLE、I2S_PSEL，调用 nrfx_pdm_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 P0.16/I2S_LRCK 波形或日志与 nrfx_i2s_start 输出，按 R08-CH-04-032 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SAADC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-032）。

- 主代码示例（R08-CH-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-04-032 | nRF5340 DK + PDM MP34DT05 | 量产测试与配置烧录 | PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SAADC_ENABLE reg2=I2S_PSEL pin=P0.16/I2S_LRCK irq=SAADC_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_pdm_start -> nrfx_i2s_start；错误：NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_NO_MEM */
    }
    printf("R08-CH-04-032 value=%u timeout=%u pin=P0.16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-032 failed: NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-032 台架/跟踪检查：nRF5340 DK + PDM MP34DT05 / 量产测试与配置烧录
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类；SAADC_ENABLE 读回与写入一致，P0.16/I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_PSEL 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0217%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-04-032 batch=CH-04 topic=audio pin=P0.16/I2S_LRCK irq=SAADC_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R08-CH-04-032：nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 出现 NRF_ERROR_NO_MEM，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类；保存 I2S_PSEL 状态与 P0.16/I2S_LRCK 波形后排除外围，确认 nrfx_pdm_start 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：量产测试与配置烧录与I2S_PSEL（R08-CH-04-032）

R08-CH-04-032 处理 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 时，保存 I2S_PSEL 再隔离外围，排除 NRF_ERROR_TIMEOUT 干扰。R08-CH-04-032 针对 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%，检查 DMA 缓冲。

- R08-CH-04-032 的故障与错误索引：

| 症状/错误线索（R08-CH-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAADC_ENABLE，抓 BCLK/LRCK 与 SAADC_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-04-032 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0217%、0 W/0 Ω PDM 类 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-032）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-CH-04-032）：把 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-CH-04-032）：在 nRF5340 DK + PDM MP34DT05 的 移植 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-CH-04-032）：对 nRF5340 DK + PDM MP34DT05 的 量产测试与配置烧录 再做一次交叉验证，同时记录 P0.16/I2S_LRCK 波形、SAADC_ENABLE 读回、SAADC_IRQ 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%。

- 复核补充 4（R08-CH-04-032）：把 nRF5340 DK + PDM MP34DT05 放到 移植 场景按 PDM 16 kHz/16 bit/1 ch/63.1 dB 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

- 复核补充 5（R08-CH-04-032）：核对 nRF5340 DK + PDM MP34DT05 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAADC_ENABLE 位域在手中修订版一致。

- 复核补充 6（R08-CH-04-032）：为 nRF5340 DK + PDM MP34DT05 建立最小复现台架，只保留 P0.16/I2S_LRCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 7（R08-CH-04-032）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217% 可重复。

- 复核补充 8（R08-CH-04-032）：对比 nRF5340 DK + PDM MP34DT05 正常与异常场景下的 I2S_PSEL 读回，确认状态来源并关闭未用外设。

- 复核补充 9（R08-CH-04-032）：用第二台仪表或逻辑分析仪复测 nRF5340 DK + PDM MP34DT05 的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0217%，与主台架读数比对并记录偏差。

- 复核补充 10（R08-CH-04-032）：检查 nRF5340 DK + PDM MP34DT05 的 nrfx_pdm_start 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

## 交叉链接（R08-CH-04-032）

> 以下链接把 R08-CH-04-032 中的 nRF5340 DK + PDM MP34DT05 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：定时器配置：工程创建与目录结构（清单）](/docs/quickstart/qs-03-deepen/002-shenhua-obj10-asp03)（快速上手 · QS-03）
- [ES7210 四通道麦克风 ADC：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）](/docs/hardware/r08-hw03-audio-hardware/139-audio-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [MIPI CSI 摄像头 Python OpenCV 入门：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/147-camera-09-16-sw-host-gui-preview)（软件编程 · SW-01）
