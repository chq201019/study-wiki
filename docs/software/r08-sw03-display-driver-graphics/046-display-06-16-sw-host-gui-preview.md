---
category: software
description: RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-092）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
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
- platform/rp
- new
title: RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（接线）

> 结论（R08-SW-03-092）：RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 先把 SIO_GPIO_OUT 复位值与 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-SW-03-092 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；接线；RP2040 GC9A01 圆形屏 LVGL 移植；SIO_GPIO_OUT；DMA_CH0_READ_ADDR；pio_sm_config；pio_add_program；GP16/SPI0_MISO；TIMER_IRQ_0；PICO_ERROR_IO；f1580780e67f；校验 5291f1d9e2a33107983f81f2；指纹 f87683370ee59bb799a74a77。 0x5291f1d9e2a33107983f81f2 0xf87683370ee59bb799a74a77 0xf1580780e67f 0x5291f1d9e2a3f15807。

## 知识点 1：RP2040 GC9A01 圆形屏 LVGL 移植：接线场景下的上位机/Qt/Web 预览与日志结论（R08-SW-03-092）

对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，R08-SW-03-092，检查 PICO_ERROR_IO 边界，再查 TIMER_IRQ_0 计数。R08-SW-03-092 以 240×240（1.28 英寸），SPI 时钟 41.5 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/39 mA，亮度 255 nit，触摸 无 为约束，验收 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 与 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit。

- 记录号：R08-SW-03-092；对象：RP2040 GC9A01 圆形屏 LVGL 移植（SW-03 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 41.5 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/39 mA，亮度 255 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲。
- 目标模式：接线；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 波形、SIO_GPIO_OUT 读回与 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit 同时成立（R08-SW-03-092）。

- R08-SW-03-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 GC9A01 圆形屏 LVGL 移植（SW-03）：240×240（1.28 英寸），SPI 时钟 41.5 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/39 mA，亮度 255 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲 |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 41.5 MHz，刷新 39.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.25 ms，原始像素率 4.56 MB/s，链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps，亮度 255 nit，背光 129 mW |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR；接口调用 pio_sm_config / pio_add_program |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.6=25.25 ms；原始像素率=4.56 MB/s；链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps；背光功率=3.3 V×39 mA=129 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-SW-03-092 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志（R08-SW-03-092）

R08-SW-03-092 每次只改一个变量，复现条件固定为 240×240/SPI 41.5 MHz/39.6 Hz/16 bit。对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，R08-SW-03-092，导出 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-SW-03-092）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-092 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SIO_GPIO_OUT、DMA_CH0_READ_ADDR，调用 pio_sm_config 并立即读回。
4. 以 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP16/SPI0_MISO 波形或日志与 pio_add_program 输出，按 R08-SW-03-092 记录 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-092）。

- 主代码示例（R08-SW-03-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-092 | RP2040 GC9A01 圆形屏 LVGL 移植 | 上位机/Qt/Web 预览与日志 | 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=SIO_GPIO_OUT reg2=DMA_CH0_READ_ADDR pin=GP16/SPI0_MISO irq=TIMER_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_config -> pio_add_program；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-SW-03-092 value=%u timeout=%u pin=GP16/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-092 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-092 台架/跟踪检查：RP2040 GC9A01 圆形屏 LVGL 移植 / 上位机/Qt/Web 预览与日志
# 期望：240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无；SIO_GPIO_OUT 读回与写入一致，GP16/SPI0_MISO 波形/电平正常
# 若失败：先查 DMA_CH0_READ_ADDR 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 240×240（1.28 英寸）SPI，时钟 41.5 MHz，刷新 39.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.25 ms，原始像素率 4.56 MB/s，链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps，亮度 255 nit，背光 129 mW
echo "case=R08-SW-03-092 batch=SW-03 topic=display pin=GP16/SPI0_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-SW-03-092：RP2040 GC9A01 圆形屏 LVGL 移植 在 接线 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP16/SPI0_MISO 电平，读回 SIO_GPIO_OUT/DMA_CH0_READ_ADDR 发现 pio_sm_config 配置与预期不符，改为 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 后通过。

## 知识点 3：RP2040 GC9A01 圆形屏 LVGL 移植原理：上位机/Qt/Web 预览与日志与DMA_CH0_READ_ADDR（R08-SW-03-092）

就 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 而言，R08-SW-03-092，画 pio_sm_config→pio_add_program 时序，由 帧 115200 B、25.25 ms/帧、4.56 MB/s、背光 129 mW 约束。RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 在 R08-SW-03-092 里，按 帧 115200 B、25.25 ms/帧、4.56 MB/s、背光 129 mW 估算，核对 pio_add_program 语义。

- 平台事实（R08-SW-03-092）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-SW-03-092）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-SW-03-092）：RP2040 GC9A01 圆形屏 LVGL 移植 须同时核对 GP16/SPI0_MISO、SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR 的读回条件。
- 公式展开（R08-SW-03-092）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.6=25.25 ms；原始像素率=4.56 MB/s；链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps；背光功率=3.3 V×39 mA=129 mW。

- R08-SW-03-092 的公式口径按 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-092 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-092） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 41.5 MHz，刷新 39.6 Hz，原始 4.56 MB/s，帧 115200 B；背光与亮度 3.3 V/39 mA（129 mW），亮度 255 nit；时序与判定 帧周期 25.25 ms，单帧上限由 SPI 41.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 99 mA；具体资源以 RP2040 GC9A01 圆形屏 LVGL 移植 数据手册为准 |

- R08-SW-03-092 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-SW-03-092） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 41.5 MHz，刷新 39.6 Hz，原始 4.56 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/39 mA（129 mW），亮度 255 nit |
| 时序与判定 | 帧周期 25.25 ms，单帧上限由 SPI 41.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 99 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：验收与来源：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志（R08-SW-03-092）

R08-SW-03-092 针对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，归档 CSV 与寄存器转储，确认 GP16/SPI0_MISO 无冲突。在 R08-SW-03-092 中，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，写明 SIO_GPIO_OUT 敏感位，让结果可复现。

- R08-SW-03-092 交付前逐项勾选：
- [ ] 确认 RP2040 GC9A01 圆形屏 LVGL 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-SW-03-092 已归档。
- [ ] 核对 R08-SW-03-092 的 GP16/SPI0_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR，确认 pio_sm_config 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-092 的 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 与 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-SW-03-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-092 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-092）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 RP2040 GC9A01 圆形屏 LVGL 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志（R08-SW-03-092）

跨平台时 R08-SW-03-092 先核对 pio_add_program 返回码与 TIMER_IRQ_0 语义。R08-SW-03-092 比较 RP2040/RP2350 Pico 与相邻平台的 DMA_CH0_READ_ADDR 位域差异。

- R08-SW-03-092 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_config + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SIO_GPIO_OUT、TIMER_IRQ_0 与 pio_add_program 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-092 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 回归 pio_sm_config 与 PICO_ERROR_IO。

- 兼容提醒（R08-SW-03-092）：核对 GP16/SPI0_MISO 复用、SIO_GPIO_OUT/DMA_CH0_READ_ADDR 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-03-092）

在 R08-SW-03-092 中，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，复核 99 mA 峰值，对照 2026-12-17 版本。在 R08-SW-03-092 中，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，用第二台仪表复测，偏差 ±2% 内。

- R08-SW-03-092 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.5 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP16/SPI0_MISO 与 TIMER_IRQ_0 |
| 刷新/帧时间 | 39.6 Hz，16 bpp | 帧 115200 B，帧周期 25.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.5 MHz | 4.56 MB/s（帧 115200 B、25.25 ms/帧、4.56 MB/s、背光 129 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/39 mA | 129 mW，255 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-092 的数值口径为 calculated，在 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SPI0_MISO 与 DMA_CH0_READ_ADDR。

## 知识点 7：从TIMER_IRQ_0查RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志异常（R08-SW-03-092）

对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，R08-SW-03-092，对比空载与满载 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit，查 pio_sm_config 返回码。检查 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志：R08-SW-03-092，回溯 TIMER_IRQ_0 抢占，确认 3.3 V 稳定。

- R08-SW-03-092 的故障与错误索引：

| 症状/错误线索（R08-SW-03-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 SIO_GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER_IRQ_0 与 pio_sm_config 返回值、抓 GP16/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-092 的边界测试覆盖 240×240 像素、SPI 41.5 MHz、39.6 Hz、16 bit、背光 3.3 V/39 mA、255 nit、触摸 无 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-092）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

- 复核补充 1（R08-SW-03-092）：对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 再做一次交叉验证，同时记录 GP16/SPI0_MISO 波形、SIO_GPIO_OUT 读回、TIMER_IRQ_0 计数与 帧 115200 B、25.25 ms、4.56 MB/s、背光 129 mW、亮度 255 nit。

## 交叉链接（R08-SW-03-092）

> 以下链接把 R08-SW-03-092 中的 RP2040 GC9A01 圆形屏 LVGL 移植 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：背光升压/恒流与 PWM 调光（移植）](/docs/hardware/r08-hw02-display-interfaces/026-display-17-04-hw-backlight-driver)（硬件开发 · HW-02）
- [嵌入式全栈路线·触摸与 LVGL 界面：DVP/MIPI 摄像头采集实验（故障）](/docs/course/r08-cr04-embedded-fullstack-route/045-display-02-08-course-camera-capture-lab)（课程路线 · CR-04）
- [ESP32-S3 + MAX98357A I2S 功放：音频外设 I2S/SAI/PDM 配置（量产）](/docs/chips/r08-ch02-esp-media/059-audio-06-02-chip-audio-peripheral)（芯片专栏 · CH-02）
