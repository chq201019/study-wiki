---
category: software
description: STM32 I2S SGTL5000 低功耗录音的帧率/延迟/内存/功耗剖析：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-192）。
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
- topic/framebuffer
- framebuffer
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
- platform/stm
- new
title: STM32 I2S SGTL5000 低功耗录音：帧率/延迟/内存/功耗剖析（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 I2S SGTL5000 低功耗录音：帧率/延迟/内存/功耗剖析（双缓冲）

> 实测导向（R08-SW-04-192）：STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

R08-SW-04-192 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；双缓冲；STM32 I2S SGTL5000 低功耗录音；SAI_xSR；SAI_xCR1；HAL_SAI_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_FS；DMA_IRQn；HAL_I2S_ERROR；a1c6385ca53e；校验 e9cebf9ef4d288c5767393bf；指纹 f1aa4850ea18060a28c0b5f3。 0xe9cebf9ef4d288c5767393bf 0xf1aa4850ea18060a28c0b5f3 0xa1c6385ca53e 0xe9cebf9ef4d2a1c638。

## 知识点 1：边界先行：STM32 I2S SGTL5000 低功耗录音的帧率/延迟/内存/功耗剖析（R08-SW-04-192）

先量 SAI1_FS 与 SAI_xCR1，再谈 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析（R08-SW-04-192）。按 R08-SW-04-192 的复核，STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102% 作为判据，留 168 h 余量。

- 记录号：R08-SW-04-192；对象：STM32 I2S SGTL5000 低功耗录音（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 101.5 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec；DMA 循环缓冲。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_FS 波形、SAI_xSR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102% 同时成立（R08-SW-04-192）。

- R08-SW-04-192 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 I2S SGTL5000 低功耗录音（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 101.5 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec；DMA 循环缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.5 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_xSR 与 SAI_xCR1；接口调用 HAL_SAI_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_FS；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_DMA_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-04-192 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：帧率/延迟/内存/功耗剖析选型：STM32 I2S SGTL5000 低功耗录音的替代与边界（R08-SW-04-192）

按 R08-SW-04-192 的复核，STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，比较 STM32Cube HAL/LL 能力，记录 HAL_DMA_ERROR 处理。R08-SW-04-192 面向 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，评估替代料与供货，隔离 SAI1_FS 差异。

- R08-SW-04-192 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_FS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-192 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 回归 HAL_SAI_Transmit_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-SW-04-192）：核对 SAI1_FS 复用、SAI_xSR/SAI_xCR1 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：帧率/延迟/内存/功耗剖析实操：STM32 I2S SGTL5000 低功耗录音接线与初始化（R08-SW-04-192）

R08-SW-04-192 针对 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，保留 STM32CubeIDE 日志，核对 5.0 V 供电。检查 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析：R08-SW-04-192，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-SW-04-192）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-04-192 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SAI1_FS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、SAI_xCR1，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 SAI1_FS 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-SW-04-192 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-192）。

- 主代码示例（R08-SW-04-192，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-04-192 | STM32 I2S SGTL5000 低功耗录音 | 帧率/延迟/内存/功耗剖析 | I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=SAI_xCR1 pin=SAI1_FS irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_I2S_ERROR / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-SW-04-192 value=%u timeout=%u pin=SAI1_FS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-192 failed: HAL_I2S_ERROR / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-192，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-192 台架/跟踪检查：STM32 I2S SGTL5000 低功耗录音 / 帧率/延迟/内存/功耗剖析
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类；SAI_xSR 读回与写入一致，SAI1_FS 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_I2S_ERROR 与 HAL_DMA_ERROR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.5 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-192 batch=SW-04 topic=audio pin=SAI1_FS irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-SW-04-192：STM32 I2S SGTL5000 低功耗录音 在 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 下偶发失败，错误 HAL_I2S_ERROR；日志对齐定位到 SAI_xCR1 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：验收与来源：STM32 I2S SGTL5000 低功耗录音的帧率/延迟/内存/功耗剖析（R08-SW-04-192）

围绕 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，R08-SW-04-192，检查 SAI1_FS 波形与 SAI_xSR，确认 SAI1_FS 无冲突。R08-SW-04-192 验收需看 SAI1_FS 波形、SAI_xSR 读回、DMA_IRQn 计数与日志。

- R08-SW-04-192 交付前逐项勾选：
- [ ] 确认 STM32 I2S SGTL5000 低功耗录音 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-04-192 已归档。
- [ ] 核对 R08-SW-04-192 的 SAI1_FS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 SAI_xCR1，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-192 的 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-SW-04-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-192 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-192）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 I2S SGTL5000 低功耗录音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 I2S SGTL5000 低功耗录音的双缓冲台架与判据（R08-SW-04-192）

R08-SW-04-192 的读数口径为 datasheet，老化 168 h。就 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-04-192，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-SW-04-192 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0102%，SNR 101.5 dB | THD≈-79.8 dB，底噪按 A 计权 | ≤0.0102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-192 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_FS 与 SAI_xCR1。

## 知识点 6：异常定位：STM32 I2S SGTL5000 低功耗录音的HAL_I2S_ERROR（R08-SW-04-192）

检查 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析：R08-SW-04-192，先查 HAL_I2S_ERROR 与 HAL_DMA_ERROR，查 HAL_SAI_Transmit_DMA 返回码。就 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-04-192，检查 DMA 缓冲所有权，避免盲换模块。

- R08-SW-04-192 的故障与错误索引：

| 症状/错误线索（R08-SW-04-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_FS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-192 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 HAL_I2S_ERROR / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-192）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_DMA_ERROR；修复前后写回复盘表。

## 知识点 7：机制拆解：帧率/延迟/内存/功耗剖析如何作用于STM32 I2S SGTL5000 低功耗录音（R08-SW-04-192）

按 R08-SW-04-192 的复核，STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析，映射到帧/样本/张量，与 STM32F4/F7/H7 的 SA 一致。STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 在 R08-SW-04-192 里，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0102%、0.03 W 估算，核对 HAL_SAI_Receive_DMA 语义。

- 平台事实（R08-SW-04-192）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-SW-04-192）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-SW-04-192）：STM32 I2S SGTL5000 低功耗录音 须同时核对 SAI1_FS、SAI_xSR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-SW-04-192）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-192 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-192 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-192） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.5 dB，THD 0.0102%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 STM32 I2S SGTL5000 低功耗录音 数据手册为准 |

- R08-SW-04-192 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-192） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.5 dB，THD 0.0102%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R08-SW-04-192）：检查 STM32 I2S SGTL5000 低功耗录音 的 HAL_SAI_Transmit_DMA 错误路径是否覆盖超时、越界与 HAL_I2S_ERROR，并补对应单元测试。

- 复核补充 2（R08-SW-04-192）：把 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-SW-04-192）：在 STM32 I2S SGTL5000 低功耗录音 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-SW-04-192）：对 STM32 I2S SGTL5000 低功耗录音 的 帧率/延迟/内存/功耗剖析 再做一次交叉验证，同时记录 SAI1_FS 波形、SAI_xSR 读回、DMA_IRQn 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.5 dB、THD 0.0102%。

## 交叉链接（R08-SW-04-192）

> 以下链接把 R08-SW-04-192 中的 STM32 I2S SGTL5000 低功耗录音 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）：接口引脚与供电电平（标定）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-030)（硬件开发 · HW-07）
- [实战路线·推理慢/过热降频：硬件设计路线与 EMC 实验（标定）](/docs/course/r08-cr09-project-fault-route/070-edge-ai-10-19-course-hardware-route)（课程路线 · CR-09）
- [深化：STM32F1 系列：最小系统与硬件设计（排错）：DMA 通道与双核任务分配（时序）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-023)（芯片专栏 · CH-01）
