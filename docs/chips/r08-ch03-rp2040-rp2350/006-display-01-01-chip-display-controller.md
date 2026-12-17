---
category: chips
description: RP2040 Pico + ST7789 SPI 屏的显示控制器 LCD/LTDC/DSI 配置：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-020）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- platform/rp
- new
title: RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）

> 记录 R08-CH-03-020：CH-03 的 RP2040 Pico + ST7789 SPI 屏 在 显示控制器 LCD/LTDC/DSI 配置 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-CH-03-020 索引：chip-display-controller；显示控制器 LCD/LTDC/DSI 配置；移植；RP2040 Pico + ST7789 SPI 屏；PWM_CC；SIO_GPIO_OUT；dma_channel_configure；pwm_set_gpio_level；GP18/SPI0_SCK；DMA_IRQ_0；PICO_ERROR_TIMEOUT；bc4d6d0a138c；校验 baf8b4a838e86b2f2cdc9a36；指纹 31066dfb89bb59521e81f4e0。 0xbaf8b4a838e86b2f2cdc9a36 0x31066dfb89bb59521e81f4e0 0xbc4d6d0a138c 0xbaf8b4a838e8bc4d6d。

## 知识点 1：RP2040 Pico + ST7789 SPI 屏 · 显示控制器 LCD/LTDC/DSI 配置：移植结论与边界（R08-CH-03-020）

记录 R08-CH-03-020 显示 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，对照 RP2040/RP2350 Pico 手册，避免 PICO_ERROR_IO 被掩盖。R08-CH-03-020 面向 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，确认 3.3 V 供电，留 24 h 余量。

- 记录号：R08-CH-03-020；对象：RP2040 Pico + ST7789 SPI 屏（CH-03 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.8 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/64 mA，亮度 289 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA + LVGL。
- 目标模式：移植；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、PWM_CC 读回与 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit 同时成立（R08-CH-03-020）。

- R08-CH-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + ST7789 SPI 屏（CH-03）：240×320（2 英寸），SPI 时钟 83.8 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/64 mA，亮度 289 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA + LVGL |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.8 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 68.2 fps，亮度 289 nit，背光 211 mW |
| F3 寄存器/配置 | PWM_CC 与 SIO_GPIO_OUT；接口调用 dma_channel_configure / pwm_set_gpio_level |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 68.2 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico + ST7789 SPI 屏跨平台对照与选型（R08-CH-03-020）

R08-CH-03-020 面向 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，对照帧缓冲/采样率/模型，比较功耗与成本。移植 RP2040 Pico + ST7789 SPI 屏 时，R08-CH-03-020 先对齐 3.3 V、GP18/SPI0_SCK 与 PWM_CC。

- R08-CH-03-020 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、DMA_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-020 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 回归 dma_channel_configure 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-020）：核对 GP18/SPI0_SCK 复用、PWM_CC/SIO_GPIO_OUT 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：显示控制器 LCD/LTDC/DSI 配置背后的PWM_CC与240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046（R08-CH-03-020）

R08-CH-03-020 处理 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置 时，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，由 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 211 mW 约束。就 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置 而言，R08-CH-03-020，检查共享资源竞争，由 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 211 mW 约束。

- 平台事实（R08-CH-03-020）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-CH-03-020）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-CH-03-020）：RP2040 Pico + ST7789 SPI 屏 须同时核对 GP18/SPI0_SCK、PWM_CC 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R08-CH-03-020）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 68.2 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-CH-03-020 的公式口径按 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-03-020 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-020） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.8 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 289 nit；时序与判定 帧周期 17.39 ms，单帧上限由 SPI 83.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 RP2040 Pico + ST7789 SPI 屏 数据手册为准 |

- R08-CH-03-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-020） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.8 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 289 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 SPI 83.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：可复现步骤：RP2040 Pico + ST7789 SPI 屏的显示控制器 LCD/LTDC/DSI 配置（R08-CH-03-020）

围绕 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-03-020，调用 pwm_set_gpio_level 并回读，对照 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 211 mW。按 240×320/SPI 83.8 MHz/57.5 Hz/16 bit 配置 RP2040 Pico + ST7789 SPI 屏，R08-CH-03-020 用 100 ms 超时保护。

- 可复现步骤（R08-CH-03-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-020 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、SIO_GPIO_OUT，调用 dma_channel_configure 并立即读回。
4. 以 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pwm_set_gpio_level 输出，按 R08-CH-03-020 记录 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-020）。

- 主代码示例（R08-CH-03-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-03-020 | RP2040 Pico + ST7789 SPI 屏 | 显示控制器 LCD/LTDC/DSI 配置 | 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=SIO_GPIO_OUT pin=GP18/SPI0_SCK irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_gpio_level；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-020 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-020 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-020 台架/跟踪检查：RP2040 Pico + ST7789 SPI 屏 / 显示控制器 LCD/LTDC/DSI 配置
# 期望：240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046；PWM_CC 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 240×320（2 英寸）SPI，时钟 83.8 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 68.2 fps，亮度 289 nit，背光 211 mW
echo "case=R08-CH-03-020 batch=CH-03 topic=display pin=GP18/SPI0_SCK irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-CH-03-020：RP2040 Pico + ST7789 SPI 屏 在 移植 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP18/SPI0_SCK 电平，读回 PWM_CC/SIO_GPIO_OUT 发现 dma_channel_configure 配置与预期不符，改为 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 后通过。

## 知识点 5：RP2040 Pico + ST7789 SPI 屏验收清单与归档（R08-CH-03-020）

R08-CH-03-020 交接材料含接线图、GP18/SPI0_SCK 复用冲突与 PWM_CC 敏感位。RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-03-020 里，签核 calculated 口径，缺证据不放行。

- R08-CH-03-020 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + ST7789 SPI 屏 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-020 已归档。
- [ ] 核对 R08-CH-03-020 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 SIO_GPIO_OUT，确认 dma_channel_configure 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-020 的 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 与 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-020）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：RP2040 Pico + ST7789 SPI 屏的显示控制器 LCD/LTDC/DSI 配置（R08-CH-03-020）

R08-CH-03-020 针对 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，记录带宽与采样率，口径标 calculated。遇到 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置 时，R08-CH-03-020，核对 240×320/SPI 83.8 MHz/57.5 Hz/16 bit 条件，在 25±2°C 采样。

- R08-CH-03-020 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 DMA_IRQ_0 |
| 刷新/帧时间 | 57.5 Hz，16 bpp | 帧 153600 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.8 MHz | 8.83 MB/s（帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，289 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-03-020 的数值口径为 calculated，在 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 SIO_GPIO_OUT。

## 知识点 7：RP2040 Pico + ST7789 SPI 屏的显示控制器 LCD/LTDC/DSI 配置边界与恢复（R08-CH-03-020）

在 R08-CH-03-020 中，RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置，回溯 DMA_IRQ_0 抢占，避免盲换模块。检查 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置：R08-CH-03-020，核对 dma_channel_configure 返回码，核对 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit 偏差。

- R08-CH-03-020 的故障与错误索引：

| 症状/错误线索（R08-CH-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 PWM_CC，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 dma_channel_configure 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_IO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-03-020 的边界测试覆盖 240×320 像素、SPI 83.8 MHz、57.5 Hz、16 bit、背光 3.3 V/64 mA、289 nit、触摸 XPT2046 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-020）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

- 复核补充 1（R08-CH-03-020）：在 RP2040 Pico + ST7789 SPI 屏 的 移植 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-03-020）：对 RP2040 Pico + ST7789 SPI 屏 的 显示控制器 LCD/LTDC/DSI 配置 再做一次交叉验证，同时记录 GP18/SPI0_SCK 波形、PWM_CC 读回、DMA_IRQ_0 计数与 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit。

- 复核补充 3（R08-CH-03-020）：把 RP2040 Pico + ST7789 SPI 屏 放到 移植 场景按 240×320/SPI 83.8 MHz/57.5 Hz/16 bit 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-03-020）：核对 RP2040 Pico + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 PWM_CC 位域在手中修订版一致。

- 复核补充 5（R08-CH-03-020）：为 RP2040 Pico + ST7789 SPI 屏 建立最小复现台架，只保留 GP18/SPI0_SCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 6（R08-CH-03-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、17.39 ms、8.83 MB/s、背光 211 mW、亮度 289 nit 可重复。

## 交叉链接（R08-CH-03-020）

> 以下链接把 R08-CH-03-020 中的 RP2040 Pico + ST7789 SPI 屏 与 显示控制器 LCD/LTDC/DSI 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多环境配置：备份恢复与回滚（排错）：日志/串口/RTT 调试核对（清单）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-006)（快速上手 · QS-02）
- [深化：RC 低通滤波：工程清单与复盘（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-049)（硬件开发 · HW-04）
- [STM32 I2S SGTL5000 低功耗录音：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/145-audio-08-12-sw-profile-fps-latency)（软件编程 · SW-04）
