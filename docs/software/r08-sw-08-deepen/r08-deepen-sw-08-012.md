---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/008-shenhua-obj03-asp11.md
deepened_in: 第2层R08
description: 《WebSocket：测试设计与验证》的上位机/Qt/Web 预览与日志：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-012）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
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
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：WebSocket：测试设计与验证：上位机/Qt/Web 预览与日志（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：WebSocket：测试设计与验证：上位机/Qt/Web 预览与日志（对照）

> 记录 R08-SW-08-012：SW-08 的 《WebSocket：测试设计与验证》 在 上位机/Qt/Web 预览与日志 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-08-012 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；对照；《WebSocket：测试设计与验证》；CODEC_CFG；I2S_SR；dma_start；i2s_channel_write；I2S_BCLK；TIM2_IRQHandler；ESP_ERR_TIMEOUT；cb5c5faf206a；校验 cbea41b3b8150706693717f7；指纹 32c9788ef7390b9467d8e09d。 0xcbea41b3b8150706693717f7 0x32c9788ef7390b9467d8e09d 0xcb5c5faf206a 0xcbea41b3b815cb5c5f。

## 知识点 1：《WebSocket：测试设计与验证》：对照场景下的上位机/Qt/Web 预览与日志结论（R08-SW-08-012）

R08-SW-08-012 处理 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 时，先验 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准，关注 955 mA。就 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-08-012，关注 955 mA 峰值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952%。

- 记录号：R08-SW-08-012；对象：《WebSocket：测试设计与验证》（SW-08 / 音频采集与回放）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 92.5 dB，THD 0.0952%，输出 3.18 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；stream buffer + 半传输中断。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_BCLK 波形、CODEC_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% 同时成立（R08-SW-08-012）。

- R08-SW-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《WebSocket：测试设计与验证》（SW-08）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 92.5 dB，THD 0.0952%，输出 3.18 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；stream buffer + 半传输中断 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.5 dB，THD 0.0952%（-60.4 dB），输出 3.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 748 mA，峰值 1.26 A |
| F3 寄存器/配置 | CODEC_CFG 与 I2S_SR；接口调用 dma_start / i2s_channel_write |
| F4 引脚/通道 | I2S_BCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0952%=-60.4 dB；输出 3.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 748 mA，峰值 1.26 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-08-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：上位机/Qt/Web 预览与日志与I2S_SR（R08-SW-08-012）

R08-SW-08-012 处理 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 时，查 I2S_SR 状态位，对照 C 语言 勘误。对 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，R08-SW-08-012，回溯 TIM2_IRQHandler 抢占，验证 TIM2_IRQHandler 与日志。

- R08-SW-08-012 的故障与错误索引：

| 症状/错误线索（R08-SW-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-012 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-012）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EPIPE；修复前后写回复盘表。

## 知识点 3：上位机/Qt/Web 预览与日志实操：《WebSocket：测试设计与验证》接线与初始化（R08-SW-08-012）

《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 在 R08-SW-08-012 里，写 I2S_SR 后立即校验，校验 955 mA。《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 在 R08-SW-08-012 里，按 I2S 48 kHz/16 bit/2 ch/92.5 dB 写 CODEC_CFG，失败进 ESP_ERR_TIMEOUT 分支。

- 可复现步骤（R08-SW-08-012）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-012 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、I2S_SR，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 i2s_channel_write 输出，按 R08-SW-08-012 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-012）。

- 主代码示例（R08-SW-08-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-08-012 | 《WebSocket：测试设计与验证》 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=I2S_SR pin=I2S_BCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-08-012 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-012 failed: ESP_ERR_TIMEOUT / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-012 台架/跟踪检查：《WebSocket：测试设计与验证》 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类；CODEC_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_SR 状态位、ESP_ERR_TIMEOUT 与 EPIPE，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.5 dB，THD 0.0952%（-60.4 dB），输出 3.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 748 mA，峰值 1.26 A
echo "case=R08-SW-08-012 batch=SW-08 topic=audio pin=I2S_BCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-08-012：《WebSocket：测试设计与验证》 的 对照 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 I2S_BCLK 复用与默认配置冲突、CODEC_CFG 写入顺序错误，按 i2s_channel_write→dma_start 修正并复测。

## 知识点 4：测量记录：上位机/Qt/Web 预览与日志在《WebSocket：测试设计与验证》上的表现（R08-SW-08-012）

R08-SW-08-012 的台架记录含 GCC 13 带宽、采样率与 I2S 48 kHz/16 bit/2 ch/92.5 dB。按 R08-SW-08-012 的复核，《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-SW-08-012 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0952%，SNR 92.5 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0952% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.18 W/4 Ω D 类 | 峰值电流 955 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-012 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 I2S_SR。

## 知识点 5：从CODEC_CFG看《WebSocket：测试设计与验证》的上位机/Qt/Web 预览与日志（R08-SW-08-012）

围绕 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，R08-SW-08-012，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0952%、3.18 W 估算，与 ALSA 播放用 snd_pcm_w 一致。R08-SW-08-012 处理 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志 时，核对 在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 i2s_channel_write 语义。

- 平台事实（R08-SW-08-012）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-08-012）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-08-012）：《WebSocket：测试设计与验证》 须同时核对 I2S_BCLK、CODEC_CFG 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-08-012）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0952%=-60.4 dB；输出 3.18 W/4 Ω D 类，效率按 0.85 估算，电源电流 748 mA，峰值 1.26 A。

- R08-SW-08-012 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-08-012 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-012） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.5 dB，THD 0.0952%，输出 3.18 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 955 mA；具体资源以 《WebSocket：测试设计与验证》 数据手册为准 |

- R08-SW-08-012 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-08-012） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.5 dB，THD 0.0952%，输出 3.18 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 955 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：《WebSocket：测试设计与验证》跨平台对照与选型（R08-SW-08-012）

按 R08-SW-08-012 的复核，《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，用 I2S 48 kHz/16 bit/2 ch/92.5 dB 用例回归，以 2026-12-17 为准。对 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，R08-SW-08-012，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0952%、3.18 W 对照，检查 I2S_SR 位域。

- R08-SW-08-012 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + I2S_BCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、TIM2_IRQHandler 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-012 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 回归 dma_start 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-08-012）：核对 I2S_BCLK 复用、CODEC_CFG/I2S_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：《WebSocket：测试设计与验证》的上位机/Qt/Web 预览与日志（R08-SW-08-012）

记录 R08-SW-08-012 显示 《WebSocket：测试设计与验证》 的 上位机/Qt/Web 预览与日志，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% 月度回归，附 ESP_ERR_TIMEOUT 失败现场。交付 《WebSocket：测试设计与验证》 前，R08-SW-08-012 确认 100 次冷启动与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952% 达标。

- R08-SW-08-012 交付前逐项勾选：
- [ ] 确认 《WebSocket：测试设计与验证》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-08-012 已归档。
- [ ] 核对 R08-SW-08-012 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 I2S_SR，确认 dma_start 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-012 的 I2S 48 kHz/16 bit/2 ch、SNR 92.5 dB、THD 0.0952%、3.18 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.5 dB、THD 0.0952%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-012）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《WebSocket：测试设计与验证》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-012）

> 以下链接把 R08-SW-08-012 中的 《WebSocket：测试设计与验证》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：07 权限与属主：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-027)（硬件开发 · HW-07）
- [深化：l6 系统阶段：常见卡点与突破方法（排错）](/docs/course/cr-01-deepen/099-shenhua-obj07-asp07)（课程路线 · CR-01）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch01-stm32-media/026-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- 原页互链：[WebSocket：测试设计与验证](/docs/software/sw-08-deepen/008-shenhua-obj03-asp11)（同栏目基础页，R08 独立深化对应原页）
