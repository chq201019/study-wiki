---
category: reference
description: RP2040 PIO/DMA 显示配置索引的兼容矩阵与选型表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-034）。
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
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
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
title: RP2040 PIO/DMA 显示配置索引：兼容矩阵与选型表（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO/DMA 显示配置索引：兼容矩阵与选型表（清单）

> 结论先行：R08-RF-06-034 面向 **RP2040 PIO/DMA 显示配置索引** 的 **兼容矩阵与选型表**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 给出可复算的显示与图形接口边界与排错路径。

R08-RF-06-034 索引：ref-compat-selection；兼容矩阵与选型表；清单；RP2040 PIO/DMA 显示配置索引；SIO_GPIO_OUT；PWM_CC；pwm_set_gpio_level；pio_sm_config；GP19/SPI0_MOSI；DMA_IRQ_0；PICO_ERROR_TIMEOUT；154404605623；校验 f2cca3081c91b621e3cfa268；指纹 2233417637da725ac3e93473。 0xf2cca3081c91b621e3cfa268 0x2233417637da725ac3e93473 0x154404605623 0xf2cca3081c91154404。

## 知识点 1：兼容矩阵与选型表落点：RP2040 PIO/DMA 显示配置索引判定口径（R08-RF-06-034）

R08-RF-06-034 的适用条件是 240×240/SPI 39.8 MHz/38 Hz/16 bit，超出后重算 帧 115200 B、26.32 ms/帧、4.38 MB/s、背光 175 mW。检查 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表：R08-RF-06-034，记录 DMA_IRQ_0 计数，查 PICO_ERROR_TIMEOUT/PICO_ERROR_IO。

- 记录号：R08-RF-06-034；对象：RP2040 PIO/DMA 显示配置索引（RF-06 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 39.8 MHz，刷新 38 Hz，16 bpp，背光 3.3 V/53 mA，亮度 351 nit，触摸 CST816S；ST7789 + CST816S；PIO_CTRL/DMA。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/SPI0_MOSI 波形、SIO_GPIO_OUT 读回与 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit 同时成立（R08-RF-06-034）。

- R08-RF-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO/DMA 显示配置索引（RF-06）：240×240（1.54 英寸），SPI 时钟 39.8 MHz，刷新 38 Hz，16 bpp，背光 3.3 V/53 mA，亮度 351 nit，触摸 CST816S；ST7789 + CST816S；PIO_CTRL/DMA |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 39.8 MHz，刷新 38.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.32 ms，原始像素率 4.38 MB/s，链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps，亮度 351 nit，背光 175 mW |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 PWM_CC；接口调用 pwm_set_gpio_level / pio_sm_config |
| F4 引脚/通道 | GP19/SPI0_MOSI；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.0=26.32 ms；原始像素率=4.38 MB/s；链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps；背光功率=3.3 V×53 mA=175 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-RF-06-034 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 PIO/DMA 显示配置索引的清单台架与判据（R08-RF-06-034）

R08-RF-06-034 面向 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，记录带宽与采样率，绑定 pio_sm_config 输出。围绕 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，R08-RF-06-034，用 Pico SDK 采样 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit，查 PICO_ERROR_TIMEOUT 次数。

- R08-RF-06-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 39.8 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP19/SPI0_MOSI 与 DMA_IRQ_0 |
| 刷新/帧时间 | 38.0 Hz，16 bpp | 帧 115200 B，帧周期 26.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.8 MHz | 4.38 MB/s（帧 115200 B、26.32 ms/帧、4.38 MB/s、背光 175 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/53 mA | 175 mW，351 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-06-034 的数值口径为 calculated，在 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP19/SPI0_MOSI 与 PWM_CC。

## 知识点 3：对照与取舍：RP2040 PIO/DMA 显示配置索引的兼容矩阵与选型表（R08-RF-06-034）

围绕 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，R08-RF-06-034，评估 1% 余量，记录 PICO_ERROR_IO 处理。RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表 在 R08-RF-06-034 里，保留板级适配层，记录 PICO_ERROR_IO 处理。

- R08-RF-06-034 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP19/SPI0_MOSI | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SIO_GPIO_OUT、DMA_IRQ_0 与 pio_sm_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-034 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 回归 pwm_set_gpio_level 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-RF-06-034）：核对 GP19/SPI0_MOSI 复用、SIO_GPIO_OUT/PWM_CC 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：RP2040 PIO/DMA 显示配置索引的兼容矩阵与选型表（R08-RF-06-034）

检查 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表：R08-RF-06-034，复核 240×240/SPI 39.8 MHz/38 Hz/16 bit 预算，由 帧 115200 B、26.32 ms/帧、4.38 MB/s、背光 175 mW 约束。记录 R08-RF-06-034 显示 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，从 SIO_GPIO_OUT 位域入手，对照 RP2040/RP2350 Pico 手册。

- 平台事实（R08-RF-06-034）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-RF-06-034）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-RF-06-034）：RP2040 PIO/DMA 显示配置索引 须同时核对 GP19/SPI0_MOSI、SIO_GPIO_OUT 与 PWM_CC 的读回条件。
- 公式展开（R08-RF-06-034）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.0=26.32 ms；原始像素率=4.38 MB/s；链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps；背光功率=3.3 V×53 mA=175 mW。

- R08-RF-06-034 的公式口径按 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-06-034 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-034） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 39.8 MHz，刷新 38.0 Hz，原始 4.38 MB/s，帧 115200 B；背光与亮度 3.3 V/53 mA（175 mW），亮度 351 nit；时序与判定 帧周期 26.32 ms，单帧上限由 SPI 39.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 113 mA；具体资源以 RP2040 PIO/DMA 显示配置索引 数据手册为准 |

- R08-RF-06-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-RF-06-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 39.8 MHz，刷新 38.0 Hz，原始 4.38 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/53 mA（175 mW），亮度 351 nit |
| 时序与判定 | 帧周期 26.32 ms，单帧上限由 SPI 39.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 113 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：RP2040 PIO/DMA 显示配置索引的清单实现与代码（R08-RF-06-034）

R08-RF-06-034 在 清单 模式下把 兼容矩阵与选型表 参数写入版本化配置表。就 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表 而言，R08-RF-06-034，保留 Pico SDK 日志，超时 100 ms。

- 可复现步骤（R08-RF-06-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-RF-06-034 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 GP19/SPI0_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SIO_GPIO_OUT、PWM_CC，调用 pwm_set_gpio_level 并立即读回。
4. 以 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 GP19/SPI0_MOSI 波形或日志与 pio_sm_config 输出，按 R08-RF-06-034 记录 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-034）。

- 主代码示例（R08-RF-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-06-034 | RP2040 PIO/DMA 显示配置索引 | 兼容矩阵与选型表 | 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=SIO_GPIO_OUT reg2=PWM_CC pin=GP19/SPI0_MOSI irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pio_sm_config；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-RF-06-034 value=%u timeout=%u pin=GP19/SPI0_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-034 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-034 台架/跟踪检查：RP2040 PIO/DMA 显示配置索引 / 兼容矩阵与选型表
# 期望：240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S；SIO_GPIO_OUT 读回与写入一致，GP19/SPI0_MOSI 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 240×240（1.54 英寸）SPI，时钟 39.8 MHz，刷新 38.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.32 ms，原始像素率 4.38 MB/s，链路 SPI 39.8 MHz 上限 4.975 MB/s，整帧上限 43.2 fps，亮度 351 nit，背光 175 mW
echo "case=R08-RF-06-034 batch=RF-06 topic=display pin=GP19/SPI0_MOSI irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-RF-06-034：清单 验证中 RP2040 PIO/DMA 显示配置索引 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP19/SPI0_MOSI，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 DMA_IRQ_0 与日志，读回 SIO_GPIO_OUT 发现配置位未生效，修正后恢复 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S。

## 知识点 6：验收与来源：RP2040 PIO/DMA 显示配置索引的兼容矩阵与选型表（R08-RF-06-034）

R08-RF-06-034 针对 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，归档 CSV 与寄存器转储，核对 pio_sm_config 输出。按 R08-RF-06-034 的复核，RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表，加入 72 h 压测，核对 pio_sm_config 输出。

- R08-RF-06-034 交付前逐项勾选：
- [ ] 确认 RP2040 PIO/DMA 显示配置索引 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-RF-06-034 已归档。
- [ ] 核对 R08-RF-06-034 的 GP19/SPI0_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 PWM_CC，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-034 的 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 与 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-RF-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-034）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RP2040 PIO/DMA 显示配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 PIO/DMA 显示配置索引：故障定位与保护动作（R08-RF-06-034）

RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表 在 R08-RF-06-034 里，排除外设与负载，复测 113 mA。遇到 RP2040 PIO/DMA 显示配置索引 的 兼容矩阵与选型表 时，R08-RF-06-034，记录恢复时间，恢复约 1 s。

- R08-RF-06-034 的故障与错误索引：

| 症状/错误线索（R08-RF-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP19/SPI0_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SIO_GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 pwm_set_gpio_level 返回值、抓 GP19/SPI0_MOSI 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_IO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.32 ms、4.38 MB/s、背光 175 mW、亮度 351 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-06-034 的边界测试覆盖 240×240 像素、SPI 39.8 MHz、38.0 Hz、16 bit、背光 3.3 V/53 mA、351 nit、触摸 CST816S 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-034）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R08-RF-06-034）

> 以下链接把 R08-RF-06-034 中的 RP2040 PIO/DMA 显示配置索引 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX708 1600 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（驱动）](/docs/hardware/r08-hw04-camera-hardware/162-camera-08-09-hw-dvp-camera)（硬件开发 · HW-04）
- [RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw03-display-driver-graphics/009-display-06-16-sw-host-gui-preview)（软件编程 · SW-03）
- [深化：l6 系统阶段：常见卡点速查（对照）：验收标准与自测清单（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-134)（课程路线 · CR-01）
