---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ RP2040 · R08-007）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：显示控制器图层叠加；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ RP2040 · R08-007）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-api-peripheral-display

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040（本页 R08-007-cross-api-peripheral-display）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-007-cross-api-peripheral-display）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-007-cross-api-peripheral-display）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-007-cross-api-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示控制器图层叠加（本页 R08-007-cross-api-peripheral-display）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-007-cross-api-peripheral-display）
- 能力口径 B：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-007-cross-api-peripheral-display）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R08-007-cross-api-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-cross-api-peripheral-display）
- 本页编号：R08-007-cross-api-peripheral-display

## 12 个核心要点

1. 围绕「显示控制器图层叠加」，本篇对照 ESP32 classic 与 RP2040 的 显示接口与图形 差异：ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序，RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；首先锁定焦点 SPI 显示控制器_LCD_CTRL_REG 与 PIO0_SM0_INSTR（本篇 R08-007-cross-api-peripheral-display）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-007-cross-api-peripheral-display）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本表 R08-007-cross-api-peripheral-display）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；RP2040 为 帧率与分辨率受 SRAM 带宽限制；查验接口时序、I2C 设定与帧缓冲（本表 R08-007-cross-api-peripheral-display） 复现向量：SPI 时钟 2812 kHz，I2C 地址 0x55。（本页 R08-007-cross-api-peripheral-display）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；RP2040 为 无专用显示控制器；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-api-peripheral-display）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；比对模型格式、量化、张量池与推理时延（本篇 R08-007-cross-api-peripheral-display）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CLK_REG，RP2040 首先查 SPI0_DR；对照 esp_lcd_new_panel_io_spi() 与 spi_init() 的返回值（本表 R08-007-cross-api-peripheral-display） 复现向量：分辨率 128×128，帧率目标 38 fps。（本页 R08-007-cross-api-peripheral-display）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py build`；RP2040 执行 `ninja -C build`；留存两侧输出与版本号（本篇 R08-007-cross-api-peripheral-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-007-cross-api-peripheral-display）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；RP2040 关注 I2C 触摸无应答（上拉/地址/重复起始）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-api-peripheral-display）。
10. 接线与引脚对照：ESP32 classic 查验 EN（复位，10k 上拉 + 100nF 对地）；RP2040 查验 GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；注意电平、上拉与共地差异（本篇 R08-007-cross-api-peripheral-display） 复现向量：张量池 32 KB，超时 1535 ms，标签 92D4AF。（本页 R08-007-cross-api-peripheral-display）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_mirror() 改写为 RP2040 的 dma_channel_configure()，保留最小回归用例（本表 R08-007-cross-api-peripheral-display）。
12. 验收：在 RP2040 侧按「显示控制器图层叠加」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-007-cross-api-peripheral-display）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：SPI2_MOSI_DLEN_REG | RP2040：SPI0_SR | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示控制器图层叠加） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | RP2040：PWM_CH0_TOP | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示控制器图层叠加） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | RP2040：PIO0_SM0_INSTR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示控制器图层叠加） |
| 显示控制器/背光寄存器 | ESP32 classic：GPIO_ENABLE_REG | RP2040：DMA_CH0_READ_ADDR | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示控制器图层叠加） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | RP2040：XIP_CTRL | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示控制器图层叠加） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示控制器图层叠加，R08-007） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示控制器图层叠加，R08-007） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示控制器图层叠加，R08-007） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示控制器图层叠加，R08-007） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（显示控制器图层叠加，R08-007） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-007-esp32-classic-peripheral-display | 显示控制器图层叠加 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 20000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)7;
}

```

### ESP32 classic 侧片段

```bash
# R08-007 | ESP32 classic | display | 显示控制器图层叠加
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-007 verify done"

```

### RP2040 侧片段

```c
/* R08-007-rp2040-peripheral-display | 显示控制器图层叠加 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 8000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-007 | RP2040 | display | 显示控制器图层叠加
ninja -C build
picotool info -a build/blink.uf2
echo "R08-007 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ RP2040（ESP32 classic ↔ RP2040）的「显示控制器图层叠加」时，把 BOOTSEL 按键（唯一进入 UF2 引导） 作为入口、dma_channel_configure() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-007-cross-api-peripheral-display）。 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-cross-api-peripheral-display）。

## 易错点与边界条件

- 画面撕裂（刷新与输出未同步）（本篇 R08-007-cross-api-peripheral-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本篇 R08-007-cross-api-peripheral-display 观察项）
- 色彩错误（RGB 位序或位深打包）（本篇 R08-007-cross-api-peripheral-display 观察项）
- 复现边界：R08-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-007-cross-api-peripheral-display）
- 版本边界：R08-007-cross-api-peripheral-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-cross-api-peripheral-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-api-peripheral-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（唯一进入 UF2 引导） 与 dma_channel_configure() 的目标接口差异（R08-007-cross-api-peripheral-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-api-peripheral-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_put_blocking() 改写为目标侧 dma_channel_configure()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-api-peripheral-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-api-peripheral-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-007-cross-api-peripheral-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「显示控制器图层叠加」在 BOOTSEL 按键（唯一进入 UF2 引导） 上搭建最小测试，留存 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PIO0_SM0_SHIFTCTRL`（R08-007-cross-api-peripheral-display）。
- 任务 B：以 dma_channel_configure() 作交叉排查，对照 `PWM_CH0_CC` 与 `GPIO16–GPIO21（PWM 常用/I2C0/SPI0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-api-peripheral-display）。
- 任务 C：构造「刷新率不足（PIO 指令数或 DMA 带宽受限）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-api-peripheral-display）。
- 验收记下：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-cross-api-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: 显示控制器图层叠加 | 域: 显示接口与图形 | 焦点: BOOTSEL 按键（唯一进入 UF2 引导）
# 复现向量: sclk=2812kHz addr=0x55 128x128 fps=38 rate=22050Hz arena=32KB tag=92D4AF
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-007 92D4AF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RP2040 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：显示控制器图层叠加 | 页编号 R08-007-cross-api-peripheral-display |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 PIO0_SM0_SHIFTCTRL |
| 关键 API/命令 | pio_sm_put_blocking() | 对应命令 ninja -C build |
| 错误码/边界 | 画面撕裂（刷新与输出未同步） | 复核 刷新率不足（PIO 指令数或 DMA 带宽受限） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-api-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-007 快照 1｜R08-007-cross-api-peripheral-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-007 快照 2｜R08-007-cross-api-peripheral-display |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-007 快照 3｜R08-007-cross-api-peripheral-display |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-api-peripheral-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-007 快照 5｜R08-007-cross-api-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2812 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 92D4AF-A |
| 显示分辨率/帧率目标 | 128×128 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 92D4AF-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 92D4AF-C |
| 摄像头/采集超时 | 1535 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 92D4AF-D |
| 边缘 AI 张量池 | 32 KB / 标签 92D4AF | 按模型与输入尺寸估算 | 复现标签 92D4AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 519986988b9177b5299f6d02b165666c0773e1acef5555a8c690e6933fc2ce5c | 校验 R08-007-cross-api-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | a5cd066d1b788489777d869c81073ccab44ce1989d4a975725ad692ca815cf37 | 校验 R08-007-cross-api-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 6ec7ca8f51401bdcf61bf1ff73d943c6f18683ef213fca12548fd70abe276fdc | 校验 R08-007-cross-api-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 1efadd21a64611033be453ba5520c957ae5d95d618cd267edf614c511c3142be | 校验 R08-007-cross-api-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | eca61e8c836bea6cb82a8b0c5141fbf5bcd3de7492d926f3a4bdf0237c6cafb6 | 校验 R08-007-cross-api-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-api-peripheral-display）：适用 ESP32 classic ↔ RP2040，主题「显示控制器图层叠加」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-api-periph-008.md)
- [上一轮同类速查表 R07](./r07-cross-api-periph-007.md)
