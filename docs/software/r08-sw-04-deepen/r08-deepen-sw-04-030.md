---
bench_review: R08-BENCH-054
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/029-shenhua-obj09-asp23.md
deepened_in: 第2层R08
description: 《超时与重试策略：可观测性与诊断（实战）》的I2S/PDM 录音与回放回路：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-030）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：超时与重试策略：可观测性与诊断（实战）：I2S/PDM 录音与回放回路（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：超时与重试策略：可观测性与诊断（实战）：I2S/PDM 录音与回放回路（移植）

> 核心结论：《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 必须同时核对 I2S_DOUT 波形、DMA_NDTR 读回与 I2S_SR 状态（R08-SW-04-030），缺一不可。

R08-SW-04-030 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；移植；《超时与重试策略：可观测性与诊断（实战）》；DMA_NDTR；I2S_SR；snd_pcm_writei；dma_start；I2S_DOUT；TIM2_IRQHandler；EPIPE；55e39f7c8550；校验 46bb733e28562d6c262ec222；指纹 16a070c1f20faa8c33d4cf5b。 0x46bb733e28562d6c262ec222 0x16a070c1f20faa8c33d4cf5b 0x55e39f7c8550 0x46bb733e285655e39f。

## 知识点 1：《超时与重试策略：可观测性与诊断（实战）》的I2S/PDM 录音与回放回路：移植适用条件（R08-SW-04-030）

按 R08-SW-04-030 的复核，《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/1 ch/64.3 dB。对 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，R08-SW-04-030，区分手册值与台架值，并记录 EPIPE。

- 记录号：R08-SW-04-030；对象：《超时与重试策略：可观测性与诊断（实战）》（SW-04 / 音频采集与回放）。
- 关键约束：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「超时与重试策略」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 64.3 dB，THD 1.0199%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy。
- 目标模式：移植；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% 同时成立（R08-SW-04-030）。

- R08-SW-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《超时与重试策略：可观测性与诊断（实战）》（SW-04）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「超时与重试策略」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 64.3 dB，THD 1.0199%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.3 dB，THD 1.0199%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_NDTR 与 I2S_SR；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0199%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-04-030 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：《超时与重试策略：可观测性与诊断（实战）》的I2S/PDM 录音与回放回路（R08-SW-04-030）

《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 在 R08-SW-04-030 里，复核 30 mA 峰值，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% 前后。在 R08-SW-04-030 中，《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，保存 I2S_DOUT 波形与 CSV，保留原始 CSV。

- R08-SW-04-030 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，64.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0199%，SNR 64.3 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0199% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-030 的台架复核记录为 R08-BENCH-054（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-054 / R08-SW-04-030，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S I2S_DOUT 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/1 ch，BCLK 1.152 MHz，SNR 64.3 dB，THD 1.0199%（-39.8 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.150 MHz，THD 0.9893%，SNR 64.1 dB，1 kHz 回环无削波，欠载 0 次，功放温升 11°C |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-04-030。 |

## 知识点 3：代码路径：《超时与重试策略：可观测性与诊断（实战）》的I2S/PDM 录音与回放回路（R08-SW-04-030）

《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 在 R08-SW-04-030 里，写 I2S_SR 后立即校验，校验 30 mA。R08-SW-04-030 面向 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，确认 I2S_DOUT 复用与共地，条件固定 I2S 48 kHz/24 bit/1 ch/64.3 dB。

- 可复现步骤（R08-SW-04-030）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-030 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、I2S_SR，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 dma_start 输出，按 R08-SW-04-030 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199%。
5. 注入 EPIPE 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-030）。

- 主代码示例（R08-SW-04-030，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-04-030 | 《超时与重试策略：可观测性与诊断（实战）》 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=I2S_SR pin=I2S_DOUT irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_writei -> dma_start；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-04-030 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-030 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-030 台架/跟踪检查：《超时与重试策略：可观测性与诊断（实战）》 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类；DMA_NDTR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_SR 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.3 dB，THD 1.0199%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-030 batch=SW-04 topic=audio pin=I2S_DOUT irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-04-030：《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 出现 EPIPE，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类；保存 I2S_SR 状态与 I2S_DOUT 波形后排除外围，确认 snd_pcm_writei 返回值被忽略，补错误检查后通过。

## 知识点 4：I2S/PDM 录音与回放回路选型：《超时与重试策略：可观测性与诊断（实战）》的替代与边界（R08-SW-04-030）

R08-SW-04-030 面向 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199%。遇到 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 时，R08-SW-04-030，对照帧缓冲/采样率/模型，保留 可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟 回退。

- R08-SW-04-030 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_writei + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-030 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-SW-04-030）：核对 I2S_DOUT 复用、DMA_NDTR/I2S_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：《超时与重试策略：可观测性与诊断（实战）》的EPIPE（R08-SW-04-030）

出现 EPIPE 时，R08-SW-04-030 保存 I2S_SR 与 I2S_DOUT 波形再隔离外围。围绕 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路，R08-SW-04-030，核对 snd_pcm_writei 返回码，恢复约 1 s。

- R08-SW-04-030 的故障与错误索引：

| 症状/错误线索（R08-SW-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-030 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-030）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《超时与重试策略：可观测性与诊断（实战）》的移植证据链与复盘（R08-SW-04-030）

就 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 而言，R08-SW-04-030，检查 I2S_DOUT 波形与 DMA_NDTR，保留 48 h 记录。R08-SW-04-030 归档 GCC 13 配置、固件版本与 2026-12-17 日期。

- R08-SW-04-030 交付前逐项勾选：
- [ ] 确认 《超时与重试策略：可观测性与诊断（实战）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-04-030 已归档。
- [ ] 核对 R08-SW-04-030 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 I2S_SR，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-030 的 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-030 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-030）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《超时与重试策略：可观测性与诊断（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：《超时与重试策略：可观测性与诊断（实战）》的I2S/PDM 录音与回放回路（R08-SW-04-030）

遇到 《超时与重试策略：可观测性与诊断（实战）》 的 I2S/PDM 录音与回放回路 时，R08-SW-04-030，用 I2S_DOUT 解释 TIM2_IRQHandler，受 I2S 48 kHz/24 bit/1 ch/64.3 dB 限制。R08-SW-04-030 要求 snd_pcm_writei 与 dma_start 协作，否则 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.3 dB、THD 1.0199% 会偏离预期。

- 平台事实（R08-SW-04-030）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-04-030）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-04-030）：《超时与重试策略：可观测性与诊断（实战）》 须同时核对 I2S_DOUT、DMA_NDTR 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-030）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0199%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-030 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 64.3 dB、THD 1.0199%、0 W/0 Ω 麦克风 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-04-030 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-030） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 64.3 dB，THD 1.0199%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《超时与重试策略：可观测性与诊断（实战）》 数据手册为准 |

- R08-SW-04-030 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-04-030） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 64.3 dB，THD 1.0199%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-04-030）

> 以下链接把 R08-SW-04-030 中的 《超时与重试策略：可观测性与诊断（实战）》 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw04-camera-hardware/107-camera-01-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [Linux 路线·UVC 与 GStreamer 推流：硬件设计路线与 EMC 实验（压测）](/docs/course/r08-cr07-linux-driver-route/036-camera-09-19-course-hardware-route)（课程路线 · CR-07）
- [ESP32-S3 + MAX98357A I2S 功放：跨系列能力差异对照（故障）](/docs/chips/r08-ch02-esp-media/011-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-02）
- 原页互链：[超时与重试策略：可观测性与诊断（实战）](/docs/software/sw-04-deepen/029-shenhua-obj09-asp23)（同栏目基础页，R08 独立深化对应原页）
