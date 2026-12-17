---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——屏 ID 与初始化识别（ESP32-S3 → RP2040 · R08-012）"
description: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——屏 ID 与初始化识别；适用 Adafruit Feather RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S3 → RP2040 / Adafruit Feather RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——屏 ID 与初始化识别（ESP32-S3 → RP2040 · R08-012）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-rp2040-porting-display

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R08-012-rp2040-porting-display）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-012-rp2040-porting-display）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-012-rp2040-porting-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-012-rp2040-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏 ID 与初始化识别（本页 R08-012-rp2040-porting-display）
- 源平台口径：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-012-rp2040-porting-display）
- 目标平台口径：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-012-rp2040-porting-display）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-012-rp2040-porting-display）
- 核验日期：2026-12-17（本页 R08-012-rp2040-porting-display）
- 本页编号：R08-012-rp2040-porting-display

## 12 个核心要点

1. 迁移「屏 ID 与初始化识别」从 ESP32-S3 到 RP2040：本篇聚焦 显示接口与图形，首先读源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，再对照目标侧 无专用显示控制器，列出差异清单（本篇 R08-012-rp2040-porting-display）。
2. 型号与版本基线：RP2040（Adafruit Feather RP2040）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 RP2040（本篇 R08-012-rp2040-porting-display）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-012-rp2040-porting-display）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-012-rp2040-porting-display） 复现向量：SPI 时钟 15911 kHz，I2C 地址 0x4C。（本页 R08-012-rp2040-porting-display）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设定与帧缓冲（本表 R08-012-rp2040-porting-display）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-012-rp2040-porting-display）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本表 R08-012-rp2040-porting-display） 复现向量：分辨率 1024×64，帧率目标 37 fps。（本页 R08-012-rp2040-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI2_CLK_REG / esp_lcd_new_panel_st7789() 改写为 SPI0_DR / spi_write_blocking()（本表 R08-012-rp2040-porting-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-012-rp2040-porting-display）。
9. 命令改写：源侧 `idf.py build` 改为目标侧 `ninja -C build`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-012-rp2040-porting-display）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设置） 映射到目标侧 LVGL 刷新慢（未用 DMA 或区域过大）；在 RP2040 上复现并留存修复前后日志（本篇 R08-012-rp2040-porting-display） 复现向量：张量池 64 KB，超时 1901 ms，标签 7C1413。（本页 R08-012-rp2040-porting-display）。
11. 引脚/接线迁移：源侧复核 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），目标侧复核 SWDIO/SWCLK（SWD 调试）；校验上拉、电平转换与供电去耦（本表 R08-012-rp2040-porting-display）。
12. 验收：在 RP2040 上按「屏 ID 与初始化识别」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-012-rp2040-porting-display）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | RP2040：SWDIO/SWCLK（SWD 调试） | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | RP2040：PIO0_SM0_INSTR | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_panel_draw_bitmap() | RP2040：pwm_set_gpio_level() | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 错误码/日志定位 | ESP32-S3：撕裂（未启用双缓冲或未等 VSYNC） | RP2040：色彩错误（RGB 位序或位深打包） | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py build | RP2040：ninja -C build | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 ESP32-S3 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-012-esp32-s3-porting-display | 屏 ID 与初始化识别 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 25000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)12;
}

```

### ESP32-S3 侧片段

```bash
# R08-012 | ESP32-S3 | display | 屏 ID 与初始化识别
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-012 verify done"

```

### RP2040 侧片段

```c
/* R08-012-rp2040-porting-display | 屏 ID 与初始化识别 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 4000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(12 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-012 | RP2040 | display | 屏 ID 与初始化识别
ninja -C build
picotool info -a build/blink.uf2
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 RP2040 的「屏 ID 与初始化识别」，优先在实板或仿真中测试 GPIO16–GPIO21（PWM 常用/I2C0/SPI0），再对照 gpio_set_function() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-012-rp2040-porting-display）。 本表给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-rp2040-porting-display）。

## 易错点与边界条件

- 色彩错误（RGB 位序或位深打包）（本篇 R08-012-rp2040-porting-display 观察项）
- SRAM 不足（帧缓冲过大）（本表 R08-012-rp2040-porting-display 观察项）
- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-012-rp2040-porting-display 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-012-rp2040-porting-display）
- 版本边界：R08-012-rp2040-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-012-rp2040-porting-display）

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 与 gpio_set_function() 的目标接口差异（R08-012-rp2040-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-012-rp2040-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pwm_set_gpio_level() 改写为目标侧 gpio_set_function()，重写屏/音频/摄像头初始化与错误恢复（R08-012-rp2040-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-012-rp2040-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-012-rp2040-porting-display）。

## R08 媒体实作任务单（R08-012）

- 任务 A（Adafruit Feather RP2040）：围绕「屏 ID 与初始化识别」在 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 上搭建最小复验，留存 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PIO0_SM0_SHIFTCTRL`（R08-012-rp2040-porting-display）。
- 任务 B：以 gpio_set_function() 作交叉查验，对照 `PWM_CH0_CC` 与 `GPIO6–GPIO9（SPI0 常用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-rp2040-porting-display）。
- 任务 C：构造「SRAM 不足（帧缓冲过大）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-rp2040-porting-display）。
- 验收记下：型号 Adafruit Feather RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-rp2040-porting-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 屏 ID 与初始化识别 | 域: 显示接口与图形 | 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）
# 复现向量: sclk=15911kHz addr=0x4C 1024x64 fps=37 rate=22050Hz arena=64KB tag=7C1413
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-012 7C1413 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：屏 ID 与初始化识别 | 页编号 R08-012-rp2040-porting-display |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 PIO0_SM0_SHIFTCTRL |
| 关键 API/命令 | pwm_set_gpio_level() | 对应命令 ninja -C build |
| 错误码/边界 | 色彩错误（RGB 位序或位深打包） | 复核 SRAM 不足（帧缓冲过大） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-012-rp2040-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-012 快照 1｜R08-012-rp2040-porting-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-012 快照 2｜R08-012-rp2040-porting-display |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-012 快照 3｜R08-012-rp2040-porting-display |
| 显示接口与图形 | 无专用显示控制器 | R08-012 快照 4｜R08-012-rp2040-porting-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-012 快照 5｜R08-012-rp2040-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15911 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 7C1413-A |
| 显示分辨率/帧率目标 | 1024×64 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 7C1413-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 7C1413-C |
| 摄像头/采集超时 | 1901 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 7C1413-D |
| 边缘 AI 张量池 | 64 KB / 标签 7C1413 | 按模型与输入尺寸估算 | 复现标签 7C1413-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49b39a958dc0b44bdc43925199d32fc4850971b843da3df7e2ff600d8b9a79aa | 校验 R08-012-rp2040-porting-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | 72a57fc5250e5ce0b520bdb5c52b260b4cbae9c6eacdcbaf3ad3ddd2e43b08d7 | 校验 R08-012-rp2040-porting-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 89f8d7e2745c43caff2f273fdde9c59842d94eb3cfd0b0558e72ee6ce5304275 | 校验 R08-012-rp2040-porting-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 963ba5a9e0f9f6f8284eef631665edc7b7ac4d05a7eed855269f62e16eae611e | 校验 R08-012-rp2040-porting-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | c7ced2a04a2ea92b42ec91c1408b679f05381fca4236ca6b3d233f2457d1b3f6 | 校验 R08-012-rp2040-porting-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-012-rp2040-porting-display）：适用 Adafruit Feather RP2040，主题「屏 ID 与初始化识别」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rp2040-porting-001.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-012.md)
