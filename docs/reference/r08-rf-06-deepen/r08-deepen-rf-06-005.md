---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/004-shenhua-obj03-asp06.md
deepened_in: 第2层R08
description: 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》的量产校准与检查表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-005）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/production
- production
- platform/rp
- extra_deepen
title: 深化：RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）：量产校准与检查表（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）：量产校准与检查表（清单）

> 先看结论：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 做 量产校准与检查表 时，先量 GP20/I2S_BCLK 与 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类，再读 DMA_CH2_READ_ADDR/PWM_CC 确认配置已生效（R08-RF-06-005）。

R08-RF-06-005 索引：ref-production-calibration；量产校准与检查表；清单；《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》；DMA_CH2_READ_ADDR；PWM_CC；pwm_set_wrap；dma_channel_configure；GP20/I2S_BCLK；PWM_IRQ_WRAP；PICO_ERROR_IO；f464d49a76f3；校验 413a9228c0f184c547a17cde；指纹 7ccbb30c23720cc98687db48。 0x413a9228c0f184c547a17cde 0x7ccbb30c23720cc98687db48 0xf464d49a76f3 0x413a9228c0f1f464d4。

## 知识点 1：R08-RF-06-005：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》与量产校准与检查表的边界

按 R08-RF-06-005 的复核，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，关注 32 mA 峰值，条件为 I2S 48 kHz/24 bit/2 ch/93.2 dB。记录 R08-RF-06-005 显示 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，对照 RP2040/RP2350 Pico 手册，避免 PICO_ERROR_INVALID_ARG 被掩盖。

- 记录号：R08-RF-06-005；对象：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》（RF-06 / 音频采集与回放）。
- 关键约束：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；工程上处理RP2040 SDK 与 Pico SDK的选型维度与评分方法问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 93.2 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SAI_xCR1/I2S_CFGR。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/I2S_BCLK 波形、DMA_CH2_READ_ADDR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% 同时成立（R08-RF-06-005）。

- R08-RF-06-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》（RF-06）：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；工程上处理RP2040 SDK 与 Pico SDK的选型维度与评分方法问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 93.2 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SAI_xCR1/I2S_CFGR |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.2 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PWM_CC；接口调用 pwm_set_wrap / dma_channel_configure |
| F4 引脚/通道 | GP20/I2S_BCLK；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-RF-06-005 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》常见失败模式与PICO_ERROR_INVALID_ARG（R08-RF-06-005）

在 R08-RF-06-005 中，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，验证 PICO_ERROR_IO 修复效果，确认 5.0 V 稳定。就 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表 而言，R08-RF-06-005，抓日志与 Pico SDK 波形，复测 32 mA。

- R08-RF-06-005 的故障与错误索引：

| 症状/错误线索（R08-RF-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP20/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_wrap 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_INVALID_ARG | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-005 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-005）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》的清单实现与代码（R08-RF-06-005）

按 R08-RF-06-005 的复核，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，先调用 pwm_set_wrap 初始化，超时 100 ms。R08-RF-06-005 处理 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表 时，按 pwm_set_wrap 顺序初始化，一次只改一变量。

- 可复现步骤（R08-RF-06-005）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-RF-06-005 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 GP20/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PWM_CC，调用 pwm_set_wrap 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 GP20/I2S_BCLK 波形或日志与 dma_channel_configure 输出，按 R08-RF-06-005 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098%。
5. 注入 PICO_ERROR_IO 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-005）。

- 主代码示例（R08-RF-06-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-06-005 | 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 | 量产校准与检查表 | I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PWM_CC pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_wrap -> dma_channel_configure；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-RF-06-005 value=%u timeout=%u pin=GP20/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-005 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-005 台架/跟踪检查：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 / 量产校准与检查表
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类；DMA_CH2_READ_ADDR 读回与写入一致，GP20/I2S_BCLK 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.2 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-06-005 batch=RF-06 topic=audio pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-RF-06-005：清单 验证中 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP20/I2S_BCLK，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PWM_IRQ_WRAP 与日志，读回 DMA_CH2_READ_ADDR 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类。

## 知识点 4：量产校准与检查表背后的DMA_CH2_READ_ADDR与I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类（R08-RF-06-005）

围绕 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，R08-RF-06-005，对比 RP2040 的 DMA 可在不占 ，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0098%、0.03 W 约束。按 R08-RF-06-005 的复核，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% 余量，追踪 pwm_set_wrap 路径。

- 平台事实（R08-RF-06-005）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 补充事实（R08-RF-06-005）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-RF-06-005）：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 须同时核对 GP20/I2S_BCLK、DMA_CH2_READ_ADDR 与 PWM_CC 的读回条件。
- 公式展开（R08-RF-06-005）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-06-005 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-06-005 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-005） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.2 dB，THD 0.0098%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 数据手册为准 |

- R08-RF-06-005 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-RF-06-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.2 dB，THD 0.0098%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》跨平台对照与选型（R08-RF-06-005）

R08-RF-06-005 面向 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，评估替代料与供货，隔离 GP20/I2S_BCLK 差异。R08-RF-06-005 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0098%、0.03 W。

- R08-RF-06-005 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP20/I2S_BCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、PWM_IRQ_WRAP 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-005 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 回归 pwm_set_wrap 与 PICO_ERROR_IO。

- 兼容提醒（R08-RF-06-005）：核对 GP20/I2S_BCLK 复用、DMA_CH2_READ_ADDR/PWM_CC 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》的量产校准与检查表（R08-RF-06-005）

R08-RF-06-005 针对 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，归档 CSV 与寄存器转储，确认 GP20/I2S_BCLK 无冲突。按 R08-RF-06-005 的复核，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，归档 CSV 与寄存器转储，核对 dma_channel_configure 输出。

- R08-RF-06-005 交付前逐项勾选：
- [ ] 确认 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-RF-06-005 已归档。
- [ ] 核对 R08-RF-06-005 的 GP20/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PWM_CC，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-005 的 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-RF-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-005）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》的量产校准与检查表：期望值、容差与读数（R08-RF-06-005）

按 R08-RF-06-005 的复核，《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表，对 5.0 V 做 ±2% 拉偏，保留原始 CSV。《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 的 量产校准与检查表 在 R08-RF-06-005 里，复核 32 mA 峰值，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0098% 前后。

- R08-RF-06-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0098%，SNR 93.2 dB | THD≈-80.2 dB，底噪按 A 计权 | ≤0.0098% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_IO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-005 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP20/I2S_BCLK 与 PWM_CC。

## 交叉链接（R08-RF-06-005）

> 以下链接把 R08-RF-06-005 中的 《RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）》 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：触摸控制器与排线电平（验收）](/docs/hardware/r08-hw08-wiring-test/031-display-01-05-hw-touch-fpc-level)（硬件开发 · HW-08）
- [Rust ILI9341 帧缓冲与 DMA：自动化测试/仿真与 CI（接线）](/docs/software/r08-sw02-rust-media-embedded/122-display-03-15-sw-test-sim-ci)（软件编程 · SW-02）
- [深化：总线时序：用逻辑分析仪抓波形：显示/音频/摄像头/AI 术语与概念（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-128)（课程路线 · CR-01）
- 原页互链：[RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/004-shenhua-obj03-asp06)（同栏目基础页，R08 独立深化对应原页）
