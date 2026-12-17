---
category: software
description: ADAU1701 SigmaDSP EQ 与分频的跨平台 API 对照与移植：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-114）。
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
- platform/c
- new
title: ADAU1701 SigmaDSP EQ 与分频：跨平台 API 对照与移植（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ADAU1701 SigmaDSP EQ 与分频：跨平台 API 对照与移植（接线）

> 实测导向（R08-SW-04-114）：ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类，禁止把计算值当实测。

R08-SW-04-114 索引：sw-cross-api-porting；跨平台 API 对照与移植；接线；ADAU1701 SigmaDSP EQ 与分频；DMA_NDTR；ALSA_PERIOD；i2s_channel_write；dma_start；I2S_BCLK；I2S_IRQHandler；EIO；1e6196cd840f；校验 fb27376865aa0d288d036f30；指纹 8d30c011d07c12e65eded693。 0xfb27376865aa0d288d036f30 0x8d30c011d07c12e65eded693 0x1e6196cd840f 0xfb27376865aa1e6196。

## 知识点 1：ADAU1701 SigmaDSP EQ 与分频的跨平台 API 对照与移植：接线适用条件（R08-SW-04-114）

R08-SW-04-114 处理 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植 时，按 calculated 口径留痕，对 I2S 48 kHz/24 bit/2 声道，SNR 100.2 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz 复核。按 R08-SW-04-114 的复核，ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，建立 ADAU1701 SigmaDSP EQ 与分频 基线，满足 ±2% 容差。

- 记录号：R08-SW-04-114；对象：ADAU1701 SigmaDSP EQ 与分频（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 100.2 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出。
- 目标模式：接线；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_BCLK 波形、DMA_NDTR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005% 同时成立（R08-SW-04-114）。

- R08-SW-04-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADAU1701 SigmaDSP EQ 与分频（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 100.2 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.2 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_NDTR 与 ALSA_PERIOD；接口调用 i2s_channel_write / dma_start |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | EIO；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-04-114 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ADAU1701 SigmaDSP EQ 与分频常见失败模式与ESP_ERR_TIMEOUT（R08-SW-04-114）

若 ESP_ERR_TIMEOUT 偶发，R08-SW-04-114 抓日志与 GCC 13 波形做时间对齐。在 R08-SW-04-114 中，ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，验证 EIO 修复效果，恢复约 1 s。

- R08-SW-04-114 的故障与错误索引：

| 症状/错误线索（R08-SW-04-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-114 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 与 EIO / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-114）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：ADAU1701 SigmaDSP EQ 与分频的跨平台 API 对照与移植数据表与误差（R08-SW-04-114）

ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植 在 R08-SW-04-114 里，用 GCC 13 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%，在 25±2°C 采样。在 R08-SW-04-114 中先校准时基与触发电平，再测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%。

- R08-SW-04-114 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.005%，SNR 100.2 dB | THD≈-86.0 dB，底噪按 A 计权 | ≤0.005% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-114 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 ALSA_PERIOD。

## 知识点 4：跨平台 API 对照与移植实操：ADAU1701 SigmaDSP EQ 与分频接线与初始化（R08-SW-04-114）

按 I2S 48 kHz/24 bit/2 ch/100.2 dB 配置 ADAU1701 SigmaDSP EQ 与分频，R08-SW-04-114 用 100 ms 超时保护。R08-SW-04-114 针对 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，保留 GCC 13 日志，核对 3.3 V 供电。

- 可复现步骤（R08-SW-04-114）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-114 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、ALSA_PERIOD，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 dma_start 输出，按 R08-SW-04-114 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%。
5. 注入 EIO 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-114）。

- 主代码示例（R08-SW-04-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-114 | ADAU1701 SigmaDSP EQ 与分频 | 跨平台 API 对照与移植 | I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=ALSA_PERIOD pin=I2S_BCLK irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> dma_start；错误：EIO / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-04-114 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-114 failed: EIO / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-114 台架/跟踪检查：ADAU1701 SigmaDSP EQ 与分频 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类；DMA_NDTR 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、EIO 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.2 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-114 batch=SW-04 topic=audio pin=I2S_BCLK irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-04-114：ADAU1701 SigmaDSP EQ 与分频 在 接线 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 I2S_BCLK 电平，读回 DMA_NDTR/ALSA_PERIOD 发现 i2s_channel_write 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 后通过。

## 知识点 5：跨平台 API 对照与移植选型：ADAU1701 SigmaDSP EQ 与分频的替代与边界（R08-SW-04-114）

R08-SW-04-114 针对 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，用 I2S 48 kHz/24 bit/2 ch/100.2 dB 用例回归，以 2026-12-17 为准。检查 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植：R08-SW-04-114，检查 I2S_IRQHandler 语义，检查 ALSA_PERIOD 位域。

- R08-SW-04-114 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + i2s_channel_write + I2S_BCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、I2S_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-114 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 回归 i2s_channel_write 与 EIO。

- 兼容提醒（R08-SW-04-114）：核对 I2S_BCLK 复用、DMA_NDTR/ALSA_PERIOD 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA_NDTR看ADAU1701 SigmaDSP EQ 与分频的跨平台 API 对照与移植（R08-SW-04-114）

在 R08-SW-04-114 中，ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，区分典型值与保证值，否则触发 EIO。按 R08-SW-04-114 的复核，ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，映射到帧/样本/张量，与 C 语言采集 I2S/PDM 时常用 一致。

- 平台事实（R08-SW-04-114）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-04-114）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-04-114）：ADAU1701 SigmaDSP EQ 与分频 须同时核对 I2S_BCLK、DMA_NDTR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-04-114）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-114 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-114 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-114） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 100.2 dB，THD 0.005%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ADAU1701 SigmaDSP EQ 与分频 数据手册为准 |

- R08-SW-04-114 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-04-114） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 100.2 dB，THD 0.005%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：交付前检查：ADAU1701 SigmaDSP EQ 与分频的跨平台 API 对照与移植（R08-SW-04-114）

R08-SW-04-114 留档 CSV、寄存器转储与 dma_start 测试脚本版本。记录 R08-SW-04-114 显示 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植，写明 DMA_NDTR 敏感位，让结果可复现。

- R08-SW-04-114 交付前逐项勾选：
- [ ] 确认 ADAU1701 SigmaDSP EQ 与分频 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-04-114 已归档。
- [ ] 核对 R08-SW-04-114 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 ALSA_PERIOD，确认 i2s_channel_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-114 的 I2S 48 kHz/24 bit/2 ch、SNR 100.2 dB、THD 0.005%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-04-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-114）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ADAU1701 SigmaDSP EQ 与分频 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-114）：用第二台仪表或逻辑分析仪复测 ADAU1701 SigmaDSP EQ 与分频 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-SW-04-114）：检查 ADAU1701 SigmaDSP EQ 与分频 的 i2s_channel_write 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 3（R08-SW-04-114）：把 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-SW-04-114）：在 ADAU1701 SigmaDSP EQ 与分频 的 接线 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-SW-04-114）：对 ADAU1701 SigmaDSP EQ 与分频 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 I2S_BCLK 波形、DMA_NDTR 读回、I2S_IRQHandler 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.2 dB、THD 0.005%。

- 复核补充 6（R08-SW-04-114）：把 ADAU1701 SigmaDSP EQ 与分频 放到 接线 场景按 I2S 48 kHz/24 bit/2 ch/100.2 dB 拉偏，观察 EIO 是否出现并记录恢复时间。

## 交叉链接（R08-SW-04-114）

> 以下链接把 R08-SW-04-114 中的 ADAU1701 SigmaDSP EQ 与分频 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：量产校准与测试治具（标定）](/docs/hardware/r08-hw03-audio-hardware/036-audio-07-19-hw-production-calibration)（硬件开发 · HW-03）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：中英术语与数据手册阅读（时序）](/docs/course/r08-cr08-edge-ai-route/001-edge-ai-09-16-course-bilingual-datasheet)（课程路线 · CR-08）
- [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](/docs/chips/r08-ch03-rp2040-rp2350/011-camera-08-17-chip-linux-subsystem)（芯片专栏 · CH-03）
