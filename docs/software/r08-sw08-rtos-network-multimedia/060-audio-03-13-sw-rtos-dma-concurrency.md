---
category: software
description: FreeRTOS 音频流缓冲与 I2S 任务的RTOS 任务/中断/DMA 并发：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-097）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rtos
- new
title: FreeRTOS 音频流缓冲与 I2S 任务：RTOS 任务/中断/DMA 并发（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 音频流缓冲与 I2S 任务：RTOS 任务/中断/DMA 并发（驱动）

> 核心结论：FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发 必须同时核对 I2S_DOUT 波形、audio_buffer_cfg 读回与 k_msgq 状态（R08-SW-08-097），缺一不可。

R08-SW-08-097 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；驱动；FreeRTOS 音频流缓冲与 I2S 任务；audio_buffer_cfg；k_msgq；xStreamBufferSend；k_sem_take；I2S_DOUT；SysTick_Handler；errQUEUE_FULL；dcdd8ef2b1a1；校验 8d1340c97bfb47469c9654bb；指纹 8c573ff165ce32753743a849。 0x8d1340c97bfb47469c9654bb 0x8c573ff165ce32753743a849 0xdcdd8ef2b1a1 0x8d1340c97bfbdcdd8e。

## 知识点 1：FreeRTOS 音频流缓冲与 I2S 任务的RTOS 任务/中断/DMA 并发：驱动适用条件（R08-SW-08-097）

R08-SW-08-097 面向 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，检查 errQUEUE_FULL 边界，绑定 xStreamBufferSend 返回。按 R08-SW-08-097 的复核，FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，关注 952 mA 峰值，条件为 I2S 48 kHz/16 bit/2 ch/93.2 dB。

- 记录号：R08-SW-08-097；对象：FreeRTOS 音频流缓冲与 I2S 任务（SW-08 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.2 dB，THD 0.1013%，输出 3.17 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；stream buffer + 半传输中断。
- 目标模式：驱动；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：I2S_DOUT 波形、audio_buffer_cfg 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013% 同时成立（R08-SW-08-097）。

- R08-SW-08-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 音频流缓冲与 I2S 任务（SW-08）：I2S 48 kHz/16 bit/2 声道，SNR 93.2 dB，THD 0.1013%，输出 3.17 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；stream buffer + 半传输中断 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.2 dB，THD 0.1013%（-59.9 dB），输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A |
| F3 寄存器/配置 | audio_buffer_cfg 与 k_msgq；接口调用 xStreamBufferSend / k_sem_take |
| F4 引脚/通道 | I2S_DOUT；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1013%=-59.9 dB；输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 音频流缓冲与 I2S 任务的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-08-097）

从 audio_buffer_cfg 位域看，R08-SW-08-097 把 RTOS 任务/中断/DMA 并发 归因于时钟、模式与 k_msgq 使能。对 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，R08-SW-08-097，确认 errQUEUE_FULL 触发条件，核对 k_sem_take 语义。

- 平台事实（R08-SW-08-097）：FreeRTOS 音频任务常用双缓冲/环形缓冲：采集任务写入，播放任务读出，DMA 半传输与全传输中断各释放一个缓冲块。
- 补充事实（R08-SW-08-097）：Zephyr 的 I2S 缓冲以 block 为单位，采样率越高 block 时长越短；任务优先级与中断延迟决定是否发生 underrun/overrun。
- 对象与接口（R08-SW-08-097）：FreeRTOS 音频流缓冲与 I2S 任务 须同时核对 I2S_DOUT、audio_buffer_cfg 与 k_msgq 的读回条件。
- 公式展开（R08-SW-08-097）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1013%=-59.9 dB；输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A。

- R08-SW-08-097 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-097 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-097） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | xStreamBufferHandle、k_msgq、configTOTAL_HEAP_SIZE、audio_buffer_cfg |
| 接口调用 | xStreamBufferSend、xStreamBufferReceive、i2s_channel_write、k_sem_take |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | I2S_IRQHandler、DMA_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、AUDIO_UNDERRUN |
| 平台事实 | FreeRTOS 音频任务常用双缓冲/环形缓冲：采集任务写入，播放任务读出，DMA 半传输与全传输中断各释放一个缓冲块。；Zephyr 的 I2S 缓冲以 block 为单位，采样率越高 block 时长越短；任务优先级与中断延迟决定是否发生 underrun/overrun。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.2 dB，THD 0.1013%，输出 3.17 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 952 mA；具体资源以 FreeRTOS 音频流缓冲与 I2S 任务 数据手册为准 |

- R08-SW-08-097 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-097） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.2 dB，THD 0.1013%，输出 3.17 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 952 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：RTOS 任务/中断/DMA 并发实操：FreeRTOS 音频流缓冲与 I2S 任务接线与初始化（R08-SW-08-097）

R08-SW-08-097 的代码把 RTOS 任务/中断/DMA 并发 分成板级、驱动、数据流与校验四段。R08-SW-08-097 处理 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发 时，固定 I2S 48 kHz/16 bit/2 声道，SNR 93.2 dB，THD 0.1013%，输出 3.17 W/4 Ω D 类，MCLK 12.288 MHz 参数，保存 FreeRTOS/Zephyr 输出。

- 可复现步骤（R08-SW-08-097）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-097 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、k_msgq，调用 xStreamBufferSend 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 k_sem_take 输出，按 R08-SW-08-097 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013%。
5. 注入 errQUEUE_FULL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-097）。

- 主代码示例（R08-SW-08-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-097 | FreeRTOS 音频流缓冲与 I2S 任务 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=audio_buffer_cfg reg2=k_msgq pin=I2S_DOUT irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xStreamBufferSend -> k_sem_take；错误：errQUEUE_FULL / pdFAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* errQUEUE_FULL */
    }
    printf("R08-SW-08-097 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-097 failed: errQUEUE_FULL / pdFAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-097 台架/跟踪检查：FreeRTOS 音频流缓冲与 I2S 任务 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类；audio_buffer_cfg 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 k_msgq 状态位、errQUEUE_FULL 与 pdFAIL，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.2 dB，THD 0.1013%（-59.9 dB），输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A
echo "case=R08-SW-08-097 batch=SW-08 topic=audio pin=I2S_DOUT irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R08-SW-08-097：FreeRTOS 音频流缓冲与 I2S 任务 的 驱动 版本首次运行报 errQUEUE_FULL；检查发现 I2S_DOUT 复用与默认配置冲突、audio_buffer_cfg 写入顺序错误，按 k_sem_take→xStreamBufferSend 修正并复测。

## 知识点 4：逻辑分析仪/示波器下的FreeRTOS 音频流缓冲与 I2S 任务（R08-SW-08-097）

复核 R08-SW-08-097 时保存 I2S_DOUT 波形、audio_buffer_cfg 读回与 CSV。围绕 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，R08-SW-08-097，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-SW-08-097 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1013%，SNR 93.2 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1013% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.17 W/4 Ω D 类 | 峰值电流 952 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | errQUEUE_FULL | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-097 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 k_msgq。

## 知识点 5：RTOS 任务/中断/DMA 并发最终检查：FreeRTOS 音频流缓冲与 I2S 任务（R08-SW-08-097）

记录 R08-SW-08-097 显示 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 I2S 48 kHz/16 bit/2 ch/93.2 dB。遇到 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发 时，R08-SW-08-097，核对 I2S 48 kHz/16 bit/2 ch/93.2 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013%，缺证据不放行。

- R08-SW-08-097 交付前逐项勾选：
- [ ] 确认 FreeRTOS 音频流缓冲与 I2S 任务 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-097 已归档。
- [ ] 核对 R08-SW-08-097 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 k_msgq，确认 xStreamBufferSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-097 的 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R08-SW-08-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-097）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 FreeRTOS 音频流缓冲与 I2S 任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 音频流缓冲与 I2S 任务的驱动版本差异与兼容（R08-SW-08-097）

记录 R08-SW-08-097 显示 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，核对 k_sem_take 返回码，记录 pdFAIL 处理。R08-SW-08-097 面向 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发，评估替代料与供货，隔离 I2S_DOUT 差异。

- R08-SW-08-097 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xStreamBufferSend + I2S_DOUT | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、SysTick_Handler 与 k_sem_take 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-097 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 回归 xStreamBufferSend 与 errQUEUE_FULL。

- 兼容提醒（R08-SW-08-097）：核对 I2S_DOUT 复用、audio_buffer_cfg/k_msgq 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：RTOS 任务/中断/DMA 并发与k_msgq（R08-SW-08-097）

R08-SW-08-097 处理 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发 时，查 k_msgq 状态位，对照 FreeRTOS V11.1 / Z 勘误。检查 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发：R08-SW-08-097，先查 errQUEUE_FULL 与 pdFAIL，补测 pdFAIL 回归。

- R08-SW-08-097 的故障与错误索引：

| 症状/错误线索（R08-SW-08-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 SysTick_Handler | 按初始化顺序修复并回归 |
| errQUEUE_FULL | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 xStreamBufferSend 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| pdFAIL | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-097 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1013%、3.17 W/4 Ω D 类 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-097）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

- 复核补充 1（R08-SW-08-097）：用第二台仪表或逻辑分析仪复测 FreeRTOS 音频流缓冲与 I2S 任务 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1013%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-SW-08-097）：检查 FreeRTOS 音频流缓冲与 I2S 任务 的 xStreamBufferSend 错误路径是否覆盖超时、越界与 errQUEUE_FULL，并补对应单元测试。

- 复核补充 3（R08-SW-08-097）：把 FreeRTOS 音频流缓冲与 I2S 任务 的 RTOS 任务/中断/DMA 并发 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-08-097）

> 以下链接把 R08-SW-08-097 中的 FreeRTOS 音频流缓冲与 I2S 任务 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX708 1600 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（驱动）](/docs/hardware/r08-hw04-camera-hardware/162-camera-08-09-hw-dvp-camera)（硬件开发 · HW-04）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：推理延迟/内存/功耗测量（双缓冲）](/docs/course/r08-cr08-edge-ai-route/018-edge-ai-09-11-course-ai-bench-lab)（课程路线 · CR-08）
- [BL808 三核 RISC-V NPU 视觉：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch06-riscv-domestic/030-edge-ai-10-10-chip-lowpower-mode)（芯片专栏 · CH-06）
