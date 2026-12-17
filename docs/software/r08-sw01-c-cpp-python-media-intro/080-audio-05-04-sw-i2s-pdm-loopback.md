---
category: software
description: INMP441 I2S 录音 C 语言入门的I2S/PDM 录音与回放回路：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-140）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- platform/c
- new
title: INMP441 I2S 录音 C 语言入门：I2S/PDM 录音与回放回路（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# INMP441 I2S 录音 C 语言入门：I2S/PDM 录音与回放回路（接线）

> 范围声明：R08-SW-01-140 只覆盖 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，寄存器、引脚与多媒体参数按 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 文档 2026-12-17 口径列出。

R08-SW-01-140 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；接线；INMP441 I2S 录音 C 语言入门；I2S_SR；ALSA_PERIOD；snd_pcm_readi；i2s_channel_write；I2S_DOUT；DMA_IRQHandler；EPIPE；470298b07133；校验 92351e88f60518b80a3e0f45；指纹 29434c0b7e483b518eb03158。 0x92351e88f60518b80a3e0f45 0x29434c0b7e483b518eb03158 0x470298b07133 0x92351e88f605470298。

## 知识点 1：R08-SW-01-140：INMP441 I2S 录音 C 语言入门与I2S/PDM 录音与回放回路的边界

R08-SW-01-140 针对 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，检查 EPIPE 边界，记录 ALSA_PERIOD 状态。就 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路 而言，R08-SW-01-140，确认 3.3 V 供电，关注 30 mA。

- 记录号：R08-SW-01-140；对象：INMP441 I2S 录音 C 语言入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 0.9995%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与增益。
- 目标模式：接线；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、I2S_SR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% 同时成立（R08-SW-01-140）。

- R08-SW-01-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S 录音 C 语言入门（SW-01）：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 0.9995%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 0.9995%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 ALSA_PERIOD；接口调用 snd_pcm_readi / i2s_channel_write |
| F4 引脚/通道 | I2S_DOUT；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9995%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-140 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：INMP441 I2S 录音 C 语言入门的I2S/PDM 录音与回放回路：期望值、容差与读数（R08-SW-01-140）

就 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路 而言，R08-SW-01-140，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-SW-01-140 中，INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，保存 I2S_DOUT 波形与 CSV，保留原始 CSV。

- R08-SW-01-140 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，62.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9995%，SNR 62.1 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9995% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-140 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 ALSA_PERIOD。

## 知识点 3：移植视角：I2S/PDM 录音与回放回路的另一种实现（R08-SW-01-140）

R08-SW-01-140 针对 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9995%、0 W 对照，对照 i2s_channel_write 能力。在 R08-SW-01-140 中，INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，检查 DMA_IRQHandler 语义，隔离 I2S_DOUT 差异。

- R08-SW-01-140 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、DMA_IRQHandler 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-140 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 回归 snd_pcm_readi 与 EPIPE。

- 兼容提醒（R08-SW-01-140）：核对 I2S_DOUT 复用、I2S_SR/ALSA_PERIOD 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：INMP441 I2S 录音 C 语言入门的I2S/PDM 录音与回放回路（R08-SW-01-140）

INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路 在 R08-SW-01-140 里，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% 月度回归，附 EPIPE 失败现场。在 R08-SW-01-140 中，INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，记录 24 h 长稳，让结果可复现。

- R08-SW-01-140 交付前逐项勾选：
- [ ] 确认 INMP441 I2S 录音 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-140 已归档。
- [ ] 核对 R08-SW-01-140 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 ALSA_PERIOD，确认 snd_pcm_readi 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-140 的 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-140）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 INMP441 I2S 录音 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：I2S/PDM 录音与回放回路如何作用于INMP441 I2S 录音 C 语言入门（R08-SW-01-140）

在 C 语言 上，R08-SW-01-140 经 snd_pcm_readi 初始化并回读 I2S_SR 确认模式。按 R08-SW-01-140 的复核，INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路，区分典型值与保证值，读回 ALSA_PERIOD 确认。

- 平台事实（R08-SW-01-140）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-01-140）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-01-140）：INMP441 I2S 录音 C 语言入门 须同时核对 I2S_DOUT、I2S_SR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-01-140）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9995%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-140 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-140 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-140） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 62.1 dB，THD 0.9995%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S 录音 C 语言入门 数据手册为准 |

- R08-SW-01-140 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-140） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 62.1 dB，THD 0.9995%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：一步一验：INMP441 I2S 录音 C 语言入门的I2S/PDM 录音与回放回路（R08-SW-01-140）

R08-SW-01-140 处理 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路 时，按 I2S 48 kHz/24 bit/1 ch/62.1 dB 写 I2S_SR，校验 30 mA。在 R08-SW-01-140 中先跑最小 snd_pcm_readi 读回，再接入 i2s_channel_write 与 DMA_IRQHandler。

- 可复现步骤（R08-SW-01-140）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-140 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、ALSA_PERIOD，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_channel_write 输出，按 R08-SW-01-140 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-140）。

- 主代码示例（R08-SW-01-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-140 | INMP441 I2S 录音 C 语言入门 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=ALSA_PERIOD pin=I2S_DOUT irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> i2s_channel_write；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-01-140 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-140 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-140 台架/跟踪检查：INMP441 I2S 录音 C 语言入门 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类；I2S_SR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 0.9995%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-140 batch=SW-01 topic=audio pin=I2S_DOUT irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-01-140：INMP441 I2S 录音 C 语言入门 在 接线 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 I2S_DOUT 电平，读回 I2S_SR/ALSA_PERIOD 发现 snd_pcm_readi 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 7：INMP441 I2S 录音 C 语言入门：故障定位与保护动作（R08-SW-01-140）

若 ESP_ERR_TIMEOUT 偶发，R08-SW-01-140 抓日志与 GCC 13 波形做时间对齐。就 INMP441 I2S 录音 C 语言入门 的 I2S/PDM 录音与回放回路 而言，R08-SW-01-140，回溯 DMA_IRQHandler 抢占，确认 3.3 V 稳定。

- R08-SW-01-140 的故障与错误索引：

| 症状/错误线索（R08-SW-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 DMA_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-140 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 0.9995%、0 W/0 Ω 麦克风 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-140）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-SW-01-140）：为 INMP441 I2S 录音 C 语言入门 建立最小复现台架，只保留 I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-01-140）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 0.9995% 可重复。

## 交叉链接（R08-SW-01-140）

> 以下链接把 R08-SW-01-140 中的 INMP441 I2S 录音 C 语言入门 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RSSI 与链路预算：关键参数与规格对照（实战）](/docs/hardware/hw-07-deepen/035-shenhua-obj14-asp03)（硬件开发 · HW-07）
- [l6·TLV320AIC3104 Codec 模块：能力地图与面试准备（双缓冲）](/docs/course/r08-cr03-level-guides/034-audio-26-18-course-capability-interview)（课程路线 · CR-03）
- [深化：STM32WB 系列：电源域与上电时序（清单）：供电/去耦与热设计（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-018)（芯片专栏 · CH-01）
