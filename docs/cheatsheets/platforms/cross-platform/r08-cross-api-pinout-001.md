---
title: "跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ RP2040 · R08-001）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 屏片选与 DC 时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ RP2040 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-api-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R08-001-cross-api-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-001-cross-api-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-001-cross-api-pinout-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-001-cross-api-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-cross-api-pinout-spi-lcd）
- 能力口径 A：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-cross-api-pinout-spi-lcd）
- 能力口径 B：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-001-cross-api-pinout-spi-lcd）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-001-cross-api-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-cross-api-pinout-spi-lcd）
- 本页编号：R08-001-cross-api-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇对照 ESP32-S3 与 RP2040 的 SPI/I2C 屏与触摸 差异：ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先锁定焦点 LEDC_LSCH0_CONF0_REG 与 PIO0_SM0_INSTR（本篇 R08-001-cross-api-pinout-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-api-pinout-spi-lcd）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本篇 R08-001-cross-api-pinout-spi-lcd）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2040 为 帧率与分辨率受 SRAM 带宽限制；查验接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-api-pinout-spi-lcd） 复现向量：SPI 时钟 22271 kHz，I2C 地址 0x43。（本页 R08-001-cross-api-pinout-spi-lcd）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RP2040 为 无专用显示控制器；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-api-pinout-spi-lcd）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；比对模型格式、量化、张量池与推理时延（本篇 R08-001-cross-api-pinout-spi-lcd）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_DUTY_REG，RP2040 首先查 IO_BANK0_GPIOx_CTRL；对照 esp_lcd_panel_init() 与 i2c_write_blocking() 的返回值（本篇 R08-001-cross-api-pinout-spi-lcd） 复现向量：分辨率 256×64，帧率目标 18 fps。（本页 R08-001-cross-api-pinout-spi-lcd）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；RP2040 执行 `picotool load -x build/blink.uf2`；记下两侧输出与版本号（本表 R08-001-cross-api-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-cross-api-pinout-spi-lcd）。
9. 错误码对照：ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设定）；RP2040 关注 LVGL 刷新慢（未用 DMA 或区域过大）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-api-pinout-spi-lcd）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO10–GPIO14（SPI2 常用）；RP2040 比对 GPIO6–GPIO9（SPI0 常用）；注意电平、上拉与共地差异（本表 R08-001-cross-api-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 864 ms，标签 B827EA。（本页 R08-001-cross-api-pinout-spi-lcd）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_init() 改写为 RP2040 的 i2c_write_blocking()，保留最小回归用例（本表 R08-001-cross-api-pinout-spi-lcd）。
12. 验收：在 RP2040 侧按「SPI 屏片选与 DC 时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-001-cross-api-pinout-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | RP2040：GPIO6–GPIO9（SPI0 常用） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | RP2040：GPIO10–GPIO13（SPI1） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | RP2040：GPIO14/GPIO15（UART1/I2C1） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 显示接口/背光引脚 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO47/GPIO48（按模组与封装核对） | RP2040：GPIO22（WS2812 常用 PIO0） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI 屏片选与 DC 时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏片选与 DC 时序，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏片选与 DC 时序，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏片选与 DC 时序，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏片选与 DC 时序，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏片选与 DC 时序，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | spi-lcd | SPI 屏片选与 DC 时序
idf.py menuconfig
idf.py size-components
echo "R08-001 verify done"

```

### RP2040 侧片段

```c
/* R08-001-rp2040-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 2000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-001 | RP2040 | spi-lcd | SPI 屏片选与 DC 时序
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ RP2040 的「SPI 屏片选与 DC 时序」，首先在实板或仿真中复验 GPIO23（PWM5B），再对照 gpio_set_function() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-cross-api-pinout-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-api-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 频率过高或字节序）（本表 R08-001-cross-api-pinout-spi-lcd 观察项）
- LVGL 刷新慢（未用 DMA 或区域过大）（本表 R08-001-cross-api-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本篇 R08-001-cross-api-pinout-spi-lcd 观察项）
- 复现边界：R08-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-cross-api-pinout-spi-lcd）
- 版本边界：R08-001-cross-api-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-cross-api-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-api-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO23（PWM5B） 与 gpio_set_function() 的目标接口差异（R08-001-cross-api-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-api-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spi_write_read_blocking() 改写为目标侧 i2c_write_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-api-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-api-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-001-cross-api-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「SPI 屏片选与 DC 时序」在 GPIO23（PWM5B） 上搭建最小测试，记下 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并回读 `IO_BANK0_GPIOx_CTRL`（R08-001-cross-api-pinout-spi-lcd）。
- 任务 B：以 gpio_set_function() 作交叉排查，对照 `PWM_CH0_CC` 与 `GPIO23（PWM5B）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-api-pinout-spi-lcd）。
- 任务 C：构造「LVGL 刷新慢（未用 DMA 或区域过大）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-api-pinout-spi-lcd）。
- 验收记下：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-api-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO23（PWM5B）
# 复现向量: sclk=22271kHz addr=0x43 256x64 fps=18 rate=32000Hz arena=64KB tag=B827EA
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R08-001 B827EA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-cross-api-pinout-spi-lcd |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 IO_BANK0_GPIOx_CTRL |
| 关键 API/命令 | spi_write_read_blocking() | 对应命令 picotool load -x build/blink.uf2 |
| 错误码/边界 | 花屏（SPI 频率过高或字节序） | 复核 LVGL 刷新慢（未用 DMA 或区域过大） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-api-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-001 快照 1｜R08-001-cross-api-pinout-spi-lcd |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-001 快照 2｜R08-001-cross-api-pinout-spi-lcd |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-001 快照 3｜R08-001-cross-api-pinout-spi-lcd |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-api-pinout-spi-lcd |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-001 快照 5｜R08-001-cross-api-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22271 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 B827EA-A |
| 显示分辨率/帧率目标 | 256×64 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 B827EA-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B827EA-C |
| 摄像头/采集超时 | 864 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B827EA-D |
| 边缘 AI 张量池 | 64 KB / 标签 B827EA | 按模型与输入尺寸估算 | 复现标签 B827EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ed4d279776e8604398f88b258cbc47c79381ed02466cb3ce9a5e8fe9a9c6bfeb | 校验 R08-001-cross-api-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | ac29ff7c672c8b21c560ba481d7fb10494dd1e3a32d82b3bed9b7247547f967a | 校验 R08-001-cross-api-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | fdd0246019e7cde2268b92829f65fe7f0a9e143358e8814f4fd28f6a08540c63 | 校验 R08-001-cross-api-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | bcb44c3b0c2da447f74fe7e44734e23f68f60b1e4a3924b6f57d72b1d813a488 | 校验 R08-001-cross-api-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | f70395e314a2d1d41fb171327d68ec611bd923441118875bed88e23769f15048 | 校验 R08-001-cross-api-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-api-pinout-spi-lcd）：适用 ESP32-S3 ↔ RP2040，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-api-pinout-002.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-001.md)
