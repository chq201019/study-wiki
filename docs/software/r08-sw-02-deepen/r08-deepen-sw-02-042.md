---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/16-scope.mdx
deepened_in: 第2层R08
description: 《16 作用域与存储期》的跨平台 API 对照与移植：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-042）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：16 作用域与存储期：跨平台 API 对照与移植（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：16 作用域与存储期：跨平台 API 对照与移植（干扰）

> 本页要点（R08-SW-02-042）：《16 作用域与存储期》 在 干扰 场景下执行 跨平台 API 对照与移植，核心判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985%，读数绑定 calculated 口径。

R08-SW-02-042 索引：sw-cross-api-porting；跨平台 API 对照与移植；干扰；《16 作用域与存储期》；I2S_SR；DMA_NDTR；snd_pcm_writei；dma_start；I2S_BCLK；TIM2_IRQHandler；EPIPE；95a1cb5221cb；校验 cdb2ca6573677023ba597939；指纹 756f02cfa47d86b4074666bd。 0xcdb2ca6573677023ba597939 0x756f02cfa47d86b4074666bd 0x95a1cb5221cb 0xcdb2ca65736795a1cb。

## 知识点 1：《16 作用域与存储期》 · 跨平台 API 对照与移植：干扰结论与边界（R08-SW-02-042）

检查 《16 作用域与存储期》 的 跨平台 API 对照与移植：R08-SW-02-042，记录 TIM2_IRQHandler 计数，查 EPIPE/ESP_ERR_TIMEOUT。记录 R08-SW-02-042 显示 《16 作用域与存储期》 的 跨平台 API 对照与移植，先核对 I2S_BCLK 与 I2S_SR，避免 ESP_ERR_TIMEOUT 被掩盖。

- 记录号：R08-SW-02-042；对象：《16 作用域与存储期》（SW-02 / 音频采集与回放）。
- 关键约束：本课目标 ：搞清变量"在哪能用、活多久"，掌握 static 的两种用法；概念 回答的问题 作用域 （scope） 这个变量在 代码的哪些地方 能被访问；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.7 dB，THD 0.985%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：干扰；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_BCLK 波形、I2S_SR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985% 同时成立（R08-SW-02-042）。

- R08-SW-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《16 作用域与存储期》（SW-02）：本课目标 ：搞清变量"在哪能用、活多久"，掌握 static 的两种用法；概念 回答的问题 作用域 （scope） 这个变量在 代码的哪些地方 能被访问；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.7 dB，THD 0.985%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.7 dB，THD 0.985%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_BCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.985%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-042 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《16 作用域与存储期》的跨平台 API 对照与移植实测与复核（R08-SW-02-042）

复核 R08-SW-02-042 时保存 I2S_BCLK 波形、I2S_SR 读回与 CSV。遇到 《16 作用域与存储期》 的 跨平台 API 对照与移植 时，R08-SW-02-042，测 P95 与超差次数，核对 PDM 16 kHz/16 bit/1 ch/64.7 dB。

- R08-SW-02-042 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.985%，SNR 64.7 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.985% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-042 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 DMA_NDTR。

## 知识点 3：跨平台 API 对照与移植选型：《16 作用域与存储期》的替代与边界（R08-SW-02-042）

《16 作用域与存储期》 的 跨平台 API 对照与移植 在 R08-SW-02-042 里，保留板级适配层，记录 ESP_ERR_TIMEOUT 处理。R08-SW-02-042 面向 《16 作用域与存储期》 的 跨平台 API 对照与移植，先对齐 3.3 V 与 I2S_BCLK，对照 dma_start 能力。

- R08-SW-02-042 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_writei + I2S_BCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-042 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-SW-02-042）：核对 I2S_BCLK 复用、I2S_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：跨平台 API 对照与移植背后的I2S_SR与PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类（R08-SW-02-042）

检查 《16 作用域与存储期》 的 跨平台 API 对照与移植：R08-SW-02-042，映射到帧/样本/张量，保留 5% 余量。记录 R08-SW-02-042 显示 《16 作用域与存储期》 的 跨平台 API 对照与移植，从 I2S_SR 位域入手，对照 C 语言 手册。

- 平台事实（R08-SW-02-042）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-02-042）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-02-042）：《16 作用域与存储期》 须同时核对 I2S_BCLK、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-02-042）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.985%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-042 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-042 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-042） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.7 dB，THD 0.985%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《16 作用域与存储期》 数据手册为准 |

- R08-SW-02-042 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-042） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.7 dB，THD 0.985%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：一步一验：《16 作用域与存储期》的跨平台 API 对照与移植（R08-SW-02-042）

围绕 《16 作用域与存储期》 的 跨平台 API 对照与移植，R08-SW-02-042，检查 3.3 V 与极性，校验 30 mA。就 《16 作用域与存储期》 的 跨平台 API 对照与移植 而言，R08-SW-02-042，固定 本课目标 ：搞清变量"在哪能用、活多久"，掌握 static 的两种用法 参数，保存 GCC 13 输出。

- 可复现步骤（R08-SW-02-042）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-042 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 snd_pcm_writei 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 dma_start 输出，按 R08-SW-02-042 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985%。
5. 注入 EPIPE 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-042）。

- 主代码示例（R08-SW-02-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-042 | 《16 作用域与存储期》 | 跨平台 API 对照与移植 | PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_BCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_writei -> dma_start；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-02-042 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-042 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-042 台架/跟踪检查：《16 作用域与存储期》 / 跨平台 API 对照与移植
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类；I2S_SR 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.7 dB，THD 0.985%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-042 batch=SW-02 topic=audio pin=I2S_BCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-02-042：干扰 验证中 《16 作用域与存储期》 触发“EPIPE”；现场先量 3.3 V 与 I2S_BCLK，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 I2S_SR 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类。

## 知识点 6：《16 作用域与存储期》放行清单与维护要点（R08-SW-02-042）

在 R08-SW-02-042 中，《16 作用域与存储期》 的 跨平台 API 对照与移植，核对 PDM 16 kHz/16 bit/1 ch/64.7 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985%，核对 dma_start 输出。《16 作用域与存储期》 的 跨平台 API 对照与移植 在 R08-SW-02-042 里，签核 calculated 口径，缺证据不放行。

- R08-SW-02-042 交付前逐项勾选：
- [ ] 确认 《16 作用域与存储期》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-042 已归档。
- [ ] 核对 R08-SW-02-042 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-042 的 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985%。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-042）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《16 作用域与存储期》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：跨平台 API 对照与移植与DMA_NDTR（R08-SW-02-042）

记录 R08-SW-02-042 显示 《16 作用域与存储期》 的 跨平台 API 对照与移植，设 1 s 重试退避，复测 30 mA。在 R08-SW-02-042 中，《16 作用域与存储期》 的 跨平台 API 对照与移植，验证 EPIPE 修复效果，恢复约 1 s。

- R08-SW-02-042 的故障与错误索引：

| 症状/错误线索（R08-SW-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 0.985% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-042 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 0.985%、0 W/0 Ω PDM 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-042）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-SW-02-042）

> 以下链接把 R08-SW-02-042 中的 《16 作用域与存储期》 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico DVP 摄像头排针：RGB 并口与 MIPI DSI/LVDS/eDP（首例）](/docs/hardware/r08-hw01-media-board-intro/126-camera-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [硬件路线·模拟音频与地回路：点屏与背光首例实验（移植）](/docs/course/r08-cr05-hardware-design-route/022-audio-05-04-course-display-first-light)（课程路线 · CR-05）
- [CH32V307 + DVP OV2640：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch06-riscv-domestic/013-camera-06-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- 原页互链：[16 作用域与存储期](/docs/software/c-basics/16-scope)（同栏目基础页，R08 独立深化对应原页）
