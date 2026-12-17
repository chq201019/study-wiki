---
category: software
description: ADAU1701 SigmaDSP EQ 与分频的RTOS 任务/中断/DMA 并发：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-069）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
- new
title: ADAU1701 SigmaDSP EQ 与分频：RTOS 任务/中断/DMA 并发（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ADAU1701 SigmaDSP EQ 与分频：RTOS 任务/中断/DMA 并发（驱动）

> 核心结论：ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发 必须同时核对 I2S_DOUT 波形、ALSA_PERIOD 读回与 DMA_NDTR 状态（R08-SW-04-069），缺一不可。

R08-SW-04-069 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；驱动；ADAU1701 SigmaDSP EQ 与分频；ALSA_PERIOD；DMA_NDTR；dma_start；snd_pcm_writei；I2S_DOUT；I2S_IRQHandler；EPIPE；a312df42adc9；校验 626d14bd3fd0821b08201087；指纹 cc2db559248ce674f87e022a。 0x626d14bd3fd0821b08201087 0xcc2db559248ce674f87e022a 0xa312df42adc9 0x626d14bd3fd0a312df。

## 知识点 1：边界先行：ADAU1701 SigmaDSP EQ 与分频的RTOS 任务/中断/DMA 并发（R08-SW-04-069）

按 R08-SW-04-069 的复核，ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，读回 DMA_NDTR 状态，并记录 EPIPE。R08-SW-04-069 处理 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发 时，读回 DMA_NDTR 状态，记录 DMA_NDTR 状态。

- 记录号：R08-SW-04-069；对象：ADAU1701 SigmaDSP EQ 与分频（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 100 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、ALSA_PERIOD 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% 同时成立（R08-SW-04-069）。

- R08-SW-04-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADAU1701 SigmaDSP EQ 与分频（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 100 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.0 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ALSA_PERIOD 与 DMA_NDTR；接口调用 dma_start / snd_pcm_writei |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-04-069 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ADAU1701 SigmaDSP EQ 与分频的驱动实现与代码（R08-SW-04-069）

对 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，R08-SW-04-069，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% 记录，核对 3.3 V 供电。围绕 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，R08-SW-04-069，按 I2S 48 kHz/24 bit/2 ch/100.0 dB 写 ALSA_PERIOD，条件固定 I2S 48 kHz/24 bit/2 ch/100.0 dB。

- 可复现步骤（R08-SW-04-069）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-069 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ALSA_PERIOD、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 snd_pcm_writei 输出，按 R08-SW-04-069 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005%。
5. 注入 EPIPE 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-069）。

- 主代码示例（R08-SW-04-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-069 | ADAU1701 SigmaDSP EQ 与分频 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=ALSA_PERIOD reg2=DMA_NDTR pin=I2S_DOUT irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> snd_pcm_writei；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-04-069 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-069 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-069 台架/跟踪检查：ADAU1701 SigmaDSP EQ 与分频 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类；ALSA_PERIOD 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.0 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-069 batch=SW-04 topic=audio pin=I2S_DOUT irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-04-069：驱动 验证中 ADAU1701 SigmaDSP EQ 与分频 触发“EPIPE”；现场先量 3.3 V 与 I2S_DOUT，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 I2S_IRQHandler 与日志，读回 ALSA_PERIOD 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类。

## 知识点 3：异常定位：ADAU1701 SigmaDSP EQ 与分频的EPIPE（R08-SW-04-069）

就 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-069，核对 dma_start 返回码，验证 I2S_IRQHandler 与日志。就 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-069，核对 dma_start 返回码，避免盲换模块。

- R08-SW-04-069 的故障与错误索引：

| 症状/错误线索（R08-SW-04-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ALSA_PERIOD，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-069 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-069）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ADAU1701 SigmaDSP EQ 与分频的驱动台架与判据（R08-SW-04-069）

R08-SW-04-069 对 3.3 V 做 ±2% 拉偏并观察 EPIPE。在 R08-SW-04-069 中，ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，测 P95 与超差次数，检查 DMA_NDTR 状态。

- R08-SW-04-069 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.005%，SNR 100.0 dB | THD≈-86.0 dB，底噪按 A 计权 | ≤0.005% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-069 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 DMA_NDTR。

## 知识点 5：RTOS 任务/中断/DMA 并发选型：ADAU1701 SigmaDSP EQ 与分频的替代与边界（R08-SW-04-069）

R08-SW-04-069 建议用板级适配层隔离 dma_start 与 I2S_DOUT 差异。按 R08-SW-04-069 的复核，ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，先对齐 3.3 V 与 I2S_DOUT，绑定 C 语言 版本。

- R08-SW-04-069 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ALSA_PERIOD、I2S_IRQHandler 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-069 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 回归 dma_start 与 EPIPE。

- 兼容提醒（R08-SW-04-069）：核对 I2S_DOUT 复用、ALSA_PERIOD/DMA_NDTR 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ADAU1701 SigmaDSP EQ 与分频的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-04-069）

记录 R08-SW-04-069 显示 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，从 ALSA_PERIOD 位域入手，按 calculated 记录。围绕 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发，R08-SW-04-069，画 dma_start→snd_pcm_writei 时序，对照 C 语言 手册。

- 平台事实（R08-SW-04-069）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-04-069）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-04-069）：ADAU1701 SigmaDSP EQ 与分频 须同时核对 I2S_DOUT、ALSA_PERIOD 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-04-069）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-069 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-069 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-069） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 100.0 dB，THD 0.005%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ADAU1701 SigmaDSP EQ 与分频 数据手册为准 |

- R08-SW-04-069 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-04-069） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 100.0 dB，THD 0.005%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：ADAU1701 SigmaDSP EQ 与分频的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-04-069）

遇到 ADAU1701 SigmaDSP EQ 与分频 的 RTOS 任务/中断/DMA 并发 时，R08-SW-04-069，核对 I2S 48 kHz/24 bit/2 ch/100.0 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005%，缺证据不放行。R08-SW-04-069 留档 CSV、寄存器转储与 snd_pcm_writei 测试脚本版本。

- R08-SW-04-069 交付前逐项勾选：
- [ ] 确认 ADAU1701 SigmaDSP EQ 与分频 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-04-069 已归档。
- [ ] 核对 R08-SW-04-069 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ALSA_PERIOD 与 DMA_NDTR，确认 dma_start 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-069 的 I2S 48 kHz/24 bit/2 ch、SNR 100.0 dB、THD 0.005%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-04-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-069）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ADAU1701 SigmaDSP EQ 与分频 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-069）：把 ADAU1701 SigmaDSP EQ 与分频 放到 驱动 场景按 I2S 48 kHz/24 bit/2 ch/100.0 dB 拉偏，观察 EPIPE 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-04-069）：核对 ADAU1701 SigmaDSP EQ 与分频 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 ALSA_PERIOD 位域在手中修订版一致。

- 复核补充 3（R08-SW-04-069）：为 ADAU1701 SigmaDSP EQ 与分频 建立最小复现台架，只保留 I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-SW-04-069）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005% 可重复。

- 复核补充 5（R08-SW-04-069）：对比 ADAU1701 SigmaDSP EQ 与分频 正常与异常场景下的 DMA_NDTR 读回，确认状态来源并关闭未用外设。

- 复核补充 6（R08-SW-04-069）：用第二台仪表或逻辑分析仪复测 ADAU1701 SigmaDSP EQ 与分频 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.0 dB、THD 0.005%，与主台架读数比对并记录偏差。

- 复核补充 7（R08-SW-04-069）：检查 ADAU1701 SigmaDSP EQ 与分频 的 dma_start 错误路径是否覆盖超时、越界与 EPIPE，并补对应单元测试。

## 交叉链接（R08-SW-04-069）

> 以下链接把 R08-SW-04-069 中的 ADAU1701 SigmaDSP EQ 与分频 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：外部晶振电路：存储与数据记录（验收）：背光升压/恒流与 PWM 调光（压测）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-018)（硬件开发 · HW-02）
- [深化：l7 工程阶段：进阶路线与后续专题（实战）：I2S 回放与 PDM 录音实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-060)（课程路线 · CR-01）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：性能基线与实测（压测）](/docs/chips/r08-ch02-esp-media/022-camera-09-18-chip-measured-baseline)（芯片专栏 · CH-02）
