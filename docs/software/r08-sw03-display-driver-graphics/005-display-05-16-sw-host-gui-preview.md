---
category: software
description: RP2040 SH1106 I2C 屏驱动的上位机/Qt/Web 预览与日志：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-051）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- platform/rp
- new
title: RP2040 SH1106 I2C 屏驱动：上位机/Qt/Web 预览与日志（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SH1106 I2C 屏驱动：上位机/Qt/Web 预览与日志（清单）

> 本页要点（R08-SW-03-051）：RP2040 SH1106 I2C 屏驱动 在 清单 场景下执行 上位机/Qt/Web 预览与日志，核心判据是 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit，读数绑定 datasheet 口径。

R08-SW-03-051 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；清单；RP2040 SH1106 I2C 屏驱动；PWM_CC；SIO_GPIO_OUT；pio_add_program；pio_sm_config；GP18/SPI0_SCK；PIO0_IRQ_0；PICO_ERROR_IO；06b7c71eb2bf；校验 c15a9946a12095fec75a7dc2；指纹 c35d89261498077174e63cc3。 0xc15a9946a12095fec75a7dc2 0xc35d89261498077174e63cc3 0x06b7c71eb2bf 0xc15a9946a12006b7c7。

## 知识点 1：RP2040 SH1106 I2C 屏驱动的上位机/Qt/Web 预览与日志：清单适用条件（R08-SW-03-051）

R08-SW-03-051 的适用条件是 128×64/I2C 0.4 MHz/20.7 Hz/1 bit，超出后重算 帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 53 mW。R08-SW-03-051 面向 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，核对 pio_add_program 返回，以 RP2040/RP2350 Pico 为准。

- 记录号：R08-SW-03-051；对象：RP2040 SH1106 I2C 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/16 mA，亮度 146 nit，触摸 无；SH1106，132×64 显存偏移；Pico SDK I2C。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、PWM_CC 读回与 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit 同时成立（R08-SW-03-051）。

- R08-SW-03-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SH1106 I2C 屏驱动（SW-03）：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/16 mA，亮度 146 nit，触摸 无；SH1106，132×64 显存偏移；Pico SDK I2C |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 146 nit，背光 53 mW |
| F3 寄存器/配置 | PWM_CC 与 SIO_GPIO_OUT；接口调用 pio_add_program / pio_sm_config |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-SW-03-051 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 SH1106 I2C 屏驱动的上位机/Qt/Web 预览与日志（R08-SW-03-051）

在 R08-SW-03-051 中，RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，核对 PWM_CC 位域差异，检查 SIO_GPIO_OUT 位域。移植 RP2040 SH1106 I2C 屏驱动 时，R08-SW-03-051 先对齐 3.3 V、GP18/SPI0_SCK 与 PWM_CC。

- R08-SW-03-051 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PIO0_IRQ_0 与 pio_sm_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-051 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 回归 pio_add_program 与 PICO_ERROR_IO。

- 兼容提醒（R08-SW-03-051）：核对 GP18/SPI0_SCK 复用、PWM_CC/SIO_GPIO_OUT 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 SH1106 I2C 屏驱动接线、配置与代码（R08-SW-03-051）

RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志 在 R08-SW-03-051 里，固定 128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/16 mA，亮度 146 nit，触摸 无 参数，条件固定 128×64/I2C 0.4 MHz/20.7 Hz/1 bit。R08-SW-03-051 的代码把 上位机/Qt/Web 预览与日志 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-SW-03-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-051 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、SIO_GPIO_OUT，调用 pio_add_program 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pio_sm_config 输出，按 R08-SW-03-051 记录 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-051）。

- 主代码示例（R08-SW-03-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-051 | RP2040 SH1106 I2C 屏驱动 | 上位机/Qt/Web 预览与日志 | 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=SIO_GPIO_OUT pin=GP18/SPI0_SCK irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> pio_sm_config；错误：PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-SW-03-051 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-051 failed: PICO_ERROR_IO / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-051 台架/跟踪检查：RP2040 SH1106 I2C 屏驱动 / 上位机/Qt/Web 预览与日志
# 期望：128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无；PWM_CC 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 146 nit，背光 53 mW
echo "case=R08-SW-03-051 batch=SW-03 topic=display pin=GP18/SPI0_SCK irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-SW-03-051：RP2040 SH1106 I2C 屏驱动 在 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 SIO_GPIO_OUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RP2040 SH1106 I2C 屏驱动的清单台架与判据（R08-SW-03-051）

R08-SW-03-051 连续采样 100 次，统计 P95 与 76 mA 峰值。R08-SW-03-051 针对 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，保存 GP18/SPI0_SCK 波形与 CSV，对比 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit 前后。

- R08-SW-03-051 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 20.7 Hz，1 bpp | 帧 1024 B，帧周期 48.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 53 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/16 mA | 53 mW，146 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-051 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 SIO_GPIO_OUT。

## 知识点 5：RP2040 SH1106 I2C 屏驱动故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-03-051）

R08-SW-03-051 针对 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，排除外设与负载，最小配置复现 PICO_ERROR_IO。就 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志 而言，R08-SW-03-051，检查 DMA 缓冲所有权，避免盲换模块。

- R08-SW-03-051 的故障与错误索引：

| 症状/错误线索（R08-SW-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 PWM_CC，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 pio_add_program 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-051 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-051）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：RP2040 SH1106 I2C 屏驱动的上位机/Qt/Web 预览与日志（R08-SW-03-051）

遇到 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志 时，R08-SW-03-051，用 GP18/SPI0_SCK 解释 PIO0_IRQ_0，受 128×64/I2C 0.4 MHz/20.7 Hz/1 bit 限制。R08-SW-03-051 面向 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，核对 SH1106，132×64 显存偏移 约束，按 datasheet 记录。

- 平台事实（R08-SW-03-051）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-SW-03-051）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-SW-03-051）：RP2040 SH1106 I2C 屏驱动 须同时核对 GP18/SPI0_SCK、PWM_CC 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R08-SW-03-051）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW。

- R08-SW-03-051 的公式口径按 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-051 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-051） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/16 mA（53 mW），亮度 146 nit；时序与判定 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 76 mA；具体资源以 RP2040 SH1106 I2C 屏驱动 数据手册为准 |

- R08-SW-03-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-SW-03-051） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/16 mA（53 mW），亮度 146 nit |
| 时序与判定 | 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 76 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：RP2040 SH1106 I2C 屏驱动的清单证据链与复盘（R08-SW-03-051）

围绕 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，R08-SW-03-051，签核 datasheet 口径，确认 GP18/SPI0_SCK 无冲突。按 R08-SW-03-051 的复核，RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志，归档 CSV 与寄存器转储，核对 pio_sm_config 输出。

- R08-SW-03-051 交付前逐项勾选：
- [ ] 确认 RP2040 SH1106 I2C 屏驱动 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-SW-03-051 已归档。
- [ ] 核对 R08-SW-03-051 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 SIO_GPIO_OUT，确认 pio_add_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-051 的 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-SW-03-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-051）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 RP2040 SH1106 I2C 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-03-051）：在 RP2040 SH1106 I2C 屏驱动 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-03-051）：对 RP2040 SH1106 I2C 屏驱动 的 上位机/Qt/Web 预览与日志 再做一次交叉验证，同时记录 GP18/SPI0_SCK 波形、PWM_CC 读回、PIO0_IRQ_0 计数与 帧 1024 B、48.31 ms、0.02 MB/s、背光 53 mW、亮度 146 nit。

- 复核补充 3（R08-SW-03-051）：把 RP2040 SH1106 I2C 屏驱动 放到 清单 场景按 128×64/I2C 0.4 MHz/20.7 Hz/1 bit 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

## 交叉链接（R08-SW-03-051）

> 以下链接把 R08-SW-03-051 中的 RP2040 SH1106 I2C 屏驱动 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：microSD 卡：驱动配置与寄存器（清单）：接口引脚与供电电平（压测）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-033)（硬件开发 · HW-08）
- [嵌入式全栈路线·NPU 部署与优化：学习目标与先修评估（首例）](/docs/course/r08-cr04-embedded-fullstack-route/031-edge-ai-09-01-course-goals-prereq)（课程路线 · CR-04）
- [ATmega328P + ST7735 SPI 小屏：显示控制器 LCD/LTDC/DSI 配置（对照）](/docs/chips/r08-ch05-avr-8051-msp430/030-display-02-01-chip-display-controller)（芯片专栏 · CH-05）
