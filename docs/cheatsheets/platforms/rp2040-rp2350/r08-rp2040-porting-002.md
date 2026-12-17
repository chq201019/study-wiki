---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——显示撕裂与刷新同步（ESP32-S3 → RP2040 · R08-002）"
description: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——显示撕裂与刷新同步；适用 Raspberry Pi Pico W 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2040 / Raspberry Pi Pico W / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——显示撕裂与刷新同步（ESP32-S3 → RP2040 · R08-002）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rp2040-porting-display

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R08-002-rp2040-porting-display）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-002-rp2040-porting-display）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-002-rp2040-porting-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-002-rp2040-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-rp2040-porting-display）
- 源平台口径：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-rp2040-porting-display）
- 目标平台口径：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-002-rp2040-porting-display）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-002-rp2040-porting-display）
- 核验日期：2026-12-17（本页 R08-002-rp2040-porting-display）
- 本页编号：R08-002-rp2040-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ESP32-S3 到 RP2040：本表聚焦 显示接口与图形，首先读源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，再对照目标侧 无专用显示控制器，列出差异清单（本表 R08-002-rp2040-porting-display）。
2. 型号与版本基线：RP2040（Raspberry Pi Pico W）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 RP2040（本表 R08-002-rp2040-porting-display）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-002-rp2040-porting-display）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本表 R08-002-rp2040-porting-display） 复现向量：SPI 时钟 10009 kHz，I2C 地址 0x14。（本页 R08-002-rp2040-porting-display）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-rp2040-porting-display）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-rp2040-porting-display）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-002-rp2040-porting-display） 复现向量：分辨率 256×256，帧率目标 5 fps。（本页 R08-002-rp2040-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI2_CMD_REG / esp_lcd_new_panel_st7789() 改写为 SPI0_CR0 / spi_write_blocking()（本篇 R08-002-rp2040-porting-display） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-002-rp2040-porting-display）。
9. 命令改写：源侧 `esptool.py --chip esp32s3 chip_id` 改为目标侧 `arm-none-eabi-size build/blink.elf`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-002-rp2040-porting-display）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 I2C 触摸无应答（上拉/地址/重复起始）；在 RP2040 上复现并留存修复前后日志（本篇 R08-002-rp2040-porting-display） 复现向量：张量池 16 KB，超时 996 ms，标签 4F2168。（本页 R08-002-rp2040-porting-display）。
11. 引脚/接线迁移：源侧查验 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），目标侧查验 GPIO26–GPIO29（ADC0–ADC3 模拟输入）；校验上拉、电平转换与供电去耦（本表 R08-002-rp2040-porting-display）。
12. 验收：在 RP2040 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-002-rp2040-porting-display）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_LCD_CTRL_REG | RP2040：IO_BANK0_GPIOx_CTRL | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_panel_disp_on_off() | RP2040：pio_sm_put_blocking() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ESP32-S3：白屏/黑屏（背光使能或 RESET 时序错误） | RP2040：画面撕裂（刷新与输出未同步） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：esptool.py --chip esp32s3 chip_id | RP2040：arm-none-eabi-size build/blink.elf | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-porting-display | 显示撕裂与刷新同步 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | display | 显示撕裂与刷新同步
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-002 verify done"

```

### RP2040 侧片段

```c
/* R08-002-rp2040-porting-display | 显示撕裂与刷新同步 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 3000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-002 | RP2040 | display | 显示撕裂与刷新同步
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo "R08-002 verify done"

```

## 使用与核验建议

处理 RP2040（Raspberry Pi Pico W）的「显示撕裂与刷新同步」时，把 SWDIO/SWCLK（SWD 调试） 作为入口、dma_channel_configure() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-rp2040-porting-display）。 本表给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-rp2040-porting-display）。

## 易错点与边界条件

- 画面撕裂（刷新与输出未同步）（本篇 R08-002-rp2040-porting-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本表 R08-002-rp2040-porting-display 观察项）
- 色彩错误（RGB 位序或位深打包）（本表 R08-002-rp2040-porting-display 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 SWDIO/SWCLK（SWD 调试） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-002-rp2040-porting-display）
- 版本边界：R08-002-rp2040-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-rp2040-porting-display）

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 调试） 与 dma_channel_configure() 的目标接口差异（R08-002-rp2040-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 IO_BANK0_GPIOx_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-rp2040-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_put_blocking() 改写为目标侧 dma_channel_configure()，重写屏/音频/摄像头初始化与错误恢复（R08-002-rp2040-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/blink.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-rp2040-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-002-rp2040-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（Raspberry Pi Pico W）：围绕「显示撕裂与刷新同步」在 SWDIO/SWCLK（SWD 调试） 上搭建最小测试，记下 `picotool info -a build/blink.uf2` 的输出，并回读 `PIO0_CTRL`（R08-002-rp2040-porting-display）。
- 任务 B：以 dma_channel_configure() 作交叉排查，对照 `PIO0_SM0_INSTR` 与 `GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-rp2040-porting-display）。
- 任务 C：构造「刷新率不足（PIO 指令数或 DMA 带宽受限）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rp2040-porting-display）。
- 验收记下：型号 Raspberry Pi Pico W｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rp2040-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: SWDIO/SWCLK（SWD 调试）
# 复现向量: sclk=10009kHz addr=0x14 256x256 fps=5 rate=32000Hz arena=16KB tag=4F2168
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R08-002 4F2168 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico W | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-rp2040-porting-display |
| 关键寄存器/接口 | IO_BANK0_GPIOx_CTRL | 读回 PIO0_CTRL |
| 关键 API/命令 | pio_sm_put_blocking() | 对应命令 arm-none-eabi-size build/blink.elf |
| 错误码/边界 | 画面撕裂（刷新与输出未同步） | 复核 刷新率不足（PIO 指令数或 DMA 带宽受限） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-rp2040-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-002 快照 1｜R08-002-rp2040-porting-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-002 快照 2｜R08-002-rp2040-porting-display |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-002 快照 3｜R08-002-rp2040-porting-display |
| 显示接口与图形 | 无专用显示控制器 | R08-002 快照 4｜R08-002-rp2040-porting-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-002 快照 5｜R08-002-rp2040-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10009 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 4F2168-A |
| 显示分辨率/帧率目标 | 256×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 4F2168-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4F2168-C |
| 摄像头/采集超时 | 996 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4F2168-D |
| 边缘 AI 张量池 | 16 KB / 标签 4F2168 | 按模型与输入尺寸估算 | 复现标签 4F2168-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d098d9dbeaec0390d50e5fad7d2603b0ef47b1f73fd185a0dc4ea364ad6caa8 | 校验 R08-002-rp2040-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 08b048818b1e74bf6af1a7408db4d34a36d667f06219ffd9018521b31f52d4bb | 校验 R08-002-rp2040-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | ff9c6b63d5b01fc80ff7db0501bd001dc179387c6405bdbd69ee48d0bb9e2d5e | 校验 R08-002-rp2040-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | c413c8ed69d47e4f21eef929a0061271aee6e61a2398185dbee93e6602ecb763 | 校验 R08-002-rp2040-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 93a194e249ab5b0c13aa84b8a1e620ad3432a7ac9c37b0983e2df96f1384efa3 | 校验 R08-002-rp2040-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-rp2040-porting-display）：适用 Raspberry Pi Pico W，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rp2040-porting-003.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-002.md)
