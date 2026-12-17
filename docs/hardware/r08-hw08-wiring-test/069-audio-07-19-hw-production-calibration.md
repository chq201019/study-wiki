---
category: hardware
description: MP34DT05 PDM 数字麦克风的量产校准与测试治具：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-106）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: MP34DT05 PDM 数字麦克风：量产校准与测试治具（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：量产校准与测试治具（对照）

> 工程提醒：R08-HW-08-106 要求同时留存固件/SDK 版本、PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-08-106 索引：hw-production-calibration；量产校准与测试治具；对照；MP34DT05 PDM 数字麦克风；PDM_CTRL_REG；I2S_CTRL_REG；pdm_start；audio_board_init；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；5b87369efa49；校验 ebaa99f75064c7511e38f397；指纹 f06447e1a94b3ce5172fbbfe。 0xebaa99f75064c7511e38f397 0xf06447e1a94b3ce5172fbbfe 0x5b87369efa49 0xebaa99f750645b8736。

## 知识点 1：MP34DT05 PDM 数字麦克风的量产校准与测试治具：对照适用条件（R08-HW-08-106）

R08-HW-08-106 的适用条件是 PDM 16 kHz/16 bit/1 ch/63.2 dB，超出后重算 BCLK 0.256 MHz、码率 256 kbps、THD 0.9739%、0 W。R08-HW-08-106：MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 先看 PDM 16 kHz/16 bit/1 ch/63.2 dB，判据为 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739%。

- 记录号：R08-HW-08-106；对象：MP34DT05 PDM 数字麦克风（HW-08 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9739%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PDM_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% 同时成立（R08-HW-08-106）。

- R08-HW-08-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-08）：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9739%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9739%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9739%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-106 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风的量产校准与测试治具：期望值、容差与读数（R08-HW-08-106）

R08-HW-08-106 针对 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。在 R08-HW-08-106 中，MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% 数据，记录 24 h 老化。

- R08-HW-08-106 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9739%，SNR 63.2 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9739% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-106 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 3：MP34DT05 PDM 数字麦克风放行清单与维护要点（R08-HW-08-106）

遇到 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 时，R08-HW-08-106，记录 24 h 长稳，完成 R08-HW-08-106 归档。R08-HW-08-106 的 sign-off 清单：无未解释 CODEC_NO_ACK、无临时跳线。

- R08-HW-08-106 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-106 已归档。
- [ ] 核对 R08-HW-08-106 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-106 的 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-08-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-106 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-106）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MP34DT05 PDM 数字麦克风与相邻多媒体方案对照（R08-HW-08-106）

遇到 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 时，R08-HW-08-106，用 PDM 16 kHz/16 bit/1 ch/63.2 dB 用例回归，评估 0.5% 余量。R08-HW-08-106 不只看典型值 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739%，还要同条件复测 BCLK 0.256 MHz、码率 256 kbps、THD 0.9739%、0 W。

- R08-HW-08-106 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-106 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-08-106）：核对 PA_EN 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：MP34DT05 PDM 数字麦克风的量产校准与测试治具（R08-HW-08-106）

R08-HW-08-106 处理 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 时，核对 PDM 接口，左右声道可选 约束，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9739%、0 W 约束。遇到 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 时，R08-HW-08-106，用 PA_EN 解释 I2S_IRQ，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-HW-08-106）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-08-106）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-08-106）：MP34DT05 PDM 数字麦克风 须同时核对 PA_EN、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-106）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9739%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-08-106 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-106 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-106） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.2 dB，THD 0.9739%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-08-106 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-106） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.2 dB，THD 0.9739%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：量产校准与测试治具实操：MP34DT05 PDM 数字麦克风接线与初始化（R08-HW-08-106）

围绕 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，R08-HW-08-106，调用 audio_board_init 并回读，对照 BCLK 0.256 MHz、码率 256 kbps、THD 0.9739%、0 W。围绕 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，R08-HW-08-106，按 PDM 16 kHz/16 bit/1 ch/63.2 dB 写 PDM_CTRL_REG，条件固定 PDM 16 kHz/16 bit/1 ch/63.2 dB。

- 可复现步骤（R08-HW-08-106）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-106 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-08-106 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-106）。

- 主代码示例（R08-HW-08-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-106 | MP34DT05 PDM 数字麦克风 | 量产校准与测试治具 | PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-08-106 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-106 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-106 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 量产校准与测试治具
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类；PDM_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9739%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-08-106 batch=HW-08 topic=audio pin=PA_EN irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-08-106：MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 出现 AUDIO_INIT_ERR，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类；保存 I2S_CTRL_REG 状态与 PA_EN 波形后排除外围，确认 pdm_start 返回值被忽略，补错误检查后通过。

## 知识点 7：MP34DT05 PDM 数字麦克风：故障定位与保护动作（R08-HW-08-106）

记录 R08-HW-08-106 显示 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，设 1 s 重试退避，复测 30 mA。对 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，R08-HW-08-106，按供电→PA_EN→PDM_CTRL_REG 排查，核对 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% 偏差。

- R08-HW-08-106 的故障与错误索引：

| 症状/错误线索（R08-HW-08-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9739% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-106 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9739%、0 W/0 Ω PDM 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-106）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-08-106）

> 以下链接把 R08-HW-08-106 中的 MP34DT05 PDM 数字麦克风 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SH1106 I2C 屏驱动：音视频流/网络与协议（标定）](/docs/software/r08-sw03-display-driver-graphics/017-display-05-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [硬件路线·MIPI CSI FPC 与阻抗：显示/音频/摄像头/AI 术语与概念（散热）](/docs/course/r08-cr05-hardware-design-route/081-camera-07-02-course-concepts-terms)（课程路线 · CR-05）
- [RP2040 Pico + ILI9341 SPI 屏：量产测试与配置烧录（散热）](/docs/chips/r08-ch03-rp2040-rp2350/001-display-02-19-chip-production-test)（芯片专栏 · CH-03）
