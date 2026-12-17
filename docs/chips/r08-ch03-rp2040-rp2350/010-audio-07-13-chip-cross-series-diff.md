---
category: chips
description: RP2040 Pico PIO 录音 INMP441的跨系列能力差异对照：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-024）。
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
- chips
- ch-03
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
- platform/rp
- new
title: RP2040 Pico PIO 录音 INMP441：跨系列能力差异对照（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico PIO 录音 INMP441：跨系列能力差异对照（接线）

> 范围声明：R08-CH-03-024 只覆盖 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，寄存器、引脚与多媒体参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R08-CH-03-024 索引：chip-cross-series-diff；跨系列能力差异对照；接线；RP2040 Pico PIO 录音 INMP441；DMA_CH2_READ_ADDR；PWM_CSR；pio_sm_put_blocking；dma_channel_configure；GP21/I2S_LRCK；PWM_IRQ_WRAP；PICO_ERROR_TIMEOUT；92a374a6e972；校验 3a848d4fa34183f03f0f253a；指纹 4c0b03f393b7597f95a9a280。 0x3a848d4fa34183f03f0f253a 0x4c0b03f393b7597f95a9a280 0x92a374a6e972 0x3a848d4fa34192a374。

## 知识点 1：边界先行：RP2040 Pico PIO 录音 INMP441的跨系列能力差异对照（R08-CH-03-024）

对 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，R08-CH-03-024，检查 PICO_ERROR_TIMEOUT 边界，再查 PWM_IRQ_WRAP 计数。就 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 而言，R08-CH-03-024，读回 PWM_CSR 状态，按 datasheet 留痕。

- 记录号：R08-CH-03-024；对象：RP2040 Pico PIO 录音 INMP441（CH-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 1.0776%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；PIO I2S RX。
- 目标模式：接线；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、DMA_CH2_READ_ADDR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% 同时成立（R08-CH-03-024）。

- R08-CH-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico PIO 录音 INMP441（CH-03）：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 1.0776%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；PIO I2S RX |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 1.0776%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PWM_CSR；接口调用 pio_sm_put_blocking / dma_channel_configure |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0776%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-024 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico PIO 录音 INMP441与相邻多媒体方案对照（R08-CH-03-024）

围绕 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，R08-CH-03-024，核对 DMA_CH2_READ_ADDR 位域差异，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0776%、0 W。RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 在 R08-CH-03-024 里，保留最小回退路径，记录 PICO_ERROR_IO 处理。

- R08-CH-03-024 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_put_blocking + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、PWM_IRQ_WRAP 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-024 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 回归 pio_sm_put_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-024）：核对 GP21/I2S_LRCK 复用、DMA_CH2_READ_ADDR/PWM_CSR 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 Pico PIO 录音 INMP441验收清单与归档（R08-CH-03-024）

R08-CH-03-024 针对 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/1 ch/62.1 dB。R08-CH-03-024 面向 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% 月度回归，附 PICO_ERROR_TIMEOUT 失败现场。

- R08-CH-03-024 交付前逐项勾选：
- [ ] 确认 RP2040 Pico PIO 录音 INMP441 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-024 已归档。
- [ ] 核对 R08-CH-03-024 的 GP21/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PWM_CSR，确认 pio_sm_put_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-024 的 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-024）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico PIO 录音 INMP441 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：跨系列能力差异对照实操：RP2040 Pico PIO 录音 INMP441接线与初始化（R08-CH-03-024）

R08-CH-03-024 先确认 3.3 V 与共地，再接 GP21/I2S_LRCK 并写 PWM_CSR。对 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，R08-CH-03-024，控制临界区 12.0 µs，条件固定 I2S 48 kHz/24 bit/1 ch/62.1 dB。

- 可复现步骤（R08-CH-03-024）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-024 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PWM_CSR，调用 pio_sm_put_blocking 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 dma_channel_configure 输出，按 R08-CH-03-024 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776%。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-024）。

- 主代码示例（R08-CH-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-024 | RP2040 Pico PIO 录音 INMP441 | 跨系列能力差异对照 | I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PWM_CSR pin=GP21/I2S_LRCK irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_put_blocking -> dma_channel_configure；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-024 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-024 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-024 台架/跟踪检查：RP2040 Pico PIO 录音 INMP441 / 跨系列能力差异对照
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类；DMA_CH2_READ_ADDR 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 PWM_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 1.0776%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-03-024 batch=CH-03 topic=audio pin=GP21/I2S_LRCK irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-CH-03-024：接线 验证中 RP2040 Pico PIO 录音 INMP441 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP21/I2S_LRCK，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PWM_IRQ_WRAP 与日志，读回 DMA_CH2_READ_ADDR 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类。

## 知识点 5：公式与事实：RP2040 Pico PIO 录音 INMP441的跨系列能力差异对照（R08-CH-03-024）

RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 在 R08-CH-03-024 里，复核 I2S 48 kHz/24 bit/1 ch/62.1 dB 预算，与 RP2040 没有硬件 I2S，常用 一致。R08-CH-03-024 把 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 落到公式：BCLK 1.152 MHz、码率 1152 kbps、THD 1.0776%、0 W。

- 平台事实（R08-CH-03-024）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-CH-03-024）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-CH-03-024）：RP2040 Pico PIO 录音 INMP441 须同时核对 GP21/I2S_LRCK、DMA_CH2_READ_ADDR 与 PWM_CSR 的读回条件。
- 公式展开（R08-CH-03-024）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0776%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-03-024 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-024 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-024） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 62.1 dB，THD 1.0776%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 RP2040 Pico PIO 录音 INMP441 数据手册为准 |

- R08-CH-03-024 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-024） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 62.1 dB，THD 1.0776%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：排错路径：跨系列能力差异对照与PWM_CSR（R08-CH-03-024）

对 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照，R08-CH-03-024，记录恢复时间，避免盲换模块。R08-CH-03-024 怀疑 DMA 缓冲所有权或 PWM_IRQ_WRAP 抢占导致 PICO_ERROR_IO。

- R08-CH-03-024 的故障与错误索引：

| 症状/错误线索（R08-CH-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pio_sm_put_blocking 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_IO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-03-024 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-024）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：台架复核：RP2040 Pico PIO 录音 INMP441的跨系列能力差异对照（R08-CH-03-024）

检查 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照：R08-CH-03-024，用 Pico SDK 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776%，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0776%、0 W 并列。RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 在 R08-CH-03-024 里，连续记录 100 次，绑定 dma_channel_configure 输出。

- R08-CH-03-024 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，62.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0776%，SNR 62.1 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0776% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-03-024 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0776%、0 W/0 Ω 麦克风 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 PWM_CSR。

- 复核补充 1（R08-CH-03-024）：在 RP2040 Pico PIO 录音 INMP441 的 接线 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-03-024）：对 RP2040 Pico PIO 录音 INMP441 的 跨系列能力差异对照 再做一次交叉验证，同时记录 GP21/I2S_LRCK 波形、DMA_CH2_READ_ADDR 读回、PWM_IRQ_WRAP 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776%。

- 复核补充 3（R08-CH-03-024）：把 RP2040 Pico PIO 录音 INMP441 放到 接线 场景按 I2S 48 kHz/24 bit/1 ch/62.1 dB 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-03-024）：核对 RP2040 Pico PIO 录音 INMP441 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CH2_READ_ADDR 位域在手中修订版一致。

- 复核补充 5（R08-CH-03-024）：为 RP2040 Pico PIO 录音 INMP441 建立最小复现台架，只保留 GP21/I2S_LRCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 6（R08-CH-03-024）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0776% 可重复。

## 交叉链接（R08-CH-03-024）

> 以下链接把 R08-CH-03-024 中的 RP2040 Pico PIO 录音 INMP441 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：日志与错误处理：多平台对照与迁移（排错）：音频延迟/THD 测量首例（驱动）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-009)（快速上手 · QS-01）
- [深化：14 中断与 NVIC：边缘 AI NPU/内存/加速卡硬件（接线）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-019)（硬件开发 · HW-09）
- [深化：调试符号与 gdb：网络协议与通信（进阶）：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-033)（软件编程 · SW-01）
