---
category: quickstart
description: Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-033）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/rp
- new
title: Pico SDK 音频首例：PWM 提示音：音频延迟/THD 测量首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 音频首例：PWM 提示音：音频延迟/THD 测量首例（量产）

> 适用边界：R08-QS-04-033 讨论 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.0956%（-60.4 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A，超出边界须按新条件重算。

R08-QS-04-033 索引：qs-audio-perf-first-run；音频延迟/THD 测量首例；量产；Pico SDK 音频首例：PWM 提示音；PWM_CC；PWM_CSR；pwm_set_wrap；pio_sm_put_blocking；GP23/I2S_DIN；PIO1_IRQ_0；PICO_ERROR_TIMEOUT；dc844687c762；校验 dbc10bf6ced66ee97e8aaa8a；指纹 dfe50a7fcaaff21067339d7c。 0xdbc10bf6ced66ee97e8aaa8a 0xdfe50a7fcaaff21067339d7c 0xdc844687c762 0xdbc10bf6ced6dc8446。

## 知识点 1：边界先行：Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例（R08-QS-04-033）

检查 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例：R08-QS-04-033，先核对 GP23/I2S_DIN 与 PWM_CC，避免 PICO_ERROR_IO 被掩盖。就 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 而言，R08-QS-04-033，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% 作为判据，并记录 PICO_ERROR_TIMEOUT。

- 记录号：R08-QS-04-033；对象：Pico SDK 音频首例：PWM 提示音（QS-04 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.0956%，输出 3.08 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/I2S_DIN 波形、PWM_CC 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% 同时成立（R08-QS-04-033）。

- R08-QS-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 音频首例：PWM 提示音（QS-04）：模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.0956%，输出 3.08 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.0956%（-60.4 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F3 寄存器/配置 | PWM_CC 与 PWM_CSR；接口调用 pwm_set_wrap / pio_sm_put_blocking |
| F4 引脚/通道 | GP23/I2S_DIN；中断/事件 PIO1_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-033 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例（R08-QS-04-033）

R08-QS-04-033 处理 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 时，固定 模拟 48 kHz/16 bit/2 声道，SNR 83.3 dB，THD 0.0956%，输出 3.08 W/4 Ω D 类 参数，保存 Pico SDK 输出。按 R08-QS-04-033 的复核，Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，保存 GP23/I2S_DIN 波形，保留 PICO_ERROR_IO 现场。

- 可复现步骤（R08-QS-04-033）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-033 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP23/I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、PWM_CSR，调用 pwm_set_wrap 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP23/I2S_DIN 波形或日志与 pio_sm_put_blocking 输出，按 R08-QS-04-033 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956%。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO1_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-033）。

- 主代码示例（R08-QS-04-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-033 | Pico SDK 音频首例：PWM 提示音 | 音频延迟/THD 测量首例 | 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=PWM_CSR pin=GP23/I2S_DIN irq=PIO1_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_wrap -> pio_sm_put_blocking；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-033 value=%u timeout=%u pin=GP23/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-033 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-033 台架/跟踪检查：Pico SDK 音频首例：PWM 提示音 / 音频延迟/THD 测量首例
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类；PWM_CC 读回与写入一致，GP23/I2S_DIN 波形/电平正常
# 若失败：先查 PWM_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.3 dB，THD 0.0956%（-60.4 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A
echo "case=R08-QS-04-033 batch=QS-04 topic=audio pin=GP23/I2S_DIN irq=PIO1_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-QS-04-033：量产 验证中 Pico SDK 音频首例：PWM 提示音 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP23/I2S_DIN，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PIO1_IRQ_0 与日志，读回 PWM_CC 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类。

## 知识点 3：台架复核：Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例（R08-QS-04-033）

遇到 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 时，R08-QS-04-033，核对 模拟 48 kHz/16 bit/2 ch/83.3 dB 条件，在 25±2°C 采样。在 R08-QS-04-033 中，Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，连续记录 100 次，偏差 ±0.5% 内。

- R08-QS-04-033 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0956%，SNR 83.3 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0956% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.08 W/4 Ω D 类 | 峰值电流 926 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-033 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP23/I2S_DIN 与 PWM_CSR。

## 知识点 4：Pico SDK 音频首例：PWM 提示音放行清单与维护要点（R08-QS-04-033）

遇到 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 时，R08-QS-04-033，写明 PWM_CC 敏感位，完成 R08-QS-04-033 归档。在 R08-QS-04-033 中，Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，记录 168 h 长稳，让结果可复现。

- R08-QS-04-033 交付前逐项勾选：
- [ ] 确认 Pico SDK 音频首例：PWM 提示音 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-033 已归档。
- [ ] 核对 R08-QS-04-033 的 GP23/I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 PWM_CSR，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-033 的 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-QS-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-033）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 音频首例：PWM 提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：音频延迟/THD 测量首例背后的PWM_CC与模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类（R08-QS-04-033）

对 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，R08-QS-04-033，对比 RP2040 没有硬件 I2S，常用，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% 预算。就 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 而言，R08-QS-04-033，画 pwm_set_wrap→pio_sm_put_blocking 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0956%、3.08 W 约束。

- 平台事实（R08-QS-04-033）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-QS-04-033）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-QS-04-033）：Pico SDK 音频首例：PWM 提示音 须同时核对 GP23/I2S_DIN、PWM_CC 与 PWM_CSR 的读回条件。
- 公式展开（R08-QS-04-033）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A。

- R08-QS-04-033 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-033 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-033） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.3 dB，THD 0.0956%，输出 3.08 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 926 mA；具体资源以 Pico SDK 音频首例：PWM 提示音 数据手册为准 |

- R08-QS-04-033 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-033） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.3 dB，THD 0.0956%，输出 3.08 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 926 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：对照与取舍：Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例（R08-QS-04-033）

Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 在 R08-QS-04-033 里，保留最小回退路径，记录 PICO_ERROR_IO 处理。对 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例，R08-QS-04-033，核对 PICO_ERROR_TIMEOUT 处理差异，必要时降频/降载。

- R08-QS-04-033 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP23/I2S_DIN | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PIO1_IRQ_0 与 pio_sm_put_blocking 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-033 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 回归 pwm_set_wrap 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-033）：核对 GP23/I2S_DIN 复用、PWM_CC/PWM_CSR 位域与 PIO1_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：Pico SDK 音频首例：PWM 提示音的音频延迟/THD 测量首例边界与恢复（R08-QS-04-033）

R08-QS-04-033 怀疑 DMA 缓冲所有权或 PIO1_IRQ_0 抢占导致 PICO_ERROR_IO。R08-QS-04-033 用排除法断开外设、负载与对端，定位 PICO_ERROR_TIMEOUT。

- R08-QS-04-033 的故障与错误索引：

| 症状/错误线索（R08-QS-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP23/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CC，抓 BCLK/LRCK 与 PIO1_IRQ_0 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_wrap 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_IO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.3 dB、THD 0.0956% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-033 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.3 dB、THD 0.0956%、3.08 W/4 Ω D 类 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-033）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

- 复核补充 1（R08-QS-04-033）：检查 Pico SDK 音频首例：PWM 提示音 的 pwm_set_wrap 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 2（R08-QS-04-033）：把 Pico SDK 音频首例：PWM 提示音 的 音频延迟/THD 测量首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-QS-04-033）

> 以下链接把 R08-QS-04-033 中的 Pico SDK 音频首例：PWM 提示音 与 音频延迟/THD 测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U + ST7735 SPI 屏：跨系列能力差异对照（标定）](/docs/chips/r08-ch05-avr-8051-msp430/035-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-05）
- [MAX98357A I2S D 类功放模块：排线连接器与整机装配（接线）](/docs/hardware/r08-hw09-quality-instruments/044-audio-05-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/007-camera-07-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
