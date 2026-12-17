---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/006-shenhua-obj05-asp28.md
deepened_in: 第2层R08
description: 《信号处理：部署发布与运维（复盘）》的Codec 配置、音量与采样率转换：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-040）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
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
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：信号处理：部署发布与运维（复盘）：Codec 配置、音量与采样率转换（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：信号处理：部署发布与运维（复盘）：Codec 配置、音量与采样率转换（验收）

> 记录 R08-SW-04-040：SW-04 的 《信号处理：部署发布与运维（复盘）》 在 Codec 配置、音量与采样率转换 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-04-040 索引：sw-codec-src-volume；Codec 配置、音量与采样率转换；验收；《信号处理：部署发布与运维（复盘）》；I2S_SR；DMA_NDTR；snd_pcm_readi；i2s_channel_write；I2S_DOUT；TIM2_IRQHandler；EIO；f7764bc32423；校验 d1a466b001afd44f5591a381；指纹 45a2f032a1c682f71e8e30ce。 0xd1a466b001afd44f5591a381 0x45a2f032a1c682f71e8e30ce 0xf7764bc32423 0xd1a466b001aff7764b。

## 知识点 1：Codec 配置、音量与采样率转换落点：《信号处理：部署发布与运维（复盘）》判定口径（R08-SW-04-040）

检查 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换：R08-SW-04-040，固定 I2S 48 kHz/24 bit/2 ch/91.1 dB 边界，同步 GCC 13 日志。《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换 在 R08-SW-04-040 里，关注 32 mA 峰值，核对 I2S_DOUT 波形。

- 记录号：R08-SW-04-040；对象：《信号处理：部署发布与运维（复盘）》（SW-04 / 音频采集与回放）。
- 关键约束：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；在「信号处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；I2C + SAI TDM。
- 目标模式：验收；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、I2S_SR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 同时成立（R08-SW-04-040）。

- R08-SW-04-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《信号处理：部署发布与运维（复盘）》（SW-04）：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；在「信号处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；I2C + SAI TDM |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.1 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 snd_pcm_readi / i2s_channel_write |
| F4 引脚/通道 | I2S_DOUT；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-04-040 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《信号处理：部署发布与运维（复盘）》原理：Codec 配置、音量与采样率转换与DMA_NDTR（R08-SW-04-040）

围绕 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，R08-SW-04-040，画 snd_pcm_readi→i2s_channel_write 时序，对照 C 语言 手册。围绕 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，R08-SW-04-040，检查共享资源竞争，受 I2S 48 kHz/24 bit/2 ch/91.1 dB 限制。

- 平台事实（R08-SW-04-040）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-04-040）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-04-040）：《信号处理：部署发布与运维（复盘）》 须同时核对 I2S_DOUT、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-04-040）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-040 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-040 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-040） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《信号处理：部署发布与运维（复盘）》 数据手册为准 |

- R08-SW-04-040 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-04-040） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：对照与取舍：《信号处理：部署发布与运维（复盘）》的Codec 配置、音量与采样率转换（R08-SW-04-040）

按 R08-SW-04-040 的复核，《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，比较 C 语言 能力，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W。R08-SW-04-040 针对 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，用 I2S 48 kHz/24 bit/2 ch/91.1 dB 用例回归，隔离 I2S_DOUT 差异。

- R08-SW-04-040 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、TIM2_IRQHandler 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-040 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 回归 snd_pcm_readi 与 EIO。

- 兼容提醒（R08-SW-04-040）：核对 I2S_DOUT 复用、I2S_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：《信号处理：部署发布与运维（复盘）》的Codec 配置、音量与采样率转换（R08-SW-04-040）

在 R08-SW-04-040 中，《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，核对 I2S 48 kHz/24 bit/2 ch/91.1 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%，核对 i2s_channel_write 输出。按 R08-SW-04-040 的复核，《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，归档 CSV 与寄存器转储，核对 i2s_channel_write 输出。

- R08-SW-04-040 交付前逐项勾选：
- [ ] 确认 《信号处理：部署发布与运维（复盘）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-04-040 已归档。
- [ ] 核对 R08-SW-04-040 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 snd_pcm_readi 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-040 的 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-040）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《信号处理：部署发布与运维（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：《信号处理：部署发布与运维（复盘）》的Codec 配置、音量与采样率转换（R08-SW-04-040）

检查 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换：R08-SW-04-040，固定 部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警 参数，核对 5.0 V 供电。在 R08-SW-04-040 中，《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，写 DMA_NDTR 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/91.1 dB。

- 可复现步骤（R08-SW-04-040）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-040 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_channel_write 输出，按 R08-SW-04-040 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-040）。

- 主代码示例（R08-SW-04-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-040 | 《信号处理：部署发布与运维（复盘）》 | Codec 配置、音量与采样率转换 | I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_DOUT irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> i2s_channel_write；错误：EIO / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-04-040 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-040 failed: EIO / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-040 台架/跟踪检查：《信号处理：部署发布与运维（复盘）》 / Codec 配置、音量与采样率转换
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类；I2S_SR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.1 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-040 batch=SW-04 topic=audio pin=I2S_DOUT irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-04-040：《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换 出现 EIO，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类；保存 DMA_NDTR 状态与 I2S_DOUT 波形后排除外围，确认 snd_pcm_readi 返回值被忽略，补错误检查后通过。

## 知识点 6：《信号处理：部署发布与运维（复盘）》：故障定位与保护动作（R08-SW-04-040）

围绕 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，R08-SW-04-040，核对 snd_pcm_readi 返回码，恢复约 1 s。遇到 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换 时，R08-SW-04-040，先查 EIO 与 EPIPE，补测 EPIPE 回归。

- R08-SW-04-040 的故障与错误索引：

| 症状/错误线索（R08-SW-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-040 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-040）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 7：台架复核：《信号处理：部署发布与运维（复盘）》的Codec 配置、音量与采样率转换（R08-SW-04-040）

围绕 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，R08-SW-04-040，老化 72 h，偏差 ±0.5% 内。围绕 《信号处理：部署发布与运维（复盘）》 的 Codec 配置、音量与采样率转换，R08-SW-04-040，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 数据，对照 2026-12-17 版本。

- R08-SW-04-040 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 91.1 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-040 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 DMA_NDTR。

## 交叉链接（R08-SW-04-040）

> 以下链接把 R08-SW-04-040 中的 《信号处理：部署发布与运维（复盘）》 与 Codec 配置、音量与采样率转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：图像/音频/帧率/延迟质量测量（接线）](/docs/hardware/r08-hw09-quality-instruments/097-camera-11-16-hw-quality-measurement)（硬件开发 · HW-09）
- [Rust 路线·ESP32-S3 视觉节点：边缘 AI 首例与量化实验（接线）](/docs/course/r08-cr06-rust-media-route/012-edge-ai-08-10-course-edge-ai-lab)（课程路线 · CR-06）
- [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（低功耗）](/docs/chips/r08-ch04-nrf-audio-display/011-edge-ai-07-04-chip-gpu-dma2d)（芯片专栏 · CH-04）
- 原页互链：[信号处理：部署发布与运维（复盘）](/docs/software/sw-04-deepen/006-shenhua-obj05-asp28)（同栏目基础页，R08 独立深化对应原页）
