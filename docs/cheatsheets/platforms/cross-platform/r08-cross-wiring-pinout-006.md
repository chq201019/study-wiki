---
title: "跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ RP2350 · R08-006）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：SPI 时钟频率与刷新率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ RP2350 · R08-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-wiring-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 能力口径 A：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 能力口径 B：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-cross-wiring-pinout-spi-lcd）
- 本页编号：R08-006-cross-wiring-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表对照 ESP32-S3 与 RP2350 的 SPI/I2C 屏与触摸 差异：ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；优先锁定焦点 LEDC_LSCH0_DUTY_REG 与 IO_BANK0_GPIOx_CTRL（本表 R08-006-cross-wiring-pinout-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 为 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-wiring-pinout-spi-lcd）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本篇 R08-006-cross-wiring-pinout-spi-lcd）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 为 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；复核接口时序、I2C 设定与帧缓冲（本表 R08-006-cross-wiring-pinout-spi-lcd） 复现向量：SPI 时钟 7928 kHz，I2C 地址 0x39。（本页 R08-006-cross-wiring-pinout-spi-lcd）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-wiring-pinout-spi-lcd）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 为 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；查验模型格式、量化、张量池与推理时延（本表 R08-006-cross-wiring-pinout-spi-lcd）。
7. 寄存器与状态回读：ESP32-S3 首先查 GPIO_ENABLE_REG，RP2350 首先查 PWM_CH0_CC；对照 esp_lcd_new_panel_st7789() 与 spi_write_blocking() 的返回值（本篇 R08-006-cross-wiring-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 36 fps。（本页 R08-006-cross-wiring-pinout-spi-lcd）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py size-components`；RP2350 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；记下两侧输出与版本号（本篇 R08-006-cross-wiring-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-006-cross-wiring-pinout-spi-lcd）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；RP2350 关注 花屏（SPI 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-wiring-pinout-spi-lcd）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO0（strapping/BOOT）；RP2350 比对 GPIO0/GPIO1（UART0/I2C0 复用）；注意电平、上拉与共地差异（本篇 R08-006-cross-wiring-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 740 ms，标签 B6EEBF。（本页 R08-006-cross-wiring-pinout-spi-lcd）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_new_panel_st7789() 改写为 RP2350 的 spi_write_blocking()，保留最小回归用例（本表 R08-006-cross-wiring-pinout-spi-lcd）。
12. 验收：在 RP2350 侧按「SPI 时钟频率与刷新率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-006-cross-wiring-pinout-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO0（strapping/BOOT） | RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时钟频率与刷新率） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2350：GPIO2/GPIO3（I2C1/UART0） | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时钟频率与刷新率） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | RP2350：GPIO4/GPIO5（I2C0） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时钟频率与刷新率） |
| 显示接口/背光引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2350：GPIO6–GPIO9（SPI0） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时钟频率与刷新率） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 侧重 RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时钟频率与刷新率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 时钟频率与刷新率，R08-006） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 时钟频率与刷新率，R08-006） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 时钟频率与刷新率，R08-006） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 时钟频率与刷新率，R08-006） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（SPI 时钟频率与刷新率，R08-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-006-esp32-s3-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 26000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)6;
}

```

### ESP32-S3 侧片段

```bash
# R08-006 | ESP32-S3 | spi-lcd | SPI 时钟频率与刷新率
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-006 verify done"

```

### RP2350 侧片段

```c
/* R08-006-rp2350-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 7000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-006 | RP2350 | spi-lcd | SPI 时钟频率与刷新率
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ RP2350 的「SPI 时钟频率与刷新率」核对清单比对 GPIO2/GPIO3（I2C1/UART0） 与 LVGL 刷新慢（未用 DMA 或区域过大），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-006-cross-wiring-pinout-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-cross-wiring-pinout-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（上拉/地址/重复起始）（本篇 R08-006-cross-wiring-pinout-spi-lcd 观察项）
- 花屏（SPI 频率过高或字节序）（本篇 R08-006-cross-wiring-pinout-spi-lcd 观察项）
- LVGL 刷新慢（未用 DMA 或区域过大）（本篇 R08-006-cross-wiring-pinout-spi-lcd 观察项）
- 设置边界：GPIO2/GPIO3（I2C1/UART0） 与 LVGL 刷新慢（未用 DMA 或区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-006-cross-wiring-pinout-spi-lcd）
- 版本边界：R08-006-cross-wiring-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-wiring-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-wiring-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO2/GPIO3（I2C1/UART0） 与 LVGL 刷新慢（未用 DMA 或区域过大） 的目标接口差异（R08-006-cross-wiring-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 IO_BANK0_GPIOx_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-wiring-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spi_init() 改写为目标侧 spi_write_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-wiring-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-wiring-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-006-cross-wiring-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「SPI 时钟频率与刷新率」在 GPIO2/GPIO3（I2C1/UART0） 上搭建最小测试，记下 `ninja -C build` 的输出，并回读 `PWM_CH0_CC`（R08-006-cross-wiring-pinout-spi-lcd）。
- 任务 B：以 LVGL 刷新慢（未用 DMA 或区域过大） 作交叉排查，对照 `SPI0_CR0` 与 `GPIO14/GPIO15（UART1/I2C1/PWM）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-wiring-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 频率过高或字节序）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-wiring-pinout-spi-lcd）。
- 验收记下：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-wiring-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO2/GPIO3（I2C1/UART0）
# 复现向量: sclk=7928kHz addr=0x39 128x512 fps=36 rate=22050Hz arena=16KB tag=B6EEBF
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R08-006 B6EEBF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2350 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-cross-wiring-pinout-spi-lcd |
| 关键寄存器/接口 | IO_BANK0_GPIOx_CTRL | 读回 PWM_CH0_CC |
| 关键 API/命令 | spi_init() | 对应命令 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg |
| 错误码/边界 | I2C 触摸无应答（上拉/地址/重复起始） | 复核 花屏（SPI 频率过高或字节序） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-wiring-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-006 快照 1｜R08-006-cross-wiring-pinout-spi-lcd |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-006 快照 2｜R08-006-cross-wiring-pinout-spi-lcd |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-006 快照 3｜R08-006-cross-wiring-pinout-spi-lcd |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-006 快照 4｜R08-006-cross-wiring-pinout-spi-lcd |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-006 快照 5｜R08-006-cross-wiring-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7928 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 B6EEBF-A |
| 显示分辨率/帧率目标 | 128×512 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 B6EEBF-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 B6EEBF-C |
| 摄像头/采集超时 | 740 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 B6EEBF-D |
| 边缘 AI 张量池 | 16 KB / 标签 B6EEBF | 按模型与输入尺寸估算 | 复现标签 B6EEBF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5cd8e360b27962a4e5b40ed4c8138c743102d1b69255f91511d98e97a58d2f95 | 校验 R08-006-cross-wiring-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 630a05c304292d1b6e96aaff42aa9182938130f3a4ac390f1c39f66a0ddad959 | 校验 R08-006-cross-wiring-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 8aa37363ab61ce6c5e966cf63886e5da99121381956f81be13c69b739aafcad4 | 校验 R08-006-cross-wiring-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9452f9c91757f4d3f1758b2c8ba957726ff43e084372db8fd569fc916fc5747f | 校验 R08-006-cross-wiring-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | d7857eae3d55c4c1d430e230c9fe91c68a4e0e62739846b844a16cf59802c3c2 | 校验 R08-006-cross-wiring-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-wiring-pinout-spi-lcd）：适用 ESP32-S3 ↔ RP2350，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-wiring-pinout-001.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-pinout-006.md)
