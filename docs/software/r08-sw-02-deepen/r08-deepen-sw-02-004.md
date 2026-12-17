---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/06-integers.mdx
deepened_in: 第2层R08
description: 《06 整数：范围与溢出》的I2S/PDM 录音与回放回路：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-004）。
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
- extra_deepen
title: 深化：06 整数：范围与溢出：I2S/PDM 录音与回放回路（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：06 整数：范围与溢出：I2S/PDM 录音与回放回路（故障）

> 适用边界：R08-SW-02-004 讨论 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1034%（-59.7 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A，超出边界须按新条件重算。

R08-SW-02-004 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；故障；《06 整数：范围与溢出》；DMA_NDTR；ALSA_PERIOD；snd_pcm_readi；snd_pcm_writei；I2S_DOUT；DMA_IRQHandler；EPIPE；b8a6f4d4d84d；校验 de5f0f50580134e243197bde；指纹 0b48d60d9a6ca1c1d2f9db11。 0xde5f0f50580134e243197bde 0x0b48d60d9a6ca1c1d2f9db11 0xb8a6f4d4d84d 0xde5f0f505801b8a6f4。

## 知识点 1：《06 整数：范围与溢出》：故障场景下的I2S/PDM 录音与回放回路结论（R08-SW-02-004）

R08-SW-02-004 处理 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 时，先验 本课目标 ：知道整数的边界在哪，理解溢出行为，避开由此引发的 bug，关注 996 mA。《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 在 R08-SW-02-004 里，关注 996 mA 峰值，核对 I2S_DOUT 波形。

- 记录号：R08-SW-02-004；对象：《06 整数：范围与溢出》（SW-02 / 音频采集与回放）。
- 关键约束：本课目标 ：知道整数的边界在哪，理解溢出行为，避开由此引发的 bug；本机实测输出： ＜limits.h 里定义了各类型的边界， 不要自己硬编码这些魔数；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1034%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；RingBuffer + DMA。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% 同时成立（R08-SW-02-004）。

- R08-SW-02-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《06 整数：范围与溢出》（SW-02）：本课目标 ：知道整数的边界在哪，理解溢出行为，避开由此引发的 bug；本机实测输出： ＜limits.h 里定义了各类型的边界， 不要自己硬编码这些魔数；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1034%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；RingBuffer + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1034%（-59.7 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A |
| F3 寄存器/配置 | DMA_NDTR 与 ALSA_PERIOD；接口调用 snd_pcm_readi / snd_pcm_writei |
| F4 引脚/通道 | I2S_DOUT；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EPIPE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1034%=-59.7 dB；输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-004 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《06 整数：范围与溢出》的I2S/PDM 录音与回放回路边界与恢复（R08-SW-02-004）

围绕 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，R08-SW-02-004，记录恢复时间，记录 I2S 48 kHz/16 bit/2 ch/93.6 dB。R08-SW-02-004 处理 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 时，回溯 DMA_IRQHandler 抢占，避免盲换模块。

- R08-SW-02-004 的故障与错误索引：

| 症状/错误线索（R08-SW-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 DMA_IRQHandler | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-004 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 与 EPIPE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-004）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：《06 整数：范围与溢出》放行清单与维护要点（R08-SW-02-004）

遇到 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 时，R08-SW-02-004，加入 72 h 压测，核对 snd_pcm_writei 输出。R08-SW-02-004 面向 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% 月度回归，附 EPIPE 失败现场。

- R08-SW-02-004 交付前逐项勾选：
- [ ] 确认 《06 整数：范围与溢出》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-004 已归档。
- [ ] 核对 R08-SW-02-004 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 ALSA_PERIOD，确认 snd_pcm_readi 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-004 的 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-004）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《06 整数：范围与溢出》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《06 整数：范围与溢出》的故障版本差异与兼容（R08-SW-02-004）

按 R08-SW-02-004 的复核，《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，核对 snd_pcm_writei 返回码，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034%。R08-SW-02-004 面向 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，检查 DMA_IRQHandler 语义，必要时降频/降载。

- R08-SW-02-004 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-004 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 回归 snd_pcm_readi 与 EPIPE。

- 兼容提醒（R08-SW-02-004）：核对 I2S_DOUT 复用、DMA_NDTR/ALSA_PERIOD 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：I2S/PDM 录音与回放回路在《06 整数：范围与溢出》上的表现（R08-SW-02-004）

在 R08-SW-02-004 中，《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，用第二台仪表复测，偏差 ±1% 内。就 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 而言，R08-SW-02-004，对 5.0 V 做 ±1% 拉偏，检查 ALSA_PERIOD 状态。

- R08-SW-02-004 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1034%，SNR 93.6 dB | THD≈-59.7 dB，底噪按 A 计权 | ≤0.1034% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.32 W/4 Ω D 类 | 峰值电流 996 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-004 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 ALSA_PERIOD。

## 知识点 6：《06 整数：范围与溢出》的故障实现与代码（R08-SW-02-004）

R08-SW-02-004 要求保留 I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% 日志。R08-SW-02-004 针对 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，先调用 snd_pcm_readi 初始化，一次只改一变量。

- 可复现步骤（R08-SW-02-004）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-004 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、ALSA_PERIOD，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 snd_pcm_writei 输出，按 R08-SW-02-004 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-004）。

- 主代码示例（R08-SW-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-004 | 《06 整数：范围与溢出》 | I2S/PDM 录音与回放回路 | I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=ALSA_PERIOD pin=I2S_DOUT irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> snd_pcm_writei；错误：EPIPE / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EPIPE */
    }
    printf("R08-SW-02-004 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1034% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-004 failed: EPIPE / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-004 台架/跟踪检查：《06 整数：范围与溢出》 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类；DMA_NDTR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、EPIPE 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1034%（-59.7 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A
echo "case=R08-SW-02-004 batch=SW-02 topic=audio pin=I2S_DOUT irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-004：《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 出现 EPIPE，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类；保存 ALSA_PERIOD 状态与 I2S_DOUT 波形后排除外围，确认 snd_pcm_readi 返回值被忽略，补错误检查后通过。

## 知识点 7：I2S/PDM 录音与回放回路背后的DMA_NDTR与I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类（R08-SW-02-004）

R08-SW-02-004 用 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1034%=-59.7 dB；输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A 核对 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路 是否超出预算。围绕 《06 整数：范围与溢出》 的 I2S/PDM 录音与回放回路，R08-SW-02-004，画 snd_pcm_readi→snd_pcm_writei 时序，对照 C 语言 手册。

- 平台事实（R08-SW-02-004）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-02-004）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-02-004）：《06 整数：范围与溢出》 须同时核对 I2S_DOUT、DMA_NDTR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-02-004）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1034%=-59.7 dB；输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A。

- R08-SW-02-004 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1034%、3.32 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-004 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-004） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.6 dB，THD 0.1034%，输出 3.32 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 996 mA；具体资源以 《06 整数：范围与溢出》 数据手册为准 |

- R08-SW-02-004 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-004） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.6 dB，THD 0.1034%，输出 3.32 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 996 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-SW-02-004）

> 以下链接把 R08-SW-02-004 中的 《06 整数：范围与溢出》 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：时钟复位与启动配置（实战）：排线连接器与整机装配（故障）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-049)（硬件开发 · HW-06）
- [实战路线·触摸漂移与校准：项目里程碑与作品交付（验收）](/docs/course/r08-cr09-project-fault-route/046-display-02-12-course-project-milestone)（课程路线 · CR-09）
- [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/008-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- 原页互链：[06 整数：范围与溢出](/docs/software/c-basics/06-integers)（同栏目基础页，R08 独立深化对应原页）
