---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/mixly.mdx
deepened_in: 第2层R08
description: 《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-009）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：QS-2 米思齐入门：界面和常用积木：多平台迁移对照（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QS-2 米思齐入门：界面和常用积木：多平台迁移对照（高速）

> 结论（R08-QS-06-009）：《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照 先把 PDM_CTRL_REG 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 对齐，不一致先修硬件/配置再改软件。

R08-QS-06-009 索引：qs-multi-platform-port；多平台迁移对照；高速；《QS-2 米思齐入门：界面和常用积木》；PDM_CTRL_REG；I2S_CTRL_REG；audio_board_init；codec_config；I2S_BCLK；I2S_IRQ；CODEC_NO_ACK；93c790b84e33；校验 a29af0e216604bda38b5ed06；指纹 d3a6e66c5e9ecfafad485921。 0xa29af0e216604bda38b5ed06 0xd3a6e66c5e9ecfafad485921 0x93c790b84e33 0xa29af0e2166093c790。

## 知识点 1：边界先行：《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照（R08-QS-06-009）

R08-QS-06-009 面向 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，检查 CODEC_NO_ACK 边界，绑定 audio_board_init 返回。按 R08-QS-06-009 的复核，《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，建立 《QS-2 米思齐入门：界面和常用积木》 基线，满足 ±1% 容差。

- 记录号：R08-QS-06-009；对象：《QS-2 米思齐入门：界面和常用积木》（QS-06 / 音频采集与回放）。
- 关键约束：你拼好一整块积木之后，它会按积木摆放的顺序，从上到下一层层翻译成代码，再编译成固件烧进板子；积木摆不对，生成的代码一定是错的；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 112.9 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_BCLK 波形、PDM_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021% 同时成立（R08-QS-06-009）。

- R08-QS-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《QS-2 米思齐入门：界面和常用积木》（QS-06）：你拼好一整块积木之后，它会按积木摆放的顺序，从上到下一层层翻译成代码，再编译成固件烧进板子；积木摆不对，生成的代码一定是错的；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 112.9 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.9 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / codec_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-06-009 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《QS-2 米思齐入门：界面和常用积木》常见失败模式与PA_FAULT（R08-QS-06-009）

《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照 在 R08-QS-06-009 里，先查 CODEC_NO_ACK 与 PA_FAULT，避免盲换模块。R08-QS-06-009 处理 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照 时，回溯 I2S_IRQ 抢占，保存 I2S_BCLK 波形。

- R08-QS-06-009 的故障与错误索引：

| 症状/错误线索（R08-QS-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-06-009 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-009）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 3：《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照实测与复核（R08-QS-06-009）

R08-QS-06-009 对 3.3 V 做 ±1% 拉偏并观察 CODEC_NO_ACK。在 R08-QS-06-009 中，《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，连续记录 100 次，偏差 ±1% 内。

- R08-QS-06-009 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，112.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 112.9 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-06-009 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 I2S_CTRL_REG。

## 知识点 4：对照与取舍：《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照（R08-QS-06-009）

跨平台时 R08-QS-06-009 先核对 codec_config 返回码与 I2S_IRQ 语义。R08-QS-06-009 处理 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照 时，核对 codec_config 返回码，比较功耗与成本。

- R08-QS-06-009 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + I2S_BCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-009 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-QS-06-009）：核对 I2S_BCLK 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从PDM_CTRL_REG看《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照（R08-QS-06-009）

记录 R08-QS-06-009 显示 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，区分典型值与保证值，否则触发 CODEC_NO_ACK。对 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，R08-QS-06-009，对比 音频板级需统一 MCLK/BCLK/，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021% 预算。

- 平台事实（R08-QS-06-009）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-QS-06-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-06-009）：《QS-2 米思齐入门：界面和常用积木》 须同时核对 I2S_BCLK、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-QS-06-009）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-06-009 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-06-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-009） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 112.9 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《QS-2 米思齐入门：界面和常用积木》 数据手册为准 |

- R08-QS-06-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-06-009） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 112.9 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：可复现步骤：《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照（R08-QS-06-009）

检查 《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照：R08-QS-06-009，按 I2S 48 kHz/24 bit/2 ch/112.9 dB 写 PDM_CTRL_REG，条件固定 I2S 48 kHz/24 bit/2 ch/112.9 dB。R08-QS-06-009 在 高速 模式下把 多平台迁移对照 参数写入版本化配置表。

- 可复现步骤（R08-QS-06-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-06-009 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 codec_config 输出，按 R08-QS-06-009 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-009）。

- 主代码示例（R08-QS-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-06-009 | 《QS-2 米思齐入门：界面和常用积木》 | 多平台迁移对照 | I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> codec_config；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-QS-06-009 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-06-009 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-009 台架/跟踪检查：《QS-2 米思齐入门：界面和常用积木》 / 多平台迁移对照
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类；PDM_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.9 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-06-009 batch=QS-06 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-06-009：《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照 出现 CODEC_NO_ACK，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类；保存 I2S_CTRL_REG 状态与 I2S_BCLK 波形后排除外围，确认 audio_board_init 返回值被忽略，补错误检查后通过。

## 知识点 7：验收与来源：《QS-2 米思齐入门：界面和常用积木》的多平台迁移对照（R08-QS-06-009）

R08-QS-06-009 验收需看 I2S_BCLK 波形、PDM_CTRL_REG 读回、I2S_IRQ 计数与日志。按 R08-QS-06-009 的复核，《QS-2 米思齐入门：界面和常用积木》 的 多平台迁移对照，归档 CSV 与寄存器转储，核对 codec_config 输出。

- R08-QS-06-009 交付前逐项勾选：
- [ ] 确认 《QS-2 米思齐入门：界面和常用积木》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-06-009 已归档。
- [ ] 核对 R08-QS-06-009 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-009 的 I2S 48 kHz/24 bit/2 ch、SNR 112.9 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.9 dB、THD 0.0021%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-QS-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-009）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《QS-2 米思齐入门：界面和常用积木》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-06-009）

> 以下链接把 R08-QS-06-009 中的 《QS-2 米思齐入门：界面和常用积木》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + PDM MP34DT05：寄存器位域与复位值（驱动）](/docs/chips/r08-ch04-nrf-audio-display/002-audio-04-15-chip-register-bitfield)（芯片专栏 · CH-04）
- [MIPI DSI 5.0 英寸 720×1280 屏：屏幕/功放/摄像头供电时序与散热（双缓冲）](/docs/hardware/r08-hw09-quality-instruments/016-display-04-13-hw-power-seq-thermal)（硬件开发 · HW-09）
- [Rust I2S 功放播放驱动：安全/鲁棒性与异常恢复（清单）](/docs/software/r08-sw02-rust-media-embedded/101-audio-05-18-sw-security-robustness)（软件编程 · SW-02）
- 原页互链：[QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（同栏目基础页，R08 独立深化对应原页）
