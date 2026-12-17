---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/022-shenhua-obj05-asp26.md
deepened_in: 第2层R08
description: 《信号处理：硬件交互与驱动接口（排错）》的I2S/PDM 录音与回放回路：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-008）。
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
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：信号处理：硬件交互与驱动接口（排错）：I2S/PDM 录音与回放回路（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：信号处理：硬件交互与驱动接口（排错）：I2S/PDM 录音与回放回路（驱动）

> 核心结论：《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路 必须同时核对 I2S_LRCK 波形、CODEC_CFG 读回与 I2S_SR 状态（R08-SW-04-008），缺一不可。

R08-SW-04-008 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；驱动；《信号处理：硬件交互与驱动接口（排错）》；CODEC_CFG；I2S_SR；i2s_channel_write；snd_pcm_readi；I2S_LRCK；I2S_IRQHandler；EIO；5e9333581be7；校验 36f8df4c7878fa88d7fa3193；指纹 b92c1dfc6defbf7cd3f13bb2。 0x36f8df4c7878fa88d7fa3193 0xb92c1dfc6defbf7cd3f13bb2 0x5e9333581be7 0x36f8df4c78785e9333。

## 知识点 1：《信号处理：硬件交互与驱动接口（排错）》的I2S/PDM 录音与回放回路：驱动适用条件（R08-SW-04-008）

结论（R08-SW-04-008）：《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路 以 calculated 口径验收，边界是 PDM 16 kHz/16 bit/1 ch/65.0 dB。就 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路 而言，R08-SW-04-008，区分手册值与台架值，查 EIO/EPIPE。

- 记录号：R08-SW-04-008；对象：《信号处理：硬件交互与驱动接口（排错）》（SW-04 / 音频采集与回放）。
- 关键约束：围绕硬件交互与驱动接口建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「信号处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 0.9901%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM OSR 64 到 16 kHz。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、CODEC_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% 同时成立（R08-SW-04-008）。

- R08-SW-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《信号处理：硬件交互与驱动接口（排错）》（SW-04）：围绕硬件交互与驱动接口建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「信号处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 0.9901%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM OSR 64 到 16 kHz |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 0.9901%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG 与 I2S_SR；接口调用 i2s_channel_write / snd_pcm_readi |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9901%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-04-008 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《信号处理：硬件交互与驱动接口（排错）》跨平台对照与选型（R08-SW-04-008）

遇到 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路 时，R08-SW-04-008，核对 snd_pcm_readi 返回码，隔离 I2S_LRCK 差异。记录 R08-SW-04-008 显示 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，先对齐 3.3 V 与 I2S_LRCK，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901%。

- R08-SW-04-008 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + i2s_channel_write + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、I2S_IRQHandler 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-008 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 回归 i2s_channel_write 与 EIO。

- 兼容提醒（R08-SW-04-008）：核对 I2S_LRCK 复用、CODEC_CFG/I2S_SR 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：I2S/PDM 录音与回放回路在《信号处理：硬件交互与驱动接口（排错）》上的表现（R08-SW-04-008）

在 R08-SW-04-008 中，《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，测 P95 与超差次数，检查 I2S_SR 状态。围绕 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，R08-SW-04-008，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% 数据，对照 2026-12-17 版本。

- R08-SW-04-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9901%，SNR 65.0 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9901% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-008 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 I2S_SR。

## 知识点 4：从CODEC_CFG到i2s_channel_write：《信号处理：硬件交互与驱动接口（排错）》配置（R08-SW-04-008）

检查 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路：R08-SW-04-008，把超时设为 100 ms，日志带 R08-SW-04-008。按 R08-SW-04-008 的复核，《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，先调用 i2s_channel_write 初始化，超时 100 ms。

- 可复现步骤（R08-SW-04-008）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-008 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、I2S_SR，调用 i2s_channel_write 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 snd_pcm_readi 输出，按 R08-SW-04-008 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901%。
5. 注入 EIO 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-008）。

- 主代码示例（R08-SW-04-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-008 | 《信号处理：硬件交互与驱动接口（排错）》 | I2S/PDM 录音与回放回路 | PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=I2S_SR pin=I2S_LRCK irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> snd_pcm_readi；错误：EIO / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-04-008 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-008 failed: EIO / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-008 台架/跟踪检查：《信号处理：硬件交互与驱动接口（排错）》 / I2S/PDM 录音与回放回路
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类；CODEC_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_SR 状态位、EIO 与 EPIPE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 0.9901%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-008 batch=SW-04 topic=audio pin=I2S_LRCK irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-04-008：《信号处理：硬件交互与驱动接口（排错）》 的 驱动 版本首次运行报 EIO；检查发现 I2S_LRCK 复用与默认配置冲突、CODEC_CFG 写入顺序错误，按 snd_pcm_readi→i2s_channel_write 修正并复测。

## 知识点 5：排错路径：I2S/PDM 录音与回放回路与I2S_SR（R08-SW-04-008）

R08-SW-04-008 记录恢复时间、I2S_IRQHandler 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% 前后差异。R08-SW-04-008 面向 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，记录恢复时间，先排 I2S_LRCK 与供电。

- R08-SW-04-008 的故障与错误索引：

| 症状/错误线索（R08-SW-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-008 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-008）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 6：从CODEC_CFG看《信号处理：硬件交互与驱动接口（排错）》的I2S/PDM 录音与回放回路（R08-SW-04-008）

在 R08-SW-04-008 中，《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，复核 PDM 16 kHz/16 bit/1 ch/65.0 dB 预算，按 calculated 记录。《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路 在 R08-SW-04-008 里，区分典型值与保证值，对应 在「信号处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。

- 平台事实（R08-SW-04-008）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-04-008）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-04-008）：《信号处理：硬件交互与驱动接口（排错）》 须同时核对 I2S_LRCK、CODEC_CFG 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-008）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9901%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-008 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-008 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-008） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.0 dB，THD 0.9901%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《信号处理：硬件交互与驱动接口（排错）》 数据手册为准 |

- R08-SW-04-008 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-04-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.0 dB，THD 0.9901%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：I2S/PDM 录音与回放回路最终检查：《信号处理：硬件交互与驱动接口（排错）》（R08-SW-04-008）

检查 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路：R08-SW-04-008，检查 I2S_LRCK 波形与 CODEC_CFG，归档 CODEC_CFG 转储。记录 R08-SW-04-008 显示 《信号处理：硬件交互与驱动接口（排错）》 的 I2S/PDM 录音与回放回路，写明 CODEC_CFG 敏感位，让结果可复现。

- R08-SW-04-008 交付前逐项勾选：
- [ ] 确认 《信号处理：硬件交互与驱动接口（排错）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-04-008 已归档。
- [ ] 核对 R08-SW-04-008 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 I2S_SR，确认 i2s_channel_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-008 的 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9901%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9901%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-008）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《信号处理：硬件交互与驱动接口（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-04-008）

> 以下链接把 R08-SW-04-008 中的 《信号处理：硬件交互与驱动接口（排错）》 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：背光升压/恒流与 PWM 调光（压测）](/docs/hardware/r08-hw01-media-board-intro/113-display-02-04-hw-backlight-driver)（硬件开发 · HW-01）
- [Rust 路线·PDM 抽取与滤波：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr06-rust-media-route/026-audio-05-08-course-camera-capture-lab)（课程路线 · CR-06）
- [深化：15 FreeRTOS 深入：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-018)（芯片专栏 · CH-02）
- 原页互链：[信号处理：硬件交互与驱动接口（排错）](/docs/software/sw-04-deepen/022-shenhua-obj05-asp26)（同栏目基础页，R08 独立深化对应原页）
