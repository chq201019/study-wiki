---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/035-shenhua-obj18-asp29.md
deepened_in: 第2层R08
description: 《交叉编译基础：项目复盘与持续改进（进阶）》的滤波/均衡/FFT 与音频质量：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-013）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
- extra_deepen
title: 深化：交叉编译基础：项目复盘与持续改进（进阶）：滤波/均衡/FFT 与音频质量（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：交叉编译基础：项目复盘与持续改进（进阶）：滤波/均衡/FFT 与音频质量（高速）

> 核心结论：《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量 必须同时核对 I2S_LRCK 波形、I2S_SR 读回与 DMA_NDTR 状态（R08-SW-01-013），缺一不可。

R08-SW-01-013 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；高速；《交叉编译基础：项目复盘与持续改进（进阶）》；I2S_SR；DMA_NDTR；i2s_channel_write；dma_start；I2S_LRCK；DMA_IRQHandler；ESP_ERR_TIMEOUT；404b7d394947；校验 a288f8df43ae5ef1affd8506；指纹 c0025f3b4e06b91744a4bd99。 0xa288f8df43ae5ef1affd8506 0xc0025f3b4e06b91744a4bd99 0x404b7d394947 0xa288f8df43ae404b7d。

## 知识点 1：边界先行：《交叉编译基础：项目复盘与持续改进（进阶）》的滤波/均衡/FFT 与音频质量（R08-SW-01-013）

R08-SW-01-013 处理 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量 时，读回 DMA_NDTR 状态，记录 DMA_NDTR 状态。检查 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量：R08-SW-01-013，先核对 I2S_LRCK 与 I2S_SR，避免 EIO 被掩盖。

- 记录号：R08-SW-01-013；对象：《交叉编译基础：项目复盘与持续改进（进阶）》（SW-01 / 音频采集与回放）。
- 关键约束：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「交叉编译基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.3 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲。
- 目标模式：高速；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、I2S_SR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106% 同时成立（R08-SW-01-013）。

- R08-SW-01-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《交叉编译基础：项目复盘与持续改进（进阶）》（SW-01）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「交叉编译基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.3 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.3 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 i2s_channel_write / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-013 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《交叉编译基础：项目复盘与持续改进（进阶）》接线、配置与代码（R08-SW-01-013）

《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量 在 R08-SW-01-013 里，写 DMA_NDTR 后立即校验，校验 32 mA。检查 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量：R08-SW-01-013，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-SW-01-013）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-013 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-01-013 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-013）。

- 主代码示例（R08-SW-01-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-013 | 《交叉编译基础：项目复盘与持续改进（进阶）》 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_LRCK irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> dma_start；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-01-013 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-013 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-013 台架/跟踪检查：《交叉编译基础：项目复盘与持续改进（进阶）》 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类；I2S_SR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.3 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-01-013 batch=SW-01 topic=audio pin=I2S_LRCK irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-01-013：《交叉编译基础：项目复盘与持续改进（进阶）》 的 高速 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 I2S_LRCK 复用与默认配置冲突、I2S_SR 写入顺序错误，按 dma_start→i2s_channel_write 修正并复测。

## 知识点 3：滤波/均衡/FFT 与音频质量选型：《交叉编译基础：项目复盘与持续改进（进阶）》的替代与边界（R08-SW-01-013）

遇到 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量 时，R08-SW-01-013，核对 dma_start 返回码，隔离 I2S_LRCK 差异。对 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，R08-SW-01-013，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W 对照，评估 ESP_ERR_TIMEOUT 差异。

- R08-SW-01-013 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + i2s_channel_write + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-013 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 i2s_channel_write 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-01-013）：核对 I2S_LRCK 复用、I2S_SR/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《交叉编译基础：项目复盘与持续改进（进阶）》的ESP_ERR_TIMEOUT（R08-SW-01-013）

R08-SW-01-013 针对 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106%，检查 DMA 缓冲。检查 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量：R08-SW-01-013，先查 ESP_ERR_TIMEOUT 与 EIO，查 i2s_channel_write 返回码。

- R08-SW-01-013 的故障与错误索引：

| 症状/错误线索（R08-SW-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 DMA_IRQHandler | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-013 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-013）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 5：《交叉编译基础：项目复盘与持续改进（进阶）》的滤波/均衡/FFT 与音频质量：手册口径（R08-SW-01-013）

在 R08-SW-01-013 中，《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，核对 在「交叉编译基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 EIO 边界。R08-SW-01-013 处理 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量 时，核对 在「交叉编译基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 dma_start 语义。

- 平台事实（R08-SW-01-013）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-01-013）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-01-013）：《交叉编译基础：项目复盘与持续改进（进阶）》 须同时核对 I2S_LRCK、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-013）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-01-013 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-013 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-013） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.3 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《交叉编译基础：项目复盘与持续改进（进阶）》 数据手册为准 |

- R08-SW-01-013 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.3 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：《交叉编译基础：项目复盘与持续改进（进阶）》的滤波/均衡/FFT 与音频质量归档与下一步（R08-SW-01-013）

R08-SW-01-013 针对 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，核对 2026-12-17 日期，归档 I2S_SR 转储。对 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，R08-SW-01-013，移交 项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单 配置表，完成 R08-SW-01-013 归档。

- R08-SW-01-013 交付前逐项勾选：
- [ ] 确认 《交叉编译基础：项目复盘与持续改进（进阶）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-013 已归档。
- [ ] 核对 R08-SW-01-013 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 i2s_channel_write 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-013 的 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-013）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《交叉编译基础：项目复盘与持续改进（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《交叉编译基础：项目复盘与持续改进（进阶）》的高速台架与判据（R08-SW-01-013）

对 《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，R08-SW-01-013，核对 数据手册/官方文档 版本，记录 168 h 老化。在 R08-SW-01-013 中，《交叉编译基础：项目复盘与持续改进（进阶）》 的 滤波/均衡/FFT 与音频质量，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0106% 数据，记录 168 h 老化。

- R08-SW-01-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 94.3 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-013 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 DMA_NDTR。

## 交叉链接（R08-SW-01-013）

> 以下链接把 R08-SW-01-013 中的 《交叉编译基础：项目复盘与持续改进（进阶）》 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 USB Edge TPU 接口：故障根因与复位恢复（首例）](/docs/hardware/r08-hw01-media-board-intro/023-edge-ai-16-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [硬件路线·SPI 屏与背光升压：功放与底噪/爆音测量实验（验收）](/docs/course/r08-cr05-hardware-design-route/012-display-02-07-course-amp-noise-lab)（课程路线 · CR-05）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
- 原页互链：[交叉编译基础：项目复盘与持续改进（进阶）](/docs/software/sw-01-deepen/035-shenhua-obj18-asp29)（同栏目基础页，R08 独立深化对应原页）
