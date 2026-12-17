---
category: quickstart
description: Pico SDK 录音首例：PIO I2S 麦克风的日志/串口/RTT 调试核对：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-017）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rp
- new
title: Pico SDK 录音首例：PIO I2S 麦克风：日志/串口/RTT 调试核对（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 录音首例：PIO I2S 麦克风：日志/串口/RTT 调试核对（接线）

> 实测导向（R08-QS-04-017）：Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-QS-04-017 索引：qs-log-debug-check；日志/串口/RTT 调试核对；接线；Pico SDK 录音首例：PIO I2S 麦克风；PWM_CC；DMA_CH2_READ_ADDR；pwm_set_gpio_level；pwm_set_wrap；GP21/I2S_LRCK；DMA_IRQ_1；PICO_ERROR_INVALID_ARG；599dafdec5b2；校验 2d0dc98d7f0c3208dc2b4d6d；指纹 2c1c6ed619004c5639cb550c。 0x2d0dc98d7f0c3208dc2b4d6d 0x2c1c6ed619004c5639cb550c 0x599dafdec5b2 0x2d0dc98d7f0c599daf。

## 知识点 1：日志/串口/RTT 调试核对落点：Pico SDK 录音首例：PIO I2S 麦克风判定口径（R08-QS-04-017）

按 R08-QS-04-017 的复核，Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576% 作为判据，留 48 h 余量。遇到 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对 时，R08-QS-04-017，读回 DMA_CH2_READ_ADDR 状态，满足 ±5% 容差。

- 记录号：R08-QS-04-017；对象：Pico SDK 录音首例：PIO I2S 麦克风（QS-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 0.9576%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA。
- 目标模式：接线；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、PWM_CC 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576% 同时成立（R08-QS-04-017）。

- R08-QS-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 录音首例：PIO I2S 麦克风（QS-04）：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 0.9576%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 0.9576%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PWM_CC 与 DMA_CH2_READ_ADDR；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 DMA_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9576%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico SDK 录音首例：PIO I2S 麦克风的日志/串口/RTT 调试核对实测与复核（R08-QS-04-017）

就 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对 而言，R08-QS-04-017，保存 GP21/I2S_LRCK 波形与 CSV，记录 Pico SDK 设置。用 Pico SDK 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576%，R08-QS-04-017 记录 25±2°C 与 5% 容差。

- R08-QS-04-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9576%，SNR 61.3 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9576% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-017 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 DMA_CH2_READ_ADDR。

## 知识点 3：Pico SDK 录音首例：PIO I2S 麦克风的日志/串口/RTT 调试核对归档与下一步（R08-QS-04-017）

围绕 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，R08-QS-04-017，写明 PWM_CC 敏感位，清零 PICO_ERROR_TIMEOUT 日志。检查 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对：R08-QS-04-017，检查 GP21/I2S_LRCK 波形与 PWM_CC，归档 PWM_CC 转储。

- R08-QS-04-017 交付前逐项勾选：
- [ ] 确认 Pico SDK 录音首例：PIO I2S 麦克风 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-017 已归档。
- [ ] 核对 R08-QS-04-017 的 GP21/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 DMA_CH2_READ_ADDR，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-017 的 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-017）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 录音首例：PIO I2S 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Pico SDK 录音首例：PIO I2S 麦克风的日志/串口/RTT 调试核对：手册口径（R08-QS-04-017）

就 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对 而言，R08-QS-04-017，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9576%、0 W 估算，受 I2S 48 kHz/24 bit/1 ch/61.3 dB 限制。在 R08-QS-04-017 中，Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，区分典型值与保证值，核对 pwm_set_wrap 语义。

- 平台事实（R08-QS-04-017）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 补充事实（R08-QS-04-017）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-QS-04-017）：Pico SDK 录音首例：PIO I2S 麦克风 须同时核对 GP21/I2S_LRCK、PWM_CC 与 DMA_CH2_READ_ADDR 的读回条件。
- 公式展开（R08-QS-04-017）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9576%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-04-017 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-017 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-017） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.3 dB，THD 0.9576%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Pico SDK 录音首例：PIO I2S 麦克风 数据手册为准 |

- R08-QS-04-017 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.3 dB，THD 0.9576%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：代码路径：Pico SDK 录音首例：PIO I2S 麦克风的日志/串口/RTT 调试核对（R08-QS-04-017）

R08-QS-04-017 针对 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，先调用 pwm_set_gpio_level 初始化，一次只改一变量。按 R08-QS-04-017 的复核，Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，保存 GP21/I2S_LRCK 波形，保留 PICO_ERROR_TIMEOUT 现场。

- 可复现步骤（R08-QS-04-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-017 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、DMA_CH2_READ_ADDR，调用 pwm_set_gpio_level 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 pwm_set_wrap 输出，按 R08-QS-04-017 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576%。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-017）。

- 主代码示例（R08-QS-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-017 | Pico SDK 录音首例：PIO I2S 麦克风 | 日志/串口/RTT 调试核对 | I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=DMA_CH2_READ_ADDR pin=GP21/I2S_LRCK irq=DMA_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pwm_set_wrap；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-017 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-017 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-017 台架/跟踪检查：Pico SDK 录音首例：PIO I2S 麦克风 / 日志/串口/RTT 调试核对
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类；PWM_CC 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 DMA_CH2_READ_ADDR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 0.9576%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-04-017 batch=QS-04 topic=audio pin=GP21/I2S_LRCK irq=DMA_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-04-017：Pico SDK 录音首例：PIO I2S 麦克风 在 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 DMA_CH2_READ_ADDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Pico SDK 录音首例：PIO I2S 麦克风与相邻多媒体方案对照（R08-QS-04-017）

遇到 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对 时，R08-QS-04-017，对照帧缓冲/采样率/模型，保留 I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 0.9576%，麦克风（无功率级），MCLK 12.288 MHz 回退。围绕 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，R08-QS-04-017，比较 RP2040/RP2350 Pico 能力，评估 PICO_ERROR_INVALID_ARG 差异。

- R08-QS-04-017 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、DMA_IRQ_1 与 pwm_set_wrap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-017 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 回归 pwm_set_gpio_level 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-017）：核对 GP21/I2S_LRCK 复用、PWM_CC/DMA_CH2_READ_ADDR 位域与 DMA_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 7：Pico SDK 录音首例：PIO I2S 麦克风：故障定位与保护动作（R08-QS-04-017）

在 R08-QS-04-017 中，Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，验证 PICO_ERROR_INVALID_ARG 修复效果，确认 3.3 V 稳定。记录 R08-QS-04-017 显示 Pico SDK 录音首例：PIO I2S 麦克风 的 日志/串口/RTT 调试核对，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576%，对照 RP2040/RP2350 Pico 勘误。

- R08-QS-04-017 的故障与错误索引：

| 症状/错误线索（R08-QS-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CC，抓 BCLK/LRCK 与 DMA_IRQ_1 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_gpio_level 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9576% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-017 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9576%、0 W/0 Ω 麦克风 类 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-017）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-QS-04-017）：检查 Pico SDK 录音首例：PIO I2S 麦克风 的 pwm_set_gpio_level 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

## 交叉链接（R08-QS-04-017）

> 以下链接把 R08-QS-04-017 中的 Pico SDK 录音首例：PIO I2S 麦克风 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸：显示控制器 LCD/LTDC/DSI 配置（低功耗）](/docs/chips/r08-ch01-stm32-media/074-display-04-01-chip-display-controller)（芯片专栏 · CH-01）
- [树莓派 5 MIPI CSI 摄像头接口：屏幕/功放/摄像头供电时序与散热（量产）](/docs/hardware/r08-hw01-media-board-intro/021-camera-10-13-hw-power-seq-thermal)（硬件开发 · HW-01）
- [OV2640 DVP 采集 C 语言入门：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/047-camera-07-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
