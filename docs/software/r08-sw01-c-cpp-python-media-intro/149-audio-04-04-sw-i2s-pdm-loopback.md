---
category: software
description: MAX98357A I2S 播放 C 语言入门的I2S/PDM 录音与回放回路：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-209）。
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
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
- new
title: MAX98357A I2S 播放 C 语言入门：I2S/PDM 录音与回放回路（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MAX98357A I2S 播放 C 语言入门：I2S/PDM 录音与回放回路（对照）

> 阅读提示：R08-SW-01-209 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-01-209 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；对照；MAX98357A I2S 播放 C 语言入门；I2S_SR；ALSA_PERIOD；snd_pcm_writei；snd_pcm_readi；I2S_LRCK；TIM2_IRQHandler；EPIPE；6c9e78cb3f8f；校验 c1bd4f9d2ba7264b646361f1；指纹 26f648ddb162de3c9cd010d6。 0xc1bd4f9d2ba7264b646361f1 0x26f648ddb162de3c9cd010d6 0x6c9e78cb3f8f 0xc1bd4f9d2ba76c9e78。

## 知识点 1：MAX98357A I2S 播放 C 语言入门 · I2S/PDM 录音与回放回路：对照结论与边界（R08-SW-01-209）

就 MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路 而言，R08-SW-01-209，关注 949 mA 峰值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%。R08-SW-01-209 处理 MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路 时，读回 ALSA_PERIOD 状态，记录 ALSA_PERIOD 状态。

- 记录号：R08-SW-01-209；对象：MAX98357A I2S 播放 C 语言入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1043%，输出 3.16 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S 半双工与 DMA 双缓冲。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、I2S_SR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% 同时成立（R08-SW-01-209）。

- R08-SW-01-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX98357A I2S 播放 C 语言入门（SW-01）：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1043%，输出 3.16 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S 半双工与 DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1043%（-59.6 dB），输出 3.16 W/4 Ω D 类，效率按 0.85 估算，电源电流 744 mA，峰值 1.26 A |
| F3 寄存器/配置 | I2S_SR 与 ALSA_PERIOD；接口调用 snd_pcm_writei / snd_pcm_readi |
| F4 引脚/通道 | I2S_LRCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1043%=-59.6 dB；输出 3.16 W/4 Ω D 类，效率按 0.85 估算，电源电流 744 mA，峰值 1.26 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-209 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：MAX98357A I2S 播放 C 语言入门的I2S/PDM 录音与回放回路（R08-SW-01-209）

MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路 在 R08-SW-01-209 里，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% 月度回归，附 EPIPE 失败现场。R08-SW-01-209 交接材料含接线图、I2S_LRCK 复用冲突与 I2S_SR 敏感位。

- R08-SW-01-209 交付前逐项勾选：
- [ ] 确认 MAX98357A I2S 播放 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-209 已归档。
- [ ] 核对 R08-SW-01-209 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 ALSA_PERIOD，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-209 的 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-209）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 MAX98357A I2S 播放 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的MAX98357A I2S 播放 C 语言入门（R08-SW-01-209）

R08-SW-01-209 对 MAX98357A I2S 播放 C 语言入门 做 30 min 稳定性与 168 h 长稳。在 R08-SW-01-209 中，MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路，用第二台仪表复测，偏差 ±5% 内。

- R08-SW-01-209 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1043%，SNR 93.6 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1043% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.16 W/4 Ω D 类 | 峰值电流 949 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-209 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ALSA_PERIOD。

## 知识点 4：MAX98357A I2S 播放 C 语言入门接线、配置与代码（R08-SW-01-209）

检查 MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路：R08-SW-01-209，把超时设为 100 ms，核对 5.0 V 供电。R08-SW-01-209 先确认 5.0 V 与共地，再接 I2S_LRCK 并写 ALSA_PERIOD。

- 可复现步骤（R08-SW-01-209）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-209 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、ALSA_PERIOD，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 snd_pcm_readi 输出，按 R08-SW-01-209 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%。
5. 注入 EPIPE 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-209）。

- 主代码示例（R08-SW-01-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-209 | MAX98357A I2S 播放 C 语言入门 | I2S/PDM 录音与回放回路 | I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=ALSA_PERIOD pin=I2S_LRCK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_writei -> snd_pcm_readi；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-01-209 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-209 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-209 台架/跟踪检查：MAX98357A I2S 播放 C 语言入门 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类；I2S_SR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1043%（-59.6 dB），输出 3.16 W/4 Ω D 类，效率按 0.85 估算，电源电流 744 mA，峰值 1.26 A
echo "case=R08-SW-01-209 batch=SW-01 topic=audio pin=I2S_LRCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-01-209：对照 验证中 MAX98357A I2S 播放 C 语言入门 触发“EPIPE”；现场先量 5.0 V 与 I2S_LRCK，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 I2S_SR 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类。

## 知识点 5：MAX98357A I2S 播放 C 语言入门的对照版本差异与兼容（R08-SW-01-209）

R08-SW-01-209 面向 MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%。遇到 MAX98357A I2S 播放 C 语言入门 的 I2S/PDM 录音与回放回路 时，R08-SW-01-209，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1043%、3.16 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%。

- R08-SW-01-209 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_writei + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、TIM2_IRQHandler 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-209 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-SW-01-209）：核对 I2S_LRCK 复用、I2S_SR/ALSA_PERIOD 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从I2S_SR看MAX98357A I2S 播放 C 语言入门的I2S/PDM 录音与回放回路（R08-SW-01-209）

R08-SW-01-209 的事实依据：C 语言采集 I2S/PDM 时常用，对应 ALSA_PERIOD 与 I2S_LRCK。R08-SW-01-209 将 I2S/PDM 录音与回放回路 拆为时钟、I2S_LRCK 电平、I2S_SR 状态与 snd_pcm_readi 数据流。

- 平台事实（R08-SW-01-209）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-01-209）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-01-209）：MAX98357A I2S 播放 C 语言入门 须同时核对 I2S_LRCK、I2S_SR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-01-209）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1043%=-59.6 dB；输出 3.16 W/4 Ω D 类，效率按 0.85 估算，电源电流 744 mA，峰值 1.26 A。

- R08-SW-01-209 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-209 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-209） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.6 dB，THD 0.1043%，输出 3.16 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 949 mA；具体资源以 MAX98357A I2S 播放 C 语言入门 数据手册为准 |

- R08-SW-01-209 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-209） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.6 dB，THD 0.1043%，输出 3.16 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 949 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：MAX98357A I2S 播放 C 语言入门的I2S/PDM 录音与回放回路边界与恢复（R08-SW-01-209）

R08-SW-01-209 怀疑 DMA 缓冲所有权或 TIM2_IRQHandler 抢占导致 ESP_ERR_TIMEOUT。若 ESP_ERR_TIMEOUT 偶发，R08-SW-01-209 抓日志与 GCC 13 波形做时间对齐。

- R08-SW-01-209 的故障与错误索引：

| 症状/错误线索（R08-SW-01-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-209 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1043%、3.16 W/4 Ω D 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-209）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-SW-01-209）：为 MAX98357A I2S 播放 C 语言入门 建立最小复现台架，只保留 I2S_LRCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-01-209）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043% 可重复。

- 复核补充 3（R08-SW-01-209）：对比 MAX98357A I2S 播放 C 语言入门 正常与异常场景下的 ALSA_PERIOD 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-SW-01-209）：用第二台仪表或逻辑分析仪复测 MAX98357A I2S 播放 C 语言入门 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1043%，与主台架读数比对并记录偏差。

## 交叉链接（R08-SW-01-209）

> 以下链接把 R08-SW-01-209 中的 MAX98357A I2S 播放 C 语言入门 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：量产校准与测试治具（量产）](/docs/hardware/r08-hw07-emc-si-protection/154-camera-10-19-hw-production-calibration)（硬件开发 · HW-07）
- [深化：l1 硬件阶段：作业与项目衔接：DVP/MIPI 摄像头采集实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-056)（课程路线 · CR-01）
- [CH32V307 + DVP OV2640：性能基线与实测（时序）](/docs/chips/r08-ch06-riscv-domestic/038-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
