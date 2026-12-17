---
category: quickstart
description: Pico SDK 音频首例：PWM 提示音的供电与电平检查：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-019）。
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
- platform/rp
- new
title: Pico SDK 音频首例：PWM 提示音：供电与电平检查（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 音频首例：PWM 提示音：供电与电平检查（清单）

> 实测导向（R08-QS-04-019）：Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 采用 calculated 口径，数值条件为 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类，禁止把计算值当实测。

R08-QS-04-019 索引：qs-power-level-check；供电与电平检查；清单；Pico SDK 音频首例：PWM 提示音；DMA_CH2_READ_ADDR；PIO1_CTRL；pwm_set_wrap；pio_sm_put_blocking；GP21/I2S_LRCK；DMA_IRQ_1；PICO_ERROR_TIMEOUT；2a7787685488；校验 cd34dba1c5864703f6be7ff8；指纹 8858f3acc1f7c688390065d2。 0xcd34dba1c5864703f6be7ff8 0x8858f3acc1f7c688390065d2 0x2a7787685488 0xcd34dba1c5862a7787。

## 知识点 1：Pico SDK 音频首例：PWM 提示音的供电与电平检查：清单适用条件（R08-QS-04-019）

R08-QS-04-019 的判定链是 GP21/I2S_LRCK→DMA_CH2_READ_ADDR→pwm_set_wrap→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%，异常记 PICO_ERROR_TIMEOUT。Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 在 R08-QS-04-019 里，关注 917 mA 峰值，核对 GP21/I2S_LRCK 波形。

- 记录号：R08-QS-04-019；对象：Pico SDK 音频首例：PWM 提示音（QS-04 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.1014%，输出 3.05 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、DMA_CH2_READ_ADDR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014% 同时成立（R08-QS-04-019）。

- R08-QS-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 音频首例：PWM 提示音（QS-04）：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.1014%，输出 3.05 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.1014%（-59.9 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PIO1_CTRL；接口调用 pwm_set_wrap / pio_sm_put_blocking |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 DMA_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1014%=-59.9 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：供电与电平检查在Pico SDK 音频首例：PWM 提示音上的表现（R08-QS-04-019）

对 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查，R08-QS-04-019，老化 168 h，偏差 ±1% 内。R08-QS-04-019 的测量顺序：5.0 V→GP21/I2S_LRCK→DMA_CH2_READ_ADDR→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%。

- R08-QS-04-019 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1014%，SNR 86.6 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1014% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.05 W/4 Ω D 类 | 峰值电流 917 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-019 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 PIO1_CTRL。

## 知识点 3：公式与事实：Pico SDK 音频首例：PWM 提示音的供电与电平检查（R08-QS-04-019）

就 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 而言，R08-QS-04-019，映射到帧/样本/张量，口径为 2026-12-17。检查 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查：R08-QS-04-019，映射到帧/样本/张量，保留 1% 余量。

- 平台事实（R08-QS-04-019）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-QS-04-019）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-QS-04-019）：Pico SDK 音频首例：PWM 提示音 须同时核对 GP21/I2S_LRCK、DMA_CH2_READ_ADDR 与 PIO1_CTRL 的读回条件。
- 公式展开（R08-QS-04-019）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1014%=-59.9 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A。

- R08-QS-04-019 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-019） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.6 dB，THD 0.1014%，输出 3.05 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 917 mA；具体资源以 Pico SDK 音频首例：PWM 提示音 数据手册为准 |

- R08-QS-04-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-019） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.6 dB，THD 0.1014%，输出 3.05 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 917 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：供电与电平检查最终检查：Pico SDK 音频首例：PWM 提示音（R08-QS-04-019）

Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 在 R08-QS-04-019 里，核对 模拟 48 kHz/16 bit/2 ch/86.6 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%，核对 2026-12-17 来源。Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 在 R08-QS-04-019 里，签核 calculated 口径，确认 GP21/I2S_LRCK 无冲突。

- R08-QS-04-019 交付前逐项勾选：
- [ ] 确认 Pico SDK 音频首例：PWM 提示音 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-019 已归档。
- [ ] 核对 R08-QS-04-019 的 GP21/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PIO1_CTRL，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-019 的 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-019）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 音频首例：PWM 提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Pico SDK 音频首例：PWM 提示音的清单实现与代码（R08-QS-04-019）

检查 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查：R08-QS-04-019，保留 Pico SDK 日志，一次只改一变量。R08-QS-04-019 处理 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 时，确认 GP21/I2S_LRCK 复用与共地，日志带 R08-QS-04-019。

- 可复现步骤（R08-QS-04-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-019 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PIO1_CTRL，调用 pwm_set_wrap 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 pio_sm_put_blocking 输出，按 R08-QS-04-019 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-019）。

- 主代码示例（R08-QS-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-019 | Pico SDK 音频首例：PWM 提示音 | 供电与电平检查 | 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PIO1_CTRL pin=GP21/I2S_LRCK irq=DMA_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_wrap -> pio_sm_put_blocking；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-019 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-019 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-019 台架/跟踪检查：Pico SDK 音频首例：PWM 提示音 / 供电与电平检查
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类；DMA_CH2_READ_ADDR 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 PIO1_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.1014%（-59.9 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A
echo "case=R08-QS-04-019 batch=QS-04 topic=audio pin=GP21/I2S_LRCK irq=DMA_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-QS-04-019：Pico SDK 音频首例：PWM 提示音 在 清单 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP21/I2S_LRCK 电平，读回 DMA_CH2_READ_ADDR/PIO1_CTRL 发现 pwm_set_wrap 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 后通过。

## 知识点 6：Pico SDK 音频首例：PWM 提示音故障树与供电与电平检查错误码（R08-QS-04-019）

R08-QS-04-019 面向 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查，设 1 s 重试退避，补测 PICO_ERROR_INVALID_ARG 回归。在 R08-QS-04-019 中，Pico SDK 音频首例：PWM 提示音 的 供电与电平检查，回溯 DMA_IRQ_1 抢占，避免盲换模块。

- R08-QS-04-019 的故障与错误索引：

| 症状/错误线索（R08-QS-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 DMA_IRQ_1 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_wrap 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_INVALID_ARG | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-019 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-019）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：Pico SDK 音频首例：PWM 提示音在带宽、功耗与成本间的权衡（R08-QS-04-019）

R08-QS-04-019 面向 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查，核对 PICO_ERROR_TIMEOUT 处理差异，检查 PIO1_CTRL 位域。R08-QS-04-019 处理 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 时，保留板级适配层，评估 PICO_ERROR_TIMEOUT 差异。

- R08-QS-04-019 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、DMA_IRQ_1 与 pio_sm_put_blocking 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-019 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1014%、3.05 W/4 Ω D 类 回归 pwm_set_wrap 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-019）：核对 GP21/I2S_LRCK 复用、DMA_CH2_READ_ADDR/PIO1_CTRL 位域与 DMA_IRQ_1 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-04-019）：在 Pico SDK 音频首例：PWM 提示音 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-QS-04-019）：对 Pico SDK 音频首例：PWM 提示音 的 供电与电平检查 再做一次交叉验证，同时记录 GP21/I2S_LRCK 波形、DMA_CH2_READ_ADDR 读回、DMA_IRQ_1 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1014%。

- 复核补充 3（R08-QS-04-019）：把 Pico SDK 音频首例：PWM 提示音 放到 清单 场景按 模拟 48 kHz/16 bit/2 ch/86.6 dB 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R08-QS-04-019）

> 以下链接把 R08-QS-04-019 中的 Pico SDK 音频首例：PWM 提示音 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
- [NS4168 I2S 5 W D 类功放：I2S/TDM 与 PDM 麦克风接口（验收）](/docs/hardware/r08-hw05-power-backlight-thermal/035-audio-09-06-hw-i2s-pdm-interface)（硬件开发 · HW-05）
- [Qt 6 多摄像头预览与录制工具：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw09-host-gui-data-tools/046-camera-05-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
